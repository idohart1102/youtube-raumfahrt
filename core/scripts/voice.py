"""Bước 4a: giọng Konrad theo đoạn → mốc từng từ → máy so với kịch bản → danh sách nghi cho Neon High.

  .venv/bin/python core/scripts/voice.py E001                # tạo đoạn mới/đổi chữ, căn chữ, so, ghi qa/voice_check.md
  .venv/bin/python core/scripts/voice.py E001 --redo ch03_2  # tạo lại một đoạn (Neon High bắt lỗi đọc); tốn credit
  .venv/bin/python core/scripts/voice.py E001 --check-only   # chỉ căn chữ và so, không gọi TTS
  .venv/bin/python core/scripts/voice.py E003 --audition     # THỬ TÊN trước khi tạo giọng cả tập (bộ máy bản 5, bước B6)
  .venv/bin/python core/scripts/voice.py E003 --audition --terms "Kwajalein,Kauai"   # chỉ thử các tên này

Thử tên (từ E003, config voice.audition_from): Opus ghi tên lạ (người, nơi, tàu, từ tiếng Anh) vào qa/lexicon-test/terms.txt,
mỗi dòng một tên (file rỗng nếu không có; máy gợi ý ở qa/lexicon-test/goi-y.md). Máy lấy thêm khóa từ điển, viết tắt, chữ trộn số.
Tên chưa có trong core/lexicon-heard.yaml (hoặc đã đổi mục từ điển) thì: mỗi tên một câu của kịch bản → TTS từng câu → nối thành
qa/lexicon-test/v<N>/thu.mp3 → Neon High nghe mù (gemini_run.py --role qc-lexicon, máy tự gọi) → tên ĐÚNG vào sổ đã nghe.
Tên SAI: sửa core/lexicon.yaml theo đề xuất rồi chạy lại --audition (chỉ thử tên còn thiếu). Còn tên chưa nghe đạt thì
voice.py không tạo giọng cả tập (trừ --skip-audition "lý do", ghi log.md).

- Mỗi đoạn (seg) của script.de.md là một lượt TTS (cắt ở [KAPITEL], [O-TON], [PAUSE]). Chữ gửi TTS đã áp core/lexicon.yaml.
- Cache theo băm (chữ + thông số giọng): đoạn không đổi thì không gọi lại TTS, không tốn credit.
- Thông số giọng ở core/config.yaml (voice). Gọi qua lệnh `tts` của platform/tts; không có API key trong dự án.
- Máy so bản chép Whisper với chữ đã gửi TTS: tỉ lệ khớp, từ thiếu/thừa, và đánh dấu nghi mọi tên riêng, số, năm lệch.
  Đoạn khớp dưới 85% coi như TTS hỏng: tự tạo lại 1 lần. Sau đó Neon High nghe toàn bộ, soi kỹ danh sách nghi
  (gemini_run.py --role qc-voice).
"""
import argparse
import difflib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import rz
import sigs

NUMW = {'null': '0', 'eins': '1', 'ein': '1', 'zwei': '2', 'drei': '3', 'vier': '4', 'fünf': '5', 'sechs': '6',
        'sieben': '7', 'acht': '8', 'neun': '9', 'zehn': '10', 'elf': '11', 'zwölf': '12'}


def merge_nums(toks):
    """Gộp số bị Whisper tách ("321" ".000" -> "321000")."""
    out = []
    for t in toks:
        if out and t[0].isdigit() and out[-1][0].isdigit() and (t[1].startswith('.') or t[1].startswith(',')):
            out[-1] = (out[-1][0] + t[0], out[-1][1] + t[1], out[-1][2])
        else:
            out.append(t)
    return out


def words_of(text):
    out = []
    for w in text.split():
        n = rz.norm_word(w)
        if n:
            out.append((NUMW.get(n, n), w, None))
    return merge_nums(out)


