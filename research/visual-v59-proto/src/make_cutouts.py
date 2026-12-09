"""Cắt nền 2 tàu Gemini từ ảnh NASA (phạm vi công cộng) bằng khóa độ sáng (nền vũ trụ đen), cho sa bàn khung thử 01.
 - Gemini 6A: NASA S65-64040 (15/12/1965, chụp từ Gemini 7, nhìn thẳng mũi tàu)
 - Gemini 7 : NASA S65-63194 (15/12/1965, chụp từ Gemini 6A); cắt bỏ mũi Gemini 6A tiền cảnh bằng đa giác
Ra PNG nền trong, đã cắt sát hộp alpha, kèm bbox alpha (json) để máy kiểm va chạm chữ/vật."""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

src6, src7, out = sys.argv[1], sys.argv[2], sys.argv[3]


def key(im, lo, hi, clip=None, close=7, force=None, core_px=3):
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    m = (lum > lo)
    if clip is not None:
        m &= clip
    if force is not None:
        m |= force
    mi = Image.fromarray((m * 255).astype(np.uint8))
    mi = mi.filter(ImageFilter.MaxFilter(close)).filter(ImageFilter.MinFilter(close))  # đóng lỗ nhỏ
    # lấp lỗ trong: tô từ viền ngoài, phần không tô tới là bên trong vật
    inv = Image.eval(mi, lambda v: 255 - v)
    ff = inv.copy()
    ImageDraw.floodfill(ff, (0, 0), 128)
    holes = np.asarray(ff) == 255
    m = (np.asarray(mi) > 0) | holes
    # bỏ đốm rời: giữ thành phần liên thông lớn nhất (tô loang trên ảnh thu nhỏ)
    mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
    sm = mi.resize((mi.width // 8, mi.height // 8), Image.NEAREST)
    arr = np.asarray(sm).copy()
    best, bestn, lab = None, 0, sm.copy()
    ys, xs = np.nonzero(arr == 255)
    tag = 1
    for y, x in zip(ys, xs):
        if lab.getpixel((int(x), int(y))) != 255:
            continue
        ImageDraw.floodfill(lab, (int(x), int(y)), tag)
        n = int((np.asarray(lab) == tag).sum())
        if n > bestn:
            best, bestn = tag, n
        tag += 1
        if tag >= 255:
            break
    keep = Image.fromarray(((np.asarray(lab) == best) * 255).astype(np.uint8)).resize(mi.size, Image.NEAREST).filter(ImageFilter.MaxFilter(17))
    mi = Image.fromarray(((np.asarray(mi) > 0) & (np.asarray(keep) > 0)).astype(np.uint8) * 255)
    soft = np.asarray(mi.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255
    # lõi vật (co mặt nạ vào core px) đặc hoàn toàn; vành ngoài (quầng nắng, mép) mờ theo độ sáng, không cắt cứng thành viền xám
    core = np.asarray(mi.filter(ImageFilter.MinFilter(core_px)).filter(ImageFilter.GaussianBlur(core_px / 3))).astype(np.float32) / 255
    ramp = np.clip((lum - lo) / max(1, hi - lo), 0, 1) ** 1.4
    alpha = np.maximum(core, ramp) * soft
    rgba = np.dstack([a, alpha * 255]).astype(np.uint8)
    img = Image.fromarray(rgba, 'RGBA')
    bb = img.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    return img.crop(bb)


im6 = Image.open(src6)
W, H = im6.size
c6 = key(im6, 70, 215, core_px=61)
im7 = Image.open(src7)
W7, H7 = im7.size
clip = Image.new('L', (W7, H7), 0)
s = W7 / 800
# vùng giữ: phía trên mép đáy module thích ứng / nắp Gemini 7, trên mũi Gemini 6A tiền cảnh
# đa giác ôm sát Gemini 7 (toạ độ ảnh thu 800 px): mép trên module thích ứng + nắp, mũi R&R, mép đáy trên mũi 6A tiền cảnh
poly = [(50, 241), (215, 249), (318, 274), (400, 304), (492, 369), (600, 371), (652, 393), (662, 428),
        (652, 462), (600, 481), (500, 481), (330, 503), (52, 508)]
ImageDraw.Draw(clip).polygon([(x * s, y * s) for x, y in poly], fill=255)
# mũi R&R (xám tối trên nền đen, khóa sáng không bắt được): giữ nguyên khối theo đa giác
nose = Image.new('L', (W7, H7), 0)
ImageDraw.Draw(nose).polygon([(x * s, y * s) for x, y in [(494, 372), (600, 374), (648, 394), (656, 428), (648, 460), (600, 478), (494, 478)]], fill=255)
c7 = key(im7, 17, 40, clip=np.asarray(clip) > 0, close=15, force=np.asarray(nose) > 0)
c6.save(f'{out}/gemini6a_s65-64040.png')
c7.save(f'{out}/gemini7_s65-63194.png')
print(json.dumps({'gemini6a': c6.size, 'gemini7': c7.size}))
