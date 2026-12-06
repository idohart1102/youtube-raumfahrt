#!/usr/bin/env python3
"""Dựng 2 thumbnail MẪU cho đề xuất thumbnail CTR (research, không phải bản giao kho).

Theo luật ĐỀ XUẤT ở research/thumbnail-ctr-proposal.md (chưa phải luật kênh):
- chữ ≤ 5 từ, có từ khóa chủ đề (Atombombe/Atomblitz), không ô ngày giờ Mono, không logo;
- chủ thể nhận ra trong 1 giây (tên lửa phóng / cầu lửa trên trời đen);
- màu theo bộ áo raumzeugen: trắng #e9eef5, xanh băng #8fd3ff, đỏ #ff5a4f (nguy hiểm);
- nền trải toàn khung, lớp tối chuyển mượt, không mép cứng (luật v5.1 mục 3.1);
- góc dưới phải để trống cho nhãn thời lượng.

Chạy: <python có Pillow> render_mau.py   (ra mau-1-*.jpg, mau-2-*.jpg và tờ kiểm *-check.jpg)
Font: Barlow Condensed ExtraBold (OFL), lấy từ cache/fonts của dự án hoặc tải từ google/fonts.
"""
import sys, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
W, H = 1280, 720
BG = (5, 8, 15)
C = {"white": (233, 238, 245), "ice": (143, 211, 255), "red": (255, 90, 79)}
FONT = HERE / "src" / "BarlowCondensed-ExtraBold.ttf"


def font(size):
    if not FONT.exists():
        urllib.request.urlretrieve(
            "https://github.com/google/fonts/raw/main/ofl/barlowcondensed/BarlowCondensed-ExtraBold.ttf", FONT)
    return ImageFont.truetype(str(FONT), size)


def smooth(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def hscrim(im, side, solid, fade, alpha):
    """Lớp tối ngang, đặc tới `solid` rồi chuyển mượt trong `fade` (tỉ lệ chiều ngang), từ cạnh `side`."""
    g = Image.new("L", (W, H), 0); d = ImageDraw.Draw(g)
    for x in range(W):
        u = x / W if side == "left" else 1 - x / W
        d.line([(x, 0), (x, H)], fill=int(alpha * (1 - smooth((u - solid) / fade))))
    return Image.composite(Image.new("RGB", (W, H), BG), im, g)


def cover(im, focus=(0.5, 0.5)):
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r) + 1, round(im.height * r) + 1), Image.LANCZOS)
    x = int((im.width - W) * focus[0]); y = int((im.height - H) * focus[1])
    return im.crop((x, y, x + W, y + H))


def text_block(im, lines, x, y_center, align="left", gap=6):
    d = ImageDraw.Draw(im)
    boxes = []
    for t, size, col in lines:
        f = font(size); b = d.textbbox((0, 0), t, font=f); boxes.append((t, f, col, b))
    total = sum(b[3] - b[1] for *_, b in boxes) + gap * (len(boxes) - 1)
    y = y_center - total / 2
    for t, f, col, b in boxes:
        w = b[2] - b[0]; xx = x if align == "left" else (x - w if align == "right" else x - w / 2)
        # bóng mờ nhẹ cho dễ đọc trên ảnh (không viền cứng)
        sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).text((xx - b[0] + 4, y - b[1] + 6), t, font=f, fill=200)
        sh = sh.filter(ImageFilter.GaussianBlur(9))
        im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
        d = ImageDraw.Draw(im)
        d.text((xx - b[0], y - b[1]), t, font=f, fill=C[col])
        y += (b[3] - b[1]) + gap
    return im


def check_sheet(im, out):
    small = im.resize((168, 94), Image.LANCZOS)
    sheet = Image.new("RGB", (W + 40 + 168 * 2 + 20, H), (30, 30, 30))
    sheet.paste(im, (0, 0))
    sheet.paste(small.resize((168, 94)), (W + 20, 20))
    sheet.paste(ImageOps.grayscale(small).convert("RGB"), (W + 20 + 168 + 20, 20))
    sheet.save(out, quality=88)


