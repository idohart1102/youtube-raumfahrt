import json, re, pathlib, sys
sys.path.insert(0, 'core/scripts')
import rz

ep = rz.episode_dir('E012')
parts = ['ch00_ch01', 'ch02_ch03', 'ch04_ch05', 'ch06_ch07', 'ch08_ch09', 'ch10']
all_scenes = []
all_bars = {}
all_illus = []

def norm_motion(m, s):
    if m is None:
        return None
    if isinstance(m, str):
        mp = {'push_in': 'in', 'push-in': 'in', 'zoom_in': 'in', 'pull_out': 'out', 'pull-out': 'out',
              'pan_left': 'left', 'pan-left': 'left', 'pan_right': 'right', 'pan-right': 'right',
              'drift_left': 'left', 'drift_right': 'right', 'static': 'none', 'still': 'none',
              'in': 'in', 'out': 'out', 'left': 'left', 'right': 'right', 'none': 'none', 'auto': 'auto'}
        return mp.get(m.lower().strip(), 'auto')
    if isinstance(m, dict):
        t = str(m.get('type') or m.get('dir') or 'auto').lower()
        if 'focus' in m and isinstance(m['focus'], list) and len(m['focus']) == 2 and 'anchor' not in s:
            s['anchor'] = {'x': float(m['focus'][0]), 'y': float(m['focus'][1])}
        elif 'focus' in m and isinstance(m['focus'], dict) and 'anchor' not in s:
            s['anchor'] = m['focus']
        return norm_motion(t, s)
    return 'auto'

def norm_img_id(val):
    if not val:
        return ''
    v = str(val).strip()
    if v.startswith('img/'):
        v = v[4:]
    if v.endswith('.png'):
        v = v[:-4]
    return v

for name in parts:
    txt = (ep / 'qa' / 'edl_parts' / f'{name}_raw.txt').read_text(encoding='utf-8')
    m = re.search(r'```json\s*(\{.*?\})\s*```', txt, re.S) or re.search(r'(\{.*\})', txt, re.S)
    d = json.loads(m.group(1))
    cb = d.get('chapter_bars')
    if isinstance(cb, dict):
        for k, v in cb.items():
            if isinstance(v, dict) and 'left' in v and 'right' in v:
                all_bars[k] = {'left': str(v['left']), 'right': str(v['right'])}
    elif isinstance(cb, list):
        for item in cb:
            if isinstance(item, dict):
                cid = item.get('ch') or item.get('id') or item.get('chapter')
                if cid:
                    all_bars[cid] = {'left': str(item.get('left', '')), 'right': str(item.get('right', ''))}
    for il in (d.get('illustrations_needed') or []):
        if isinstance(il, dict):
            il['_part'] = name
            all_illus.append(il)
    for s in (d.get('scenes') or []):
        ns = {
            'id': s.get('id'),
            'ch': s.get('ch'),
            'at': s.get('at'),
            'kind': s.get('kind'),
            'year': s.get('year') or 2024,
        }
        kind = ns['kind']
        if kind == 'clip':
            ns['src'] = s.get('src')
            ns['in'] = float(s.get('in') or 0.0)
            if s.get('push'):
                ns['push'] = True
        elif kind in ('still', 'doc'):
            ns['img'] = s.get('img') or s.get('src')
            if 'anchor' in s:
                if isinstance(s['anchor'], list) and len(s['anchor']) == 2:
                    ns['anchor'] = {'x': float(s['anchor'][0]), 'y': float(s['anchor'][1])}
                elif isinstance(s['anchor'], dict):
                    ns['anchor'] = s['anchor']
            if 'motion' in s:
                ns['motion'] = norm_motion(s['motion'], ns)
            if kind == 'doc' and 'focus' in s and isinstance(s['focus'], dict):
                ns['focus'] = s['focus']
        elif kind == 'illus':
            il = s.get('illus') or {}
            method = il.get('method', 'c')
            if method == 'a':
                method = 'c'
            layers = []
            for ly in (il.get('layers') or []):
                if not isinstance(ly, dict):
                    continue
                img_id = norm_img_id(ly.get('img') or ly.get('src'))
                if not img_id:
                    continue
                role = ly.get('role', 'subject')
                if role == 'bg':
                    layers.append({'img': img_id, 'role': 'bg', 'x': 0.5, 'y': 0.5, 'w': 1.0})
                else:
                    w = float(ly.get('w') or ly.get('scale') or 0.6)
                    if w > 1.0:
                        w = w / 1920.0
                    x = float(ly.get('x', 0.5))
                    y = float(ly.get('y', 0.42))
                    if x > 1.0: x /= 1920.0
                    if y > 1.0: y /= 1080.0
                    layers.append({'img': img_id, 'role': 'subject', 'x': round(x, 3), 'y': round(y, 3), 'w': round(w, 3),
                                   **({'depth': ly['depth']} if 'depth' in ly else {})})
            if not any(l.get('role') != 'bg' for l in layers):
                layers.append({'img': f'placeholder_{ns["id"]}', 'role': 'subject', 'x': 0.5, 'y': 0.42, 'w': 0.6})
            nil = {'method': method, 'layers': layers}
            # Omit malformed callouts/brackets for now; we will add clean v5.9 callouts if needed after seeing exact schema
            if isinstance(il.get('callouts'), list):
                good_c = []
                for c in il['callouts']:
                    if isinstance(c, dict) and all(k in c for k in ('ax', 'ay', 'ex', 'ey', 'lx', 'text')):
                        good_c.append(c)
                if good_c:
                    nil['callouts'] = good_c
            if isinstance(il.get('brackets'), list):
                good_b = [b for b in il['brackets'] if isinstance(b, dict) and all(k in b for k in ('x', 'y', 'w', 'h'))]
                if good_b:
                    nil['brackets'] = good_b
            ns['illus'] = nil
            ns['illus_method'] = method
            ns['illus_reason'] = s.get('illus_reason') or s.get('why') or 'minh họa kỹ thuật 3D không có phim thật'
        # caption
        cap = s.get('caption')
        if isinstance(cap, dict):
            cap = cap.get('text', '')
        if isinstance(cap, str) and cap.strip():
            # remove forbidden ':' or '—' in caption if any, keep clean
            c_txt = cap.strip().replace(' · ', ', ').replace(':', ',')
            ns['caption'] = c_txt
        # infocard
        ic = s.get('infocard')
        if isinstance(ic, dict):
            if 'text' in ic:
                txt_ic = str(ic['text']).strip()
            else:
                parts_ic = [str(ic.get(k, '')).strip() for k in ('head', 'title', 'sub') if ic.get(k)]
                txt_ic = ' · '.join(parts_ic)
            if txt_ic:
                ns['infocard'] = {'type': ic.get('type', 'time'), 'text': txt_ic, 'at': (float(ic['at']) if isinstance(ic.get('at'), (int, float)) else 0.3)}
                ns.pop('caption', None)  # cannot have both infocard and caption
        # hero
        h = s.get('hero')
        if isinstance(h, dict):
            ns['hero'] = {
                'at': (float(h['at']) if isinstance(h.get('at'), (int, float)) else 0.3),
                'pos': h.get('pos', 'bl'),
                'kicker': str(h.get('kicker', '')),
                'head': str(h.get('head', '')),
                **({'sub': str(h['sub'])} if h.get('sub') else {}),
                **({'tone': h['tone']} if h.get('tone') else {}),
            }
        # stand_in / montage_ok / reuse_ok / era_ok
        for k in ('stand_in', 'montage_ok', 'reuse_ok', 'era_ok', 'fadeIn'):
            if k in s and s[k] is not None:
                ns[k] = s[k]
        all_scenes.append(ns)

