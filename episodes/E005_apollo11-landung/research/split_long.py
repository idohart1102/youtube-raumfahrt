import json, re, sys
from pathlib import Path
EP = Path(sys.argv[1])
ep = json.load(open(EP / 'build/episode.json')); real = {s['id']: (s['start'], s['end']) for s in ep['scenes']}
edl = json.load(open(EP / 'edl.pass1.json')); out = []; n = 0
end_speech = json.load(open(EP / 'build/timeline.json'))['speech_end']
for sc in edl['scenes']:
    out.append(sc)
    a, b = real.get(sc['id'], (0, 0)); d = b - a
    lim = 14.5 if sc['kind'] == 'illus' else 7.0 if sc['kind'] == 'still' else 7.2
    if d > lim and sc['kind'] in ('clip', 'still', 'illus'):
        k = int(d // 5.5)
        for j in range(1, k + 1):
            off = round(j * d / (k + 1), 2)
            base = sc['at']; m = re.match(r'(.*?)([+-]\d+\.\d+)$', base)
            at = f'{m[1]}+{float(m[2]) + off:.2f}' if m else f'{base}+{off:.2f}'
            new = dict(at=at, kind='clip', year=1969, chpool=sc.get('chpool', 'ch04'))
            out.append(new); n += 1
for i, sc in enumerate(out, 1):
    sc['id'] = f's{i:03d}'
edl['scenes'] = out
json.dump(edl, open(EP / 'edl.pass1.json', 'w'), ensure_ascii=False, indent=1)
tmp = json.loads(json.dumps(edl))
for sc in tmp['scenes']:
    if sc['kind'] == 'clip':
        sc.pop('want', None); sc.pop('chpool', None); sc['src'] = 'F01'; sc['in'] = 1919.0
json.dump(tmp, open(EP / 'edl.json', 'w'), ensure_ascii=False, indent=1)
print('split added', n)
