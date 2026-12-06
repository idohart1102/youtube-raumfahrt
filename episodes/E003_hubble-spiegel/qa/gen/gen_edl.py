"""Sinh edl.json E003 từ bảng phủ + danh mục cảnh + timeline (Opus, Pha 1)."""
import json, re, sys
from pathlib import Path
import yaml

EP = Path('/Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel')
tl = json.load(open(EP / 'build/timeline.json'))
shots = json.load(open(EP / 'qa/shots.json'))
foot = yaml.safe_load(open(EP / 'footage.yaml'))
edl = json.load(open(EP / 'edl.json'))

def ts(x):
    m, s = x.split(':'); return int(m) * 60 + float(s)

cov = {}
for l in open(EP / 'coverage.md').read().splitlines():
    if l.startswith('| ch'):
        m = l.split('|'); cov[m[1].strip()] = (m[3].strip(), m[4].strip())

def good(sh):
    if sh.get('hong'): return False
    if len((sh.get('chu') or '').strip()) > 12: return False
    if sh.get('chat_luong', 3) < 3: return False
    return sh['end'] - sh['start'] >= 2.2

by_src = {}
for k, v in shots.items():
    v['id'] = k; by_src.setdefault(v['src'], []).append(v)
for v in by_src.values(): v.sort(key=lambda s: s['start'])
used = set()
group = {}
for src, lst in by_src.items():
    g = 0; prev = None
    for sh in lst:
        if not (prev and sh.get('split') and prev.get('split') and abs(sh['start'] - prev['end']) < 0.05):
            g += 1
        group[sh['id']] = f'{src}#{g}'; prev = sh
gused = set()
EXCL = {'F25@14.8'}
def mark(sh):
    used.add(sh['id']); srcn[sh['src']] = srcn.get(sh['src'], 0) + 1
import os
BAN = set(json.load(open('/private/tmp/claude-501/ban.json'))) if os.path.exists('/private/tmp/claude-501/ban.json') else set()
srcn = {}
SRC_MAX = {'F14': 1}
def free(sh):
    if sh['id'] in used or sh['id'] in BAN or group[sh['id']] in gused: return False
    if any(sh['id'].startswith(e) for e in EXCL): return False
    if srcn.get(sh['src'], 0) >= SRC_MAX.get(sh['src'], 999): return False
    return True
# giữ trước khúc cho tiếng gốc
for k, o in tl['otons'].items():
    for sh in by_src[o['src']]:
        if sh['end'] > o['in'] and sh['start'] < o['in'] + o['dur'] + 1.5: gused.add(group[sh['id']])


def pool_from(refs):
    out = []
    for part in refs.split(';'):
        part = part.strip()
        m = re.match(r'^(F\d+)\s+(\d+:\d+(?:\.\d+)?)-(\d+:\d+(?:\.\d+)?)$', part)
        if m:
            a, b = ts(m.group(2)), ts(m.group(3))
            out += [('clip', s) for s in by_src.get(m.group(1), []) if s['start'] >= a - 1 and s['end'] <= b + 1 and good(s)]
        elif re.match(r'^F\d+$', part):
            out.append(('still', part))
    return out

FALL = {
    1990: 'F33 2:00-2:50; F33 9:30-10:20; F06 21:00-27:00; F06 30:00-33:00; F06 36:00-39:00',
    1993: 'F09 14:00-15:45; F15 11:55-12:55; F05 0:40-1:10; F15 5:10-6:55; F09 21:00-22:30; F11 0:30-2:10',
    2026: 'F26 0:00-1:30',
}
def era(seg):
    ch = int(seg[2:4])
    return 2026 if ch == 8 else (1993 if ch in (0, 5, 6, 7) else 1990)

scenes = []
def add(at_t, **kw):
    scenes.append(dict(_t=round(at_t, 3), **kw))

def year_of(src):
    return int(foot[src]['year'])

def fill(t0, t1, pool, seg, maxlen=5.5, first_min=0.0):
    t = t0
    fb = None
    while t1 - t > 0.05:
        rem = t1 - t
        item = None
        while pool:
            cand = pool.pop(0)
            if cand[0] == 'clip' and not free(cand[1]): continue
            if cand[0] == 'still' and cand[1] in used: continue
            item = cand; break
        if item is None:
            if fb is None:
                fb = pool_from(FALL[era(seg)])
            while fb:
                cand = fb.pop(0)
                if cand[0] == 'clip' and free(cand[1]): item = cand; break
            if item is None:
                raise SystemExit(f'hết hình cho {seg} lúc {t:.1f}')
        if item[0] == 'still':
            L = min(rem, 5.5)
            if rem - L < 2.2: L = rem
            used.add(item[1])
            extra = {'F23': {'motion': 'none', 'anchor': {'x': 0.5, 'y': 0.0}}, 'F21': {'anchor': {'x': 0.5, 'y': 0.35}}}.get(item[1], {})
            add(t, kind='still', src=item[1], **({'motion': 'in'} | extra), year=year_of(item[1]), _seg=seg)
            t += L; continue
        sh = item[1]; mark(sh)
        avail = sh['end'] - sh['start'] - 0.3
        L = min(avail, max(maxlen, first_min))
        if rem - L < 2.2:
            L = rem if rem <= avail else min(avail, rem - 2.2)
        if L < 2.0 and rem > L:  # shot quá ngắn so với chỗ còn lại: bỏ
            continue
        add(t, kind='clip', src=sh['src'], **{'in': round(sh['start'] + 0.15, 2)}, year=year_of(sh['src']), _seg=seg, _shot=sh['id'], _len=L)
        t += L
        first_min = 0.0