# Sort scenes? Keep chapter order
music = [
    {"file": "tension/slow-pulse-rapid-unscheduled-disassembly.mp3", "from": "ch00_1-0.5", "to": "ch02_1-1.0", "gain_db": -22},
    {"file": "neutral/bed-icelandic-arpeggios.mp3", "from": "ch02_1-1.0", "to": "ch03_1-1.0", "gain_db": -23},
    {"file": "tension/cinematic-in-battery.mp3", "from": "ch03_1-1.0", "to": "ch04_1-1.0", "gain_db": -22},
    {"file": "tension/cinematic-standoff.mp3", "from": "ch04_1-1.0", "to": "ch05_1-1.0", "gain_db": -22},
    {"file": "mystery/space-ambient-singularity.mp3", "from": "ch05_1-1.0", "to": "ch06_1-1.0", "gain_db": -22},
    {"file": "tension/ambient-obon-fog.mp3", "from": "ch06_1-1.0", "to": "ch07_1-1.0", "gain_db": -22},
    {"file": "mystery/space-ambient-aether.mp3", "from": "ch07_1-1.0", "to": "ch08_1-1.0", "gain_db": -22},
    {"file": "calm/reflective-red-shift.mp3", "from": "ch08_1-1.0", "to": "ch09_1-1.0", "gain_db": -23},
    {"file": "calm/reflective-natural-light.mp3", "from": "ch09_1-1.0", "to": "ch10_1-1.0", "gain_db": -23},
    {"file": "hopeful/ambient-spaghettification.mp3", "from": "ch10_1-1.0", "to": "video_end", "gain_db": -22},
]

edl = {
    "year": 2024,
    "chapter_bars": all_bars,
    "scenes": all_scenes,
    "cards": [],
    "quotes": [],
    "music": music,
    "sfx": [],
    "bed": []
}

out = ep / 'qa' / 'edl_parts' / 'merged_draft.json'
out.write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding='utf-8')
(ep / 'qa' / 'edl_parts' / 'all_illus.json').write_text(json.dumps(all_illus, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"Merged {len(all_scenes)} scenes, {len(all_bars)} chapter_bars, {len(all_illus)} illus specs -> {out}")
