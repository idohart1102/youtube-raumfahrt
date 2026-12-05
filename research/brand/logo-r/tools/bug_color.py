"""Bug góc video bản 3 màu (R trắng, quỹ đạo xanh băng, vệ tinh đỏ) có bóng mềm xanh đêm, từ master 2048.
Sếp chốt 2026-12-06: video từ E002 dùng bản 3 màu, không dùng bản trắng một màu.

  PY research/brand/logo-r/tools/bug_color.py   → assets/brand/logo-r/raumzeugen-r-bug-color-256.png (+ bản 512)
"""
from pathlib import Path
from PIL import Image
from finalize import shadowed

D = Path(__file__).resolve().parents[4] / 'assets' / 'brand' / 'logo-r'
m = Image.open(D / 'raumzeugen-r-master-2048.png').convert('RGBA')
big = shadowed(m.resize((1024, 1024), Image.LANCZOS), 18, 0.55)
for s in (256, 512):
    big.resize((s, s), Image.LANCZOS).save(D / f'raumzeugen-r-bug-color-{s}.png')
    print(D / f'raumzeugen-r-bug-color-{s}.png')
