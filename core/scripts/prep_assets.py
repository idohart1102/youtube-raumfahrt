"""Bước 4c (máy, 0 token Claude): chuẩn bị thư mục public cho Remotion từ build/cuts.json và build/episode.json.

  .venv/bin/python core/scripts/prep_assets.py E001 [--jobs 4]
- Cắt từng clip đúng độ dài cảnh: bỏ viền đen (dò một lần mỗi nguồn ở cảnh sáng `crop_at`), phóng kín 1920x1080,
  30 fps, không tiếng, H.264 crf 16. Cache theo (nguồn, mốc vào, độ dài, crop, tốc độ): cảnh không đổi thì không cắt lại.
- Chép ảnh tĩnh (footage.yaml) và ảnh AI (media/img/<id>.png) vào build/public/img/.
- Nối tắt font của bộ mẫu vào build/public/fonts.
- Báo khung đen và đoạn đứng hình trong clip (blackdetect, freezedetect) vào qa/asset_flags.md cho người soi hình.
- Bộ máy bản 5: soi 0,6 giây đầu và cuối mỗi clip (checks.edges): khung gần trắng, nhảy sáng (mối nối, cháy phim), khung đen,
  out nét so với giữa clip. Ghi qa/asset_edges.json và phần "Hai đầu clip" của qa/asset_flags.md kèm số giây nên dời điểm vào.
  --fix-edges: tự dời "in" của các cảnh đó trong edl.json (ghi log.md), rồi phải chạy lại timeline.py, plan_lint.py, prep_assets.py.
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
    """Dò viền đen/xám của phim 4:3 (sổ lỗi 33, 35). Nguồn 16:9 trở lên (mô phỏng SVS nền vũ trụ đen) không dò: cropdetect cắt nhầm
    nền đen. Ngưỡng 60 để thấy viền xám của phim JSC. Kết quả cắt quá 25% chiều nào thì bỏ (dò sai ở cảnh tối)."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,sample_aspect_ratio',
                        '-of', 'csv=p=0', str(src)], capture_output=True, text=True).stdout.strip().split(',')
    try:
        w, h = int(r[0]), int(r[1])
        sar = [int(x) for x in r[2].split(':')] if len(r) > 2 and ':' in r[2] and r[2] != '0:1' else [1, 1]
        if w * sar[0] / (h * sar[1]) >= 1.7:
            return 'iw:ih:0:0'
    except (ValueError, IndexError, ZeroDivisionError):
        w = h = 0
    out = subprocess.run(['ffmpeg', '-nostdin', '-ss', str(at), '-t', '3', '-i', str(src), '-vf', 'cropdetect=60:2:0',
                          '-f', 'null', '-'], capture_output=True, text=True).stderr
    crops = [l.split('crop=')[-1].strip() for l in out.splitlines() if 'crop=' in l]
    if not crops:
        return 'iw:ih:0:0'
    m = re.match(r'(\d+):(\d+):', crops[-1])
    if m and w and h and (int(m.group(1)) < 0.75 * w or int(m.group(2)) < 0.75 * h):
        return 'iw:ih:0:0'
    return crops[-1]


def tighter(a: str, b: str) -> str:
    """Chọn khung cắt chặt hơn (diện tích nhỏ hơn) giữa dò ở mốc nguồn và dò ở chính đoạn cảnh (rà "khuôn mẫu" 2026-12-06, Fable
    5.2 SỬA N1: E002 còn dải đen 20-50 px ở mép vì phim cũ đổi khung giữa cuộn, dò một lần mỗi nguồn không đủ)."""
    def area(c):
        m = re.match(r'(\d+):(\d+):', c)
        return int(m.group(1)) * int(m.group(2)) if m else 10 ** 12
    return a if area(a) <= area(b) else b


