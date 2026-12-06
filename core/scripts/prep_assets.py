"""Bước 4c (máy, 0 token Claude): chuẩn bị thư mục public cho Remotion từ build/cuts.json và build/episode.json.

  .venv/bin/python core/scripts/prep_assets.py E001 [--jobs 4]
- Cắt từng clip đúng độ dài cảnh: bỏ viền đen (dò một lần mỗi nguồn ở cảnh sáng `crop_at` và ở chính đoạn cảnh; cả phim 4:3
  đóng trong khung 16:9, sổ lỗi 76; crop tay trong footage.yaml thắng dò máy), phóng kín 1920x1080,
  30 fps, không tiếng, H.264 crf 16. Cache theo (nguồn, mốc vào, độ dài, crop, tốc độ): cảnh không đổi thì không cắt lại.
- Chép ảnh tĩnh (footage.yaml) và ảnh AI (media/img/<id>.png) vào build/public/img/.
- Luật sa bàn (Sếp chốt 2026-12-06): kiểm mép cắt mọi PNG lớp/vật sa bàn, minh họa (check_cutout.py → qa/cutout.json); chặn từ E005.
- Nối tắt font của bộ mẫu vào build/public/fonts.
- Báo khung đen và đoạn đứng hình trong clip (blackdetect, freezedetect) vào qa/asset_flags.md cho người soi hình.
- Bộ máy bản 5: soi 0,6 giây đầu và cuối mỗi clip (checks.edges): khung gần trắng, nhảy sáng (mối nối, cháy phim), khung đen,
  out nét so với giữa clip. Ghi qa/asset_edges.json và phần "Hai đầu clip" của qa/asset_flags.md kèm số giây nên dời điểm vào.
  --fix-edges: tự dời "in" của các cảnh đó trong edl.json (ghi log.md), rồi phải chạy lại timeline.py, plan_lint.py, prep_assets.py.
- Ghi cổng prep-assets vào qa/gates.jsonl (ĐẠT/KHÔNG ĐẠT) theo băm edl.json + build/ (sigs.current): contact_sheet.py và
  gpt_review.py sheet chỉ chạy khi plan-lint và prep-assets ĐẠT đúng bản hiện tại (sổ lỗi 79).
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


def _probe(src: Path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,sample_aspect_ratio',
                        '-of', 'csv=p=0', str(src)], capture_output=True, text=True).stdout.strip().split(',')
    try:
        w, h = int(r[0]), int(r[1])
        sar = [int(x) for x in r[2].split(':')] if len(r) > 2 and ':' in r[2] and r[2] != '0:1' else [1, 1]
        return w, h, w * sar[0] / (h * sar[1])
    except (ValueError, IndexError, ZeroDivisionError):
        return 0, 0, 0.0


def _detect(src: Path, at: float, dur: float = 3.0):
    out = subprocess.run(['ffmpeg', '-nostdin', '-ss', f'{max(0.0, at):.2f}', '-t', f'{dur:.2f}', '-i', str(src), '-vf', 'cropdetect=60:2:0',
                          '-f', 'null', '-'], capture_output=True, text=True).stderr
    crops = [l.split('crop=')[-1].strip() for l in out.splitlines() if 'crop=' in l]
    m = re.match(r'(\d+):(\d+):(\d+):(\d+)$', crops[-1]) if crops else None
    return tuple(map(int, m.groups())) if m else None


FULL = 'iw:ih:0:0'
WIDE = 1.7     # khung từ 16:9: chỉ nhận viền dạng pillarbox/letterbox, đều hai bên, giống nhau ở mọi mẫu
BAR_MAX = 0.30  # dải viền tối đa mỗi chiều (4:3 trong 16:9 là 25%)


def cropdetect(src: Path, at: float, span=None) -> str:
    """Dò viền đen/xám (sổ lỗi 33, 35, 76). Ngưỡng 60 để thấy viền xám của phim JSC. Crop tay trong footage.yaml (crop, no_crop)
    luôn được ưu tiên ở main(), hàm này chỉ chạy khi không khai tay.
    - Khung hẹp (< 1,7, vd phim 4:3): dò ở mốc at như cũ; cắt quá 25% chiều nào thì bỏ (dò sai ở cảnh tối).
    - Khung rộng (≥ 1,7): trước đây không dò để khỏi cắt nhầm nền vũ trụ đen của mô phỏng SVS, nên phim 4:3 đóng sẵn trong khung
      16:9 lọt 2 dải đen dọc vào video (E003 sổ lỗi 73). Nay luôn dò, ở 3 mẫu (at và 2 điểm trong span hoặc 20%/80% nguồn), lấy khung
      rộng nhất, và chỉ nhận khi là viền thật: pillarbox (đủ cao, hụt ngang) hoặc letterbox (đủ ngang, hụt dọc), không cả hai,
      dải hai bên đều nhau, mỗi dải ≤ 30%, các mẫu lệch nhau ≤ 3%. Nền vũ trụ đen có vật thể chuyển động không thỏa: không cắt."""
    w, h, dar = _probe(src)
    if dar < WIDE or not w:
        c = _detect(src, at)
        if not c:
            return FULL
        if w and h and (c[0] < 0.75 * w or c[1] < 0.75 * h):
            return FULL
        return '%d:%d:%d:%d' % c
    if span:
        a, b = float(span[0]), float(span[1])
        pts = [at, a + (b - a) * 0.15, a + (b - a) * 0.7]
        win = max(0.5, min(3.0, (b - a) / 3))
    else:
        d = rz.duration(src) or 0.0
        pts = [at, d * 0.2, d * 0.8]
        win = 3.0
    got = [_detect(src, t, win) for t in pts]
    got = [c for c in got if c]
    if not got:
        return FULL
    cw, ch, cx, cy = max(got, key=lambda c: c[0] * c[1])  # khung rộng nhất: mẫu nào có hình chạm mép thì không cắt mép đó
    if any(abs(c[0] - cw) > 0.03 * w or abs(c[1] - ch) > 0.03 * h for c in got):
        return FULL  # mẫu không giống nhau: hình tối thay đổi, không phải viền cố định
    pillar = ch >= 0.98 * h and cw < 0.97 * w
    letter = cw >= 0.98 * w and ch < 0.97 * h
    if not (pillar or letter):
        return FULL
    if pillar and (cw < (1 - 2 * BAR_MAX) * w or abs(cx - (w - cw - cx)) > 0.02 * w + 4):
        return FULL
    if letter and (ch < (1 - 2 * BAR_MAX) * h or abs(cy - (h - ch - cy)) > 0.02 * h + 4):
        return FULL
    return (f'{cw}:{h}:{cx}:0' if pillar else f'{w}:{ch}:0:{cy}')


def source_crop(f: dict, src: Path, at: float) -> str:
    """Khung cắt của nguồn: khai tay trong footage.yaml (no_crop, crop) luôn thắng dò máy."""
    if f.get('no_crop'):
        return FULL
    return f.get('crop') or cropdetect(src, float(at))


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
    # sổ lỗi 79: ghi cổng prep-assets theo đúng bản (edl.json + build/); contact_sheet và gpt_review sheet đòi cổng này ĐẠT
    try:
        run(a, ep)
    except SystemExit as e:
        if e.code not in (0, None):
            rz.gate_log(ep, 'prep-assets', 'KHÔNG ĐẠT', 'prep_assets.py', note=str(e.code)[:300],
                        in_sha=sigs.current(ep, 'prep-assets'))
        raise
    rz.gate_log(ep, 'prep-assets', 'ĐẠT', 'prep_assets.py', in_sha=sigs.current(ep, 'prep-assets'))


def run(a, ep):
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
    # sổ lỗi 76: kết quả "không cắt" lưu trước bản dò khung rộng (nguồn ≥ 1,7 không được dò) phải dò lại một lần
    rechk = set(crops.get('_rechecked_v76') or [])

    def need(k, manual=False):
        if k not in crops:
            rechk.add(k)
            return True
        if crops[k] == FULL and not manual and k not in rechk:
            rechk.add(k)
            return True
        return False

    for c in cuts:
        f = foot[c['src']]
        src = ep / f['file']
        if not src.exists():
            raise SystemExit(f"thiếu file nguồn {src} ({c['src']})")
        key = f"{c['src']}@{f.get('crop_at')}"
        manual = bool(f.get('no_crop') or f.get('crop'))
        if need(key, manual) or (manual and crops[key] != source_crop(f, src, 0)):  # khai tay đổi thì theo khai tay
            at = f.get('crop_at') if f.get('crop_at') is not None else max(0.0, rz.duration(src) / 2)
            crops[key] = source_crop(f, src, at)
        # dò thêm ở chính đoạn cảnh (N1); khai crop tay hoặc no_crop thì giữ như khai
        if not manual:
            ck = f"{c['src']}@cut{float(c['in']):.2f}"
            if need(ck):
                here = cropdetect(src, sum(rz.src_span(c)) / 2, span=rz.src_span(c))  # giữa khoảng nguồn in..in+dur×speed
                base = crops[key]
                both = tighter(base, here) if 'iw' not in here else base
                crops[ck] = inset(both) if 'iw' not in both else both
    crops['_rechecked_v76'] = sorted(rechk)
    rz.save_json(crops_p, crops)

    def cut(c):
        f = foot[c['src']]
        src = ep / f['file']
        manual = f.get('no_crop') or f.get('crop')  # khai tay thắng cả bản dò theo đoạn cảnh đã lưu trước đó
        crop = (None if manual else crops.get(f"{c['src']}@cut{float(c['in']):.2f}")) or crops[f"{c['src']}@{f.get('crop_at')}"]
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
        for ly in (s.get('illus') or {}).get('layers', []) + (s.get('illus') or {}).get('under', []):  # lớp ảnh của cảnh minh họa (cách b/c; under = lớp nền dưới SVG)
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

    # LUẬT DỰNG SA BÀN (Sếp chốt 2026-12-06): kiểm mép cắt mọi PNG lớp/vật sa bàn, minh họa (check_cutout.py, qa/cutout.json).
    # Chặn từ sabaan_assets.from (E005); tập trước chỉ cảnh báo. Sửa: check_cutout.py ep <mã> --soften, hoặc đổi ảnh.
    import check_cutout  # noqa: PLC0415
    cut = check_cutout.check_episode(ep)
    if cut['errors']:
        if check_cutout.blocking(ep):
            errs += [f'mép cắt PNG: {e}' for e in cut['errors']]
        else:
            print('CẢNH BÁO mép cắt PNG (luật sa bàn; chặn từ E005):\n  ' + '\n  '.join(cut['errors']))
    for w in cut['warnings']:
        print(f'  mép cắt PNG: {w}')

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
