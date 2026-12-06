"""Lớp chặn 2: ảnh ghép từng cảnh trước khi render, kèm câu lời và năm của sự kiện (bộ máy bản 4, bước 4c).

  .venv/bin/python core/scripts/contact_sheet.py E001              # dựng qa/sheet/page_NN.jpg + manifest.json
  .venv/bin/python core/scripts/contact_sheet.py E001 --only s012,s013   # chỉ dựng lại các cảnh đã sửa
Mỗi hàng một cảnh: id, chương, mốc, loại, nguồn (năm, tên), nhãn khai báo, năm của sự kiện trong lời, lời đang đọc,
và 3-4 khung lấy mỗi 1-3 giây (đầu, giữa, cuối). Khung cuối hàng trên và khung đầu hàng dưới cho thấy điểm cắt.
Tập có logo (logo.on: từ E002, status.yaml logo không false): mọi ô ảnh ghép có logo R vẽ đúng như LogoBug lúc render
(ảnh, cỡ, lề, độ đậm của bộ áo trong skins.ts, tỉ lệ theo cỡ ô); cảnh minh họa chụp bằng bộ mẫu dựng nên đã có sẵn (sổ lỗi 70).
Người phán là GPT 6.2 sol (gpt_review.py sheet). Duyệt ghi vào qa/sheet_ok.json kèm h0 (băm nội dung cảnh);
cảnh đổi nội dung thì mất duyệt. Người dựng không tự ghi duyệt; ngoại lệ chỉ Opus ghi ở qa/asset_override.md.
--stale chỉ lấy cảnh chưa duyệt ở bản hiện tại, trừ cảnh có ngoại lệ còn hiệu lực (h0 khớp). Id cảnh ổn định giữa các lần
dựng lại kế hoạch (scene_ids.py, timeline.py): cảnh không đổi giữ id và h0, nên chỉ cảnh mới/đổi vào trang soi (sổ lỗi 74, 75).
"""
import argparse
import re
import subprocess
import tempfile
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import rz

ROWS = 6
TW, TH = 336, 189
LEFT = 560
FONT = rz.CORE / 'remotion' / 'public' / 'fonts' / 'IBMPlexMono-Regular.ttf'
FONTB = rz.CORE / 'remotion' / 'public' / 'fonts' / 'IBMPlexMono-Bold.ttf'


def scene_h0(ep, s, ctx):
    pub = ep / 'build' / 'public'
    files = ([s.get('src')] + [i['src'] for i in (s.get('sabaan') or {}).get('items', [])]
             + [l['src'] for l in (s.get('illus') or {}).get('layers', []) + (s.get('illus') or {}).get('under', [])])
    shas = []
    for f in filter(None, files):
        meta = pub / (str(f)[:-4] + '.json')
        shas.append(rz.load_json(meta, {}).get('hash') if str(f).startswith('clips/') else rz.file_sha(pub / f))
    cut = next(({k: c.get(k) for k in ('src', 'in', 'dur', 'speed')} for c in rz.load_json(ep / 'build' / 'cuts.json', [])
                if c['id'] == s['id']), None)  # mốc cắt clip nằm ở cuts.json, không ở episode.json
    import render  # noqa: PLC0415
    f0 = round(s['start'] * render.FPS)
    nf = round(s['end'] * render.FPS) - f0
    if cut:
        cut = {**cut, 'dur': round(cut['dur'] * render.FPS)}  # độ dài theo số khung, không theo giây làm tròn
    return rz.sha(render.rel({k: v for k, v in s.items() if k not in ('start', 'end')}, f0), nf, shas,
                  ctx.get('year'), ctx.get('line'), cut)


def overrides(ep) -> dict:
    """Dòng ngoại lệ ảnh ghép của Opus ở qa/asset_override.md: {id cảnh: {h0, ...}} (bảng | cảnh | h0 | lý do |)."""
    f = ep / 'qa' / 'asset_override.md'
    out = {}
    if f.exists():
        for sid, h in re.findall(r'^\|\s*([A-Za-z_]\w*)\s*\|\s*([0-9a-f]{6,})\s*\|', f.read_text(encoding='utf-8'), re.M):
            out.setdefault(sid, set()).add(h)
    return out


