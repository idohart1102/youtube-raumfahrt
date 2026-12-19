"""Người chấm Opus 5.5 thay Gemini 4 Neon (NGOẠI LỆ SẾP QUYẾT 2026-12-19, chỉ worktree E012; không đẩy về space-studio-core gốc).

Lý do: agy 1.6.0 (2026-12-19 02:02) gỡ hết gemini-4-neon-high/medium/low và carbon. Sếp quyết (--by sep): mọi chỗ trước đây dùng
Gemini 4 Neon chạy bằng claude-opus-5-5 effort medium. gemini_run.run_agy() chuyển sang đây khi model bắt đầu bằng 'claude-'.

Cách chạy: một phiên `claude -p` cách ly (không công cụ, không MCP, không lưu phiên, --safe-mode bỏ CLAUDE.md), một lượt:
- Opus không nghe được âm thanh và không mở được mp4 trực tiếp, nên media trong thư mục chạy được đổi thành:
  trang khung hình 3x3 (mỗi ô ghi mốc thời gian trong file), bản ghi lời mlx-whisper có mốc (từ nghe kém ghi '?'),
  số đo âm lượng (ebur128) và khoảng lặng; ảnh tĩnh (thumbnail) gửi nguyên.
- Lượt chấm tính vào quỹ Opus của tập: ghi qa/opus_judge_turns.jsonl và status.yaml opus_judge_turns; trước mỗi lượt kiểm
  quỹ (lượt worktree + lượt chấm) và từ chối khi chạm ngưỡng dừng cứng (không tự nâng quỹ).
"""
from __future__ import annotations

import base64
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import rz

SHEET_COLS, SHEET_ROWS, TILE_W, TILE_H = 3, 3, 640, 360
MAX_FRAMES = 117  # 13 trang
OPUS_MARGIN = 3


def _ep_of(cwd: Path) -> Path | None:
    for p in [cwd, *cwd.parents]:
        if (p / 'status.yaml').exists() and p.parent.name == 'episodes':
            return p
    return None


def _dur(f: Path) -> float:
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def _mmss(t: float) -> str:
    return f'{int(t // 60):02d}:{t % 60:04.1f}'


def frame_sheets(video: Path, outdir: Path) -> tuple[list[Path], float, float]:
    from PIL import Image, ImageDraw, ImageFont  # noqa: PLC0415
    dur = _dur(video)
    step = max(2.0, math.ceil(dur / MAX_FRAMES * 2) / 2) if dur else 2.0
    outdir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', f'{step / 2:.2f}', '-i', str(video), '-vf',
                        f'fps=1/{step},scale={TILE_W}:{TILE_H}', '-q:v', '3', f'{td}/f_%04d.jpg'], check=True)
        frames = sorted(Path(td).glob('f_*.jpg'))
        try:
            font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
        except OSError:
            font = ImageFont.load_default()
        sheets = []
        per = SHEET_COLS * SHEET_ROWS
        for si in range(0, len(frames), per):
            sheet = Image.new('RGB', (SHEET_COLS * TILE_W, SHEET_ROWS * TILE_H), (40, 40, 40))
            d = ImageDraw.Draw(sheet)
            for k, f in enumerate(frames[si:si + per]):
                x, y = (k % SHEET_COLS) * TILE_W, (k // SHEET_COLS) * TILE_H
                sheet.paste(Image.open(f), (x, y))
                t = step / 2 + (si + k) * step
                d.rectangle([x, y, x + 130, y + 40], fill=(255, 0, 255))
                d.text((x + 8, y + 4), _mmss(t), fill=(0, 0, 0), font=font)
                d.rectangle([x, y, x + TILE_W - 1, y + TILE_H - 1], outline=(255, 0, 255), width=2)
            p = outdir / f'sheet_{si // per + 1:02d}.jpg'
            sheet.save(p, 'JPEG', quality=82)
            sheets.append(p)
    return sheets, step, dur


def transcript(audio: Path, lang: str = 'de') -> str:
    py = rz.HUB / rz.CFG['paths']['whisper_python']
    if not py.exists():
        return '(không có máy Whisper: không có bản ghi lời)'
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / 'a.wav'
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(audio), '-vn', '-ac', '1', '-ar', '16000', str(wav)],
                       check=True)
        env = {**os.environ, 'RZ_WHISPER_LANG': lang, 'HF_HUB_OFFLINE': '1'}
        subprocess.run([str(py), '-I', str(rz.CORE / 'scripts' / 'whisper_words.py'), rz.CFG['paths']['whisper_model'], td, str(wav)],
                       capture_output=True, text=True, env=env, timeout=900)
        wj = Path(td) / 'a.words.json'
        if not wj.exists():
            return '(Whisper lỗi: không có bản ghi lời)'
        words = json.loads(wj.read_text(encoding='utf-8')).get('words', [])
    lines, cur = [], []
    for w in words:
        if cur and (w['s'] - cur[-1]['e'] > 0.6 or len(cur) >= 14):
            lines.append(cur)
            cur = []
        cur.append(w)
    if cur:
        lines.append(cur)
    out = []
    for ln in lines:
        txt = ' '.join(w['w'] + ('?' if w.get('p', 1) < 0.5 else '') for w in ln)
        out.append(f"[{_mmss(ln[0]['s'])}–{_mmss(ln[-1]['e'])}] {txt}")
    return '\n'.join(out) or '(không nghe được lời nào)'


