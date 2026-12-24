"""Bước soi văn AI trong kịch bản (Sếp chốt 2026-12-25; docs/pipeline.md mục "Soi văn AI"; config van_ai.from: DE E014+, EN E004+).

  .venv/bin/python core/scripts/van_ai.py soi E014                  # soi + sửa script.<lang>.md, ghi qa/van-ai.md (tối đa 2 vòng)
  .venv/bin/python core/scripts/van_ai.py kiem E014                 # bản hiện tại đã soi chưa (thoát 0/1)
  .venv/bin/python core/scripts/van_ai.py thu <file kịch bản> --chapter ch02 --out <thư mục>   # chạy thử, không sửa file gốc

Người soi là một phiên Claude Opus 5.6 medium MỚI (config van_ai.model; người viết là models.claude_opus), đọc cả bài như khán giả bản xứ và
tự xét theo ngữ cảnh (templates/briefs/van-ai.md). Không có danh sách cụm cấm. Máy ở đây chỉ giữ an toàn khi áp câu sửa: đúng dòng, giữ
con số, lời trích, thẻ, dòng CTA và chữ đã chốt, độ dài cả bài lệch ≤ 3%; câu không qua thì không áp và ghi lại.
Luồng: vòng 1 đọc cả bài và sửa; có sửa thì vòng 2 (phiên mới) đọc lại cả bài. Kịch bản đổi sau khi đã soi (sửa theo phiếu chấm) thì `soi`
chạy một lượt bổ sung: đọc cả bài nhưng chỉ được sửa dòng mới. Cổng `script` (gemini_run.py) đòi qa/van-ai.md đúng mã băm bản hiện tại.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

import rz

C = rz.CFG.get('van_ai') or {}
SHA_LINE = 'Mã băm kịch bản đã soi'
TAG = re.compile(r'\[[^\]]*\]|<!--.*?-->')
QUOTE = re.compile(r'„[^“”"]*[“”"]|»[^«]*«|“[^”]*”|"[^"]*"')
DIGITS = re.compile(r'\d+(?:[.,:]\d+)*')
NUM_WORDS = {  # số viết bằng chữ (không gồm ein/one vì trùng mạo từ, đại từ)
    'de': r'\b(?:zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|\w*zehn|\w+zig|\w*hundert\w*|\w*tausend\w*|million\w*|milliarde\w*|halb\w*|'
          r'dutzend\w*|erste[nmrs]?|zweite[nmrs]?|dritte[nmrs]?|vierte[nmrs]?|doppelt\w*)\b',
    'en': r'\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|\w+ty-\w+|twenty|thirty|forty|fifty|sixty|seventy|eighty|'
          r'ninety|hundreds?|thousands?|millions?|billions?|half|dozens?|first|second|third|fourth|twice)\b',
}
LANG_VI = {'de': 'Đức', 'en': 'Mỹ (tiếng Anh)', 'es': 'Tây Ban Nha', 'ja': 'Nhật', 'fr': 'Pháp'}


def applies(ep: Path) -> bool:
    import storytelling_v15 as s15  # noqa: PLC0415
    return s15.in_scope(ep, C, rz.lang())


def sha_of(ep: Path) -> str:
    import sigs  # noqa: PLC0415
    return sigs.current(ep, 'script')


def state(ep: Path) -> tuple[bool, str]:
    """(đã soi đúng bản hiện tại, lý do). Tập trước mốc: luôn True."""
    if not applies(ep):
        return True, 'tập trước mốc van_ai.from'
    p = ep / 'qa' / 'van-ai.md'
    if not p.exists():
        return False, 'chưa có qa/van-ai.md'
    m = re.search(rf'^{SHA_LINE}: `([^`]+)`', p.read_text(encoding='utf-8'), re.M)
    if not m or m.group(1) != sha_of(ep):
        return False, 'qa/van-ai.md là của bản kịch bản khác'
    return True, 'đã soi đúng bản hiện tại'


# ---------- đọc dòng lời ----------
def body_lines(src: str) -> list[dict]:
    """Dòng lời đọc theo đúng cách rz.parse_script chia chương/đoạn, kèm số dòng trong file: {n, raw, ch, para}."""
    raw = src.splitlines()
    clean = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), src, flags=re.S).splitlines()
    clean += [''] * (len(raw) - len(clean))
    start = next((i + 1 for i, x in enumerate(clean) if re.match(r'^---\s*$', x)), 0)
    out, ch, para = [], 0, 0
    for i in range(start, len(raw)):
        t = clean[i].strip()
        if t.startswith('#'):
            continue
        m = rz.MARK.match(t) if t else None
        if not t or m:
            para += 1
            if m and m.group(1).upper() == 'KAPITEL':
                ch += 1
            continue
        out.append({'n': i + 1, 'raw': raw[i].strip(), 'ch': f'ch{ch:02d}', 'para': para, 'words': len(rz.spoken(TAG.sub('', t)).split())})
    return out


def _norm(s: str) -> str:
    return re.sub(r'\W+', ' ', s.lower()).strip()


def protect(lines: list[dict], src: str, rules: dict, locked: tuple[str, ...] = ()) -> set[int]:
    """Số dòng không được sửa: ba nhịp CTA v6.0 và câu chứa chữ Sếp đã chốt."""
    keep: set[int] = set()
    total, pos = sum(x['words'] for x in lines), 0
    wps = rz.CFG['voice']['words_per_min'] / 60
    sub, like, chan = (rules.get(k) for k in ('subscribe_only', 'like_comment', 'channel_ref'))
    raw, asks = src.splitlines(), []
    for x in lines:
        left = total - pos
        if sub and re.search(sub, x['raw'], re.I):
            keep.add(x['n'])
        if left <= 15 * wps or (left <= 60 * wps and any(r and re.search(r, x['raw'], re.I) for r in (like, chan))):
            keep.add(x['n'])
        if '?' in x['raw'] and 0.65 * total <= pos <= 0.92 * total:
            asks.append(x['n'])
        if any(h and _norm(h) in _norm(x['raw']) for h in locked):
            keep.add(x['n'])
        pos += x['words']
    marked = [n for n in asks if any(re.search(r'<!--\s*cta\s*-?\s*2\b', y, re.I) for y in raw[max(0, n - 3):n + 2])]
    keep.update(marked or asks[-1:])  # Nhịp 2: câu hỏi suy ngẫm (có ghi chú cta2 thì theo ghi chú)
    return keep


# ---------- áp câu sửa ----------
def numbers(t: str, lang: str) -> Counter:
    t = TAG.sub(' ', t)
    c = Counter(DIGITS.findall(t))
    if lang in NUM_WORDS:
        c += Counter(w.lower() for w in re.findall(NUM_WORDS[lang], t, re.I))
    return c


def problem(e: dict, by_n: dict, keep: set[int], only: set[int] | None, lang: str) -> str:
    """'' khi câu sửa an toàn; ngược lại là lý do không áp."""
    try:
        a, b = int(e['tu']), int(e.get('den') or e['tu'])
        new = [str(x).strip() for x in ([e['moi']] if isinstance(e['moi'], str) else e['moi'])]
    except (KeyError, TypeError, ValueError):
        return 'thiếu trường hoặc sai kiểu'
    rng = list(range(a, b + 1))
    if not rng or any(n not in by_n for n in rng) or len({by_n[n]['para'] for n in rng}) != 1:
        return 'số dòng không phải các dòng lời liền nhau trong một đoạn'
    if keep & set(rng):
        return 'dòng CTA hoặc chữ đã chốt'
    if only is not None and not set(rng) <= only:
        return 'lượt bổ sung chỉ sửa dòng mới'
    old = ' '.join(by_n[n]['raw'] for n in rng)
    if ' '.join(str(e.get('cu', '')).split()) != ' '.join(old.split()):
        return 'câu cũ không khớp nguyên văn'
    if not new or not all(new) or any('\n' in x or x.startswith(('#', '---')) or rz.MARK.match(x) for x in new):
        return 'câu mới trống hoặc sai dạng dòng'
    txt = ' '.join(new)
    if txt == old:
        return 'câu mới giống câu cũ'
    if Counter(TAG.findall(txt)) != Counter(TAG.findall(old)):
        return 'đổi thẻ hoặc ghi chú trong dòng'
    if Counter(QUOTE.findall(txt)) != Counter(QUOTE.findall(old)):
        return 'đổi lời trích'
    if numbers(txt, lang) != numbers(old, lang):
        return 'đổi con số'
    return ''


def apply_edits(src: str, edits: list, keep: set[int], lang: str, base_words: int, only: set[int] | None = None,
                outside: int = 0) -> tuple[str, list, list]:
    """(kịch bản mới, câu đã áp, câu bị chặn kèm 'chan'). outside: số chữ ngoài phạm vi thử, không tính vào độ dài."""
    lines = body_lines(src)
    by_n = {x['n']: x for x in lines}
    tol = float(C.get('len_tol', 0.03)) * base_words
    total, used, ok, bad = sum(x['words'] for x in lines) - outside, set(), [], []
    for e in edits:
        e = e if isinstance(e, dict) else {'cu': str(e)}
        why = problem(e, by_n, keep, only, lang)
        if not why:
            a, b = int(e['tu']), int(e.get('den') or e['tu'])
            new = [e['moi']] if isinstance(e['moi'], str) else list(e['moi'])
            d = sum(len(rz.spoken(TAG.sub('', x)).split()) for x in new) - sum(by_n[n]['words'] for n in range(a, b + 1))
            if used & set(range(a, b + 1)):
                why = 'trùng dòng với câu sửa khác'
            elif abs(total + d - base_words) > tol and abs(total + d - base_words) > abs(total - base_words):
                why = f'vượt độ dài cho phép (lệch tối đa {C.get("len_tol", 0.03):.0%} cả bài)'
        if why:
            bad.append({**e, 'chan': why})
            continue
        total += d
        used |= set(range(a, b + 1))
        ok.append({**e, 'tu': a, 'den': b, 'moi': [x.strip() for x in new], 'ch': by_n[a]['ch']})
    out = src.split('\n')
    for e in sorted(ok, key=lambda x: -x['tu']):
        out[e['tu'] - 1:e['den']] = e['moi']
    ok.sort(key=lambda x: x['tu'])
    return '\n'.join(out), ok, bad


# ---------- gọi người soi ----------
def build_prompt(src: str, keep: set[int], lang: str, chapters=None, only=None, prev=()) -> tuple[str, list[str]]:
    import gemini_run  # noqa: PLC0415
    lines = [x for x in body_lines(src) if not chapters or x['ch'] in chapters]
    raw = src.splitlines()
    ids = list(dict.fromkeys(x['ch'] for x in lines))
    titles = {'ch00': '(mở đầu)'}
    for ch in rz.parse_script(src)['chapters']:
        titles[ch['id']] = ch['title'] or '(mở đầu)'
    out, last = [], None
    for x in lines:
        if last is None or x['ch'] != last['ch']:
            out.append(f"\n=== {x['ch']} {titles.get(x['ch'], '')} ===")
        elif x['para'] != last['para']:
            between = [y.strip() for y in raw[last['n']:x['n'] - 1] if re.match(r'\s*\[', y)]
            out.append(' '.join(between))
        lab = (' [GIỮ]' if x['n'] in keep else '') + (' [MỚI]' if only and x['n'] in only else '')
        out.append(f"{x['n']}{lab}: {x['raw']}")
        last = x
    luot = ''
    if only is not None:
        luot = ('- LƯỢT BỔ SUNG: bài đã được soi, chỉ các dòng [MỚI] vừa đổi theo phiếu chấm. Vẫn đọc cả bài để nghe mạch, nhưng `sua` chỉ '
                'được chứa dòng [MỚI].\n')
    elif prev:
        luot = ('- VÒNG 2: bài đã sửa một vòng. Đọc lại cả bài từ đầu như chưa từng xem, không chỉ các câu đã sửa. Riêng từng câu đã sửa dưới '
                'đây, so bản cũ với bản mới: nghĩa, mức chắc chắn hay dữ kiện bị lệch, hoặc câu mới vẫn gợn, thì sửa lại.\n'
                + ''.join(f"  · cũ: {e['cu']}\n    mới: {' '.join(e['moi'])}\n" for e in prev))
    tpl = (rz.CORE / 'templates' / 'briefs' / 'van-ai.md').read_text(encoding='utf-8')
    for k, v in (('{NGON_NGU}', LANG_VI.get(lang, lang)), ('{LUOT}', luot), ('{CHUONG}', ', '.join(ids)), ('{LOI}', '\n'.join(out))):
        tpl = tpl.replace(k, v)
    return gemini_run.channel_prompt_header('van-ai') + ' Không sửa file nào, không chạy lệnh nào.\n\n' + tpl, ids


def parse_reply(txt: str, ids: list[str]) -> tuple[dict | None, str]:
    m = re.findall(r'```json\s*(\{.*\})\s*```', txt, re.S) or re.findall(r'(\{.*\})', txt, re.S)
    try:
        r = json.loads(m[-1]) if m else None
    except json.JSONDecodeError as e:
        return None, f'khối json hỏng: {e}'
    if not isinstance(r, dict) or not all(isinstance(r.get(k), list) for k in ('chuong', 'sua', 'giu')):
        return None, 'thiếu khối json hoặc thiếu chuong/sua/giu'
    miss = [i for i in ids if i not in {c.get('id') for c in r['chuong'] if isinstance(c, dict)}]
    return (None, f'chưa đọc chương {", ".join(miss)}') if miss else (r, '')


def ask(prompt: str, ids: list[str], run: Path, tag: str, call=None) -> dict:
    """Một phiên đọc; câu trả lời hỏng thì hỏi lại đúng một lần bằng phiên mới."""
    if call is None:
        import gemini_run  # noqa: PLC0415
        call = gemini_run.run_agy
    why, p = '', prompt
    for k in (1, 2):
        rc, out, err, secs = call(str(C.get('model')), p, run, int(C.get('timeout', 1500)))
        (run / f'{tag}_lan{k}.md').write_text(f'{out}\n\n<!-- rc={rc} {secs}s {str(err)[-1500:]} -->\n', encoding='utf-8')
        r, why = parse_reply(out, ids) if rc == 0 else (None, f'rc={rc}')
        if r:
            return r
        p = prompt + f'\n\nLẦN TRƯỚC TRẢ LỜI KHÔNG DÙNG ĐƯỢC ({why}). Làm lại toàn bộ, đúng khuôn json.'
    sys.exit(f'van-ai: người soi trả lời không dùng được sau 2 lần ({why}); xem {run}')


def one_round(src, keep_fn, lang, base, run, tag, chapters=None, only=None, prev=(), call=None) -> tuple[str, dict]:
    keep = keep_fn(src)
    prompt, ids = build_prompt(src, keep, lang, chapters, only, prev)
    r = ask(prompt, ids, run, tag, call)
    allowed, outside = only, 0
    if chapters:
        lines = body_lines(src)
        allowed = {x['n'] for x in lines if x['ch'] in chapters}
        outside = sum(x['words'] for x in lines if x['ch'] not in chapters)
    new, ok, bad = apply_edits(src, r['sua'], keep, lang, base, allowed, outside)
    return new, {'vong': tag, 'chuong': r['chuong'], 'sua': ok, 'chan': bad, 'giu': r['giu'],
                 'chu': [base, sum(x['words'] for x in body_lines(new) if not chapters or x['ch'] in chapters)]}


# ---------- báo cáo ----------
def report(title: str, sha: str, passes: list[dict]) -> str:
    t = [f'# Soi văn AI — {title}', '', f'{SHA_LINE}: `{sha}`', '',
         f'Tổng: {sum(len(p["sua"]) for p in passes)} chỗ sửa, {sum(len(p["giu"]) for p in passes)} câu cân nhắc mà giữ, '
         f'{sum(len(p["chan"]) for p in passes)} đề xuất bị máy chặn.', '']
    for p in passes:
        t += [f'## {p["vong"]} ({p.get("ts", "")}, {p.get("model", "")}; {p["chu"][0]} → {p["chu"][1]} chữ)', '', '### Chương đã đọc']
        t += [f'- **{c.get("id")}**: {c.get("nhan_xet", "")}' for c in p['chuong'] if isinstance(c, dict)]
        t += ['', '### Câu đã sửa'] + ([] if p['sua'] else ['(không có)'])
        for e in p['sua']:
            t += [f'- {e["ch"]}, dòng {e["tu"]}' + (f'-{e["den"]}' if e['den'] != e['tu'] else ''),
                  f'  - Cũ: {e["cu"]}', f'  - Mới: {" ".join(e["moi"])}', f'  - Lý do: {e.get("ly_do", "")}']
        t += ['', '### Câu cân nhắc mà giữ'] + ([] if p['giu'] else ['(không có)'])
        t += [f'- dòng {g.get("dong")}: {g.get("cau", "")} — {g.get("ly_do", "")}' for g in p['giu'] if isinstance(g, dict)]
        if p['chan']:
            t += ['', '### Đề xuất bị máy chặn (không áp)']
            t += [f'- dòng {e.get("tu")}: {e.get("cu", "")} → {e.get("moi", "")} — {e["chan"]}' for e in p['chan']]
        t.append('')
    return '\n'.join(t)


def soi(ep: Path, call=None) -> int:
    code = rz.code_of(ep)
    if not applies(ep):
        print(f'{code}: tập trước mốc van_ai.from, không áp bước soi văn AI')
        return 0
    rz.guard(ep)
    if state(ep)[0]:
        print(f'{code}: bản hiện tại đã soi, không soi lại')
        return 0
    import runner  # noqa: PLC0415
    import script_check  # noqa: PLC0415
    import status as status_mod  # noqa: PLC0415
    if not runner.check_en_quota_guard(ep, session='van-ai')[0]:
        return runner.WEEKLY_LIMIT_EXIT
    rules, lang, sp = script_check.load_rules(), rz.lang(), rz.script_path(ep)
    locked = (status_mod._locked_hook(ep),)  # noqa: SLF001
    jp = ep / 'qa' / 'van_ai.json'
    J = rz.load_json(jp, {}) or {}
    passes = J.get('luot') or []
    src = sp.read_text(encoding='utf-8')
    cur = body_lines(src)
    only = None
    if J.get('xong'):  # đã soi trọn một lần: chỉ soi dòng đổi từ đó
        seen = set(J.get('dong') or [])
        only = {x['n'] for x in cur if x['raw'] not in seen}
        todo = ['Lượt bổ sung'] if only else []
        J['goc_chu'] = sum(x['words'] for x in cur)
    else:
        first = int(J.get('vong') or 0) + 1  # đứt giữa chừng: chạy tiếp vòng còn lại, không quá trần
        todo = [f'Vòng {k}' for k in range(min(first, 2), int(C.get('max_rounds', 2)) + 1)]
        J.setdefault('goc_chu', sum(x['words'] for x in cur))
    run = ep / 'qa' / 'runs' / f'van-ai_{time.strftime("%Y%m%d-%H%M%S")}'
    run.mkdir(parents=True, exist_ok=True)
    (run / f'truoc_{sp.name}').write_text(src, encoding='utf-8')
    if (ep / 'facts.md').exists():
        (run / 'facts.md').write_text((ep / 'facts.md').read_text(encoding='utf-8'), encoding='utf-8')
    prev = J.get('sua_vong_1') or []
    for tag in todo:
        print(f'{code}: {tag}, {C.get("model")} đọc cả bài…', flush=True)
        new, p = one_round(src, lambda s: protect(body_lines(s), s, rules, locked), lang, J['goc_chu'], run, tag, only=only, prev=prev, call=call)
        if sp.read_text(encoding='utf-8') != src:
            sys.exit(f'van-ai: {sp.name} bị sửa trong lúc soi; không ghi đè, chạy lại')
        p.update(ts=rz.now(), model=str(C.get('model')))
        passes.append(p)
        if new != src:
            sp.write_text(new, encoding='utf-8')
            src = new
        J.update(luot=passes, vong=int(J.get('vong') or 0) + (only is None), sua_vong_1=p['sua'])
        rz.save_json(jp, J)
        prev = p['sua']
        if not p['sua']:
            break
    J.update(xong=True, dong=[x['raw'] for x in body_lines(src)])
    rz.save_json(jp, J)
    (ep / 'qa' / 'van-ai.md').write_text(report(code, sha_of(ep), passes), encoding='utf-8')
    n = sum(len(p['sua']) for p in passes[-len(todo):]) if todo else 0
    rz.log(ep, f'soi văn AI: {len(todo) and ", ".join(p["vong"] for p in passes[-len(todo):]) or "không có dòng mới"}, sửa {n} chỗ (qa/van-ai.md)')
    print(f'{code}: sửa {n} chỗ → qa/van-ai.md. Kịch bản đổi thì chạy lại script_check.py {code} rồi mới tới bảng phủ và cổng kịch bản.')
    return 0


def thu(path: Path, chapters: list[str], out: Path, lang: str, call=None) -> int:
    """Chạy thử trên kịch bản bất kỳ: ghi báo cáo và bản đã sửa vào `out`, không đụng file gốc."""
    import script_check  # noqa: PLC0415
    src = path.read_text(encoding='utf-8')
    out.mkdir(parents=True, exist_ok=True)
    if (path.parent / 'facts.md').exists():
        (out / 'facts.md').write_text((path.parent / 'facts.md').read_text(encoding='utf-8'), encoding='utf-8')
    rules = script_check.load_rules()
    base = sum(x['words'] for x in body_lines(src) if not chapters or x['ch'] in chapters)
    passes, prev = [], []
    for tag in ('Vòng 1', 'Vòng 2'):
        src, p = one_round(src, lambda s: protect(body_lines(s), s, rules), lang, base, out, tag, chapters=chapters, prev=prev, call=call)
        p.update(ts=rz.now(), model=str(C.get('model')))
        passes.append(p)
        prev = p['sua']
        if not prev:
            break
    (out / f'sau_{path.name}').write_text(src, encoding='utf-8')
    (out / 'van-ai.md').write_text(report(f'thử {path.parent.name} {",".join(chapters)}', '(chạy thử)', passes), encoding='utf-8')
    print(out / 'van-ai.md')
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['soi', 'kiem', 'thu'])
    ap.add_argument('target')
    ap.add_argument('--chapter', default='')
    ap.add_argument('--out', default='')
    ap.add_argument('--lang', default='')
    a = ap.parse_args()
    if a.cmd == 'thu':
        if not a.out:
            sys.exit('thu cần --out <thư mục>')
        sys.exit(thu(Path(a.target), [c.strip() for c in a.chapter.split(',') if c.strip()], Path(a.out).resolve(), a.lang or rz.lang()))
    ep = rz.episode_dir(a.target)
    if a.cmd == 'kiem':
        ok, why = state(ep)
        print(f'{rz.code_of(ep)}: {why}')
        sys.exit(0 if ok else 1)
    sys.exit(soi(ep))


if __name__ == '__main__':
    main()
