"""Vá tay edl.json E003 theo đoạn (Pha 2, Opus).
spec: {đoạn: [[mốc, nguồn, mốc vào | 'm:ss-m:ss' | null, {thêm}], ...]}
- mốc 'chXX_Y:Từ' tự đổi sang lần xuất hiện đúng (#n, khớp nguyên từ có phân biệt hoa thường).
- clip: chọn cảnh danh mục đủ dài cho độ dài cần (tính từ mốc kế tiếp), không dùng lại cú máy (chuỗi cảnh chia liền nhau) đã dùng.
"""
import json, re, sys
from pathlib import Path
import yaml
EP = Path('/Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel')
edl = json.load(open(EP / 'edl.json'))
shots = json.load(open(EP / 'qa/shots.json'))
foot = yaml.safe_load(open(EP / 'footage.yaml'))
TL = json.load(open(EP / 'build/timeline.json'))
spec = json.load(open(sys.argv[1]))

by_src = {}
for k, v in shots.items():
    v['id'] = k; by_src.setdefault(v['src'], []).append(v)
group = {}
for src, lst in by_src.items():
    lst.sort(key=lambda s: s['start'])
    g = 0; prev = None
    for sh in lst:
        if not (prev and sh.get('split') and prev.get('split') and abs(sh['start'] - prev['end']) < 0.05):
            g += 1
        group[sh['id']] = f'{src}#{g}'; prev = sh

def seg_of(at):
    m = re.match(r'^(ch\d\d_\d+|o\d\d|end)', at)
    return m.group(1) if m else None

def shot_of(src, x):
    for v in by_src.get(src, []):
        if v['start'] <= x + 0.05 < v['end']: return v
    return None

keep = [s for s in edl['scenes'] if seg_of(s['at']) not in spec]
gused = set(); stills = set()
for s in keep:
    if s['kind'] == 'clip':
        v = shot_of(s['src'], float(s['in']))
        if v: gused.add(group[v['id']])
    if s['kind'] == 'still': stills.add(s['src'])

def good(v):
    return not v.get('hong') and len((v.get('chu') or '').strip()) <= 12 and v.get('chat_luong', 3) >= 3

def ts(x):
    if ':' in str(x):
        m, s = str(x).split(':'); return int(m) * 60 + float(s)
    return float(x)

def fix_at(at):
    m = re.match(r'^(ch\d\d_\d+):(.+?)(#\d+)?([+-]\d+\.\d+)?$', at)
    if not m or m.group(3): return at
    seg, w, rest = m.group(1), m.group(2), m.group(4) or ''
    k = 0
    for x in [x['w'] for x in TL['segs'][seg]['words']]:
        if x.lower().startswith(w.lower()):
            k += 1
            if x.strip('„“".,:;!?') == w.strip('„“".,:;!?'): break
    else:
        raise SystemExit(f'không thấy {w} trong {seg}')
    return f'{seg}:{w}#{k}{rest}' if k > 1 else at

def t_of(at):
    m = re.match(r'^(ch\d\d_\d+|o\d\d)(?::(.+?)(?:#(\d+))?)?([+-]\d+\.\d+)?$', at)
    seg, w, n, off = m.group(1), m.group(2), int(m.group(3) or 1), float(m.group(4) or 0)
    if seg.startswith('o'): return TL['otons'][seg]['start'] + off
    s = TL['segs'][seg]
    if not w: return s['start'] + off
    k = 0
    for x in s['words']:
        if x['w'].lower().startswith(w.lower()):
            k += 1
            if k == n: return x['s'] + off
    raise SystemExit(f'mốc {at}')

starts = sorted([v['start'] for v in TL['segs'].values()] + [v['start'] for v in TL['otons'].values()] + [TL['speech_end'] + 0.2])
def next_start(t):
    for x in starts:
        if x > t + 0.01: return x
    return TL['duration']

def pick(src, a, b, need):
    for v in by_src.get(src, []):
        if a - 0.5 <= v['start'] and v['end'] <= b + 0.5 and good(v) and group[v['id']] not in gused and v['end'] - v['start'] - 0.25 >= need:
            gused.add(group[v['id']]); return round(v['start'] + 0.12, 2)
    raise SystemExit(f'không còn cảnh {src} {a:.0f}-{b:.0f} dài {need:.1f} s')

new_by_seg = {}
for seg, items in spec.items():
    items = [[fix_at(it[0])] + it[1:] for it in items]
    ts_ = [t_of(it[0]) for it in items]
    out = []
    for i, it in enumerate(items):
        at, src = it[0], it[1]
        extra = it[3] if len(it) > 3 and it[3] else {}
        t0 = ts_[i]; t1 = ts_[i + 1] if i + 1 < len(items) else next_start(t0)
        need = t1 - t0
        if need < 1.0: raise SystemExit(f'{seg} {at}: cảnh {need:.2f} s')
        if src == 'ILLUS':
            out.append(dict(at=at, **extra)); continue
        f = foot[src]
        if f.get('kind') == 'image':
            if src in stills: raise SystemExit(f'ảnh {src} đã dùng')
            stills.add(src)
            out.append(dict(at=at, kind='still', src=src, year=int(f['year']), **({'motion': 'in'} | extra))); continue
        rng = it[2]
        if isinstance(rng, str) and '-' in rng:
            x = None
            for alt in rng.split('|'):
                a, b = alt.split('-')
                try:
                    x = pick(src, ts(a), ts(b), need); break
                except SystemExit:
                    continue
            if x is None: raise SystemExit(f'{seg} {at}: không còn cảnh {src} {rng} dài {need:.1f} s')
        else:
            x = float(rng); v = shot_of(src, x)
            if v is None: raise SystemExit(f'{src}@{x} chưa có trong danh mục')
            if x + need > v['end'] - 0.05:
                x = round(max(v['start'] + 0.1, v['end'] - 0.1 - need), 2)
                if x + need > v['end'] - 0.05: raise SystemExit(f'{seg} {at}: {src}@{v["start"]} chỉ {v["end"]-v["start"]:.1f} s, cần {need:.1f} s')
            gused.add(group[v['id']])
        out.append(dict(at=at, kind='clip', src=src, **{'in': x}, year=int(f['year']), **extra))
    new_by_seg[seg] = out

res = []; done = set()
for s in edl['scenes']:
    sg = seg_of(s['at'])
    if sg in spec:
        if sg not in done:
            res += new_by_seg[sg]; done.add(sg)
        continue
    res.append(s)
for sg in spec:
    if sg not in done: raise SystemExit(f'đoạn {sg} không có cảnh cũ để thay')
ids = {s['id'] for s in res if 'id' in s}
n = 0
for s in res:
    if 'id' not in s:
        while True:
            n += 1; cand = f'p{n:03d}'
            if cand not in ids: break
        s['id'] = cand; ids.add(cand)
edl['scenes'] = [{'id': s['id'], **{k: v for k, v in s.items() if k != 'id'}} for s in res]
json.dump(edl, open(EP / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('vá', len(spec), 'đoạn;', len(res), 'cảnh')