def loudness(audio: Path) -> str:
    r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', str(audio), '-af', 'ebur128=peak=true,silencedetect=noise=-45dB:d=1.2',
                        '-f', 'null', '-'], capture_output=True, text=True)
    e = r.stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)
    pk = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    lra = re.findall(r'LRA:\s+(-?[\d.]+) LU', e)
    sil = re.findall(r'silence_start: (-?[\d.]+)[\s\S]*?silence_end: (-?[\d.]+)', e)
    s = f"Âm lượng tích hợp {I[-1] if I else '?'} LUFS; đỉnh thật {pk[-1] if pk else '?'} dBTP; LRA {lra[-1] if lra else '?'} LU."
    s += (' Khoảng lặng ≥ 1,2 s (dưới -45 dB): ' + ', '.join(f'{_mmss(float(a))}–{_mmss(float(b))}' for a, b in sil)) if sil else \
        ' Không có khoảng lặng ≥ 1,2 s.'
    return s


def opus_total(ep: Path | None) -> tuple[int, int, int]:
    """(tổng, lượt worktree, lượt chấm) — tổng = quỹ worktree (status.opus_turn_budget) + lượt chấm Opus cách ly."""
    if ep is None:
        return 0, 0, 0
    import status as _st  # noqa: PLC0415
    base = int(_st.opus_turn_budget(ep)['turns'])
    judge = int(rz.status(ep).get('opus_judge_turns') or 0)
    return base + judge, base, judge


def _hard(ep: Path) -> int:
    lg = rz.CFG.get('loop_guards') or {}
    return int(lg.get('opus_turns_hard_stop', 600)) + max(0, int(rz.status(ep).get('sep_opus_budget_bonus') or 0))


