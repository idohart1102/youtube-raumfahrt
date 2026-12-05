"""Bước 4a: giọng Konrad theo đoạn → mốc từng từ → máy so với kịch bản → danh sách nghi cho Neon High.

  .venv/bin/python core/scripts/voice.py E001                # tạo đoạn mới/đổi chữ, căn chữ, so, ghi qa/voice_check.md
  .venv/bin/python core/scripts/voice.py E001 --redo ch03_2  # tạo lại một đoạn (Neon High bắt lỗi đọc); tốn credit
  .venv/bin/python core/scripts/voice.py E001 --check-only   # chỉ căn chữ và so, không gọi TTS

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
    subprocess.run([str(py), '-I', str(rz.CORE / 'scripts' / 'whisper_words.py'), rz.CFG['paths']['whisper_model'],
                    str(vdir), *map(str, files)], check=True)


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--redo', default='', help='id đoạn, cách nhau dấu phẩy: tạo lại dù cache còn')
    ap.add_argument('--check-only', action='store_true')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    if not a.check_only:
        ok, why = sigs.state(ep, 'script')
        if not ok:
            sys.exit(f'cổng kịch bản (Neon High) chưa ĐẠT ở bản hiện tại ({why}): chưa được tạo giọng (tốn credit)')
    sc = rz.parse_script((ep / 'script.de.md').read_text(encoding='utf-8'))
    v = rz.CFG['voice']
    lex = rz.load_lexicon()
    vdir = ep / 'voice'
    vdir.mkdir(exist_ok=True)
    redo = set(filter(None, a.redo.split(',')))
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
    verdict = 'ĐẠT' if total >= rz.CFG['voice']['min_match'] and not low else 'KHÔNG ĐẠT'
    rz.gate_log(ep, 'voice-machine', verdict, 'voice.py', out, score=round(total * 100, 1), note=f'{len(crit)} nghi nặng',
                in_sha=sigs.current(ep, 'voice-machine'))
    rz.log(ep, f'giọng: khớp {total:.1%}, {len(crit)} nghi nặng, tạo {len(made)} đoạn ({chars} ký tự)')
    print(f'{out}: khớp {total:.1%}, {len(crit)} nghi nặng, đoạn thấp: {low or "không"}')
    import prune  # noqa: PLC0415  luật cứng 13: dọn media bị loại cuối bước giọng
    prune.auto(ep, 'giong')


if __name__ == '__main__':
    main()
