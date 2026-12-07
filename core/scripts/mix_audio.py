"""Trộn âm thanh liền cả tập (bộ máy bản 4 mục 4: hình render theo cảnh, âm thanh một bản liền) + master -14 LUFS.

  .venv/bin/python core/scripts/mix_audio.py E001
Đọc build/audio_plan.json (timeline.py). Ghi build/audio/mix.wav (chưa master) và build/audio/master.wav.
Năm lớp theo sổ tay B.2:
- Giọng 0 dB.
- Tiếng gốc ngang giọng: lọc thông dải 250-3.800 Hz, chuẩn hóa -16 LUFS.
- Nhạc dưới giọng 16-18 dB, lên 6 dB khi giọng nghỉ quá 1 giây. Tắt khi có tiếng gốc (mute_music) và ở các khoảng
  mute của bài (vd 1 giây trước cú lật). Lên/xuống mượt 0,3 giây, vào/ra bài có fade.
- Tiếng nền khoảng -28 dB: cabin (ù khoang tàu), static (nhiễu radio), hoặc file.
- SFX tự tổng hợp bằng ffmpeg (không vướng giấy phép): subhit, whoosh, clunk, quindar_in, quindar_out; hoặc file.
Cache theo băm của kế hoạch + file: không đổi thì không trộn lại.
Chặn an toàn (sổ lỗi số 36: mix.wav từng phình 24,6 GB làm đầy ổ):
- Đầu vào lặp có số vòng hữu hạn (không dùng -stream_loop -1); apad có whole_len, atrim cắt theo số mẫu.
- Mọi lệnh ghi wav dài có -t (độ dài tập + 1 giây) và -fs; một luồng canh cỡ file, vượt trần thì dừng ffmpeg và xóa file.
- Không trộn khi ổ còn dưới 10 GiB; trộn xong kiểm độ dài và cỡ file.
"""
import argparse
import json
import math
import re
import shutil
import subprocess
import threading
import time
from pathlib import Path

import numpy as np

import rz
import sigs

A = rz.CFG['audio']
SR = A['sr']
ENV_SR = 1000
MIN_FREE = A.get('min_free_gib', 10) * 2 ** 30   # dưới mức này không trộn
MAX_OUT = A.get('max_wav_bytes', 2 * 10 ** 9)     # trần cỡ một file wav đầu ra
OUT_BPS = SR * 2 * 3                              # wav stereo 24 bit

SFX = {  # công thức tổng hợp (đã dùng ở bản thử Apollo 13; whoosh/clunk đã hạ theo góp ý Gemini)
    'subhit': ['-f', 'lavfi', '-i', 'sine=f=48:d=1.6', '-f', 'lavfi', '-i', 'anoisesrc=c=brown:d=1.6:a=0.6',
               '-filter_complex', '[0][1]amix=inputs=2:weights=1 0.5,lowpass=f=140,afade=t=out:st=0.05:d=1.5,volume=2.2'],
    'whoosh': ['-f', 'lavfi', '-i', 'anoisesrc=c=pink:d=0.9:a=0.5',
               '-af', 'highpass=f=400,lowpass=f=5000,afade=t=in:d=0.45,afade=t=out:st=0.45:d=0.45,volume=0.5'],
    'clunk': ['-f', 'lavfi', '-i', 'sine=f=95:d=0.35', '-f', 'lavfi', '-i', 'anoisesrc=c=brown:d=0.35:a=0.7',
              '-filter_complex', '[0][1]amix=inputs=2,lowpass=f=600,afade=t=out:st=0.02:d=0.33,volume=1.6'],
    'quindar_in': ['-f', 'lavfi', '-i', 'sine=f=2525:d=0.25', '-af', 'volume=0.25,afade=t=in:d=0.005,afade=t=out:st=0.24:d=0.01'],
    'quindar_out': ['-f', 'lavfi', '-i', 'sine=f=2475:d=0.25', '-af', 'volume=0.25,afade=t=in:d=0.005,afade=t=out:st=0.24:d=0.01'],
}
BED = {
    'cabin': ['-f', 'lavfi', '-i', 'anoisesrc=c=brown:d=60:a=0.5', '-f', 'lavfi', '-i', 'sine=f=118:d=60',
              '-filter_complex', '[0][1]amix=inputs=2:weights=1 0.15,lowpass=f=320'],
    'static': ['-f', 'lavfi', '-i', 'anoisesrc=c=pink:d=60:a=0.4', '-af', 'highpass=f=250,lowpass=f=3800,tremolo=f=7:d=0.3'],
}