def shot_at(src, x):
    for s in by_src[src]:
        if s['start'] <= x < s['end']: return s
    raise SystemExit(f'không có cảnh danh mục {src} @ {x}')

# ---- danh sách mục theo thời gian
items = [(v['start'], 'seg', k) for k, v in tl['segs'].items()] + [(v['start'], 'oton', k) for k, v in tl['otons'].items()]
items.sort()
END = tl['duration']
spans = []
for i, (t0, typ, k) in enumerate(items):
    t1 = items[i + 1][0] if i + 1 < len(items) else END
    spans.append((t0, t1, typ, k))
spans[0] = (0.0,) + spans[0][1:]
ES = tl['speech_end'] + 0.2
lt0, lt1, ltyp, lk = spans[-1]
spans[-1] = (lt0, ES, ltyp, lk)
spans.append((ES, END, 'end', lk))
ch_starts = {c['start'] for c in tl['chapters']}

ILLUS = json.load(open('/private/tmp/claude-501/illus.json'))

for (t0, t1, typ, k) in spans:
    if typ == 'end':
        add(t0, kind='black', year=2026, _seg='END')
        continue
    if typ == 'oton':
        o = tl['otons'][k]; src = o['src']; x = o['in'] - (o['start'] - t0)
        t = t0
        while t1 - t > 0.05:
            sh = shot_at(src, x + 0.05); used.add(sh['id'])
            L = min(sh['end'] - x - 0.03, t1 - t)
            if 0 < t1 - t - L < 1.05: L = max(1.05, t1 - t - 1.05)
            add(t, kind='clip', src=src, **{'in': round(x, 2)}, year=year_of(src), speaker_shot=True, _seg=k, _shot=sh['id'], _len=L)
            t += L; x = sh['end'] + 0.02 if L >= sh['end'] - x - 0.05 else x + L
        continue
    refs, kind = cov[k]
    if k == 'ch00_1':  # hình mở h1 + cảnh 2 khác cú máy, chuyển cảnh ở giây 6
        sh = shot_at('F05', 180.0); mark(sh)
        hin = 179.83
        add(0.0, kind='clip', src='F05', **{'in': round(hin, 2)}, year=1993, _seg=k, _shot=sh['id'])
        fill(5.4, t1, pool_from(refs), k)
        continue
    if kind == 'minh họa':
        il = ILLUS[k]
        Lmax = il.get('max', 14.0)
        L = min(t1 - t0, Lmax)
        if t1 - t0 - L < 2.5: L = t1 - t0
        add(t0, kind='illus', year=il['year'], illus=il['illus'], illus_reason=il['reason'], _seg=k, **({'depth': True} if il.get('depth') else {}))
        if L < t1 - t0:
            fill(t0 + L, t1, pool_from(il.get('after', '')), k)
        continue
    first_min = 3.6 if any(abs(t0 - c) < 0.9 for c in ch_starts) else 0.0
    fill(t0, t1, pool_from(refs), k, first_min=first_min)

# ---- mốc at: neo vào đoạn + lệch giây
seg_start = {k: v['start'] for k, v in tl['segs'].items()}
oton_start = {k: v['start'] for k, v in tl['otons'].items()}
out = []
SHOTMAP = {}
CAPS = {('ch01_6', 'illus'): 'Licht vom Spiegelrand trifft neben dem Brennpunkt der Mitte',
        ('ch02_2', 'illus'): 'Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981',
        ('ch04_2', 'F13'): 'Die neue Kamera WFPC2 im Reinraum, 1993',
        ('ch04_5', 'F13'): 'COSTAR mit kleinen Spiegeln an ausklappbaren Armen',
        ('ch07_2', 'F20'): 'Galaxie M100 vor und nach der Reparatur, 1993'}
capdone = set()
for s_ in scenes:
    key = (s_['_seg'], 'illus' if s_['kind'] == 'illus' else s_.get('src'))
    if key in CAPS and key not in capdone:
        s_['caption'] = CAPS[key]; capdone.add(key)
for i, s in enumerate(scenes):
    t = s.pop('_t'); seg = s.pop('_seg'); SHOTMAP[f's{i + 1:03d}'] = s.pop('_shot', None); s.pop('_len', None)
    if seg == 'END':
        s2 = {'id': f's{i + 1:03d}', 'at': 'end+0.2'}; s2.update(s); out.append(s2); continue
    base = oton_start.get(seg, seg_start.get(seg))
    off = t - base
    if i == 0: at = 'ch00_1-0.8' if False else 'ch00_1'
    else: at = seg if abs(off) < 0.02 else f'{seg}{"+" if off >= 0 else "-"}{abs(off):.2f}'
    if i == 0:
        s2 = {'id': 's001', 'at': 'ch00_1'}
    else:
        s2 = {'id': f's{i + 1:03d}', 'at': at}
    s2.update(s); out.append(s2)
