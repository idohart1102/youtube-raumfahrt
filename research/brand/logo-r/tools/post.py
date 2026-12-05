"""Hậu kỳ máy cho bản nháp logo: cắt sát theo alpha, vuông, lề 8%, làm sạch alpha, đưa màu về bảng màu bộ áo.

  PY tools/post.py gen/A1.png [...]   -> work/<id>.png (1024 vuông)
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

PAL = np.array([[233, 238, 245], [143, 211, 255], [255, 90, 79]], float)  # trắng, xanh băng, đỏ
OUT = Path(__file__).resolve().parent.parent / 'work'


def clean(src, size=1024, margin=0.08, snap=True):
    im = Image.open(src).convert('RGBA')
    a = np.asarray(im).astype(float)
    al = a[..., 3]
    al = np.clip((al - 60) * (255 / 140), 0, 255)  # cạnh nét, bỏ quầng mờ
    a[..., 3] = al
    if snap:  # mỗi điểm về màu gần nhất trong bảng màu
        rgb = a[..., :3]
        d = ((rgb[..., None, :] - PAL[None, None]) ** 2).sum(-1)
        a[..., :3] = PAL[d.argmin(-1)]
    im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    bb = im.getbbox()
    im = im.crop(bb)
    w, h = im.size
    side = int(max(w, h) / (1 - 2 * margin))
    can = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    can.paste(im, ((side - w) // 2, (side - h) // 2))
    return can.resize((size, size), Image.LANCZOS)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for p in sys.argv[1:]:
        clean(p).save(OUT / Path(p).name)
        print(OUT / Path(p).name)
