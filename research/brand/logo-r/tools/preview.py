"""Ảnh xem trước bộ logo: nền tối/sáng, avatar tròn 98 px (và phóng to 4x để nhìn), watermark 150 px,
đặt thử bug góc phải trên 2 khung hình thật của E001 (1920x1080, cỡ thật như component LogoBug mặc định).

  PY tools/preview.py <thư mục bộ file> <tên> <frame1.jpg> <frame2.jpg> <out.png> [--title "..."]
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

NAVY, LIGHT = (5, 8, 15), (233, 238, 245)
d, n, f1, f2, out = sys.argv[1:6]
title = sys.argv[sys.argv.index('--title') + 1] if '--title' in sys.argv else n
D = Path(d)
L = lambda s: Image.open(D / f'{n}-{s}.png').convert('RGBA')
F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 30)
FB = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 44)
W = 1920
canvas = Image.new('RGB', (W, 2390), (24, 26, 30))
dr = ImageDraw.Draw(canvas)
dr.text((40, 28), title, font=FB, fill=(255, 255, 255))


def cell(x, y, w, h, bg, im, label, s=None):
    c = Image.new('RGBA', (w, h), bg + (255,))
    s = s or int(min(w, h) * 0.8)
    c.alpha_composite(im.resize((s, s), Image.LANCZOS), ((w - s) // 2, (h - s) // 2))
    canvas.paste(c.convert('RGB'), (x, y))
    dr.text((x + 8, y + h + 6), label, font=F, fill=(200, 200, 200))


def circ(im, bg):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).ellipse((0, 0, im.width - 1, im.height - 1), fill=255)
    c = Image.new('RGBA', im.size, (0, 0, 0, 0))
    c.paste(im, (0, 0), m)
    return c


y = 100
cell(40, y, 600, 600, NAVY, L('master-2048'), 'Master trên nền tối')
cell(660, y, 600, 600, LIGHT, L('master-light-bg-2048'), 'Bản nền sáng')
cell(1280, y, 600, 600, (60, 66, 76), L('mono-white-2048'), 'Trắng một màu')
y = 760
av = Image.open(D / f'{n}-avatar-800.png').convert('RGBA')
a98 = circ(av.resize((98, 98), Image.LANCZOS), NAVY)
big = circ(av.resize((392, 392), Image.LANCZOS), NAVY)
for i, bg in enumerate([(255, 255, 255), (15, 15, 15)]):  # giao diện YouTube sáng/tối
    c = Image.new('RGBA', (300, 392), bg + (255,))
    c.alpha_composite(a98, (101, 147))
    canvas.paste(c.convert('RGB'), (40 + i * 320, y))
    dr.text((48 + i * 320, y + 398), f'Avatar 98 ({"sáng" if i == 0 else "tối"})', font=F, fill=(200, 200, 200))
canvas.paste(big.convert('RGB'), (700, y), big)
dr.text((700, y + 398), 'Avatar 800 (thu nhỏ)', font=F, fill=(200, 200, 200))
wm = Image.open(D / f'{n}-watermark-150.png').convert('RGBA')
for i, bg in enumerate([(30, 40, 55), (205, 208, 212)]):
    c = Image.new('RGBA', (330, 392), bg + (255,))
    c.alpha_composite(wm, (90, 121))
    canvas.paste(c.convert('RGB'), (1140 + i * 370, y))
    dr.text((1140 + i * 370, y + 398), f'Watermark 150 ({"cảnh tối" if i == 0 else "cảnh sáng"})', font=F, fill=(200, 200, 200))
y = 1220
bug = Image.open(D / f'{n}-bug-256.png').convert('RGBA').resize((88, 88), Image.LANCZOS)
bug.putalpha(bug.getchannel('A').point(lambda v: int(v * 0.72)))
for i, f in enumerate([f1, f2]):
    fr = Image.open(f).convert('RGBA').resize((1920, 1080))
    fr.alpha_composite(bug, (1920 - 52 - 88, 44))
    canvas.paste(fr.resize((920, 518), Image.LANCZOS).convert('RGB'), (40 + i * 960, y))
    dr.text((48 + i * 960, y + 524), 'E001, logo góc phải trên (88 px, 72%)', font=F, fill=(200, 200, 200))
y = 1800
for i, f in enumerate([f1, f2]):  # phóng to góc để nhìn cỡ thật
    fr = Image.open(f).convert('RGBA').resize((1920, 1080))
    fr.alpha_composite(bug, (1920 - 52 - 88, 44))
    crop = fr.crop((1920 - 460, 0, 1920, 260)).resize((920, 520), Image.NEAREST)
    canvas.paste(crop.convert('RGB'), (40 + i * 960, y))
    dr.text((48 + i * 960, y + 526), 'Phóng 2x góc phải trên (cỡ thật ở 1080p)', font=F, fill=(200, 200, 200))
canvas.save(out)
print(out, canvas.size)
