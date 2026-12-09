"""Máy kiểm va chạm chữ ↔ vật cho khung thử v5.9 (nguyên mẫu của plan_lint.callout_checks đề xuất).
 - Vật = mặt nạ alpha > 32 của lớp PNG nền trong (đặt đúng vị trí/xoay như khung), hoặc với ảnh nền phẳng: mọi điểm KHÔNG phải phông
   (phông xanh đậm/ sàn) rồi lấp lỗ. Ảnh nền phức tạp (ảnh thật): vùng cấm `keepout` khai tay, GPT soi.
 - Hộp chữ = hộp nhãn callout / thẻ Cấp 1-2 / thanh chương (đo theo cỡ chữ Mono 0,6 em + khoảng chữ + đệm), nới 8 px.
 - Đạt khi số điểm vật nằm trong hộp chữ = 0 (dung sai 0,5% diện tích hộp cho quầng sáng mờ alpha thấp), đoạn ngang của đường dẫn
   không chạm vật, và không chữ nào dưới đáy 40 px.
In bảng kết quả; mã thoát 1 nếu có lỗi."""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PUB = sys.argv[1]
W, H = 1920, 1080
MONO = 0.6  # bề rộng ký tự IBM Plex Mono theo em


def text_w(s, size, ls):
    return len(s) * (MONO * size + ls)


def callout_box(c):
    head = text_w(c['text'].upper(), 32, 2.5)
    sub = text_w(c.get('sub', ''), 24, 0.6)
    w = 18 * 2 + max(head, sub) + 3
    h = 32 * 1.1 + (24 * 1.3 + 4 if c.get('sub') else 0) + 20
    x0 = c['lx'] if c['lx'] >= c['ex'] else c['lx'] - w
    return (x0, c['ey'] - h / 2, x0 + w, c['ey'] + h / 2)


def place(mask_img, left, top, width, rot=0):
    m = mask_img.resize((width, round(mask_img.height * width / mask_img.width)), Image.BILINEAR)
    canvas = Image.new('L', (W, H), 0)
    if rot:
        big = Image.new('L', (W, H), 0)
        big.paste(m, (left, top))
        cx, cy = left + m.width / 2, top + m.height / 2
        return big.rotate(rot, center=(cx, cy), resample=Image.BILINEAR)
    canvas.paste(m, (left, top))
    return canvas


def obj_from_backdrop(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    clay = (np.abs(b - r) < 24) & (lum > 150)
    pipe = (b - r > 50) & (lum > 120) & (g > 120)
    m = Image.fromarray(((clay | pipe) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    inv = Image.eval(m, lambda v: 255 - v)
    ImageDraw.floodfill(inv, (0, 0), 128)
    holes = np.asarray(inv) == 255
    return (np.asarray(m) > 0) | holes


def seg_hits(mask, x0, x1, y):
    xs = np.arange(int(min(x0, x1)), int(max(x0, x1)))
    return int(mask[int(y), xs].sum())


def check(name, mask, boxes, segs):
    rows, bad = [], False
    # chữ không chồng chữ: hai hộp bất kỳ phải cách nhau >= 12 px
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            (la, a), (lb, b) = boxes[i], boxes[j]
            gap = max(b[0] - a[2], a[0] - b[2], b[1] - a[3], a[1] - b[3])
            if gap < 12:
                bad = True
                rows.append(f'  {la} ↔ {lb}: hai hộp chữ cách {gap:.0f} px < 12  TRƯỢT')
    for lab, (x0, y0, x1, y1) in boxes:
        low = y1 > H - 40  # đáy chữ thật (chưa nới) không được vào 40 px đáy
        x0, y0, x1, y1 = [int(round(v)) for v in (x0 - 8, y0 - 8, x1 + 8, y1 + 8)]
        sub = mask[max(0, y0):min(H, y1), max(0, x0):min(W, x1)]
        hit = int(sub.sum())
        area = max(1, (x1 - x0) * (y1 - y0))
        ok = hit <= 0.005 * area and not low
        bad |= not ok
        rows.append(f'  {lab:<34} hộp {x0:>4},{y0:>4}-{x1:>4},{y1:>4}  điểm vật trong hộp {hit:>6} ({100 * hit / area:4.1f}%)  {"ĐẠT" if ok else "TRƯỢT"}')
    for lab, (xa, xb, y) in segs:
        hit = seg_hits(mask, xa, xb, y)
        ok = hit == 0
        bad |= not ok
        rows.append(f'  {lab:<34} đoạn ngang y={y} x {xa}-{xb}: điểm vật {hit}  {"ĐẠT" if ok else "TRƯỢT"}')
    print(f'{name}: {"ĐẠT" if not bad else "TRƯỢT"}')
    print('\n'.join(rows))
    return bad


L = json.load(open(sys.argv[2]))
fail = False

# 01: 2 tàu (alpha)
a6 = Image.open(f'{PUB}/proto/gemini6a_s65-64040.png').getchannel('A').point(lambda v: 255 if v > 32 else 0)
a7 = Image.open(f'{PUB}/proto/gemini7_s65-63194.png').getchannel('A').point(lambda v: 255 if v > 32 else 0)
m = (np.asarray(place(a6, **L['g6a'])) > 0) | (np.asarray(place(a7, **L['g7'])) > 0)
fail |= check('01 sa bàn 2 tàu', m, [(f"callout {c['text']}", callout_box(c)) for c in L['f01']] +
             [('ChapterBar (40-70 px)', (64, H - 70, W - 64, H - 40))],
             [(f"đường dẫn ngang {c['text']}", (c['ex'], c['lx'], c['ey'])) for c in L['f01']])

# 02: máy bơm trên nền xưởng (ảnh nền phức tạp → vùng cấm khai tay = hộp bao máy bơm đo trên ảnh)
k = np.zeros((H, W), bool)
for x0, y0, x1, y1 in L['f02_keepout']:
    k[y0:y1, x0:x1] = True
fail |= check('02 thẻ Cấp 2 + thanh', k, [('thẻ Cấp 2 (đáy 104 px, 38 px)', L['f02_card']), ('ChapterBar', (64, H - 70, W - 64, H - 40))], [])

# 03: sơ đồ cắt lớp (phông phẳng → tách vật tự động)
m3 = obj_from_backdrop(f'{PUB}/proto/bg03.jpg')
Image.fromarray((m3 * 255).astype(np.uint8)).save(sys.argv[3])
fail |= check('03 sơ đồ cắt lớp', m3, [(f"callout {c['text']}", callout_box(c)) for c in L['f03']] +
             [('ChapterBar', (64, H - 70, W - 64, H - 40))],
             [(f"đường dẫn ngang {c['text']}", (c['ex'], c['lx'], c['ey'])) for c in L['f03']])

# 04: ảnh thật NASA → vùng cấm khai tay = tên lửa + tháp + bệ (đo trên ảnh)
k = np.zeros((H, W), bool)
for x0, y0, x1, y1 in L['f04_keepout']:
    k[y0:y1, x0:x1] = True
fail |= check('04 thẻ Cấp 1 (trên trái)', k, [('thẻ Cấp 1', L['f04_card'])], [])
sys.exit(1 if fail else 0)