def inset(crop: str, k: float = 0.01) -> str:
    """Cắt thêm k mỗi mép quanh khung dò được: mép mềm của viền đen phim cũ không lọt vào hình (N1)."""
    m = re.match(r'(\d+):(\d+):(\d+):(\d+)$', crop)
    if not m:
        return crop
    w, h, x, y = map(int, m.groups())
    dx, dy = int(w * k) // 2 * 2, int(h * k) // 2 * 2
    return f'{w - 2 * dx}:{h - 2 * dy}:{x + dx}:{y + dy}'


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
    ap.add_argument('--fix-edges', action='store_true', help='dời điểm vào các clip có khung hỏng ở hai đầu (sửa edl.json)')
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
    import render  # noqa: PLC0415
    render.link_brand(ep)  # logo kênh (core/remotion/public/brand)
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
            crops[key] = 'iw:ih:0:0' if f.get('no_crop') else (f.get('crop') or cropdetect(src, float(at)))
        # dò thêm ở chính đoạn cảnh (N1); khai crop tay hoặc no_crop thì giữ như khai
        if not f.get('no_crop') and not f.get('crop'):
            ck = f"{c['src']}@cut{float(c['in']):.2f}"
            if ck not in crops:
                here = cropdetect(src, sum(rz.src_span(c)) / 2)  # giữa khoảng nguồn in..in+dur×speed
                base = crops[key]
                both = tighter(base, here) if 'iw' not in here else base
                crops[ck] = inset(both) if 'iw' not in both else both
    rz.save_json(crops_p, crops)

    def cut(c):
        f = foot[c['src']]
        src = ep / f['file']
        crop = crops.get(f"{c['src']}@cut{float(c['in']):.2f}") or crops[f"{c['src']}@{f.get('crop_at')}"]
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
        for ly in (s.get('illus') or {}).get('layers', []):  # lớp ảnh của cảnh minh họa (cách b/c), E002 dựng lại 2026-12-06
            need_img.add(ly['src'])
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
    import checks  # noqa: PLC0415
    edge_cache = rz.load_json(b / 'edges.json', {})

    def edge(c):
        meta = rz.load_json(pub / 'clips' / f"{c['id']}.json", {})
        h = meta.get('hash')
        if h and h in edge_cache:
            return edge_cache[h]
        r = checks.edges(pub / 'clips' / f"{c['id']}.mp4")
        if h:
            edge_cache[h] = r
        return r
    with ThreadPoolExecutor(a.jobs) as ex:
        edge_res = dict(zip([c['id'] for c in cuts], ex.map(edge, cuts)))
    rz.save_json(b / 'edges.json', edge_cache)
    bad_edges = {k: v for k, v in edge_res.items() if v}
    rz.save_json(ep / 'qa' / 'asset_edges.json', bad_edges)
    edge_rows = [f"| {k} | {e['end']} | {e['kind']} ở {e['t']} s | dời điểm vào {e['shift']:+.2f} s |" for k, v in bad_edges.items() for e in v]
    (ep / 'qa').mkdir(exist_ok=True)
    (ep / 'qa' / 'asset_flags.md').write_text('# Máy lọc clip (khung đen, đứng hình)\n\n| Cảnh | Nguồn | Cờ |\n|---|---|---|\n'
                                              + '\n'.join(flag_rows) + '\n\n## Hai đầu clip (bộ máy bản 5)\n'
                                              '| Cảnh | Đầu | Lỗi | Cách sửa |\n|---|---|---|---|\n' + '\n'.join(edge_rows) + '\n', encoding='utf-8')
    print(f'{len(cuts)} clip, {len(need_img)} ảnh; {len(flag_rows)} clip có cờ, {len(bad_edges)} clip hỏng ở hai đầu (qa/asset_flags.md)')
    if bad_edges and a.fix_edges:
        edl = rz.load_json(ep / 'edl.json')
        done = []
        for sc in edl['scenes']:
            v = bad_edges.get(sc['id'])
            if not v or sc.get('kind') != 'clip':
                continue
            heads = [e['shift'] for e in v if e['end'] == 'đầu']
            tails = [e['shift'] for e in v if e['end'] == 'cuối']
            shift = max(heads) if heads else min(tails)
            # shift đo trên clip đã cắt (giây dòng thời gian); đổi sang giây nguồn: × speed (khớp in..in+dur×speed)
            new_in = round(max(0.0, float(sc['in']) + shift * rz.clip_speed(sc)), 2)
            if new_in != float(sc['in']):
                done.append(f"{sc['id']} {sc['in']}→{new_in}")
                sc['in'] = new_in
        if done:
            rz.save_json(ep / 'edl.json', edl)
            rz.log(ep, f"prep_assets --fix-edges: dời điểm vào {len(done)} clip có khung hỏng ở hai đầu ({'; '.join(done)})")
            raise SystemExit(f"đã dời điểm vào {len(done)} clip trong edl.json: chạy lại timeline.py, plan_lint.py, prep_assets.py")
    elif bad_edges:
        print('  → xem qa/asset_flags.md mục "Hai đầu clip"; sửa tay hoặc chạy lại với --fix-edges')
    if errs:
        raise SystemExit('LỖI:\n- ' + '\n- '.join(errs))
    import prune  # noqa: PLC0415  luật cứng 13: dọn clip của cảnh đã bỏ cuối bước chuẩn bị dựng
    prune.auto(ep, 'dung-tap')


if __name__ == '__main__':
    main()