def db(x):
    return 10 ** (x / 20)


def synth(name, table, out):
    out = out.with_name(f'{out.stem}_{rz.sha(table[name], n=8)}{out.suffix}')  # đổi công thức thì tạo lại
    if not out.exists():
        rz.ff(*table[name], '-ar', SR, '-ac', 1, out)
    return out


def envelope(m, plan):
    """Hệ số nhạc theo thời gian (ENV_SR mẫu/giây) cho đoạn [from, to] của một bài."""
    t0, t1 = m['from'], m['to']
    n = int((t1 - t0) * ENV_SR) + 1
    t = t0 + np.arange(n) / ENV_SR
    speaking = np.zeros(n, bool)
    for a, b in plan['speech']:
        speaking |= (t >= a - 0.25) & (t <= b + 0.6)
    # giọng nghỉ quá 1 giây: nâng nhạc; nghỉ ngắn hơn: giữ mức dưới giọng
    g = np.where(speaking, db(m['gain_db']), db(m['gain_db'] + A['music_gap_boost_db']))
    edges = np.flatnonzero(np.diff(speaking.astype(int)) == -1)
    for e in edges:  # khoảng nghỉ < 1 s: không nâng
        nxt = np.flatnonzero(speaking[e + 1:])
        if len(nxt) and nxt[0] / ENV_SR < 1.0:
            g[e + 1:e + 1 + nxt[0]] = db(m['gain_db'])
    mutes = list(m.get('mute', []))
    mutes += [[o['start'] - 0.3, o['start'] + o['dur'] + 0.2] for o in plan['oton'] if o.get('mute_music', True)]
    for a, b in mutes:
        g[(t >= a) & (t <= b)] = 0.0
    k = int(0.3 * ENV_SR)  # làm mượt 0,3 giây
    g = np.convolve(np.pad(g, (k, k), mode='edge'), np.ones(k) / k, mode='same')[k:-k]
    fi, fo = int(m['fade_in'] * ENV_SR), int(m['fade_out'] * ENV_SR)
    if fi:
        g[:fi] *= np.linspace(0, 1, fi)
    if fo:
        g[-fo:] *= np.linspace(1, 0, fo)
    return g.astype(np.float32)


def write_wav_f32(path, data, sr):
    import wave  # noqa: F401  (ghi qua ffmpeg để có wav float)
    raw = path.with_suffix('.f32')
    data.astype(np.float32).tofile(raw)
    rz.ff('-f', 'f32le', '-ar', sr, '-ac', 1, '-i', raw, path)
    raw.unlink()


def loops(f, need):
    """Số vòng lặp thêm (hữu hạn) để file dài ít nhất need giây. Không bao giờ -stream_loop -1."""
    d = rz.duration(f)
    if d <= 0:
        raise SystemExit(f'không đọc được độ dài {f}')
    return str(max(0, math.ceil(need / d) - 1))


def check_disk(path):
    free = shutil.disk_usage(path).free
    if free < MIN_FREE:
        raise SystemExit(f'ổ chỉ còn {free / 2 ** 30:.1f} GiB trống (cần ≥ {MIN_FREE / 2 ** 30:.0f} GiB): không trộn')


