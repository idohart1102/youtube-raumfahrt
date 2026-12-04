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
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np

import rz
import sigs

A = rz.CFG['audio']
SR = A['sr']
ENV_SR = 1000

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


def master(src, dst):
    T = A['target_lufs']
    base = f'loudnorm=I={T}:TP={A["true_peak"]}:LRA=11'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(src), '-af', base + ':print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}') + 1])
    af = (f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample={SR}")
    rz.ff('-i', src, '-af', af, '-ac', 2, '-c:a', 'pcm_s24le', dst)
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
        idx = add_input(['-stream_loop', '-1', '-i', str(f)])
        delayed(idx, bd['from'], pre=f'atrim=duration={dur:.3f},afade=t=in:d=1.5,afade=t=out:st={max(0, dur - 2):.2f}:d=2,',
                vol=db(bd['db']))
    for i, m in enumerate(plan['music']):
        env = ad / f'env_{i}.wav'
        write_wav_f32(env, envelope(m, plan), ENV_SR)
        dur = m['to'] - m['from']
        mi = add_input(['-stream_loop', '-1', '-i', str(find(m['file']))])
        ei = add_input(['-i', str(env)])
        ms = int(round(m['from'] * 1000))
        chains.append(f'[{mi}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,'
                      f"atrim=start={m.get('offset', 0):.3f}:duration={dur:.3f},asetpts=PTS-STARTPTS[m{i}]")
        chains.append(f'[{ei}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=duration={dur:.3f}[e{i}]')
        chains.append(f'[m{i}][e{i}]amultiply,adelay={ms}|{ms}[mm{i}]')
        labels.append(f'mm{i}')
    graph = ';'.join(chains) + ';' + ''.join(f'[{l}]' for l in labels) + \
        f"amix=inputs={len(labels)}:duration=longest:normalize=0,apad,atrim=duration={plan['duration']:.3f}[out]"
    gf = ad / 'graph.txt'
    gf.write_text(graph, encoding='utf-8')
    import resource  # một lệnh ffmpeg mở 100-300 file: nâng giới hạn file mở của tiến trình con (macOS mặc định 256)
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(max(soft, 4096), hard), hard))
    rz.ff(*inputs, '-/filter_complex', gf, '-map', '[out]', '-ac', 2, '-c:a', 'pcm_s24le', mix)
    lufs, peak = master(mix, mst)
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
