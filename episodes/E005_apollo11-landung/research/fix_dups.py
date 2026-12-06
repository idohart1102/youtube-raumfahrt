"""E005: cấp lại cảnh sau của mỗi cặp 'hình gần như trùng' trong qa/plan_lint.md; chặn ±6 s quanh đoạn cũ của cả hai cảnh."""
import json, re, sys
from pathlib import Path
E = Path(sys.argv[1])
ed = json.load(open(E / 'edl.json')); S = {s['id']: s for s in ed['scenes']}
epi = {s['id']: s['end'] - s['start'] for s in json.load(open(E / 'build/episode.json'))['scenes']}
sh = json.load(open(E / 'qa/shots.json'))
cat = {}
for x in sh.values():
    if x.get('vat') is None or x.get('hong') or x.get('chat_luong', 0) < 3: continue
    cat.setdefault(x['src'], []).append((x['start'], x['end']))
banp = E / 'qa/edl_ban.json'; ban = json.load(open(banp))
used = {}
for s in ed['scenes']:
    if s.get('src'): used.setdefault(s['src'], []).append((s['in'], s['in'] + epi.get(s['id'], 5) * s.get('speed', 1)))
t = open(E / 'qa/plan_lint.md').read().split('## Cảnh báo')[0]
pairs = re.findall(r'- (s\d+) và (s\d+): hình gần như trùng', t)
for a, b in pairs:
    for k in (a, b):
        x = S.get(k)
        if x and x.get('src'):
            ban.append([x['src'], x['in'] - 6, x['in'] + epi[k] * x.get('speed', 1) + 6])
for b0 in ban: used.setdefault(b0[0], []).append((b0[1], b0[2]))
def take(src, lo, hi, need, gap=0.2):
    for s0, e in sorted(cat.get(src, [])):
        if e <= lo or s0 >= hi or e - s0 < need + 0.3: continue
        busy = sorted((u, v) for u, v in used.get(src, []) if v > s0 - gap and u < e + gap)
        a = max(s0, lo) + 0.15
        for u, v in busy + [(e - 0.1 + gap, e + gap)]:
            if a + need <= u - gap: break
            a = max(a, v + gap)
        if a + need <= min(e, hi) - 0.1:
            used.setdefault(src, []).append((a, a + need)); return round(a, 2)
POOLS = {'F01': [('F01', 1750, 2175, .5), ('F03', 640, 830, .5)], 'F03': [('F03', 640, 830, .5), ('F01', 1750, 2175, .5)],
         'F04': [('F04', 2272, 2366, 1), ('F03', 840, 1000, 1), ('F01', 2238, 2375, 1)], 'F05': [('F05', 0, 138, 1)], 'F07': [('F07', 37, 120, 1), ('F07', 140, 330, 1)]}
done = set(); n = 0
for a, b in pairs:
    if b in done or a in done or b in ('s001', 's254'):
        b = a if b in ('s001', 's254') else b
    if b in done: continue
    x = S[b]; done.add(b)
    pool = POOLS.get(x['src'], [])
    if x.get('stand_in') and x['src'] in ('F03', 'F04') and x['in'] > 1000:
        pool = [(x['src'], 1100, 1800, 1)]
    got = None
    for src, lo, hi, sp in pool:
        r = take(src, lo, hi, epi[b] * sp)
        if r is not None: got = (src, r, sp); break
    print(b, x['src'], x['in'], '->', got)
    if got:
        x['src'], x['in'] = got[0], got[1]
        if got[2] != 1: x['speed'] = got[2]
        else: x.pop('speed', None)
        n += 1
json.dump(ban, open(banp, 'w')); json.dump(ed, open(E / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('đổi', n)
