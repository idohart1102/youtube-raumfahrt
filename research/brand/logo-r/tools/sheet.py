"""Ảnh ghép chấm logo: mỗi hàng một bản; cột: lớn trên nền tối, lớn trên nền sáng, avatar tròn 98 px (tối/sáng),
watermark 150 px trắng một màu trên khung hình tối và sáng.

  PY tools/sheet.py out.png work/A1.png work/B1.png ...
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np

DARK, LIGHT = (5, 8, 15), (233, 238, 245)
FONT = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 28)


def mono(im, rgb=(255, 255, 255)):
    a = np.asarray(im).copy()
    a[..., :3] = rgb
    return Image.fromarray(a, 'RGBA')


def on_light(im):
    """Bản cho nền sáng: phần trắng đổi sang xanh đêm #05080f, xanh băng đổi sang xanh đậm #1f6fa8."""
    a = np.asarray(im).copy()
    rgb = a[..., :3].astype(int)
    white = (rgb[..., 0] > 200) & (rgb[..., 2] > 200) & (rgb[..., 0] > rgb[..., 1] - 30) & (abs(rgb[..., 0] - rgb[..., 2]) < 40)
    ice = (rgb[..., 2] > 200) & (rgb[..., 0] < 190)
    a[white, :3] = (5, 8, 15)
    a[ice, :3] = (31, 111, 168)
    return Image.fromarray(a, 'RGBA')


def avatar(im, bg, d=98):
    s = d * 4
    c = Image.new('RGBA', (s, s), bg + (255,))
    lg = im.resize((int(s * 0.78),) * 2, Image.LANCZOS)
    c.alpha_composite(lg, ((s - lg.width) // 2,) * 2)
    m = Image.new('L', (s, s), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255)
    c.putalpha(m)
    return c.resize((d, d), Image.LANCZOS)


def row(p):
    im = Image.open(p).convert('RGBA')
    H = 300
    cells = []
    for bg in (DARK, LIGHT):
        c = Image.new('RGBA', (H, H), bg + (255,))
        c.alpha_composite((im if bg == DARK else on_light(im)).resize((H - 20, H - 20), Image.LANCZOS), (10, 10))
        cells.append(c)
    for bg in (DARK, LIGHT):
        c = Image.new('RGBA', (H // 2, H), (128, 128, 128, 255))
        c.alpha_composite(avatar(im if bg == DARK else on_light(im), bg), (26, 101))
        cells.append(c)
    for bg in ((30, 40, 55), (190, 195, 200)):  # khung hình giả tối/sáng
        c = Image.new('RGBA', (H, H), bg + (255,))
        c.alpha_composite(mono(im.resize((150, 150), Image.LANCZOS)), (75, 75))
        cells.append(c)
    W = sum(x.width for x in cells) + 220
    r = Image.new('RGBA', (W, H), (60, 60, 60, 255))
    ImageDraw.Draw(r).text((20, H // 2 - 14), Path(p).stem, font=FONT, fill=(255, 255, 255))
    x = 220
    for c in cells:
        r.alpha_composite(c, (x, 0))
        x += c.width
    return r


if __name__ == '__main__':
    rows = [row(p) for p in sys.argv[2:]]
    out = Image.new('RGB', (rows[0].width, sum(r.height + 6 for r in rows)), (20, 20, 20))
    y = 0
    for r in rows:
        out.paste(r, (0, y))
        y += r.height + 6
    out.save(sys.argv[1])
    print(sys.argv[1], out.size)