def tts(text, out: Path, v: dict) -> None:
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write(text)
    cmd = ['tts', 'say', '--file', f.name, '--out', str(out), '--project', 'raumfahrt', '--provider', v['provider'],
           '--voice', v['voice_id'], '--model', v['model']]
    for k in ('stability', 'similarity', 'style', 'speed'):
        if v.get(k) is not None:
            cmd += [f'--{k}', str(v[k])]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        msg = (r.stdout + r.stderr).strip()
        if 'uncertain' in msg:
            sys.exit(f'TTS trạng thái uncertain (có thể đã trừ credit) ở {out.name}: báo Sếp, không tự gửi lại.\n{msg}')
        sys.exit(f'TTS lỗi ở {out.name}: {msg}')


def align(files: list[Path], vdir: Path) -> None:
    py = rz.HUB / rz.CFG['paths']['whisper_python']
    if not py.exists():
        sys.exit(f'không thấy Python căn chữ {py}')
    with rz.heavy_slot('whisper', vdir.parent.name[:4]):  # luồng v4 (V12): hàng đợi việc nặng toàn máy
        subprocess.run([str(py), '-I', str(rz.CORE / 'scripts' / 'whisper_words.py'), rz.CFG['paths']['whisper_model'],
                        str(vdir), *map(str, files)], check=True)


def breaths(mp3, words, floor_db=-32.0):
    """Tiếng thở/âm rác trong khoảng lặng giữa hai từ (luồng v3, G4; E002 qc-voice v1 chê thở gắt ở ch01_4, ch02_4, ch04_3):
    khoảng >= 0,25 s mà có đoạn 80-450 ms to hơn floor_db. Chỉ đánh dấu nghi cho Neon High, không tự tạo lại."""
    import numpy as np  # noqa: PLC0415
    sr = 16000
    raw = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', str(mp3), '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    out = []
    for w0, w1 in zip(words, words[1:]):
        g0, g1 = w0['e'] + 0.04, w1['s'] - 0.04
        if g1 - g0 < 0.25:
            continue
        seg = x[int(g0 * sr):int(g1 * sr)]
        if not len(seg):
            continue
        hop = int(0.02 * sr)
        rms = np.array([np.sqrt(np.mean(seg[i:i + hop] ** 2) + 1e-12) for i in range(0, max(1, len(seg) - hop), hop)])
        loud = 20 * np.log10(rms) > floor_db
        run = best = 0
        for v in loud:
            run = run + 1 if v else 0
            best = max(best, run)
        if 4 <= best <= 22:
            out.append({'t': round(g0, 2), 'kind': 'tiếng thở/âm rác', 'crit': False, 'script': f"{w0['w']} … {w1['w']}",
                        'heard': f'{best * 20} ms to hơn {floor_db:.0f} dB trong khoảng lặng'})
    return out


def compare(expected: str, original: str, words: list[dict]):
    """So bản chép Whisper với chữ GỐC của kịch bản (Whisper viết tên theo chính tả gốc, không theo chữ phiên âm
    của từ điển phát âm). Trả (tỉ lệ khớp, danh sách nghi). Tên nghe gần giống (vd Haise/Hayes) tính là khớp nhưng
    vẫn đưa vào danh sách nghi (không nặng) để Neon High nghe lại."""
    exp = words_of(original or expected)
    hyp = merge_nums([(NUMW.get(rz.norm_word(w['w']), rz.norm_word(w['w'])), w['w'], w) for w in words if rz.norm_word(w['w'])])
    sm = difflib.SequenceMatcher(a=[e[0] for e in exp], b=[h[0] for h in hyp], autojunk=False)
    matched = sum(b.size for b in sm.get_matching_blocks())
    sus = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        e = [x[1] for x in exp[i1:i2]]
        h = [x[1] for x in hyp[j1:j2]]
        t0 = hyp[j1][2]['s'] if j1 < len(hyp) else (hyp[-1][2]['e'] if hyp else 0)
        if tag == 'insert' and len(h) < 3:
            continue
        near = tag == 'replace' and i2 - i1 == j2 - j1 and all(
            difflib.SequenceMatcher(a=a[0], b=b[0]).ratio() >= 0.5 and not (a[0].isdigit() or b[0].isdigit())
            for a, b in zip(exp[i1:i2], hyp[j1:j2]))
        if near:
            matched += i2 - i1
            sus.append({'t': round(t0, 2), 'kind': 'nghe gần giống', 'crit': False, 'script': ' '.join(e), 'heard': ' '.join(h)})
            continue
        crit = any(re.search(r'\d', x) or (x[:1].isupper() and k > 0) for k, x in enumerate(e))
        kind = 'thiếu' if tag == 'delete' else 'thừa' if tag == 'insert' else 'khác'
        if tag == 'delete' and len(e) >= 3:
            kind = 'mất câu/cụm'
        sus.append({'t': round(t0, 2), 'kind': kind, 'crit': crit or kind == 'mất câu/cụm',
                    'script': ' '.join(e), 'heard': ' '.join(h)})
    return matched / max(len(exp), 1), sus


