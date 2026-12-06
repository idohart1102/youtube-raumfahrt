"""Kiểm máy trước người chấm (bộ máy bản 5, mục 2.6): mặt người bị khung Ken Burns cắt, trùng hình giữa các bản sao của cùng
một cuộn phim, khung cháy/mờ/đen ở hai đầu clip. Không gọi trực tiếp; plan_lint.py và prep_assets.py dùng.

- Mặt người: Vision của macOS qua core/tools/faces.swift (dịch một lần vào cache/bin/faces). Kết quả cache theo mã băm ảnh.
- Trùng bản sao: dHash 256 bit, 2 khung/giây của đoạn cắt (ffmpeg 1 khung/giây, 9x8 xám), cache trong media/.dhash.json của tập.
  Hai cảnh từ HAI NGUỒN KHÁC NHAU trùng khi ít nhất 3 khung liền và ≥ 60% phần chồng nhau khớp (lệch ≤ 28/256 bit) với CÙNG một
  độ lệch thời gian. Khung gần như phẳng (tối, đen, trời trống) không tính, tránh báo nhầm.
- Hai đầu clip: 0,6 giây đầu và cuối của clip đã cắt: khung gần trắng, nhảy sáng đột ngột (mối nối phim, cháy phim), khung đen,
  hoặc độ nét kém hẳn phần giữa clip (out nét lúc máy quay đang lấy nét).
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import rz

BIN = rz.ROOT / 'cache' / 'bin' / 'faces'
SRC = rz.CORE / 'tools' / 'faces.swift'


# ---------- mặt người ----------
def _faces_bin():
    if not BIN.exists() or BIN.stat().st_mtime < SRC.stat().st_mtime:
        BIN.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(['swiftc', '-O', str(SRC), '-o', str(BIN)], capture_output=True, text=True)
        if r.returncode:
            return None
    return BIN


def faces(ep: Path, paths: list[Path]) -> dict[str, dict]:
    """{đường dẫn: {w, h, faces: [[x, y, w, h]]}} (0..1, gốc trên-trái). Cache media/.faces.json theo mã băm ảnh."""
    cache_p = ep / 'media' / '.faces.json'
    cache = rz.load_json(cache_p, {}) if cache_p.parent.exists() else {}
    out, need = {}, []
    for p in paths:
        k = rz.file_sha(p)
        if k in cache:
            out[str(p)] = cache[k]
        else:
            need.append(p)
    if need:
        b = _faces_bin()
        if b is None:
            return out
        r = subprocess.run([str(b), *map(str, need)], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if 'error' in d:
                continue
            p = Path(d['file'])
            rec = {'w': d['w'], 'h': d['h'], 'faces': d['faces']}
            cache[rz.file_sha(p)] = rec
            out[str(p)] = rec
        if cache_p.parent.exists():
            rz.save_json(cache_p, cache)
    return out


MOTION = {'in': (1.14, 0.0), 'out': (1.14, 0.0), 'left': (1.1, 3.0), 'right': (1.1, 3.0), 'none': (1.04, 0.0)}


def visible_box(w, h, motion='in', anchor=None):
    """Khung luôn thấy được của ảnh (toạ độ 0..1 của ẢNH) suốt cảnh still: ảnh phủ kín 1920x1080 (object-fit cover, vị trí theo
    anchor, mặc định giữa), rồi phóng s và trượt ±x% quanh tâm (core/remotion/src/components/Scenes.tsx kenBurns)."""
    s, xs = MOTION.get(motion or 'in', MOTION['in'])
    c = max(1920 / w, 1080 / h)
    dw, dh = w * c, h * c
    ax, ay = (anchor or {}).get('x', 0.5), (anchor or {}).get('y', 0.5)
    ox, oy = (1920 - dw) * ax, (1080 - dh) * ay  # góc trên-trái của ảnh trong khung
    hw, hh = 960 / s - xs / 100 * 1920, 540 / s  # nửa khung thấy được (trừ phần trượt ngang ở cả hai phía)
    ex0, ex1, ey0, ey1 = 960 - hw, 960 + hw, 540 - hh, 540 + hh
    return ((ex0 - ox) / dw, (ey0 - oy) / dh, (ex1 - ox) / dw, (ey1 - oy) / dh)


def _outside(box, vb):
    """Tỉ lệ diện tích hộp nằm ngoài khung thấy được (chỉ tính phần nằm trong ảnh)."""
    x0, y0, x1, y1 = max(box[0], 0), max(box[1], 0), min(box[2], 1), min(box[3], 1)
    a = max(0, x1 - x0) * max(0, y1 - y0)
    if a <= 0:
        return 0.0
    ix = max(0, min(x1, vb[2]) - max(x0, vb[0])) * max(0, min(y1, vb[3]) - max(y0, vb[1]))
    return 1 - ix / a


def cut_faces(rec, motion='in', anchor=None, tol=0.15):
    """(số mặt bị cắt nặng, số đầu bị xén đỉnh, anchor gợi ý hoặc None).
    Nặng: hơn 15% hộp mặt (nới lên 10%) nằm ngoài khung thấy được. Nhẹ: hơn 15% hộp đầu (nới lên 45%, hai bên 15%) nằm ngoài."""
    if not rec or not rec.get('faces'):
        return 0, 0, None
    face = lambda f: (f[0], f[1] - 0.10 * f[3], f[0] + f[2], f[1] + f[3])  # noqa: E731
    head = lambda f: (f[0] - 0.15 * f[2], f[1] - 0.45 * f[3], f[0] + 1.15 * f[2], f[1] + f[3])  # noqa: E731

    def count(vb, shape):
        return sum(1 for f in rec['faces'] if _outside(shape(f), vb) > tol)
    vb = visible_box(rec['w'], rec['h'], motion, anchor)
    hard = count(vb, face)
    soft = count(vb, head) - hard
    if not hard and soft <= 0:
        return 0, 0, None
    best = None  # anchor gần giữa nhất: ưu tiên giữ trọn đầu, không được thì giữ trọn mặt
    for shape in (head, face):
        for ay in [i / 20 for i in range(21)]:
            for ax in [i / 20 for i in range(21)]:
                if count(visible_box(rec['w'], rec['h'], motion, {'x': ax, 'y': ay}), shape) == 0:
                    d = abs(ax - 0.5) + abs(ay - 0.5)
                    if best is None or d < best[0]:
                        best = (d, {'x': ax, 'y': ay})
        if best:
            break
    return hard, max(soft, 0), (best[1] if best else None)


# ---------- trùng bản sao ----------
def _dhash_frames(src: Path, t0: float, dur: float) -> list[int | None]:
    """dHash 256 bit (17x16 xám) 2 khung/giây; khung gần phẳng trả None."""
    r = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', f'{t0:.3f}', '-t', f'{max(dur, 1.0):.3f}', '-i', str(src),
                        '-vf', 'fps=2,scale=17:16:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    b, n = r.stdout, 17 * 16
    out = []
    for k in range(len(b) // n):
        px = b[k * n:(k + 1) * n]
        mean = sum(px) / n
        if sum((p - mean) ** 2 for p in px) / n < 150:
            out.append(None)
            continue
        h = 0
        for row in range(16):
            for col in range(16):
                h = (h << 1) | (px[row * 17 + col] < px[row * 17 + col + 1])
        out.append(h)
    return out


def dhashes(ep: Path, cuts: list[dict], foot: dict) -> dict[str, list]:
    cache_p = ep / 'media' / '.dhash.json'
    cache = rz.load_json(cache_p, {}) if cache_p.parent.exists() else {}
    out = {}
    for c in cuts:
        f = foot.get(c['src']) or {}
        src = ep / f.get('file', '')
        if not src.is_file():
            continue
        t0, t1 = rz.src_span(c)  # khoảng nguồn in..in+dur×speed (khớp prep_assets); speed 1 giữ khóa cache cũ
        k = f"v2|{c['src']}|{src.stat().st_size}|{t0:.2f}|{t1 - t0:.2f}"
        if k not in cache:
            cache[k] = _dhash_frames(src, t0, t1 - t0)
        out[c['id']] = cache[k]
    if cache_p.parent.exists():
        rz.save_json(cache_p, cache)
    return out


def copies(cuts: list[dict], hashes: dict[str, list], thr: int = 28, share: float = 0.6, same_src: bool = False) -> list[tuple[str, str, float]]:
    """(cảnh a, cảnh b, tỉ lệ khung trùng) cho cặp cảnh từ hai nguồn khác nhau mà một chuỗi khung liền nhau khớp nhau với
    CÙNG một độ lệch thời gian (bản sao thật của cùng cuộn phim), không chỉ vài khung giống nhau rời rạc."""
    hits = []
    by = {c['id']: c for c in cuts}
    order = {c['id']: k for k, c in enumerate(cuts)}
    ids = [i for i in hashes if sum(x is not None for x in hashes[i]) >= 3]
    for k, a in enumerate(ids):
        for b in ids[k + 1:]:
            if by[a]['src'] == by[b]['src']:
                if not same_src:
                    continue
                # luồng v3: cùng nguồn khác mốc (phim gốc tự lặp cú máy; E002 vòng khói F01 3 lần). Chồng mốc đã có luật riêng.
                a0, a1 = rz.src_span(by[a])
                b0, b1 = rz.src_span(by[b])
                if a0 < b1 and b0 < a1:
                    continue
                # hai cảnh liền nhau trên dòng thời gian, nối tiếp cùng một cú máy trong nguồn: là cắt nối, không phải lặp
                if order.get(b, -9) - order.get(a, -9) in (1, -1) and (0 <= b0 - a1 < 2.5 or 0 <= a0 - b1 < 2.5):
                    continue
            ha, hb = hashes[a], hashes[b]
            same = by[a]['src'] == by[b]['src']
            t, need = (18, 0.75) if same else (thr, share)  # cùng nguồn: ngưỡng chặt hơn (hoạt hình cùng nền khác nội dung)
            best = 0.0
            for off in range(-len(hb) + 1, len(ha)):
                pairs = [(ha[i], hb[i - off]) for i in range(max(0, off), min(len(ha), len(hb) + off))]
                pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
                if len(pairs) < 3:
                    continue
                m = sum(1 for x, y in pairs if bin(x ^ y).count('1') <= t)
                best = max(best, m / len(pairs) if m >= 3 else 0)
            if best >= need:
                hits.append((a, b, best))
    return hits


# ---------- hai đầu clip ----------
def _stats(clip: Path, ss: float, t: float) -> list[dict]:
    r = subprocess.run(['ffmpeg', '-nostdin', '-ss', f'{max(ss, 0):.3f}', '-t', f'{t:.3f}', '-i', str(clip), '-vf',
                        'scale=480:-2,signalstats,blurdetect=block_width=16:block_height=16,metadata=print:file=-',
                        '-f', 'null', '-'], capture_output=True, text=True)
    fr, cur = [], {}
    for line in r.stdout.splitlines():
        m = re.match(r'frame:\d+\s+pts:\d+\s+pts_time:([\d.]+)', line)
        if m:
            if cur:
                fr.append(cur)
            cur = {'t': ss + float(m.group(1))}
            continue
        m = re.match(r'lavfi\.(signalstats\.YAVG|blur)=([\d.]+)', line)
        if m:
            cur['y' if 'YAVG' in m.group(1) else 'b'] = float(m.group(2))
    if cur:
        fr.append(cur)
    return fr


def edges(clip: Path, edge: float = 0.6) -> list[dict]:
    """Lỗi ở hai đầu clip: [{'end': 'đầu'|'cuối', 'kind', 't', 'shift'}]. shift = số giây nên dời điểm vào (+ ở đầu, - ở cuối).
    Chỉ đọc 0,6 giây đầu, 0,6 giây cuối và 1 giây giữa (mốc độ nét), ở 480p cho nhanh."""
    dur = rz.duration(clip)
    if dur < 2 * edge + 0.5:
        return []
    head, tail, mid = _stats(clip, 0, edge), _stats(clip, dur - edge, edge), _stats(clip, dur / 2 - 0.5, 1.0)
    if not head or not tail or not mid:
        return []
    bl = sorted(f.get('b', 0) for f in mid)[len(mid) // 2]
    out = []
    for end, seg in (('đầu', head), ('cuối', tail)):
        bad_t, kind = None, ''
        for k, f in enumerate(seg):
            y = f.get('y', 128)
            prev = seg[k - 1].get('y', y) if k else y
            why = ('khung gần trắng (cháy phim/mối nối)' if y >= 225 else 'nhảy sáng đột ngột (mối nối phim)' if abs(y - prev) >= 70
                   else 'khung đen' if y <= 12 else 'mờ hẳn so với phần giữa clip (out nét)'
                   if bl > 0 and f.get('b', 0) > max(1.8 * bl, bl + 4) else '')
            if why:
                bad_t, kind = f['t'], why
                if end == 'cuối':
                    break
        if bad_t is not None:
            shift = round(bad_t + 0.1, 2) if end == 'đầu' else -round(dur - bad_t + 0.1, 2)
            out.append({'end': end, 'kind': kind, 't': round(bad_t, 2), 'shift': shift})
    return out
