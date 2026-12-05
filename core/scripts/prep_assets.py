"""Bước 4c (máy, 0 token Claude): chuẩn bị thư mục public cho Remotion từ build/cuts.json và build/episode.json.

  .venv/bin/python core/scripts/prep_assets.py E001 [--jobs 4]
- Cắt từng clip đúng độ dài cảnh: bỏ viền đen (dò một lần mỗi nguồn ở cảnh sáng `crop_at`), phóng kín 1920x1080,
  30 fps, không tiếng, H.264 crf 16. Cache theo (nguồn, mốc vào, độ dài, crop, tốc độ): cảnh không đổi thì không cắt lại.
- Chép ảnh tĩnh (footage.yaml) và ảnh AI (media/img/<id>.png) vào build/public/img/.
- Nối tắt font của bộ mẫu vào build/public/fonts.
- Báo khung đen và đoạn đứng hình trong clip (blackdetect, freezedetect) vào qa/asset_flags.md cho người soi hình.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import rz


def cropdetect(src: Path, at: float) -> str:
    out = subprocess.run(['ffmpeg', '-nostdin', '-ss', str(at), '-t', '3', '-i', str(src), '-vf', 'cropdetect=24:2:0',
                          '-f', 'null', '-'], capture_output=True, text=True).stderr
    crops = [l.split('crop=')[-1].strip() for l in out.splitlines() if 'crop=' in l]
    return crops[-1] if crops else 'iw:ih:0:0'


def flags(clip: Path):
    r = subprocess.run(['ffmpeg', '-nostdin', '-i', str(clip), '-vf', 'blackdetect=d=0.25:pix_th=0.08,freezedetect=n=0.003:d=1.5',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    out = []
    for m in re.finditer(r'black_start:([\d.]+) black_end:([\d.]+)', r):
        out.append(f'khung đen {float(m.group(1)):.1f}-{float(m.group(2)):.1f} s')
    for m in re.finditer(r'freeze_start: ([\d.]+)', r):
        out.append(f'đứng hình từ {float(m.group(1)):.1f} s')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    import sigs  # noqa: PLC0415
    ok, why = sigs.state(ep, 'plan-lint')
    if not ok:
        raise SystemExit(f'lớp chặn 1 (plan_lint.py) chưa ĐẠT ở bản hiện tại: {why}')
    b = ep / 'build'
    pub = b / 'public'
    for d in ('clips', 'img'):
        (pub / d).mkdir(parents=True, exist_ok=True)
    fonts = pub / 'fonts'
    if not fonts.exists():
        os.symlink(rz.CORE / 'remotion' / 'public' / 'fonts', fonts)
    foot = rz.load_yaml(ep / 'footage.yaml')
    cuts = rz.load_json(b / 'cuts.json', [])
    crops_p = b / 'crops.json'
    crops = rz.load_json(crops_p, {})
    for c in cuts:
        f = foot[c['src']]
        src = ep / f['file']
        if not src.exists():
            raise SystemExit(f"thiếu file nguồn {src} ({c['src']})")
        key = f"{c['src']}@{f.get('crop_at')}"
        if key not in crops:
            at = f.get('crop_at') if f.get('crop_at') is not None else max(0.0, rz.duration(src) / 2)
            crops[key] = f.get('crop') or cropdetect(src, float(at))
    rz.save_json(crops_p, crops)

    def cut(c):
        f = foot[c['src']]
        src = ep / f['file']
        crop = crops[f"{c['src']}@{f.get('crop_at')}"]
        h = rz.sha(str(src), src.stat().st_size, c['in'], c['dur'], crop, c.get('speed', 1.0))
        out = pub / 'clips' / f"{c['id']}.mp4"
        meta = pub / 'clips' / f"{c['id']}.json"
        if out.exists() and rz.load_json(meta, {}).get('hash') == h:
            return c['id'], None
        sp = float(c.get('speed', 1.0))
        # setpts=PTS-STARTPTS: nguồn MPEG-PS có start_time khác 0 (F09 của E002: 0,168 s) làm '-t' đầu ra cắt hụt clip
        vf = (f'setpts=PTS-STARTPTS,crop={crop},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,'
              f'{"setpts=PTS/" + str(sp) + "," if sp != 1.0 else ""}fps=30,format=yuv420p')
        need = c['dur'] * sp + 0.2
        rz.ff('-ss', c['in'], '-t', f'{need:.3f}', '-i', src, '-an', '-vf', vf, '-t', f"{c['dur'] + 0.1:.3f}",
              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 16, out)
        got = rz.duration(out)
        if got + 0.05 < c['dur']:
            return c['id'], f"clip chỉ dài {got:.2f} s, cần {c['dur']:.2f} s (nguồn hết sớm? kiểm mốc vào)"
        rz.save_json(meta, {'hash': h, 'spec': {k: c.get(k) for k in ('src', 'in', 'dur', 'speed')}})
        return c['id'], None

    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(cut, cuts))
    errs = [f'{i}: {e}' for i, e in res if e]

    epi = rz.load_json(b / 'episode.json')
    imgs = rz.load_yaml(ep / 'images.yaml')
    need_img = set()
    for s in epi['scenes']:
        if s.get('src', '').startswith('img/'):
            need_img.add(s['src'])
        for it in (s.get('sabaan') or {}).get('items', []):
            need_img.add(it['src'])
    for rel in sorted(need_img):
        name = Path(rel).stem
        if name in imgs:
            src = ep / 'media' / 'img' / f'{name}.png'
        elif name in foot:
            src = ep / foot[name]['file']
        else:
            errs.append(f'{rel}: không rõ nguồn ảnh')
            continue
        if not src.exists():
            errs.append(f'{rel}: thiếu file {src.relative_to(ep)}')
            continue
        dst = pub / rel
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            shutil.copy2(src, dst)

    flag_rows = []
    with ThreadPoolExecutor(a.jobs) as ex:
        for c, fl in zip(cuts, ex.map(lambda c: flags(pub / 'clips' / f"{c['id']}.mp4"), cuts)):
            if fl:
                flag_rows.append(f"| {c['id']} | {c['src']} {c['in']:.1f}s | {'; '.join(fl)} |")
    (ep / 'qa').mkdir(exist_ok=True)
    (ep / 'qa' / 'asset_flags.md').write_text('# Máy lọc clip (khung đen, đứng hình)\n\n| Cảnh | Nguồn | Cờ |\n|---|---|---|\n'
                                              + '\n'.join(flag_rows) + '\n', encoding='utf-8')
    print(f'{len(cuts)} clip, {len(need_img)} ảnh; {len(flag_rows)} clip có cờ (qa/asset_flags.md)')
    if errs:
        raise SystemExit('LỖI:\n- ' + '\n- '.join(errs))
    import prune  # noqa: PLC0415  luật cứng 13: dọn clip của cảnh đã bỏ cuối bước chuẩn bị dựng
    prune.auto(ep, 'dung-tap')


if __name__ == '__main__':
    main()