def ff_guarded(args, out, max_s):
    """Chạy ffmpeg ghi wav `out`, giới hạn -t và -fs; canh cỡ file lúc ghi, vượt trần thì dừng, xóa, báo lỗi."""
    cap = min(MAX_OUT, int((max_s + 5) * OUT_BPS * 1.05) + 10 ** 6)
    cmd = ['ffmpeg', '-nostdin', '-y', '-loglevel', 'error'] + [str(a) for a in args] + \
          ['-t', f'{max_s:.3f}', '-fs', str(cap), str(out)]
    p = subprocess.Popen(cmd)
    over = threading.Event()

    def watch():
        while p.poll() is None:
            try:
                too_big = out.exists() and out.stat().st_size > cap
                low = shutil.disk_usage(out.parent).free < 2 * 2 ** 30
            except OSError:
                too_big = low = False
            if too_big or low:
                over.set()
                p.kill()
                return
            time.sleep(0.5)

    threading.Thread(target=watch, daemon=True).start()
    try:
        rc = p.wait()
    except BaseException:  # bị kill (SIGTERM → SystemExit qua rz) hay Ctrl-C: dừng ffmpeg con, xóa file dở (MrBeast quyết 2026-12-08)
        p.kill()
        p.wait()
        out.unlink(missing_ok=True)
        raise
    size = out.stat().st_size if out.exists() else 0
    if over.is_set() or size > cap:
        out.unlink(missing_ok=True)
        raise SystemExit(f'{out.name} vượt trần {cap / 1e9:.2f} GB hoặc ổ sắp đầy: đã dừng ffmpeg và xóa file')
    if rc != 0:
        out.unlink(missing_ok=True)
        raise SystemExit(f'ffmpeg lỗi (mã {rc}) khi ghi {out.name}')
    return size


def check_out(out, want_s, size):
    got = rz.duration(out)
    if abs(got - want_s) > 0.5:
        out.unlink(missing_ok=True)
        raise SystemExit(f'{out.name} dài {got:.2f} s, kế hoạch {want_s:.2f} s: đã xóa')
    print(f'{out.name}: {size / 2 ** 30:.3f} GiB, {got:.3f} s')


