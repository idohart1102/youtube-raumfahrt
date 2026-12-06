"""E005 edl v2: hai lượt. Lượt 1 (--pass1): đặt mốc + loại cảnh. Lượt 2 (--pass2): đọc build/episode.json (độ dài thật), cấp điểm vào."""
import json, re, sys, subprocess
from pathlib import Path
EP = Path(sys.argv[1]); MODE = sys.argv[2]
ROOT = EP.parent.parent
shots = json.load(open(EP / 'qa/shots.json'))
plan = json.load(open(EP / 'illus-plan.json'))

rows = {}
for l in open(EP / 'coverage.md'):
    if l.startswith('| ch'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        rows[c[0]] = dict(text=c[1], src=c[2], kind=c[3], note=c[4])

cat = {}
for k, x in shots.items():
    if x.get('vat') is None or x.get('hong') or x.get('chat_luong', 0) < 3:
        continue
    cat.setdefault(x['src'], []).append((x['start'], x['end']))
for v in cat.values():
    v.sort()

# vùng phim dự phòng theo chương (đúng thời đại; Houston = MOCR Apollo 11 F05, MOCR thời Apollo F07 là đứng thay)
POOL = {'ch00': [('F01', 1750, 2175)], 'ch01': [('F05', 0, 138), ('F07', 37, 120), ('F07', 140, 330)],
        'ch02': [('F04', 260, 920), ('F03', 300, 600), ('F01', 1750, 2175)],
        'ch03': [('F07', 37, 120), ('F07', 140, 330), ('F05', 0, 138)],
        'ch04': [('F01', 1750, 2175), ('F03', 640, 790), ('F05', 0, 138)],
        'ch05': [('F01', 1750, 2175), ('F03', 640, 790), ('F05', 0, 138)],
        'ch06': [('F01', 1750, 2175), ('F03', 640, 830)],
        'ch07': [('F01', 1750, 2175), ('F03', 790, 830), ('F05', 0, 138)],
        'ch08': [('F01', 1750, 2175), ('F03', 640, 790), ('F04', 1140, 1300)],
        'ch09': [('F05', 0, 138), ('F07', 140, 330), ('F01', 1750, 2175)],
        'ch10': [('F04', 1800, 2366), ('F03', 1300, 1500), ('F01', 1750, 2175)]}
NOGO = [('F07', 120, 140), ('F05', 248, 400), ('F07', 260, 300)]  # Goddard, phòng phục dựng 2019, bản đồ thu hồi

def parse(srcs):
    out = []
    for tok in [t.strip() for t in srcs.split(';')]:
        m = re.match(r'(F0\d) (\d+):(\d+)-(\d+):(\d+)', tok)
        if m:
            out.append(('clip', m[1], int(m[2]) * 60 + int(m[3]), int(m[4]) * 60 + int(m[5])))
        elif re.match(r'^I\d\d$', tok):
            out.append(('still', tok))
        elif tok.startswith('a:'):
            out.append(('illus', tok[2:].strip()))
    return out

def trim_labels(il):
    txt = [it for it in il.get('items', []) if it.get('tag') == 'text']
    keep = txt[:4]
    for it in keep:
        w = it['text'].split()
        if len(w) > 8:
            it['text'] = ' '.join(w[:8])
    il['items'] = [it for it in il['items'] if it.get('tag') != 'text' or it in keep]
    return il

ANCH = {'I07': {'x': 0.5, 'y': 0.1}, 'I08': {'x': 0.5, 'y': 0.25}, 'I17': {'x': 0.35, 'y': 0.15}, 'I12': {'x': 0.5, 'y': 0.15}}
STAND = {'I10': 'LRO-Aufnahme 2009 des echten West Crater (Objekt richtig, Jahr 2009)', 'I25': 'LM-1 am Startplatz 1967 (frühere Mondfähre)', 'I06': 'Aufstiegsstufe von Eagle am 21.07.1969', 'I12': 'Gene Kranz 1965 (Gemini)'}
if MODE == '--pass1':
    tl = json.load(open(EP / 'build/timeline.json'))
    segs = tl['segs']; otons = tl['otons']
    def words(sid):
        return [re.sub(r'[^\wäöüß]', '', w['w']).lower() for w in segs[sid]['words']]
    def remap_at(at, sid, off, i):
        m = re.match(r'(ch\d\d_\d+):([^+#$]+)(.*)', at)
        if m and m[2].lower() in words(sid):
            return f'{sid}:{m[2]}{m[3]}'
        return f'{sid}+{off + 0.5 + 0.7 * (i % 8):.2f}'
    def illus_for(desc, sid, off):
        d = desc.lower()
        key = ('sabaan_landung' if 'sa bàn' in d and 'đường hạ cánh' in d else 'kette' if 'chuỗi' in d else
               'schreibtisch' if 'bàn làm việc' in d or 'bàn được dọn' in d else '800hz' if '800' in d else
               'bingo' if 'bingo' in d or 'nhiên liệu' in d else 'liste' if 'danh sách' in d else None)
        if key:
            il = json.loads(json.dumps(plan[key]))
            for i, it in enumerate(il.get('items', [])):
                a = it.get('at', '+0')
                it['at'] = remap_at(a, sid, off, i) if not a.startswith('+') else f'{sid}+{off + float(a[1:]):.2f}'
            for ly in il.get('layers', []):
                ly['img'] = Path(ly.pop('src')).stem
            reason = il.pop('illus_reason'); depth = il.pop('depth', False)
            if key == 'kette':  # bỏ nút EAGLE để còn 4 nhãn
                il['items'] = [it for it in il['items'] if it.get('text') != 'EAGLE' and not (it.get('tag') == 'line' and it.get('x2', 0) > 1600)]
            return trim_labels(il), reason, depth
        txt = re.sub(r'\(.*?\)', '', desc).replace('→', ' ').strip()
        txt = ' '.join(txt.split()[:7]).upper()
        il = {'method': 'a', 'items': [{'tag': 'text', 'x': 960, 'y': 540, 'text': txt, 'at': f'{sid}+{off + 0.3:.2f}', 'size': 44,
                                        'font': 'sans', 'color': 'white', 'anchor': 'middle'}], 'camera': {'from': {'s': 1.0}, 'to': {'s': 1.06}}}
        return il, f'Minh họa (không có tư liệu hợp pháp đúng lúc): {desc}', False
    scenes = []
    USED_IMG = {'I17'}
    OTON_VIS = {'o05': ('F05', 0, 138), 'o09': ('F05', 0, 138), 'o01': ('F03', 700, 735), 'o04': ('F03', 735, 765), 'o03': ('F01', 2094, 2118), 'o06': ('F03', 800, 815),
                'o07': ('F03', 807, 830), 'o08': ('F05', 0, 16), 'o10': ('F01', 1754, 1790)}
    ev = sorted([(s['start'], 'seg', k) for k, s in segs.items()] + [(o['start'], 'oton', k) for k, o in otons.items()])
    first = True
    for (t0, typ, k) in ev:
        if typ == 'oton':
            if k == 'o02':
                scenes.append(dict(at=k, kind='still', img='I17', motion='in', speaker_shot=True, anchor={'x': 0.35, 'y': 0.15}, year=1969))
            else:
                src, lo, hi = OTON_VIS.get(k, ('F01', 1750, 2175))
                scenes.append(dict(at=k, kind='clip', want=(src, lo, hi), year=1969))
            continue
        s = segs[k]; dur = s['dur']; row = rows.get(k); ch = k.split('_')[0]
        if not row:
            continue
        parts = parse(row['src'])
        clips = [p for p in parts if p[0] == 'clip']; stills = [p for p in parts if p[0] == 'still']; ill = [p for p in parts if p[0] == 'illus']
        plan_ = []  # (kind, len, payload)
        if ill:
            plan_.append(('illus', 10.0 if dur > 12 else dur, ill[0]))
        stills = [p for p in stills if p[1] not in USED_IMG]
        if stills and not ill:
            USED_IMG.add(stills[0][1])
            plan_.append(('still', min(4.5, dur), stills[0]))
        off = sum(p[1] for p in plan_)
        while off < dur - 1.5:
            ln = 5.0 if dur - off > 6.5 else dur - off
            plan_.append(('clip', ln, clips[0] if clips else None))
            off += ln
            if clips and len(clips) > 1:
                clips = clips[1:] + clips[:1]
        if first:
            plan_ = [('clip', 6.2, ('clip', 'F01', 1919, 1927))] + [p for p in plan_ if p[0] != 'clip'] + [p for p in plan_ if p[0] == 'clip'][1:]
            first = False
        off = 0.0
        for kind, ln, p in plan_:
            at = k if off == 0 else f'{k}+{off:.2f}'
            if kind == 'illus':
                il, reason, depth = illus_for(p[1], k, off)
                sc = dict(at=at, kind='illus', illus=il, illus_method=il['method'], illus_reason=reason, year=1969)
                if depth:
                    sc['depth'] = True
                    il.setdefault('camera', {'from': {'s': 1.0, 'tilt': 18}, 'to': {'s': 1.1, 'tilt': 8}})
            elif kind == 'still':
                sc = dict(at=at, kind='still', img=p[1], motion='in', year=1969)
                if p[1] in ANCH: sc['anchor'] = ANCH[p[1]]
                if p[1] in STAND: sc['stand_in'] = STAND[p[1]]
            else:
                sc = dict(at=at, kind='clip', want=(p[1], p[2], p[3]) if p else None, chpool=ch, year=1969)
            if row['kind'] == 'đứng thay' and (kind == 'still' or (kind == 'clip' and p)):
                sc['stand_in'] = row['note'][:180]
            scenes.append(sc); off += ln
    for n, sc in enumerate(scenes, 1):
        sc['id'] = f's{n:03d}'
    edl = json.load(open(EP / 'edl.json'))
    edl['scenes'] = scenes
    json.dump(edl, open(EP / 'edl.pass1.json', 'w'), ensure_ascii=False, indent=1)
    # để timeline chạy: tạm cho mọi clip src F01 in 0
    tmp = json.loads(json.dumps(edl))
    for sc in tmp['scenes']:
        if sc['kind'] == 'clip':
            sc.pop('want', None); sc.pop('chpool', None); sc['src'] = 'F01'; sc['in'] = 1919.0
    json.dump(tmp, open(EP / 'edl.json', 'w'), ensure_ascii=False, indent=1)
    print('pass1', len(scenes))

if MODE == '--pass2':
    ep = json.load(open(EP / 'build/episode.json'))
    real = {s['id']: s['end'] - s['start'] for s in ep['scenes']}
    edl = json.load(open(EP / 'edl.pass1.json'))
    used = {}
    BAN = EP / 'qa' / 'edl_ban.json'
    for (bs, ba, bb) in (json.load(open(BAN)) if BAN.exists() else []):
        used.setdefault(bs, []).append((ba, bb))
    def free(src, a, b):
        return all(not (a < v - 0.05 and b > u + 0.05) for (u, v) in used.get(src, [])) and \
            all(not (src == s and a < e and b > b0) for (s, b0, e) in NOGO)
    def take(src, lo, hi, need):
        for (s, e) in cat.get(src, []):
            if e <= lo or s >= hi or e - s < need + 0.3:
                continue
            a = s + 0.15
            for (u, v) in sorted(used.get(src, [])):
                if u - 0.05 <= a < v + 0.1:
                    a = v + 0.15
            if a + need > e - 0.1:
                continue
            if src == 'F01' and 1750 <= a < 1960:
                z = [u for (u, v) in used.get('F01', []) if 1750 <= u < 1960]
                if len(z) >= 7 or any(abs(a - u) < 25 for u in z):
                    continue
            gap = {'F01': 10, 'F03': 6, 'F04': 6, 'F05': 5, 'F07': 5}.get(src, 6)
            if any(not (a >= v + gap or a + need <= u - gap) for (u, v) in used.get(src, [])):
                continue
            if free(src, a, a + need):
                used.setdefault(src, []).append((a, a + need))
                return round(a, 2)
        return None
    out = []; short = []
    for sc in edl['scenes']:
        if sc['kind'] != 'clip':
            out.append(sc); continue
        need = real.get(sc['id'], 5.0)
        if need > 7.6:
            short.append(sc['id'])
        need = min(need, 7.6)
        cands = []
        if sc.get('want'):
            cands.append(tuple(sc['want']))
        cands += POOL.get(sc.get('chpool', 'ch04'), POOL['ch04'])
        got = None
        hist = [x for x in out if x['kind'] == 'clip'][-3:]
        avoid = hist[0]['src'] if len(hist) == 3 and all(h.get('stand_in') and h.get('src') == hist[0].get('src') for h in hist) else None
        if avoid:
            cands = [c for c in cands if c[0] != avoid]
        for (src, lo, hi) in cands:
            r = take(src, lo, hi, need)
            if r is not None:
                got = (src, r); break
        if not got:
            for (src, lo, hi) in [('F01', 1750, 2400), ('F03', 300, 1500), ('F04', 0, 2366), ('F07', 37, 330), ('F05', 0, 248), ('F03', 1500, 2820)]:
                r = take(src, lo, hi, need)
                if r is not None:
                    got = (src, r); break
        sc.pop('want', None); sc.pop('chpool', None)
        if sc['id'] == 's001':
            got = ('F01', 1919.0); used.setdefault('F01', []).append((1919.0, 1919.0 + need))
        if got:
            sc['src'], sc['in'] = got[0], got[1]
            if got[0] == 'F07':
                sc.setdefault('stand_in', 'Mission Control der Apollo-Ära (NASA-Film), nicht der Moment selbst')
        else:
            print('KHÔNG CẤP ĐƯỢC', sc['id'], need)
        out.append(sc)
    edl['scenes'] = out
    json.dump(edl, open(EP / 'edl.json', 'w'), ensure_ascii=False, indent=1)
    print('pass2 ok; scenes >7.6 s:', short)
