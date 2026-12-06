"""E005: đưa asset sa bàn/minh họa (luật sa bàn Sếp chốt 2026-12-06) vào edl.json theo quyết định MrBeast."""
import json, sys
from pathlib import Path
E = Path(sys.argv[1]); ed = json.load(open(E / 'edl.json')); S = {s['id']: s for s in ed['scenes']}
def size(n):
    from PIL import Image
    return Image.open(E / 'media' / 'img' / f'{n}.png').size
def lay(n, x, y, w, role='subject', depth=0):
    W, H = size(n); h = w * 1920 * H / W / 1080
    return {'img': n, 'x': x, 'y': y, 'w': w, 'h': round(h, 4), 'depth': depth, 'role': role}
def at(sid, d):
    a = S[sid]['at']
    if '+' in a:
        b, o = a.split('+'); return f'{b}+{float(o) + d:.2f}'
    return f'{a}+{d:.2f}'
INK = '#1d1a16'; AMBER = '#f2b233'
# s015 sa bàn đường hạ cánh: nền ảnh thật, bỏ đường mặt đất vẽ tay, Eagle tách nền ở cuối đường
il = S['s015']['illus']
il['items'] = [it for it in il['items'] if not (it['tag'] == 'path' and it.get('color') == 'dim')]
il['layers'] = [lay('sab-terrain-anflug', 0.5, 0.62, 1.1, 'bg'), lay('sab-eagle', 0.86, 0.74, 0.09, 'subject', 1)]
S['s015']['illus_method'] = 'b'; S['s015']['illus_reason'] = 'Sa bàn đường hạ cánh trên ảnh thật AS11-37-5437 (I05) và Eagle tách nền (I15); đường bay, báo động, nhãn do Remotion'
# s150: LRO 2009, nhãn chung, không chỉ hố nhỏ vì không chắc vị trí
S['s150']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.08, 'x': 40}},
    'layers': [lay('sab-terrain-lro', 0.552, 0.611, 1.0, 'bg')],
    'items': [{'tag': 'circle', 'x': 292, 'y': 487, 'r': 26, 'at': at('s150', 0.2), 'color': 'ice', 'width': 4, 'grow': True},
              {'tag': 'text', 'x': 292, 'y': 440, 'text': 'EAGLE', 'at': at('s150', 0.4), 'size': 34, 'font': 'mono', 'color': 'ice', 'anchor': 'middle'},
              {'tag': 'text', 'x': 1636, 'y': 930, 'text': 'WEST CRATER', 'at': at('s150', 0.8), 'size': 34, 'font': 'mono', 'color': 'white', 'anchor': 'middle'}]}
S['s150']['illus_method'] = 'b'; S['s150']['illus_reason'] = 'Bãi đáp và West Crater trên ảnh LRO 2009 (I10, đã xóa chữ in sẵn); nhãn chung, không chỉ hố nhỏ'
# s062: DSKY thật, đèn PROG sáng
W, H = size('sab-dsky'); lw = 0.45; px, py = 960 - lw * 1920 / 2, 540 - lw * 1920 * H / W / 2
sx = lw * 1920; sy = lw * 1920 * H / W
S['s062']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.1, 'x': 60, 'y': 40}},
    'layers': [lay('sab-dsky', 0.5, 0.5, lw, 'bg')],
    'items': [{'tag': 'rect', 'x': round(px + 0.335 * sx), 'y': round(py + 0.255 * sy), 'w': round(0.095 * sx), 'h': round(0.045 * sy), 'at': 'ch02_9:Warnlampe', 'color': AMBER, 'fill': AMBER, 'width': 2},
              {'tag': 'text', 'x': 960, 'y': 1010, 'text': 'PROG · 1202', 'at': 'ch02_9:Warnlampe', 'size': 40, 'font': 'mono', 'color': AMBER, 'anchor': 'middle'}]}
S['s062']['illus_method'] = 'b'; S['s062']['illus_reason'] = 'Ảnh DSKY thật (I13) tách nền; đèn PROG sáng do Remotion'
# s023: ảnh MOCR thật 20.07.1969, nhãn chung
S['s023']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.06}},
    'layers': [lay('sab-mocr', 0.5, 0.5, 1.0, 'bg')],
    'items': [{'tag': 'rect', 'x': 0, 'y': 0, 'w': 1920, 'h': 150, 'at': at('s023', 0.0), 'color': 'rgba(5,8,15,0.6)', 'fill': 'rgba(5,8,15,0.6)', 'width': 0},
              {'tag': 'text', 'x': 960, 'y': 95, 'text': 'FLIGHT · GUIDO · CAPCOM', 'at': at('s023', 0.2), 'size': 44, 'font': 'mono', 'color': 'ice', 'anchor': 'middle'}]}
