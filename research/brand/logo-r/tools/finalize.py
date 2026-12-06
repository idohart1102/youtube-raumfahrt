"""Xuất bộ logo chốt từ bản nháp 9router: tách 3 lớp màu (trắng, xanh băng, đỏ), sửa hình theo QC vòng 3, cạnh nét, đủ cỡ.

  PY tools/finalize.py gen/A1c2.png ../../../assets/brand/logo-r/win   [--name raumzeugen-r]
Sửa theo QC vòng 3 (Gemini 4 Neon High): khe hở âm bản quanh chấm vệ tinh (cả bản màu và bản một màu);
chỗ nối trên của quỹ đạo với thân chữ cắt thẳng theo mép phải thân (bỏ mẩu lấn trái).
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WHITE, ICE, RED, NAVY, DEEP = (233, 238, 245), (143, 211, 255), (255, 90, 79), (5, 8, 15), (31, 111, 168)
PAL = np.array([WHITE, ICE, RED], float)
UP = 4


def opening(m, k=5):
    im = Image.fromarray((m * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))) > 0


def fit_x(ys, xs):
    """đường thẳng x = a*y + b, bỏ 10% điểm lệch nhất rồi khớp lại."""
    a, b = np.polyfit(ys, xs, 1)
    r = np.abs(xs - (a * ys + b))
    k = r <= np.quantile(r, 0.9)
    return np.polyfit(ys[k], xs[k], 1)


def rebuild_white(w, stem_r):
    """Dựng lại thân (chữ nhật) và chân chéo (tứ giác) bằng hình học, cạnh thẳng tuyệt đối."""
    H, W = w.shape
    rows = np.where(w[:, :stem_r + 1].sum(1) > 0.6 * w[:, :stem_r + 1].sum(1).max())[0]
    top, bot = rows.min(), rows.max()
    lefts = np.array([np.argmax(w[y, :stem_r + 1]) for y in rows])
    left = int(np.median(lefts))
    # chân: các hàng dưới phần quỹ đạo, điểm trắng bên phải thân
    leg_l, leg_r, ys = [], [], []
    for y in range(top, bot + 1):
        xs = np.nonzero(w[y, stem_r + 3:])[0]
        if len(xs) > 5:
            ys.append(y); leg_l.append(xs.min() + stem_r + 3); leg_r.append(xs.max() + stem_r + 3)
    ys, leg_l, leg_r = map(np.array, (ys, leg_l, leg_r))
    sel = ys > ys.min() + 0.15 * (ys.max() - ys.min())  # bỏ đoạn đầu chân chạm quỹ đạo
    al, bl = fit_x(ys[sel], leg_l[sel])
    ar, br = fit_x(ys[sel], leg_r[sel])
    y0 = ys.min()
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    d.rectangle((left, top, stem_r, bot), fill=255)
    # chân: mép trên kéo lên 10 px cho khuất dưới dải quỹ đạo (không hở khe); mép trái cắt thân tại điểm giao
    yt = y0 - 10
    yc = (stem_r - bl) / al if abs(al) > 1e-6 else bot
    d.polygon([(stem_r, yt), (ar * yt + br, yt), (ar * bot + br, bot), (al * bot + bl, bot), (stem_r, max(yt, min(bot, yc)))], fill=255)
    return np.asarray(im) > 0


def layers(src):
    a = np.asarray(Image.open(src).convert('RGBA')).astype(float)
    al = a[..., 3] > 128
    d = ((a[..., :3][..., None, :] - PAL[None, None]) ** 2).sum(-1)
    lab = np.where(al, d.argmin(-1) + 1, 0)  # 0 trong, 1 trắng, 2 xanh, 3 đỏ
    w, ice, red = [opening(lab == i) for i in (1, 2, 3)]  # bỏ hạt lẻ, viền màu pha
    # thân chữ: cột trắng liên tục bên trái -> mép phải thân
    cols = np.where(w.sum(0) > 0.5 * w.sum(0).max())[0]
    stem_r = cols.max() if len(cols) else None
    rows = np.where(w.any(1))[0]
    if stem_r is not None:
        ice[:, :stem_r + 1] = False  # quỹ đạo không lấn sang trái mép phải thân
        w = rebuild_white(w, stem_r)
    if red.any():
        yy0, xx0 = np.nonzero(red)
        cy, cx = yy0.mean(), xx0.mean()
        r = np.sqrt(red.sum() / np.pi)
        yy, xx = np.mgrid[:red.shape[0], :red.shape[1]]
        dist = np.hypot(yy - cy, xx - cx)
        red = dist <= r  # chấm tròn đều
        gap = dist <= r * 1.38
        ice &= ~gap
        w &= ~gap
    return w, ice, red


def smooth(mask, size):
    """phóng 4 lần, làm mịn, cắt ngưỡng, thu về: cạnh nét không răng cưa."""
    im = Image.fromarray((mask * 255).astype(np.uint8))
    big = im.resize((im.width * UP, im.height * UP), Image.BICUBIC).filter(ImageFilter.GaussianBlur(UP * 2.2))
    big = big.point(lambda v: 255 if v >= 128 else 0)
    return big


def compose(ms, colors, side=2048, margin=0.08):
    bigs = [smooth(m, side) for m in ms]
    union = np.zeros_like(np.asarray(bigs[0]), bool)
    for b in bigs:
        union |= np.asarray(b) > 0
    ys, xs = np.where(union)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    h, w = y1 - y0, x1 - x0
    S = int(max(h, w) / (1 - 2 * margin))
    canvas = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ox, oy = (S - w) // 2, (S - h) // 2
    for b, c in zip(bigs, colors):
        if c is None:
            continue
        layer = Image.new('RGBA', (S, S), c + (255,) if len(c) == 3 else c)
        m = Image.new('L', (S, S), 0)
        m.paste(b.crop((x0, y0, x1, y1)), (ox, oy))
        canvas.paste(layer, (0, 0), m)
    return canvas.resize((side, side), Image.LANCZOS)


def shadowed(im, radius, alpha=0.45):
    a = np.asarray(im)[..., 3]
    sh = Image.fromarray(a).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(radius))
    base = Image.new('RGBA', im.size, NAVY + (0,))
    base.putalpha(sh.point(lambda v: int(v * alpha)))
    base.alpha_composite(im)
    return base


def avatar(color_master, side=800, scale=0.66):
    c = Image.new('RGBA', (side, side), NAVY + (255,))
    lg = color_master.resize((int(side * scale),) * 2, Image.LANCZOS)
    c.alpha_composite(lg, ((side - lg.width) // 2,) * 2)
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--name', default='raumzeugen-r')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    w, ice, red = layers(a.src)
    n = a.name
    color = compose([w, ice, red], [WHITE, ICE, RED])
    color.save(out / f'{n}-master-2048.png')
    compose([w, ice, red], [NAVY, DEEP, RED]).save(out / f'{n}-master-light-bg-2048.png')
    mono = compose([w, ice, red], [WHITE, WHITE, WHITE])
    mono.save(out / f'{n}-mono-white-2048.png')
    compose([w, ice, red], [NAVY, NAVY, NAVY]).save(out / f'{n}-mono-navy-2048.png')
    av = avatar(color)
    av.convert('RGB').save(out / f'{n}-avatar-800.png')
    # watermark YouTube Studio 150x150: trắng một màu, viền tối mờ để đọc được cả trên cảnh sáng
    wm = shadowed(mono.resize((600, 600), Image.LANCZOS), 10, 0.55).resize((150, 150), Image.LANCZOS)
    wm.save(out / f'{n}-watermark-150.png')
    # bug góc video: 256x256 trắng một màu có bóng mềm (Remotion đặt cỡ 72-84 px ở 1080p, opacity ~0.7)
    bug = shadowed(mono.resize((1024, 1024), Image.LANCZOS), 18, 0.5).resize((256, 256), Image.LANCZOS)
    bug.save(out / f'{n}-bug-256.png')
    # 3 lớp rời, cùng khung 2048, để làm ident động trong Remotion (thân chữ, quỹ đạo, vệ tinh)
    for nm, cols in (('layer-letter', [WHITE, None, None]), ('layer-orbit', [None, ICE, None]), ('layer-dot', [None, None, RED])):
        compose([w, ice, red], cols).save(out / f'{n}-{nm}-2048.png')
    for p in sorted(out.glob(f'{n}-*')):
        print(p.name, Image.open(p).size)


if __name__ == '__main__':
    main()
