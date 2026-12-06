"""E005 Pha 2 lượt 1: sửa theo qa/sheet_review.md (GPT 2026-12-06 18:38), chọn hình theo nghĩa từng câu."""
import json, sys
from pathlib import Path
E = Path(sys.argv[1])
ed = json.load(open(E / 'edl.json')); sc = ed['scenes']; S = {s['id']: s for s in sc}
epi = {s['id']: s['end'] - s['start'] for s in json.load(open(E / 'build/episode.json'))['scenes']}
sh = json.load(open(E / 'qa/shots.json'))
cat = {}
for x in sh.values():
    if x.get('vat') is None or x.get('hong') or x.get('chat_luong', 0) < 3: continue
    cat.setdefault(x['src'], []).append((x['start'], x['end']))
used = {}
for s in sc:
    if s.get('src'): used.setdefault(s['src'], []).append((s['in'], s['in'] + epi[s['id']] * s.get('speed', 1)))
def take(src, lo, hi, need, gap=0.5):
    for s0, e in sorted(cat.get(src, [])):
        if e <= lo or s0 >= hi or e - s0 < need + 0.3: continue
        busy = sorted((u, v) for u, v in used.get(src, []) if v > s0 - gap and u < e + gap)
        a = max(s0, lo) + 0.15
        for u, v in busy + [(e - 0.1 + gap, e + gap)]:
            if a + need <= u - gap: break
            a = max(a, v + gap)
        if a + need <= min(e, hi) - 0.1:
            used.setdefault(src, []).append((a, a + need)); return round(a, 2)
    raise SystemExit(f'hết phim {src} {lo}-{hi} cần {need}')
def off(sid, d):
    at = S[sid]['at']
    if '+' in at:
        b, o = at.split('+'); return f'{b}+{float(o) + d:.2f}'
    return f'{at}+{d:.2f}'
def reset(sid, **kw):
    s = S[sid]; at = s['at']; s.clear(); s.update(dict(id=sid, at=at, year=1969, **kw))
def illus(sid, items, reason, method='a', layers=None, cam=(1.0, 1.06)):
    il = {'method': method, 'items': items, 'camera': {'from': {'s': cam[0]}, 'to': {'s': cam[1]}}}
    if layers: il['layers'] = layers
    reset(sid, kind='illus', illus=il, illus_method=method, illus_reason=reason)
def txt(sid, d, t, x=960, y=540, size=44, color='white', font='sans', at=None):
    return {'tag': 'text', 'x': x, 'y': y, 'text': t, 'at': at or off(sid, d), 'size': size, 'font': font, 'color': color, 'anchor': 'middle'}
def clip(sid, src, lo, hi, stand=None, speed=1):
    need = epi[sid] * speed
    a = take(src, lo, hi, need)
    reset(sid, kind='clip', src=src, **{'in': a})
    if speed != 1: S[sid]['speed'] = speed
    if stand: S[sid]['stand_in'] = stand
def still(sid, img, motion='in', stand=None, anchor=None):
    reset(sid, kind='still', img=img, motion=motion)
    if stand: S[sid]['stand_in'] = stand
    if anchor: S[sid]['anchor'] = anchor
drop = set()
MCC = 'Kontrollzentrum der Apollo-Ära (NASA-Film), nicht der genannte Moment selbst'
# ch00
illus('s014', [{'tag': 'rect', 'x': 760, 'y': 300, 'w': 400, 'h': 480, 'at': off('s014', 0.1), 'color': 'white', 'width': 3},
               txt('s014', 0.6, '1201   GO', y=460, font='mono'), txt('s014', 1.2, '1202   GO', y=560, font='mono')],
      'Tờ giấy viết tay của Garman (F31) không có ảnh; dựng sơ đồ tờ ghi mã')