def overridden(ep, cur: dict) -> set:
    """Cảnh có ngoại lệ CÒN hiệu lực: h0 trong dòng ngoại lệ khớp h0 hiện tại (cur: {id: h0}). Cảnh này không vào --stale,
    không gửi GPT chấm lại, không cộng lượt trượt (sổ lỗi 75: E003 p046 bị đếm lượt 5). Cảnh đổi nội dung thì ngoại lệ hết hiệu lực."""
    ov = overrides(ep)
    return {i for i, h in cur.items() if h and h in ov.get(i, ())}


def illus_stills(ep, scenes, times_of):
    """Chụp khung cảnh minh họa bằng chính bộ mẫu dựng (render_chunks.mjs, chế độ stills), để ảnh ghép giống bản render."""
    import json  # noqa: PLC0415
    import render  # noqa: PLC0415
    out = {}
    stills = []
    td = Path(tempfile.mkdtemp(prefix='illus_'))
    for s in scenes:
        for k, t in enumerate(times_of(s)):
            p = td / f"{s['id']}_{k}.jpg"
            stills.append({'frame': round((s['start'] + t) * render.FPS), 'out': str(p)})
            out.setdefault(s['id'], []).append(p)
    if not stills:
        return out
    job = td / 'job.json'
    job.write_text(json.dumps({'comp': 'Episode', 'stills': stills, 'publicDir': str(ep / 'build' / 'public'),
                               'propsFile': str(ep / 'build' / 'episode.json'), 'opts': {'scale': 0.5}}), encoding='utf-8')
    with rz.heavy_slot('chup-minh-hoa', rz.code_of(ep)):  # luồng v4 (V12)
        subprocess.run(['node', str(rz.CORE / 'remotion' / 'render_chunks.mjs'), str(job)], cwd=rz.CORE / 'remotion', check=False)
    return out


def burn_caption(im, text):
    """Vẽ chú thích thời điểm lên khung như bản render (góc dưới trái), để người soi thấy đúng chữ trên hình."""
    if not text:
        return im
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(str(FONTB), 12)
    w = d.textlength(text, font=f)
    d.rectangle((6, TH - 24, 14 + w, TH - 6), fill=(5, 8, 15))
    d.text((10, TH - 22), text, font=f, fill=(233, 238, 245))
    return im


RENDER_W = 1920  # khung gốc của bản render; ô ảnh ghép thu nhỏ theo tỉ lệ TW / RENDER_W
LOGO_DEFAULT = {'src': 'brand/raumzeugen-r-bug-color-256.png', 'size': 88, 'right': 52, 'top': 44, 'opacity': 0.8}


def skin_logo(name='raumzeugen'):
    """Ô logo của bộ áo trong skins.ts (cùng nguồn với LogoBug). Bộ áo không có ô logo: None. Không đọc được bộ áo: mặc định."""
    ts = (rz.CORE / 'remotion' / 'src' / 'skins.ts').read_text(encoding='utf-8')
    blk = re.search(rf"\n  {re.escape(name)}: \{{(.*?)\n  \}},", ts, re.S)
    if not blk:
        return dict(LOGO_DEFAULT)
    m = re.search(r"\n    logo: \{(.*?)\}", blk.group(1))
    if not m:
        return None
    out = {k: (v.strip("'") if v.startswith("'") else float(v))
           for k, v in re.findall(r"(\w+):\s*('[^']*'|[\d.]+)", m.group(1))}
    return {**LOGO_DEFAULT, **out}