def audition_required(ep) -> bool:
    m = re.match(r'E(\d{3})', ep.name)
    return bool(m) and int(m.group(1)) >= int(rz.CFG['voice'].get('audition_from', 3))


def audition_work(terms, lex, say_of):
    """[(nhãn, tên, từ điển dùng khi TTS)]. A10 (sổ lỗi 71, tổng kết E001-E005): tên Anh/Mỹ đã Đức hóa trong từ điển thì thử thêm
    CHỮ GỐC (Musgrave đọc ổn, Massgreyv lúc đúng lúc sai). Nhãn "<tên> (chữ gốc)": Neon High nghe mù cả hai; chữ gốc ĐÚNG thì
    máy gợi ý bỏ mục Đức hóa."""
    work = []
    for term in terms:
        work.append((term, term, lex))
        if say_of(term) and re.fullmatch(r"[A-Za-z][A-Za-z .'-]+", term):
            pat = r'(?<![\w-])' + re.escape(term) + r'(?![\w-])'  # đúng mẫu rz.load_lexicon dựng cho mục của tên này
            work.append((f'{term} (chữ gốc)', term, [x for x in lex if x[0].pattern != pat]))
    return work


def audition(ep, terms_arg: str) -> None:
    """Bước thử tên: TTS mỗi tên một câu, nối thành một file, Neon High nghe mù (vai qc-lexicon)."""
    import names  # noqa: PLC0415
    d = ep / 'qa' / 'lexicon-test'
    d.mkdir(parents=True, exist_ok=True)
    sug = names.suggestions(ep)
    have = set(names.candidates(ep))
    (d / 'goi-y.md').write_text('# Gợi ý tên lạ (máy, names.py) — Opus chép tên thật vào terms.txt\n\n'
                                + ''.join(f'- {t}: {l}\n' for t, l in sug.items() if t not in have), encoding='utf-8')
    cand = names.candidates(ep)
    terms = [t.strip() for t in terms_arg.split(',') if t.strip()] if terms_arg else names.pending(ep)
    if not terms:
        print('không còn tên nào cần thử (mọi tên đã có trong core/lexicon-heard.yaml đúng cách đọc hiện tại)')
        return
    lex = rz.load_lexicon()
    v = rz.CFG['voice']
    n = 1 + len(list(d.glob('mau-v*.json')))
    vd = d / f'v{n}'
    vd.mkdir(exist_ok=True)
    items, chars, t = [], 0, 0.0
    GAP = 1.2
    parts = []
    work = audition_work(terms, lex, names.say_of)
    for k, (label, term, lx) in enumerate(work, 1):
        sent = cand.get(term) or next((l for l in names.spoken_lines(ep) if term in l), term)
        say = rz.tts_text(sent, lx)
        out = vd / f'{k:02d}.mp3'
        tts(say, out, v)
        chars += len(say)
        dur = rz.duration(out)
        items.append({'n': k, 'term': label, 'sentence': sent, 'sent_to_tts': say,
                      'lexicon': None if label != term else names.say_of(term),
                      'start': round(t, 1), 'end': round(t + dur, 1)})
        parts.append(out)
        t += dur + GAP
    ins, fl = [], []
    for k, p in enumerate(parts):  # mỗi câu + 1,2 giây lặng; đưa về cùng định dạng rồi nối
        ins += ['-i', p]
        fl.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={GAP}[a{k}]')
    fl.append(''.join(f'[a{k}]' for k in range(len(parts))) + f'concat=n={len(parts)}:v=0:a=1[o]')
    rz.ff(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-c:a', 'libmp3lame', '-b:a', '128k', vd / 'thu.mp3')
    for p in vd.glob('*.mp3'):  # luật cứng 13: giữ file nối để nghe, xóa từng câu lẻ
        if p.name != 'thu.mp3':
            p.unlink()
    rz.save_json(d / f'mau-v{n}.json', items)
    rz.save_json(d / 'mau.json', {'round': n, 'items': items, 'audio': f'v{n}/thu.mp3'})
    st = rz.status(ep)
    cost = st.get('cost') or {}
    cost['tts_chars'] = int(cost.get('tts_chars') or 0) + chars
    rz.set_status(ep, cost=cost)
    rz.log(ep, f'thử tên lượt {n}: {len(items)} mẫu ({", ".join(x[0] for x in work)}), {chars} ký tự TTS')
    print(f'thử tên lượt {n}: {len(items)} tên, {chars} ký tự → {vd / "thu.mp3"}; gọi Neon High nghe (qc-lexicon)')
    r = subprocess.run([sys.executable, str(rz.CORE / 'scripts' / 'gemini_run.py'), '--role', 'qc-lexicon', str(ep)])
    if r.returncode:
        sys.exit('qc-lexicon lỗi: xem qa/runs/qc-lexicon_*')
    for it in items:  # A10: chữ gốc nghe ĐÚNG (sổ đã nghe ghi say rỗng) → gợi ý bỏ mục Đức hóa của tên đó
        if it['term'].endswith(' (chữ gốc)'):
            base = it['term'][:-len(' (chữ gốc)')]
            e = (names.heard() or {}).get(base) or {}
            if e and not e.get('say') and names.say_of(base):
                print(f'{base}: chữ gốc nghe ĐÚNG → bỏ mục "{base}" khỏi core/lexicon.yaml (chỉ Đức hóa khi chữ gốc sai; A10)')
    left = names.pending(ep) if not terms_arg else [x for x in terms if not names.is_heard(x)]
    if left:
        print(f'còn {len(left)} tên chưa đạt: {", ".join(left)} → sửa core/lexicon.yaml theo qa/qc-lexicon_v*.md rồi chạy lại --audition')
    else:
        print('mọi tên đã nghe đạt: chạy voice.py để tạo giọng cả tập')


def backup_before_redo(ep, vdir: Path, ids) -> Path | None:
    """G8 / sổ lỗi 40: chép voice/<đoạn>.mp3/.json/.words.json sang build/voice_before_redo/<giờ>/ TRƯỚC khi --redo ghi đè (bản đã
    chấm có thể còn cần khi một quyết định còn treo). build/ ngoài Git, bị dọn cùng media sau giao kho (deliver.py --purge-due)."""
    import shutil  # noqa: PLC0415
    import time  # noqa: PLC0415
    files = [f for i in sorted(ids) for f in (vdir / f'{i}.mp3', vdir / f'{i}.json', vdir / f'{i}.words.json') if f.exists()]
    if not files:
        return None
    d = ep / 'build' / 'voice_before_redo' / time.strftime('%Y%m%d-%H%M%S')
    d.mkdir(parents=True, exist_ok=True)
    for f in files:
        shutil.copy2(f, d / f.name)
    rz.log(ep, f'voice --redo {",".join(sorted(ids))}: sao lưu {len(files)} file giọng cũ → {d.relative_to(ep)} (sổ lỗi 40)')
    print(f'sao lưu giọng cũ trước --redo: {d}')
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--redo', default='', help='id đoạn, cách nhau dấu phẩy: tạo lại dù cache còn')
    ap.add_argument('--check-only', action='store_true')
    ap.add_argument('--audition', action='store_true', help='thử tên lạ trước khi tạo giọng cả tập (Neon High nghe mù)')
    ap.add_argument('--terms', default='', help='với --audition: chỉ thử các tên này (cách nhau dấu phẩy)')
    ap.add_argument('--skip-audition', default='', help='lý do bỏ qua bước thử tên (ghi log.md); chỉ khi thật cần')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    if not a.check_only:
        ok, why = sigs.state(ep, 'script')
        if not ok:
            sys.exit(f'cổng kịch bản (Neon High) chưa ĐẠT ở bản hiện tại ({why}): chưa được tạo giọng (tốn credit)')
    if a.audition:
        return audition(ep, a.terms)
    if not a.check_only and not a.redo and audition_required(ep):
        import names  # noqa: PLC0415
        if not (ep / 'qa' / 'lexicon-test' / 'terms.txt').exists() and not a.skip_audition:
            sys.exit('chưa có qa/lexicon-test/terms.txt: Opus ghi tên lạ của kịch bản (mỗi dòng một tên; để rỗng nếu không có), '
                     'rồi chạy voice.py --audition')
        left = names.pending(ep)
        if left and not a.skip_audition:
            sys.exit(f'còn {len(left)} tên chưa nghe đạt ({", ".join(left[:12])}): chạy voice.py {rz.code_of(ep)} --audition trước')
        if left:
            rz.log(ep, f'bỏ qua thử tên cho {", ".join(left)}: {a.skip_audition}')
    sc = rz.parse_script((ep / 'script.de.md').read_text(encoding='utf-8'))
    v = rz.CFG['voice']
    lex = rz.load_lexicon()
    vdir = ep / 'voice'
    vdir.mkdir(exist_ok=True)
    redo = set(filter(None, a.redo.split(',')))
    if redo and not a.check_only:
        backup_before_redo(ep, vdir, redo)
    segs = [it for ch in sc['chapters'] for it in ch['items'] if it['type'] == 'seg']
    made, chars = [], 0
    for s in segs:
        orig = rz.seg_text(s)
        text = rz.tts_text(orig, lex)
        h = rz.sha(text, {k: v.get(k) for k in ('voice_id', 'model', 'stability', 'similarity', 'style', 'speed')})
        mp3, meta = vdir / f"{s['id']}.mp3", vdir / f"{s['id']}.json"
        old = rz.load_json(meta, {})
        if not a.check_only and (s['id'] in redo or old.get('hash') != h or not mp3.exists()):
            # chèn/xóa đoạn văn làm đổi số thứ tự đoạn: đoạn không đổi chữ thì lấy lại giọng cũ, không gọi TTS
            twin = None if s['id'] in redo else next((m for m in vdir.glob('*.json') if not m.name.endswith('.words.json')
                                                      and m != meta and rz.load_json(m, {}).get('hash') == h
                                                      and m.with_suffix('.mp3').exists()), None)
            if twin is not None:
                import shutil  # noqa: PLC0415
                shutil.copy2(twin.with_suffix('.mp3'), mp3)
                w = twin.with_name(twin.stem + '.words.json')
                if w.exists():
                    shutil.copy2(w, vdir / f"{s['id']}.words.json")
                rz.save_json(meta, {**rz.load_json(twin, {}), 'copied_from': twin.stem})
                continue
            tts(text, mp3, v)
            chars += len(text)
            rz.save_json(meta, {'hash': h, 'text': text, 'original': orig, 'created': rz.now(),
                                **({'retried': old['retried']} if old.get('retried') and old.get('hash') == h else {})})
            (vdir / f"{s['id']}.words.json").unlink(missing_ok=True)
            made.append(s['id'])
    need = [vdir / f"{s['id']}.mp3" for s in segs
            if (vdir / f"{s['id']}.mp3").exists() and not (vdir / f"{s['id']}.words.json").exists()]
    if need:
        align(need, vdir)

    rows, all_sus, low = [], [], []
    tot_exp = tot_match = 0
    for s in segs:
        meta = rz.load_json(vdir / f"{s['id']}.json", {})
        wj = rz.load_json(vdir / f"{s['id']}.words.json")
        if not wj:
            rows.append(f"| {s['id']} | — | thiếu giọng hoặc mốc từ |")
            low.append(s['id'])
            continue
        ratio, sus = compare(meta.get('text', ''), meta.get('original', ''), wj['words'])
        n = len(words_of(meta.get('original') or meta.get('text', '')))
        tot_exp += n
        tot_match += ratio * n
        dur = rz.duration(vdir / f"{s['id']}.mp3")
        rows.append(f"| {s['id']} | {ratio:.1%} | {dur:.1f} s, {sum(1 for x in sus if x['crit'])} nghi nặng |")
        if ratio < 0.85:
            low.append(s['id'])
        all_sus += [dict(x, seg=s['id']) for x in sus]
        if rz.v3(ep):
            all_sus += [dict(x, seg=s['id']) for x in breaths(vdir / f"{s['id']}.mp3", wj['words'])]

    # đoạn dưới 85%: tạo lại 1 lần (TTS hỏng), lần thứ hai vẫn dưới thì để Neon High nghe và báo
    if low and not a.check_only and not a.redo:
        retry = [x for x in low if rz.load_json(vdir / f'{x}.json', {}).get('retried') is None]
        if retry:
            for x in retry:
                m = rz.load_json(vdir / f'{x}.json', {})
                m['retried'] = rz.now()
                rz.save_json(vdir / f'{x}.json', m)
            print(f'đoạn khớp dưới 85%, tạo lại 1 lần: {", ".join(retry)}')
            st0 = rz.status(ep)  # ghi credit đã dùng ở lượt này trước khi gọi lại
            c0 = st0.get('cost') or {}
            c0['tts_chars'] = int(c0.get('tts_chars') or 0) + chars
            rz.set_status(ep, cost=c0)
            sys.argv = [sys.argv[0], a.episode, '--redo', ','.join(retry)]
            return main()

    total = tot_match / max(tot_exp, 1)
    crit = [x for x in all_sus if x['crit']]
    out = ep / 'qa' / 'voice_check.md'
    out.write_text(
        '# Máy so giọng với kịch bản (bước 4a)\n\n'
        f'Khớp chữ toàn tập: **{total:.1%}** (ngưỡng {rz.CFG["voice"]["min_match"]:.0%}); '
        f'{len(crit)} chỗ nghi nặng (tên riêng, số, năm, mất câu); đoạn dưới 85%: {", ".join(low) or "không"}.\n'
        f'Đoạn vừa tạo: {", ".join(made) or "không"} ({chars} ký tự).\n\n'
        '## Danh sách nghi cho Neon High (nghe kỹ từng chỗ)\n| Đoạn | Giây trong đoạn | Loại | Kịch bản | Whisper nghe |\n|---|---|---|---|---|\n'
        + ''.join(f"| {x['seg']} | {x['t']} | {x['kind']}{' ‼' if x['crit'] else ''} | {x['script']} | {x['heard']} |\n" for x in all_sus)
        + '\n## Từng đoạn\n| Đoạn | Khớp | Ghi chú |\n|---|---|---|\n' + '\n'.join(rows) + '\n'
        '\nLưu ý: Whisper hay viết sai chính tả tên nước ngoài (vd Haise → Heise) dù máy đọc đúng; người nghe quyết định.\n',
        encoding='utf-8')
    st = rz.status(ep)
    cost = st.get('cost') or {}
    cost['tts_chars'] = int(cost.get('tts_chars') or 0) + chars
    rz.set_status(ep, cost=cost, step='4a-giong', voice_match=round(total, 4))
    if chars:  # sổ ký tự TTS đã gửi (status.py metrics cộng từ đây; sổ lỗi 60: bộ đếm cũ hụt khi giọng tạo ở phiên khác)
        with (ep / 'qa' / 'tts_ledger.jsonl').open('a', encoding='utf-8') as f:
            f.write(__import__('json').dumps({'ts': rz.now(), 'segs': made, 'chars': chars}, ensure_ascii=False) + '\n')
    verdict = 'ĐẠT' if total >= rz.CFG['voice']['min_match'] and not low else 'KHÔNG ĐẠT'
    rz.gate_log(ep, 'voice-machine', verdict, 'voice.py', out, score=round(total * 100, 1), note=f'{len(crit)} nghi nặng',
                in_sha=sigs.current(ep, 'voice-machine'))
    rz.log(ep, f'giọng: khớp {total:.1%}, {len(crit)} nghi nặng, tạo {len(made)} đoạn ({chars} ký tự)')
    print(f'{out}: khớp {total:.1%}, {len(crit)} nghi nặng, đoạn thấp: {low or "không"}')
    import prune  # noqa: PLC0415  luật cứng 13: dọn media bị loại cuối bước giọng
    prune.auto(ep, 'giong')


if __name__ == '__main__':
    main()
