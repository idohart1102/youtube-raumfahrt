import json, re, sys
from pathlib import Path
EP = Path(sys.argv[1]); edl = json.load(open(EP / 'edl.json')); S = {s['id']: s for s in edl['scenes']}
t = open(EP / 'qa/plan_lint.md').read().split('## Cảnh báo')[0]
ban = json.load(open(EP / 'qa/edl_ban.json')) if (EP / 'qa/edl_ban.json').exists() else []
n = 0
for a, b in re.findall(r'- (s\d+) và (s\d+): hình gần như trùng', t):
    s = S[b]
    if s.get('src') and [s['src'], s['in'], s['in'] + 8] not in ban:
        ban.append([s['src'], s['in'] - 2, s['in'] + 10]); n += 1
json.dump(ban, open(EP / 'qa/edl_ban.json', 'w')); print('ban +', n, 'total', len(ban))
