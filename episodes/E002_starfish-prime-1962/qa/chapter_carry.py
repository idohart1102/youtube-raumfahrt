"""Đo bản mới (chunk theo cảnh, render/master mới) so với bản đã chấm (render/final_kho_cu.mp4) cho ch01-ch07, ngoài ô logo."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path.cwd() / 'core' / 'scripts'))
import rz, render
ep = rz.episode_dir('E002'); old = ep / 'render' / 'final_kho_cu.mp4'
epi = rz.load_json(ep / 'build' / 'episode.json')
chunks, _ = render.plan_chunks(ep, epi, 'final')
BOX_PAD = 24; x0, y1 = 1920 - 52 - 88 - BOX_PAD, 44 + 88 + BOX_PAD
def frame(p, t):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t:.4f}', '-i', str(p), '-frames:v', '1', '-vf', 'scale=1920:1080',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1080, 1920, 3).astype(np.int16)
def pcm(p, t0, d):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0:.4f}', '-t', f'{d:.4f}', '-i', str(p), '-map', '0:a', '-ac', '2',
                        '-ar', '48000', '-f', 's16le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.int16)
OFF = 2 / 30  # luồng hình bản kho cũ bắt đầu ở 0,0667 s (sổ lỗi 51)
kind = {s['id']: s['kind'] for s in epi['scenes']}
res = {}
for ch in ['ch01', 'ch02', 'ch03', 'ch04', 'ch05', 'ch06', 'ch07']:
    cs = [c for c in chunks if c['ch'] == ch]
    samp = []  # (cảnh, t, {lệch: sai khác})
    for c in cs:
        nf = c['to'] + 1 - c['from']
        for k in sorted({min(nf - 1, 9), nf // 2, max(0, nf - 10)}):
            fb = frame(Path(c['out']), (k + 0.5) / 30)
            row = {}
            for off in range(0, 5):
                fa = frame(old, (c['from'] + k + off + 0.5) / 30)
                diff = np.abs(fa - fb).mean(axis=2); m = np.ones_like(diff, bool); m[:y1, x0:] = False
                row[off] = float(diff[m].mean())
            samp.append((c['id'], (c['from'] + k) / 30, row))
    best_off = min(range(5), key=lambda o: sorted(r[o] for _, _, r in samp)[len(samp) // 2])
    vals = [r[best_off] for _, _, r in samp]
    worst_i = max(range(len(samp)), key=lambda i: vals[i])
    worst, wt, ws = vals[worst_i], samp[worst_i][1], samp[worst_i][0]
    per_kind = {}
    for (sid, _, r), v in zip(samp, vals):
        per_kind.setdefault(kind[sid], []).append(v)
    over = [(sid, round(t, 2), round(r[best_off], 2), round(min(r.values()), 2)) for sid, t, r in samp if r[best_off] > 1.2]
    t0, t1 = cs[0]['from'] / 30, (cs[-1]['to'] + 1) / 30
    pn = pcm(ep / 'build' / 'audio' / 'master.wav', t0, t1 - t0).astype(np.int32)
    po0 = pcm(old, max(0, t0 - 0.2), t1 - t0 + 0.4).astype(np.int32)
    # tìm độ lệch (mẫu stereo) khớp nhất trên 2 s đầu, rồi so cả chương
    L = 48000 * 2 * 2; best = None
    for lag in range(0, 2 * 48000 * 2 * 0 + 48000 * 2 * 2 // 5, 2):
        seg = po0[lag:lag + L]
        if len(seg) < L: break
        e = int(np.abs(seg - pn[:L]).mean())
        if best is None or e < best[0]: best = (e, lag)
    lag = best[1]; po = po0[lag:lag + len(pn)]; n = min(len(po), len(pn))
    dd = np.abs(po[:n] - pn[:n])
    ad = int(dd.max()); am = round(float(dd.mean()), 2)
    off_ms = round(lag / 2 / 48 - 200, 2)
    res[ch] = {'scenes': len(cs), 'frames': len(vals), 'max_mean_diff_outside_logo': round(worst, 3), 'at_s': round(wt, 2), 'scene': ws, 'frame_offset_old': best_off, 'over_1_2': over,
               'avg': round(sum(vals) / len(vals), 3), 'by_kind_max': {k: round(max(v), 3) for k, v in per_kind.items()},
               'audio_max_sample_diff_vs_old_final': ad, 'audio_mean_sample_diff': am, 'audio_offset_ms_old_vs_new': off_ms, 'audio_samples': n}
    print(ch, res[ch], flush=True)
rz.save_json(ep / 'qa' / 'chapter_carry.json', {'ts': rz.now(), 'old': old.name, 'old_sha': rz.file_sha(old), 'method':
             '3 khung/cảnh (khung thứ 10, giữa, thứ 10 từ cuối; tua giữa khung; bản cũ dời 2 khung vì luồng hình bắt đầu 0,0667 s) 1080p, sai khác tuyệt đối trung bình RGB ngoài ô logo (ô + lề 24 px), như logo.py carry (sổ lỗi 54); '
             'tiếng: PCM s16 48 kHz bản kho cũ so master.wav mới cùng đoạn', 'chapters': res})