def logo_stamp(ep, epi):
    """Lớp logo RGBA cỡ ô (TW x TH) như LogoBug vẽ trên khung render, hoặc None nếu tập không có logo."""
    import logo  # noqa: PLC0415
    if not logo.on(ep):
        return None
    cfg = skin_logo(epi.get('skin') or rz.status(ep).get('skin') or 'raumzeugen')
    if not cfg:
        return None
    src = next((p for p in (ep / 'build' / 'public' / cfg['src'], rz.CORE / 'remotion' / 'public' / cfg['src']) if p.exists()), None)
    if not src:
        raise SystemExit(f"thiếu ảnh logo {cfg['src']} (bộ áo): ảnh ghép không logo sẽ bị soi trượt")
    # dựng lớp logo ở khung gốc 1920x1080 đúng như LogoBug (right/top/size/opacity), rồi thu nhỏ cả lớp về cỡ ô: hình học khớp bản render
    lg = Image.open(src).convert('RGBA').resize((round(cfg['size']),) * 2, Image.LANCZOS)
    lg.putalpha(lg.getchannel('A').point(lambda v: round(v * cfg['opacity'])))
    layer = Image.new('RGBA', (RENDER_W, RENDER_W * 9 // 16), (0, 0, 0, 0))
    layer.paste(lg, (RENDER_W - round(cfg['right'] + cfg['size']), round(cfg['top'])))
    return layer.resize((TW, TH), Image.LANCZOS)


def burn_logo(im, stamp):
    if stamp is None:
        return im
    if im.size != stamp.size:  # ô nhỏ hơn cỡ chuẩn: lớp logo theo cỡ ô
        stamp = stamp.resize(im.size, Image.LANCZOS)
    return Image.alpha_composite(im.convert('RGBA'), stamp).convert('RGB')


def grab(ep, s, n, illus=None, stamp=None):
    pub = ep / 'build' / 'public'
    d = s['end'] - s['start']
    times = [0.2, d / 2, max(0.2, d - 0.25)] if n == 3 else [0.2 + (d - 0.45) * k / (n - 1) for k in range(n)]
    out = []
    if s['kind'] == 'clip':
        for t in times:
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
                subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', f'{t:.2f}', '-i', str(pub / s['src']),
                                '-frames:v', '1', '-vf', f'scale={TW}:{TH}', f.name], check=False)
                try:
                    out.append(Image.open(f.name).convert('RGB'))
                except Exception:  # noqa: BLE001
                    out.append(Image.new('RGB', (TW, TH), (80, 0, 0)))
    elif s['kind'] in ('still', 'doc', 'ai'):
        im = Image.open(pub / s['src']).convert('RGB')
        im.thumbnail((TW, TH))
        canvas = Image.new('RGB', (TW, TH), (5, 8, 15))
        canvas.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2))
        out = [canvas]
    elif s['kind'] == 'sabaan':
        for it in (s.get('sabaan') or {}).get('items', [])[:4]:
            im = Image.open(pub / it['src']).convert('RGBA')
            im.thumbnail((TW, TH))
            canvas = Image.new('RGB', (TW, TH), (5, 8, 15))
            canvas.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2), im)
            out.append(canvas)
    elif s['kind'] == 'illus' and illus:
        for p in illus.get(s['id'], []):
            try:
                im = Image.open(p).convert('RGB')
                im.thumbnail((TW, TH))
                out.append(im)
            except Exception:  # noqa: BLE001
                out.append(Image.new('RGB', (TW, TH), (80, 0, 0)))
    else:
        out = [Image.new('RGB', (TW, TH), (5, 8, 15))]
    if s['kind'] != 'illus':  # cảnh minh họa đã render đủ lớp chữ
        out = [burn_logo(burn_caption(im, s.get('caption')), stamp) for im in out]  # cảnh minh họa: bộ dựng đã vẽ logo
    return out