# ch01
illus('s023', [{'tag': 'rect', 'x': 330, 'y': 470, 'w': 360, 'h': 140, 'at': off('s023', 0.1), 'color': 'dim', 'width': 3},
               {'tag': 'rect', 'x': 780, 'y': 470, 'w': 360, 'h': 140, 'at': off('s023', 0.1), 'color': 'ice', 'width': 5},
               {'tag': 'rect', 'x': 1230, 'y': 470, 'w': 360, 'h': 140, 'at': off('s023', 0.1), 'color': 'dim', 'width': 3},
               txt('s023', 0.2, 'FLIGHT', x=510, size=40), txt('s023', 0.2, 'GUIDO', x=960, size=40, color='ice'), txt('s023', 0.2, 'CAPCOM', x=1410, size=40)],
      'Vai GUIDO trong dãy bàn (F05-F07); tránh gán mặt người cụ thể cho GUIDO')
illus('s024', [], 'Steve Bales (ảnh thật I07, 08/1969) tách lớp đúng lúc đọc tên', 'b',
      layers=[{'x': 0.62, 'y': 0.5, 'w': 0.3, 'depth': 1, 'img': 'cut-bales'}], cam=(1.0, 1.1))
illus('s025', [txt('s025', 0.0, 'OTTUMWA, IOWA · 1942', y=470, at='ch01_3:Ottumwa'), txt('s025', 0.0, 'NASA · ENDE 1964', y=610, color='ice', at='ch01_3:Ende'),
               {'tag': 'line', 'x1': 560, 'y1': 540, 'x2': 1360, 'y2': 540, 'at': 'ch01_3:Ottumwa', 'color': 'dim', 'width': 2}],
      'Tiểu sử Bales (F26): nơi sinh, năm vào NASA; không có ảnh đúng')
drop.add('s026')
il = json.loads(json.dumps(S['s065']['illus']))
for k, it in enumerate(il['items']):
    it['at'] = off('s036', 0.0 + 0.4 * (k % 4))
illus('s036', il['items'], 'Chuỗi truyền quyết định Garman → Bales → Kranz → Duke (F33, F54); ảnh thật tách lớp', 'b', layers=il['layers'])
clip('s038', 'F04', 1204, 1211)
# ch02
clip('s041', 'F04', 1139, 1192)
clip('s044', 'F04', 1139, 1192)
clip('s057', 'F04', 1198, 1205.1, stand='Erde über dem Mondhorizont, Apollo-11-Film aus dem Orbit, nicht aus Eagle beim Abstieg')
# ch03 (Übung 5.7.1969)
still('s069', 'I23')
still('s072', 'I22'); drop.add('s073')
illus('s075', [txt('s075', 0.2, 'ÜBUNG · 5.7.1969', y=420, size=36, font='mono'), txt('s075', 0.0, 'ABBRUCH', y=560, size=96, color='red', at='ch03_3:Abbruch')],
      'Lệnh hủy trong buổi tập 05/07/1969 (F29); không có hình buổi tập')
clip('s078', 'F07', 37, 330, stand=MCC.replace('genannte Moment', 'Übung vom 5. Juli'))
clip('s079', 'F07', 37, 330, stand=MCC.replace('genannte Moment', 'Übung vom 5. Juli'))
illus('s085', [txt('s085', 0.2, 'ALARMCODES', y=360, size=40, color='ice', font='mono'),
               txt('s085', 0.0, '1201 · 1202 · …', y=540, size=56, font='mono', at='ch03_9:durch')],
      'Đội rà từng mã báo động (F30, F31); không có hình')
drop.add('s086')
# ch04: sửa nhịp minh họa ngăn kéo
it96 = [it for it in S['s096']['illus']['items'] if not (it.get('tag') == 'text' and it['text'] == 'NEUSTART') and not (it.get('fill') == 'white')]
S['s096']['illus']['items'] = it96
it99 = [it for it in S['s099']['illus']['items'] if not (it.get('tag') == 'text' and it['text'] == 'KEIN FACH FREI') and not (it.get('fill') == 'ice')]
S['s099']['illus']['items'] = it99
# ch06/ch07 sau chạm đất
illus('s150', [{'tag': 'circle', 'cx': 760, 'cy': 540, 'r': 150, 'at': off('s150', 0.1), 'color': 'dim', 'width': 3},
               txt('s150', 0.2, 'KLEINER KRATER', x=760, y=780, size=34, font='mono'),
               {'tag': 'circle', 'cx': 1200, 'cy': 540, 'r': 14, 'at': off('s150', 1.0), 'color': 'ice', 'fill': 'ice', 'width': 0},
               txt('s150', 1.2, '≈ 60 M', x=1060, y=500, size=34, color='ice', font='mono')],
      'Sa bàn: Eagle đáp khoảng 60 m sau hố nhỏ Little West Crater (F71); không có hình từ trên')