def mau1(variant):
    """Mẫu 1: Thor phóng ban đêm ở đảo Johnston 1962 (F02 giây 1356, USAF „Participation in Operation Dominic“,
    Public Domain). Ảnh 4:3 có viền đen hai bên: cắt vùng có hình.
    a/b (lượt 1, vidIQ 53/55 "quá nhiều khoảng trống"): tiền cảnh lệch phải, nền trái tối đặc -> bỏ.
    c: phóng ảnh tràn khung, lùi khung sang trái để tên lửa ở khoảng x 800; lửa khói lấp đầy khung; lớp tối
       chỉ vừa đủ sau chữ (không mảng đen trống)."""
    src = Image.open(HERE / "src" / "F02_1356.png").convert("RGB").crop((42, 0, 638, 442))
    src = ImageEnhance.Contrast(src).enhance(1.12)
    src = ImageEnhance.Color(src).enhance(1.08)
    if variant in ("a", "b"):
        bg = cover(src, (0.5, 0.45)).filter(ImageFilter.GaussianBlur(22))
        bg = ImageEnhance.Brightness(bg).enhance(0.55)
        fg = src.resize((round(src.width * H / src.height), H), Image.LANCZOS)
        fg = fg.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        x0 = W - fg.width + 60
        m = Image.new("L", fg.size, 255); dm = ImageDraw.Draw(m)
        for x in range(320):
            dm.line([(x, 0), (x, H)], fill=int(255 * smooth(x / 320)))
        bg.paste(fg, (x0, 0), m)
        im = hscrim(bg, "left", 0.30, 0.30, 235)
    elif variant == "d":
        # d: khung rộng hơn (F02 giây 1354): tên lửa giữa khung, lửa khói hai bên lấp đầy; chữ 125 px bên trái
        src = Image.open(HERE / "src" / "F02_1354.png").convert("RGB").crop((42, 0, 638, 442))
        src = ImageEnhance.Contrast(src).enhance(1.12)
        src = ImageEnhance.Color(src).enhance(1.08)
        im = cover(src, (0.5, 0.30))
        im = im.filter(ImageFilter.UnsharpMask(radius=3, percent=70, threshold=2))
        im = hscrim(im, "left", 0.12, 0.36, 170)
    else:
        k = 1500 / src.width
        big = src.resize((1500, round(src.height * k)), Image.LANCZOS)
        big = big.filter(ImageFilter.UnsharpMask(radius=3, percent=70, threshold=2))
        y0 = int((big.height - H) * 0.30)
        im = big.crop((0, y0, W, y0 + H))
        im = hscrim(im, "left", 0.16, 0.40, 175)
    if variant == "a":
        lines = [("ATOMBOMBE", 150, "red"), ("400 KM HOCH", 150, "white")]
    elif variant == "b":
        lines = [("ATOMBOMBE", 150, "white"), ("400 KM HOCH", 150, "ice")]
    elif variant == "c":
        lines = [("ATOMBOMBE", 165, "white"), ("400 KM HOCH", 165, "ice")]
    else:
        # QC vòng 1: chữ H cuối chạm thân tên lửa -> chữ 118 px, lề 40; xóa chấm bụi phim ở khoảng (828, 388)
        lines = [("ATOMBOMBE", 118, "white"), ("400 KM HOCH", 118, "ice")]
        cx, cy, r = 827, 390, 9   # vá chấm bụi bằng màu trung bình vành ngoài, mặt nạ tròn mềm
        ring = [im.getpixel((cx + dx, cy + dy)) for dx in range(-16, 17, 4) for dy in range(-16, 17, 4) if dx * dx + dy * dy > 144]
        avg = tuple(sum(c[i] for c in ring) // len(ring) for i in range(3))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        im = Image.composite(Image.new("RGB", (W, H), avg), im, m.filter(ImageFilter.GaussianBlur(3)))
        return text_block(im, lines, 40, 300)
    return text_block(im, lines, 48, 300)


def mau2(variant):
    """Mẫu 2 (thay bản cầu lửa sau QC vòng 1): Trái Đất và vành đai bức xạ, hình minh họa của NASA Goddard
    (F11 „Van Allen Probes Human-Made Bubble“ 2017, giây 44, Public Domain). Hình rõ là minh họa, không giả ảnh chụp.
    Chữ nói hệ quả có trong kịch bản: „Die Bombe hat einen künstlichen Strahlungsgürtel geschaffen.“
    Bản cầu lửa cũ (F01 giây 1265, chữ „ATOMBLITZ / IM ALL“) bị loại: không xác định được vụ nổ nào (vệt khói tên lửa
    sát cầu lửa gợi ý vụ nổ thấp như Bluegill/Kingfish), nên chữ „IM ALL“ có thể sai; chủ thể trông như Mặt Trăng."""
    src = Image.open(HERE / "src" / "F11_44.png").convert("RGB")
    k = 1.12
    big = src.resize((round(W * k), round(H * k)), Image.LANCZOS)
    x0 = (big.width - W) // 2
    im = Image.new("RGB", (W, H), (0, 0, 0))
    # đẩy hình xuống 95 px để chừa trời sao phía trên cho chữ; phần trên cùng là nền đen sao của chính khung
    im.paste(big.crop((x0, 0, x0 + W, H - 95 + (big.height - H) // 2)), (0, 95 - (big.height - H) // 2))
    g = Image.new("L", (W, H), 0); dg = ImageDraw.Draw(g)
    for y in range(H):  # lớp tối từ trên xuống, chuyển mượt (không mép cứng)
        dg.line([(0, y), (W, y)], fill=int(200 * (1 - smooth((y - 150) / 170))))
    im = Image.composite(Image.new("RGB", (W, H), BG), im, g)
    lines = [("ATOMBOMBE", 130, "white"), ("STRAHLUNG UM DIE ERDE", 112, "ice")]
    return text_block(im, lines, W // 2, 140, align="center")


if __name__ == "__main__":
    for name, fn, v in [("mau-1a-atombombe-400km", mau1, "a"), ("mau-1b-atombombe-400km", mau1, "b"), ("mau-1c-atombombe-400km", mau1, "c"), ("mau-1d-atombombe-400km", mau1, "d"),
                        ("mau-2c-atombombe-strahlung", mau2, "c")]:
        im = fn(v)
        out = HERE / f"{name}.jpg"
        im.save(out, quality=90)
        check_sheet(im, HERE / f"{name}-check.jpg")
        print(out, out.stat().st_size // 1024, "KB")
