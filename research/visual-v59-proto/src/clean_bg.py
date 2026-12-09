"""Làm nền sạch cho 4 khung thử v5.9 (chỉ dùng cho prototype, không vào core/).
Gỡ chữ/nét chú thích cũ đã in cháy trong ảnh chụp màn hình E006 bằng nội suy khuếch tán (PIL + numpy), đưa về 1920x1080.
Chạy: <venv>/bin/python clean_bg.py <thư mục ảnh Sếp gửi> <ảnh NASA S65-59967> <thư mục ra>"""
import sys
import numpy as np
from PIL import Image, ImageFilter

UP, NASA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]


def inpaint(img, mask, iters=400):
    """Khuếch tán Laplace đa tầng: điền vùng mask từ viền vào."""
    a = img.astype(np.float32)
    m = mask.astype(bool)

    def solve(a, m, it):
        a = a.copy()
        # khởi tạo bằng trung bình viền
        a[m] = a[~m].mean(axis=0)
        for _ in range(it):
            p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
            avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
            a[m] = avg[m]
        return a

    # tầng thô để có màu khởi đầu đúng, rồi tầng mịn
    h, w = m.shape
    small = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((w // 4, h // 4), Image.BILINEAR)
    sm = Image.fromarray((m * 255).astype(np.uint8)).resize((w // 4, h // 4), Image.BILINEAR)
    sa = solve(np.asarray(small).astype(np.float32), np.asarray(sm) > 0, iters)
    up = np.asarray(Image.fromarray(np.clip(sa, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32)
    a[m] = up[m]
    for _ in range(iters):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
        avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
        a[m] = avg[m]
    return a


def grow(mask, r):
    im = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))
    return np.asarray(im) > 0


def add_noise(a, mask, sigma, seed=1):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, sigma, a.shape[:2])[..., None]
    a = a.copy()
    a[mask] = (a + n)[mask]
    return a


def patch(a, mask, dx=0, dy=0):
    """Ghép vá: lấy điểm ảnh lệch (dx, dy) để giữ kết cấu và mép (thay vì làm nhòe như khuếch tán)."""
    a = a.copy()
    ys, xs = np.nonzero(mask)
    sy = np.clip(ys + dy, 0, a.shape[0] - 1)
    sx = np.clip(xs + dx, 0, a.shape[1] - 1)
    a[ys, xs] = a[sy, sx]
    return a


def feather(orig, new, mask, r=2):
    """Trộn mép vùng vá cho khỏi lộ đường nối."""
    k = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)[..., None] / 255
    return orig * (1 - k) + new * k


def blueish(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (b > 150) & (b - r > 55)


def box(shape, x0, y0, x1, y1):
    m = np.zeros(shape[:2], bool)
    m[y0:y1, x0:x1] = True
    return m


def finish(a, name, top=0, bottom=None):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    w, h = im.size
    bottom = bottom or h
    im = im.crop((0, top, w, bottom))
    im = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    im.save(f'{OUT}/{name}', quality=95)
    print(name, im.size)


# --- Ảnh 1: hai tàu Gemini. Gỡ GEMINI 6 / NEUES ZIEL, vạch nối trắng, ngày ở mép dưới; nối thêm 13 px đáy cho đủ 16:9
a = np.asarray(Image.open(f'{UP}/uploaded_media_0_1796758212521.jpg').convert('RGB')).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
txt = (b > 95) & (b - r > 25) & (box(a.shape, 280, 522, 472, 562) | box(a.shape, 748, 522, 1122, 562))
line = box(a.shape, 500, 366, 792, 381) & (a.mean(axis=2) > 90)
dates = box(a.shape, 20, 697, 175, 708) | box(a.shape, 1120, 697, 1275, 708)
logo = box(a.shape, 1200, 18, 1272, 84)
m = grow(txt | line, 3) | dates | logo
a = inpaint(a, m, 500)
# 1282x708 -> 16:9 giữ đủ chiều cao: cắt 23 px mép trái (nền tối), không kéo dài đáy
a = a[:, 23:]
finish(a, 'bg01_gemini.jpg')

# --- Ảnh 2: máy bơm trong xưởng. Gỡ thẻ ngày + thanh chương ở đáy; bỏ dải đen đầu ảnh
a = np.asarray(Image.open(f'{UP}/uploaded_media_1_1796758212521.jpg').convert('RGB')).astype(np.float32)
m = box(a.shape, 18, 668, 500, 706) | box(a.shape, 20, 712, 1275, 735)
logo = box(a.shape, 1208, 28, 1272, 98)
a = inpaint(a, grow(m, 3) | logo, 600)
a = add_noise(a, grow(m, 3), 2.5)
# 1289x743 -> 16:9 = 1289x725; cắt 6 px trên (dải đen), 12 px dưới
finish(a, 'bg02_pump.jpg', top=6, bottom=731)

# --- Ảnh 3: sơ đồ cắt lớp. Gỡ GASGENERATOR, vòng nét đứt (tâm ~390,232, r ~78), vạch xanh tới tua-bin, cung xanh ở tua-bin phải,
# thanh chương đáy, logo cũ. Giữ hai ống xanh (y > 440). Nội suy có hướng để giữ mép vỏ:
#  - chữ: nội suy dọc từng cột (nền xanh đậm chuyển dọc, ống đứng giữ nguyên bóng ngang);
#  - vòng nét đứt: nội suy theo cung (lấy điểm ở khe giữa hai nét, cùng bán kính);
#  - vạch xanh thẳng: nội suy vuông góc với vạch.
a = np.asarray(Image.open(f'{UP}/uploaded_media_2_1796758212521.jpg').convert('RGB')).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
H, W = a.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
blue = (b > 95) & (b - r > 30)

# 1) chữ: cột x 280..505, hàng 106..144
y0, y1 = 106, 145
for x in range(280, 506):
    col = blue[y0:y1, x]
    if not col.any():
        continue
    ys = np.nonzero(col)[0]
    lo, hi = y0 + max(0, ys.min() - 4), y0 + min(y1 - y0 - 1, ys.max() + 4)
    lo, hi = max(y0 - 2, lo), min(y1 + 2, hi)
    top, bot = a[lo - 1, x].copy(), a[hi + 1, x].copy()
    for y in range(lo, hi + 1):
        t = (y - lo + 1) / (hi - lo + 2)
        a[y, x] = top * (1 - t) + bot * t

# 2) vòng nét đứt
cx, cy = 390.0, 232.0
rr = np.hypot(xx - cx, yy - cy)
th = np.degrees(np.arctan2(yy - cy, xx - cx)) % 360
ringm = grow(blue & (rr > 70) & (rr < 87) & box(a.shape, 290, 140, 480, 320), 2)
src = a.copy()
ys, xs = np.nonzero(ringm)
for y, x in zip(ys, xs):
    rho, t0 = rr[y, x], th[y, x]
    got = []
    for sgn in (-1, 1):
        for k in range(1, 40):
            t = np.radians(t0 + sgn * k * 0.7)
            sx, sy = int(round(cx + rho * np.cos(t))), int(round(cy + rho * np.sin(t)))
            if 0 <= sx < W and 0 <= sy < H and not ringm[sy, sx]:
                got.append((k, src[sy, sx]))
                break
    if len(got) == 2:
        (k1, c1), (k2, c2) = got
        a[y, x] = (c1 * k2 + c2 * k1) / (k1 + k2)
    elif got:
        a[y, x] = got[0][1]

# 3) vạch xanh từ vòng tới tua-bin và cung nhỏ ở tua-bin phải: nội suy vuông góc (đi dọc hướng y)
for (bx0, by0, bx1, by1) in [(440, 228, 615, 315), (660, 325, 765, 372)]:
    reg = box(a.shape, bx0, by0, bx1, by1)
    lm = grow(blue & reg & ~ringm & (yy < 440), 2)
    src = a.copy()
    for x in range(bx0, bx1):
        colm = lm[:, x]
        ys = np.nonzero(colm)[0]
        if not len(ys):
            continue
        # các đoạn liền
        segs = np.split(ys, np.nonzero(np.diff(ys) > 1)[0] + 1)
        for sg in segs:
            lo, hi = sg.min(), sg.max()
            top, bot = src[lo - 1, x], src[hi + 1, x]
            for y in range(lo, hi + 1):
                t = (y - lo + 1) / (hi - lo + 2)
                a[y, x] = top * (1 - t) + bot * t

bar = box(a.shape, 0, 708, 1281, 734)
logo = box(a.shape, 1200, 24, 1270, 94)
a = inpaint(a, bar | logo, 600)
finish(a, 'bg03_cutaway.jpg', top=0, bottom=721)

# --- Ảnh 4: NASA S65-59967 (PD), 12/12/1965 bệ 19 sau tắt máy. Cắt 16:9 giữ trời trên trái cho thẻ Cấp 1.
im = Image.open(NASA).convert('RGB')
w, h = im.size  # 3000x1940
ch = int(w * 9 / 16)
im = im.crop((0, h - ch - 120, w, h - 120)).resize((1920, 1080), Image.LANCZOS)
im.save(f'{OUT}/bg04_s65-59967.jpg', quality=95)
print('bg04', im.size)