def master(src, dst, dur):
    T = A['target_lufs']
    base = f'loudnorm=I={T}:TP={A["true_peak"]}:LRA=11'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(src), '-af', base + ':print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}') + 1])
    af = (f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample={SR}")
    check_disk(dst.parent)
    size = ff_guarded(['-i', src, '-af', af, '-ac', 2, '-c:a', 'pcm_s24le'], dst, dur + 1.0)
    check_out(dst, dur, size)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(dst), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind('Summary'):]
    lufs = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1))
    peak = float(re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', tail).group(1))
    return lufs, peak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    plan = rz.load_json(ep / 'build' / 'audio_plan.json')
    ad = ep / 'build' / 'audio'
    (ad / 'sfx').mkdir(parents=True, exist_ok=True)
    lib = rz.HUB / rz.CFG['paths']['music_library']

    def find(f):
        for base in (ep, lib):
            if (base / f).exists():
                return base / f
        raise SystemExit(f'không thấy file âm thanh {f}')

    files = [find(v['file']) for v in plan['voice']] + [find(o['file']) for o in plan['oton']] + [find(m['file']) for m in plan['music']]
    files += [find(x['file']) for x in plan['sfx'] + plan['bed'] if x.get('file')]
    h = rz.sha(plan, [rz.file_sha(f) for f in files], A, SFX, BED, ENV_SR, rz.file_sha(Path(__file__)))
    mix, mst = ad / 'mix.wav', ad / 'master.wav'
    if mst.exists() and rz.load_json(ad / 'mix.json', {}).get('hash') == h and rz.load_json(ad / 'mix.json', {}).get('plan_sha'):
        print('âm thanh không đổi, dùng lại', mst)
        return

    dur_ep = float(plan['duration'])
    st_dur = rz.status(ep).get('duration_s')
    if st_dur and abs(float(st_dur) - dur_ep) > 2.0:
        raise SystemExit(f'độ dài kế hoạch âm thanh {dur_ep:.1f} s lệch status.yaml {float(st_dur):.1f} s: chạy lại timeline.py')
    if not 60 <= dur_ep <= 3600:
        raise SystemExit(f'độ dài tập {dur_ep:.1f} s bất thường')
    check_disk(ad)
    inputs, chains, labels = [], [], []

    def add_input(args):
        inputs.extend(args)
        return sum(1 for x in inputs if x == '-i') - 1

    def delayed(idx, start, pre='', vol=1.0):
        ms = max(0, int(round(start * 1000)))
        lab = f'x{len(labels)}'
        chains.append(f'[{idx}:a]{pre}aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,'
                      f'volume={vol:.4f},adelay={ms}|{ms}[{lab}]')
        labels.append(lab)

    for v in plan['voice']:
        delayed(add_input(['-i', str(find(v['file']))]), v['start'])
    for o in plan['oton']:
        wav = ad / f"oton_{o['id']}.wav"
        rz.ff('-ss', o['in'], '-t', o['dur'], '-i', find(o['file']), '-af',
              f"highpass=f=250,lowpass=f=3800,loudnorm=I=-16:TP=-2,afade=t=in:d=0.05,afade=t=out:st={max(0, o['dur'] - 0.15):.2f}:d=0.15",
              '-ar', SR, wav)
        delayed(add_input(['-i', str(wav)]), o['start'], vol=db(o.get('gain_db', 0)))
    for x in plan['sfx']:
        f = find(x['file']) if x.get('file') else synth(x['name'], SFX, ad / 'sfx' / f"{x['name']}.wav")
        delayed(add_input(['-i', str(f)]), x['start'], vol=x.get('vol', 0.5))
    for bd in plan['bed']:
        f = find(bd['file']) if bd.get('file') else synth(bd['name'], BED, ad / 'sfx' / f"bed_{bd['name']}.wav")
        dur = bd['to'] - bd['from']
        idx = add_input(['-stream_loop', loops(f, dur), '-i', str(f)])
        delayed(idx, bd['from'], pre=f'atrim=duration={dur:.3f},afade=t=in:d=1.5,afade=t=out:st={max(0, dur - 2):.2f}:d=2,',
                vol=db(bd['db']))
    for i, m in enumerate(plan['music']):
        env = ad / f'env_{i}.wav'
        write_wav_f32(env, envelope(m, plan), ENV_SR)
        dur = m['to'] - m['from']
        mf = find(m['file'])
        mi = add_input(['-stream_loop', loops(mf, m.get('offset', 0) + dur), '-i', str(mf)])
        ei = add_input(['-i', str(env)])
        ms = int(round(m['from'] * 1000))
        chains.append(f'[{mi}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,'
                      f"atrim=start={m.get('offset', 0):.3f}:duration={dur:.3f},asetpts=PTS-STARTPTS[m{i}]")
        chains.append(f'[{ei}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=duration={dur:.3f}[e{i}]')
        chains.append(f'[m{i}][e{i}]amultiply,adelay={ms}|{ms}[mm{i}]')
        labels.append(f'mm{i}')
    ns = int(round(dur_ep * SR))  # cắt theo số mẫu, không dựa vào pts (pts lệch khi có đầu vào lặp)
    graph = ';'.join(chains) + ';' + ''.join(f'[{l}]' for l in labels) + \
        f"amix=inputs={len(labels)}:duration=longest:normalize=0,asetpts=N/SR/TB,apad=whole_len={ns},atrim=end_sample={ns}[out]"
    gf = ad / 'graph.txt'
    gf.write_text(graph, encoding='utf-8')
    import resource  # một lệnh ffmpeg mở 100-300 file: nâng giới hạn file mở của tiến trình con (macOS mặc định 256)
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(max(soft, 4096), hard), hard))
    size = ff_guarded([*inputs, '-/filter_complex', gf, '-map', '[out]', '-ac', 2, '-c:a', 'pcm_s24le'], mix, dur_ep + 1.0)
    check_out(mix, dur_ep, size)
    lufs, peak = master(mix, mst, dur_ep)
    rz.save_json(ad / 'mix.json', {'hash': h, 'plan_sha': rz.file_sha(ep / 'build' / 'audio_plan.json'), 'lufs': lufs, 'peak': peak,
                                    'ts': rz.now()})
    ok = abs(lufs - A['target_lufs']) <= 1.0 and peak <= A['true_peak'] + 0.1  # sổ tay B.2: đỉnh dưới -1,5 dBTP
    rz.gate_log(ep, 'audio-master', 'ĐẠT' if ok else 'KHÔNG ĐẠT', 'mix_audio.py', note=f'{lufs} LUFS, đỉnh {peak} dBTP',
                in_sha=sigs.current(ep, 'audio-master'))
    print(f'{mst}: {lufs} LUFS, đỉnh {peak} dBTP, {len(labels)} lớp')
    if not ok:
        raise SystemExit('master ngoài chuẩn -14 ±1 LUFS, đỉnh ≤ -1 dBTP')


if __name__ == '__main__':
    main()