def tail_black(epi) -> set:
    """Cảnh màn đen chạm vùng màn hình nguồn/màn hình kết cuối tập (trống theo thiết kế, hiến pháp Điều 7a): không gửi soi,
    không tính lượt trượt (sổ lỗi 49). So theo điểm KẾT của cảnh: khi bỏ màn QUELLEN, màn đen bắt đầu sau lời cuối, có thể trước
    vùng màn hình kết vài trăm ms (E002 2026-12-06: s247 bắt đầu 0,8 s trước endscreen.start)."""
    end0 = (epi.get('sources') or {}).get('start') or epi['endscreen']['start']
    return {s['id'] for s in epi['scenes'] if s['kind'] == 'black' and s['end'] > end0 + 0.5}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--only', default='')
    ap.add_argument('--stale', action='store_true', help='chỉ dựng lại cảnh chưa duyệt ở bản hiện tại (sau Pha 2)')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    epi = rz.load_json(ep / 'build' / 'episode.json')
    tl = rz.load_json(ep / 'build' / 'timeline.json')
    ctx = {c['id']: c for c in tl['scenes_ctx']}
    foot = rz.load_yaml(ep / 'footage.yaml')
    imgs = rz.load_yaml(ep / 'images.yaml')
    only = set(filter(None, a.only.split(',')))
    if a.stale:
        ok = rz.load_json(ep / 'qa' / 'sheet_ok.json', {})
        cur = {s['id']: scene_h0(ep, s, ctx[s['id']]) for s in epi['scenes']}
        only = {i for i, h in cur.items() if (ok.get(i) or {}).get('h0') != h} - overridden(ep, cur)
        if not only:
            print('mọi cảnh đã duyệt ở bản hiện tại')
            return
    new_pages = []
    scenes = [s for s in epi['scenes'] if not only or s['id'] in only]  # gồm cả cảnh dưới màn nguồn/màn kết
    # màn đen cuối tập (vùng màn hình nguồn/kết theo thiết kế) không gửi soi (sổ lỗi 49)
    tb = tail_black(epi)
    scenes = [s for s in scenes if s['id'] not in tb]
    ill = illus_stills(ep, [s for s in scenes if s['kind'] == 'illus'],
                       lambda s: [0.3, (s['end'] - s['start']) / 2, max(0.3, s['end'] - s['start'] - 0.3)])
    sd = ep / 'qa' / 'sheet'
    sd.mkdir(parents=True, exist_ok=True)
    if not only:
        for p in sd.glob('page_*.jpg'):
            p.unlink()
    man = rz.load_json(sd / 'manifest.json', {}) if only else {}
    stamp = logo_stamp(ep, epi)
    f = ImageFont.truetype(str(FONT), 17)
    fb = ImageFont.truetype(str(FONTB), 19)
    start_page = max([v['page'] for v in man.values()], default=0) + 1
    for pi in range(0, len(scenes), ROWS):
        chunk = scenes[pi:pi + ROWS]
        page = Image.new('RGB', (LEFT + 4 * (TW + 8) + 8, ROWS * (TH + 14) + 10), (18, 18, 22))
        d = ImageDraw.Draw(page)
        pno = start_page + pi // ROWS
        for r, s in enumerate(chunk):
            y = 8 + r * (TH + 14)
            c = ctx[s['id']]
            src = foot.get(c.get('src') or '', {}) or {}
            img = imgs.get(c.get('src') or '', {}) or {}
            lab = {'ki': 'KI-Illustration (chỉ E001)', 'symbolbild': 'Symbolbild (chỉ E001)'}.get(s.get('label') or '', '—')
            if c.get('stand_in'):
                lab += f" | [NỘI BỘ, không hiện trên hình] hình đứng thay: {c['stand_in']}"
            if s['kind'] == 'illus':
                lab += f" | minh họa cách {(s.get('illus') or {}).get('method', '?')}"
            head = f"{s['id']} {s['ch']} {s['start']:.1f}-{s['end']:.1f}s {s['kind']}"
            info = (f"nguồn: {c.get('src') or '—'} năm {src.get('year') or img.get('year') or '?'} "
                    f"{(src.get('title') or img.get('kind') or '')[:40]}\n"
                    f"nhãn: {lab}{' | chữ trên hình (đã vẽ lên khung): ' + s['caption'] if s.get('caption') else ''}\n"
                    f"năm sự kiện trong lời: {c.get('year') or '?'}\nlời: " + c.get('line', ''))
            d.text((10, y), head, font=fb, fill=(143, 211, 255))
            wrapped = [w for ln in info.split('\n') for w in (textwrap.wrap(ln, 50) or [''])][:8]
            d.multiline_text((10, y + 26), '\n'.join(wrapped), font=f,
                             fill=(233, 238, 245), spacing=3)
            n = 4 if s['kind'] == 'clip' and s['end'] - s['start'] > 6 else 3
            for k, im in enumerate(grab(ep, s, n, ill, stamp)[:4]):
                page.paste(im, (LEFT + k * (TW + 8), y))
            man[s['id']] = {'page': pno, 'h0': scene_h0(ep, s, c)}
        page.save(sd / f'page_{pno:02d}.jpg', quality=86)
        new_pages.append(pno)
    keep = {s['id'] for s in epi['scenes']}
    man = {k: v for k, v in man.items() if k in keep}  # bỏ cảnh đã xóa khỏi kế hoạch (sổ lỗi 48)
    rz.save_json(sd / 'manifest.json', man)
    rz.set_status(ep, step='4c-anh-ghep')
    print(f'{len(scenes)} cảnh, trang mới: {",".join(map(str, new_pages))} → {sd}\n'
          f'tiếp: gpt_review.py sheet {rz.code_of(ep)} (tự chấm các trang có cảnh chưa duyệt)')


if __name__ == '__main__':
    main()
