"""E005: với mỗi cặp trùng, xóa cảnh sau (hoặc cảnh trung tâm) và kéo dài cảnh clip liền trước nếu cú máy nguồn còn chỗ."""
import json, re, sys
from collections import Counter
from pathlib import Path
E = Path(sys.argv[1])
ed = json.load(open(E / 'edl.json')); sc = ed['scenes']; idx = {s['id']: i for i, s in enumerate(sc)}
epi = {s['id']: (s['start'], s['end'] - s['start']) for s in json.load(open(E / 'build/episode.json'))['scenes']}
sh = json.load(open(E / 'qa/shots.json'))
cat = {}
for x in sh.values():
    if x.get('vat') is None or x.get('hong') or x.get('chat_luong', 0) < 3: continue
    cat.setdefault(x['src'], []).append((x['start'], x['end']))
def span(s, dur): return (s['in'], s['in'] + dur * s.get('speed', 1))
used = {}
for s in sc:
    if s.get('src'): used.setdefault(s['src'], []).append((s['id'],) + span(s, epi[s['id']][1]))
t = open(E / 'qa/plan_lint.md').read().split('## Cảnh báo')[0]
pairs = re.findall(r'- (s\d+) và (s\d+): hình gần như trùng', t)
deg = Counter(x for p in pairs for x in p)
cover = []
left = list(pairs)
while left:
    k = max({x for p in left for x in p} - {'s001', 's254'}, key=lambda x: (deg[x], idx[x]))
    cover.append(k); left = [p for p in left if k not in p]
drop = set()
for k in cover:
    i = idx[k]; p = sc[i - 1]
    if i == 0 or p['kind'] != 'clip' or p['id'] in drop: print(k, 'không gộp được (trước không phải clip)'); continue
    dur = epi[p['id']][1] + epi[k][1]
    if dur > 10: print(k, 'không gộp: cảnh gộp', round(dur, 1), 's'); continue
    a, b = span(p, dur)
    shot = [(s0, e) for s0, e in cat.get(p['src'], []) if s0 - 0.05 <= p['in'] < e]
    if not shot or b > shot[0][1] - 0.05: print(k, 'không gộp: vượt cú máy', p['src'], p['in'], round(b, 1), shot); continue
    if any(o != p['id'] and o != k and u < b and v > a for (o, u, v) in used.get(p['src'], [])): print(k, 'không gộp: chồng đoạn'); continue
    drop.add(k); print(k, '-> gộp vào', p['id'], round(dur, 1), 's')
ed['scenes'] = [s for s in sc if s['id'] not in drop]
json.dump(ed, open(E / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('xóa', sorted(drop))