# cảnh 1 bắt đầu ở 0 (lead-in), giữ neo ch00_1 nhưng lệch -0.8
out[0]['at'] = 'ch00_1-0.80'
edl['scenes'] = out
edl['year'] = 1993
edl['otons'] = {'o01': {'speaker': True}, 'o02': {'speaker': True}, 'o03': {'speaker': True}}
edl['music'] = [
    {'file': 'tension/dark-pulse-the-empty-moons-of-jupiter.mp3', 'from': 'ch00_1-0.8', 'to': 'ch01_1-1.0', 'gain_db': -20},
    {'file': 'neutral/bed-laniakea.mp3', 'from': 'ch01_1-1.0', 'to': 'ch02_1', 'gain_db': -23},
    {'file': 'mystery/space-ambient-event-horizon.mp3', 'from': 'ch02_1', 'to': 'ch03_1'},
    {'file': 'mystery/space-ambient-aether.mp3', 'from': 'ch03_1', 'to': 'ch04_4'},
    {'file': 'neutral/bed-icelandic-arpeggios.mp3', 'from': 'ch04_4', 'to': 'ch05_1', 'gain_db': -23},
    {'file': 'tension/slow-pulse-false-vacuum-decay.mp3', 'from': 'ch05_1', 'to': 'ch06_5'},
    {'file': 'hopeful/restrained-beyond.mp3', 'from': 'ch06_5', 'to': 'ch07_1'},
    {'file': 'calm/reflective-pulsar.mp3', 'from': 'ch07_1', 'to': 'ch08_1'},
    {'file': 'calm/reflective-natural-light.mp3', 'from': 'ch08_1', 'to': 'video_end', 'fade_out': 4.0},
]
edl['cards'] = []; edl['quotes'] = []
edl['sfx'] = [
 {'name': 'whoosh', 'at': 'ch00_1:lässt', 'vol': 0.35},
 {'name': 'subhit', 'at': 'ch00_2:2,2', 'vol': 0.45},
 {'name': 'subhit', 'at': 'ch00_3:1,3', 'vol': 0.4},
 {'name': 'whoosh', 'at': 'ch01_1', 'vol': 0.3},
 {'name': 'subhit', 'at': 'ch01_1:hebt', 'vol': 0.5},
 {'name': 'clunk', 'at': 'ch01_4:hebt', 'vol': 0.35},
 {'name': 'clunk', 'at': 'ch01_4:Arm', 'vol': 0.35},
 {'name': 'subhit', 'at': 'ch01_5:Schleier', 'vol': 0.4},
 {'name': 'whoosh', 'at': 'ch02_1', 'vol': 0.3},
 {'name': 'subhit', 'at': 'ch02_2:landete', 'vol': 0.45},
 {'name': 'clunk', 'at': 'ch02_2:Unterlegscheiben', 'vol': 0.3},
 {'name': 'whoosh', 'at': 'ch03_1', 'vol': 0.3},
 {'name': 'whoosh', 'at': 'ch04_1', 'vol': 0.3},
 {'name': 'clunk', 'at': 'ch04_4:klappen', 'vol': 0.3},
 {'name': 'whoosh', 'at': 'ch05_1', 'vol': 0.3},
 {'name': 'subhit', 'at': 'ch05_1:startet', 'vol': 0.55},
 {'name': 'clunk', 'at': 'ch05_3:greift', 'vol': 0.4},
 {'name': 'quindar_in', 'at': 'o02-0.30', 'vol': 0.25},
 {'name': 'quindar_out', 'at': 'o02$+0.05', 'vol': 0.25},
 {'name': 'whoosh', 'at': 'ch06_1', 'vol': 0.3},
 {'name': 'clunk', 'at': 'ch06_2:Riegel', 'vol': 0.35},
 {'name': 'whoosh', 'at': 'ch06_3:lässt', 'vol': 0.3},
 {'name': 'clunk', 'at': 'ch06_5:schiebt', 'vol': 0.4},
 {'name': 'whoosh', 'at': 'ch07_1', 'vol': 0.3},
 {'name': 'subhit', 'at': 'ch07_1:Kein', 'vol': 0.45},
 {'name': 'whoosh', 'at': 'ch08_1', 'vol': 0.3},
]
edl['bed'] = [{'name': 'static', 'from': 'o02-0.3', 'to': 'o02$'}]
json.dump(edl, open(EP / 'edl.json', 'w'), ensure_ascii=False, indent=1)
json.dump(SHOTMAP, open('/private/tmp/claude-501/shotmap.json', 'w'))
print(len(out), 'cảnh;', sum(1 for s in out if s['kind'] == 'illus'), 'minh họa;', sum(1 for s in out if s['kind'] == 'still'), 'ảnh tĩnh')