def run(model: str, prompt: str, cwd, timeout: int):
    cwd = Path(cwd)
    t0 = time.time()
    ep = _ep_of(cwd)
    if ep is not None:
        tot, base, judge = opus_total(ep)
        if tot + OPUS_MARGIN >= _hard(ep):
            return 76, '', f'QUỸ OPUS: {tot}/{_hard(ep)} (worktree {base} + chấm {judge}) — dừng sạch, không tự nâng quỹ', 0.0
    blocks = []
    notes = []
    video = cwd / 'video.mp4'
    if video.exists():
        sheets, step, dur = frame_sheets(video, cwd / 'frames')
        notes.append(f'video.mp4 ({_mmss(dur)}) → {len(sheets)} trang khung hình 3x3, mỗi {step:g} s một ô, mốc tím ở góc trái trên '
                     'mỗi ô là thời điểm trong file (đọc trái → phải, trên → dưới). Không thấy chuyển động giữa hai ô; cảnh ngắn hơn '
                     f'{step:g} s có thể lọt giữa hai ô.')
        for p in sheets:
            blocks.append({'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg',
                                                       'data': base64.b64encode(p.read_bytes()).decode()}})
    for img in sorted([*cwd.glob('*.jpg'), *cwd.glob('*.png')]):
        notes.append(f'ảnh {img.name} gửi nguyên (ảnh số {len(blocks) + 1} trong tin này)')
        mt = 'image/png' if img.suffix == '.png' else 'image/jpeg'
        blocks.append({'type': 'image', 'source': {'type': 'base64', 'media_type': mt, 'data': base64.b64encode(img.read_bytes()).decode()}})
    audio_txt = ''
    for au in sorted(cwd.glob('*.mp3')):
        tr = transcript(au)
        audio_txt += f'\n\n### {au.name}: bản ghi lời Whisper (large-v3-turbo, ép tiếng Đức; tiếng gốc tiếng Anh có thể ghi lệch)\n'
        audio_txt += loudness(au) + '\n' + tr
    head = (
        'CHẾ ĐỘ OPUS (ngoại lệ Sếp quyết 2026-12-19: Gemini 4 Neon thay bằng Opus 5.5): bạn KHÔNG có công cụ, không mở được file và '
        'không nghe được âm thanh. Câu "mở và xem/nghe trực tiếp file" bên dưới được thay bằng: các ảnh đính kèm tin này và bản ghi lời '
        'Whisper + số đo âm lượng ở cuối. Phần hình: chấm theo khung hình. Phần tiếng: so bản Whisper với kịch bản để bắt câu thiếu/thừa, '
        'sai chữ, từ nghe kém (đánh "?"), lệch hình–lời theo mốc; chất giọng/âm sắc không nghe được thì ghi rõ "không nghe được", không đoán '
        'và không trừ điểm vì giới hạn này. Lỗi nặng chỉ ghi khi có bằng chứng thấy được (ô khung hình + mốc, hoặc dòng Whisper + mốc).\n'
        + ('Media đính kèm: ' + '; '.join(notes) + '\n' if notes else '')
    )
    content = [{'type': 'text', 'text': head + '\n' + prompt + (('\n\nÂM THANH (thay cho nghe trực tiếp):' + audio_txt) if audio_txt else '')}]
    content += blocks
    msg = json.dumps({'type': 'user', 'message': {'role': 'user', 'content': content}}, ensure_ascii=False)
    (cwd / 'opus_input_note.txt').write_text(head + f'\n{len(blocks)} ảnh; {len(msg) // 1024} KB tin nhắn\n' + audio_txt, encoding='utf-8')
    cmd = ['claude', '--model', model, '--effort', 'medium', '--max-turns', '2', '--tools', '', '--strict-mcp-config', '--mcp-config',
           '{"mcpServers":{}}', '--no-session-persistence', '--safe-mode', '--input-format', 'stream-json', '--output-format', 'stream-json',
           '--verbose', '-p']
    try:
        r = subprocess.run(cmd, cwd=cwd, input=msg, capture_output=True, text=True, timeout=timeout + 60)
    except subprocess.TimeoutExpired:
        return 124, '', 'timeout', round(time.time() - t0, 1)
    result, turns, cost, sub = '', 0, 0.0, ''
    for line in r.stdout.splitlines():
        try:
            j = json.loads(line)
        except ValueError:
            continue
        if j.get('type') == 'result':
            result, turns, cost, sub = j.get('result') or '', int(j.get('num_turns') or 1), float(j.get('total_cost_usd') or 0), j.get('subtype', '')
    turns = max(turns, 1)
    if ep is not None:
        with (ep / 'qa' / 'opus_judge_turns.jsonl').open('a', encoding='utf-8') as f:
            f.write(json.dumps({'ts': rz.now(), 'run': cwd.name, 'model': model, 'effort': 'medium', 'turns': turns, 'cost_usd': cost,
                                'rc': r.returncode, 'subtype': sub, 'images': len(blocks)}, ensure_ascii=False) + '\n')
        rz.set_status(ep, opus_judge_turns=int(rz.status(ep).get('opus_judge_turns') or 0) + turns)
    err = r.stderr[-3000:] + ('' if result else '\n' + r.stdout[-3000:])
    return (r.returncode if result else (r.returncode or 1)), result, err, round(time.time() - t0, 1)


if __name__ == '__main__':  # thử: claude_judge.py <thư mục chạy có video.mp4/audio.mp3> (chỉ dựng media, không gọi Opus)
    d = Path(sys.argv[1])
    if (d / 'video.mp4').exists():
        s, st, du = frame_sheets(d / 'video.mp4', d / 'frames')
        print(len(s), 'trang', st, 's/ô', du, 's')
    for au in d.glob('*.mp3'):
        print(loudness(au))
        print(transcript(au)[:1500])