still('s174', 'I28', stand='Armstrong in Eagle nach dem Mondspaziergang (21.07.1969), nicht beim Satz selbst')
still('s175', 'I26')
clip('s176', 'F04', 1216, 1221)
illus('s177', [], 'Charlie Duke (ảnh thật I17) tách lớp; không có phim Duke lúc nói vấp', 'b',
      layers=[{'x': 0.62, 'y': 0.5, 'w': 0.3, 'depth': 1, 'img': 'cut-duke'}], cam=(1.0, 1.1))
illus('s180', [txt('s180', 0.0, 'PULS · 150 / MIN', y=540, size=72, color='red', font='mono', at='ch07_11:150')],
      'Nhịp tim Armstrong 150/phút lúc hạ cánh (F46); không có hình')
clip('s184', 'F07', 37, 330, stand=MCC)
illus('s185', [txt('s185', 0.2, '„STAY FOR T1“', y=540, size=64, color='ice')], 'Lệnh „Stay for T1“ (F68); không có hình')
illus('s187', [{'tag': 'rect', 'x': 1300, 'y': 440, 'w': 300, 'h': 200, 'at': off('s187', 0.1), 'color': 'dim', 'width': 3},
               txt('s187', 0.2, 'TRIEBWERK', x=1450, y=400, size=34, font='mono'),
               {'tag': 'line', 'x1': 300, 'y1': 540, 'x2': 1300, 'y2': 540, 'at': off('s187', 0.3), 'color': 'ice', 'width': 6},
               txt('s187', 0.0, 'GEFRORENER TREIBSTOFF', x=800, y=480, size=34, color='ice', font='mono', at='ch07_13:gefriert'),
               txt('s187', 0.0, 'DRUCK ↑', x=800, y=640, size=44, color='red', font='mono', at='ch07_13:Druck')],
      'Nhiên liệu đóng băng trong đường ống sau khi đáp (F69); không có hình')
drop |= {'s188', 's189'}
# ch08
illus('s194', [txt('s194', 0.0, 'MIT INSTRUMENTATION LAB', y=540, size=56, at='ch08_2:Labor')], 'Lỗi được tìm ra ở MIT Instrumentation Lab (F50); không có hình')
drop |= {'s195', 's197', 's206', 's209'}
# ch10
S['s236']['illus']['items'].append(txt('s236', 0.0, 'FREIHEITSMEDAILLE', y=640, size=40, color='ice', at='ch10_1:Freiheitsmedaille'))
drop |= {'s237', 's240'}
still('s241', 'I29', stand='Mission Control am 20.07.1969, hier für Bales’ spätere Laufbahn in Houston, kein bestimmter Tag')
illus('s242', [{'tag': 'rect', 'x': 760, 'y': 280, 'w': 400, 'h': 480, 'at': off('s242', 0.1), 'color': 'white', 'width': 3},
               txt('s242', 0.0, 'JACK GARMAN · 1944–2016', y=840, size=40, at='ch10_4:stirbt')],
      'Danh sách viết tay Garman giữ lại (F31, F28); không có ảnh')
drop.add('s243')
illus('s244', [txt('s244', 0.0, 'MARGARET HAMILTON', y=480, size=56, at='ch10_4:Margaret'), txt('s244', 0.0, '† 30.9.2026 · 90 JAHRE', y=600, size=40, color='ice', font='mono', at='ch10_4:gestorben')],
      'Margaret Hamilton mất 30/09/2026, 90 tuổi (F67); không có ảnh hợp pháp')
drop |= {'s245', 's246'}
reset('s247', kind='clip', src='F05', **{'in': 54.1})
reset('s248', kind='clip', src='F05', **{'in': 60.8})
ed['scenes'] = [s for s in sc if s['id'] not in drop]
json.dump(ed, open(E / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('cảnh', len(ed['scenes']), 'xóa', sorted(drop))