S['s023']['illus_method'] = 'b'; S['s023']['illus_reason'] = 'Ảnh MOCR thật 20/07/1969 (I30, S69-39815); nhãn chung các vai, không chỉ bàn cụ thể'
# s096, s099: mô-đun lõi từ thật, ô sáng dần
W, H = size('sab-kernspeicher'); lw = 0.8; px, py = 960 - lw * 1920 / 2, 540 - lw * 1920 * H / W / 2; sx, sy = lw * 1920, lw * 1920 * H / W
x0, x1, y0, y1 = px + 0.06 * sx, px + 0.92 * sx, py + 0.22 * sy, py + 0.78 * sy
cw = (x1 - x0) / 7
def slots(sid, empty_at, full_at):
    it = []
    for i in range(7):
        it.append({'tag': 'rect', 'x': round(x0 + i * cw + 4), 'y': round(y0), 'w': round(cw - 8), 'h': round(y1 - y0), 'at': empty_at(i), 'color': 'ice', 'width': 3})
    for i, a in full_at:
        it.append({'tag': 'rect', 'x': round(x0 + i * cw + 4), 'y': round(y0), 'w': round(cw - 8), 'h': round(y1 - y0), 'at': a, 'color': 'white', 'fill': 'rgba(233,238,245,0.35)', 'width': 8})
    return it
old96 = [x for x in S['s096']['illus']['items'] if x['tag'] == 'text']
S['s096']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.05}}, 'layers': [lay('sab-kernspeicher', 0.5, 0.5, lw, 'bg')],
    'items': slots('s096', lambda i: 'ch04_4:Für', [(i, f'ch04_4:Aufträge+{0.3 * i:.1f}') for i in range(7)]) + [dict(t, y=1010) for t in old96]}
old99 = [x for x in S['s099']['illus']['items'] if x['tag'] == 'text']
S['s099']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.05}}, 'layers': [lay('sab-kernspeicher', 0.5, 0.5, lw, 'bg')],
    'items': slots('s099', lambda i: f'ch04_5+{0.5 + 0.7 * i:.2f}', [(i, f'ch04_5:wichtigen+{0.3 * i:.1f}') for i in range(3)]) + [dict(t, y=1010) for t in old99]}
for k in ('s096', 's099'):
    S[k]['illus_method'] = 'b'; S[k]['illus_reason'] = 'So sánh ngăn bàn trên ảnh thật mô-đun bộ nhớ lõi từ AGC (I31, PD); ô sáng do Remotion (F19)'
# s187: LM vẽ kỹ thuật NASA, mũi tên và nhãn
W, H = size('sab-lm-zeichnung'); lw = 0.35; cx = 0.64
px = cx * 1920 - lw * 1920 / 2; py = 540 - lw * 1920 * H / W / 2; sx, sy = lw * 1920, lw * 1920 * H / W
ex, ey = px + 0.5 * sx, py + 0.74 * sy
S['s187']['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.06}}, 'layers': [lay('sab-lm-zeichnung', cx, 0.5, lw, 'bg')],
    'items': [{'tag': 'line', 'x1': 420, 'y1': round(ey), 'x2': round(ex - 60), 'y2': round(ey), 'at': at('s187', 0.3), 'color': 'ice', 'width': 5},
              {'tag': 'text', 'x': 420, 'y': round(ey - 40), 'text': 'GEFRORENER TREIBSTOFF', 'at': 'ch07_13:gefriert', 'size': 34, 'font': 'mono', 'color': 'ice', 'anchor': 'start'},
              {'tag': 'text', 'x': 420, 'y': round(ey + 70), 'text': 'DRUCK ↑', 'at': 'ch07_13:Druck', 'size': 44, 'font': 'mono', 'color': 'red', 'anchor': 'start'}]}
S['s187']['illus_method'] = 'b'; S['s187']['illus_reason'] = 'Hình LM trong sơ đồ chính thức NASA MSFC 0101207 (I32); mũi tên và nhãn chung vùng tầng hạ cánh (F69)'
# tờ giấy: ảnh thật trang giấy, chữ đánh máy mực tối
W, H = size('sab-papier'); lw = 0.3
def paper(sid, lines, extra=()):
    s = S[sid]; il = s['illus']
    txt = [x for x in il['items'] if x['tag'] == 'text']
    items = []
    for j, t in enumerate(txt[:lines]):
        items.append({**t, 'x': 960, 'y': 430 + 110 * j, 'size': 44, 'font': 'mono', 'color': INK, 'anchor': 'middle'})
    items += [dict(e) for e in extra]
    s['illus'] = {'method': 'b', 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.05}}, 'layers': [lay('sab-papier', 0.5, 0.5, lw, 'bg')], 'items': items}
    s['illus_method'] = 'b'; s['illus_reason'] = 'Thẻ minh họa trên ảnh thật trang giấy trơn (I34); chữ đánh máy theo facts (F31), không phải tài liệu gốc của Garman'
for k in ('s013', 's014', 's088', 's089', 's124'):
    paper(k, 2)
t242 = [x for x in S['s242']['illus']['items'] if x['tag'] == 'text']
paper('s242', 0, extra=[{**t242[0], 'y': 960, 'color': 'white'}, {'tag': 'text', 'x': 960, 'y': 470, 'text': '1201   GO', 'at': at('s242', 0.3), 'size': 44, 'font': 'mono', 'color': INK, 'anchor': 'middle'},
                        {'tag': 'text', 'x': 960, 'y': 580, 'text': '1202   GO', 'at': at('s242', 0.6), 'size': 44, 'font': 'mono', 'color': INK, 'anchor': 'middle'}])
json.dump(ed, open(E / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
