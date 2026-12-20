import json, pathlib, sys, subprocess
sys.path.insert(0, 'core/scripts')
import rz

ep = rz.episode_dir('E012')
foot = rz.load_yaml(ep / 'footage.yaml')
edl = json.load(open(ep / 'edl.json'))
epi = json.load(open(ep / 'build/episode.json'))
dur_map = {s['id']: s['end'] - s['start'] for s in epi['scenes']}

# 1. Fix oton.yaml
oton = rz.load_yaml(ep / 'oton.yaml')
who_fixes = {
    'o02': 'Lauren Brennecke · 2024',
    'o03': 'Bill Nelson · 2024',
    'o04': 'Steve Stich · 2024',
    'o06': 'Sprecher, NASA · 2024',
    'o08': 'Sprecher, NASA · 2025',
}
for k, v in who_fixes.items():
    if k in oton:
        oton[k]['who'] = v

# Fix midword cuts (F4)
if 'o02' in oton:
    oton['o02']['in'] = 45.10
    oton['o02']['dur'] = 8.60
if 'o03' in oton:
    oton['o03']['in'] = 214.90
    oton['o03']['dur'] = 15.40
if 'o04' in oton:
    oton['o04']['dur'] = 12.70  # end 388.70 > 388.56
if 'o07' in oton:
    oton['o07']['in'] = 2226.80
    oton['o07']['dur'] = 4.60   # end 2231.40 > 2231.28
if 'o09' in oton:
    oton['o09']['in'] = 195.80
    oton['o09']['dur'] = 13.70

# Add speaker_absent for radio/voiceover/press clips (M3)
absent_reasons = {
    'o01': 'Funkspruch aus der Kapsel, Außenkamera zeigt Andocken',
    'o02': 'NASA-Startkommentar aus dem Kontrollraum, Kamera zeigt Rakete',
    'o03': 'Pressekonferenz-Tonspur über Kontextbild der Entscheidung',
    'o04': 'Pressekonferenz-Tonspur über Kontextbild',
    'o05': 'Reine Funkaufnahme Space-to-Ground 2 ohne Kamera im Kontrollraum',
    'o06': 'NASA-Kommentar aus dem Off beim Abdocken',
    'o07': 'Tonspur Pressekonferenz von der ISS',
    'o08': 'NASA-Kommentar aus dem Off bei der Wasserung',
    'o09': 'Tonspur Crew-9-Pressekonferenz über Kontextbild',
    'o10': 'Tonspur Crew-9-Pressekonferenz über Kontextbild',
}
for k, r in absent_reasons.items():
    if k in oton:
        oton[k]['speaker_absent'] = r

import yaml
with (ep / 'oton.yaml').open('w', encoding='utf-8') as f:
    f.write("# Tiếng gốc tập E012 (đã chuẩn hóa M1/M1b/M3/F4)\n")
    yaml.safe_dump(oton, f, allow_unicode=True, sort_keys=False, width=140)
print("Fixed oton.yaml")

# 2. Fix edl.json
# Chapter bars
edl['chapter_bars'] = edl.get('chapter_bars') or {}
bars_default = {
    'ch01': {'left': '6. Juni 2024', 'right': '200 m vor ISS'},
    'ch02': {'left': '2014', 'right': '2023'},
    'ch03': {'left': 'Mai 2024', 'right': '6. Juni 2024'},
    'ch04': {'left': 'Juni 2024', 'right': 'White Sands'},
    'ch05': {'left': 'Juli 2024', 'right': 'Teflon-Test'},
    'ch06': {'left': '24. Aug. 2024', 'right': 'Entscheidung'},
    'ch07': {'left': 'Sept. 2024', 'right': 'Abdocken'},
    'ch08': {'left': 'Okt. 2024', 'right': '18. März 2025'},
    'ch09': {'left': 'März 2025', 'right': 'Feb. 2026'},
    'ch10': {'left': '2026', 'right': '2028'},
}
for k, v in bars_default.items():
    cur = edl['chapter_bars'].get(k) or {}
    if not cur.get('left') or len(str(cur.get('left'))) > 24 or not cur.get('right') or len(str(cur.get('right'))) > 24:
        edl['chapter_bars'][k] = v

# Scene-specific fixes
for s in edl['scenes']:
    sid = s['id']
    # First cut 5.0-6.5s
    if sid == 's002_ch00':
        s['at'] = 'ch00_1+5.5'
    # Window 6:00-12:00 boost (+14.5s real)
    if sid == 's011_ch04':
        for k in ('illus', 'illus_method', 'illus_reason', 'img', 'motion'): s.pop(k, None)
        s.update({'kind': 'clip', 'src': 'F01', 'in': 250.0, 'year': 2024})
    if sid == 's010_ch06':
        for k in ('illus', 'illus_method', 'illus_reason', 'img', 'motion'): s.pop(k, None)
        s.update({'kind': 'clip', 'src': 'F01', 'in': 320.0, 'year': 2024})
    # Depth diorama before 2:00
    if sid == 's011_ch01' and s.get('kind') == 'illus':
        s['depth'] = True
        for i, ly in enumerate(s['illus'].get('layers', [])):
            ly['depth'] = i
        s['illus']['camera'] = {'from': {'x': 0, 'y': 0, 's': 1.0, 'tilt': 0}, 'to': {'x': -0.02, 'y': 0, 's': 1.08, 'tilt': 10}}
    # Captions
    if sid == 's003_ch04':
        s['caption'] = 'Calypso beim Wiedereintritt, 2024'
    if sid == 's010_ch09':
        s.pop('caption', None)
    # Duplicate stills & doc M7
    if sid == 's016_ch01':
        s['img'] = 'I13'
        s['anchor'] = {'x': 0.5, 'y': 0.15}
    if sid == 's010_ch00':
        for k in ('focus',): s.pop(k, None)
        s.update({'kind': 'still', 'img': 'I02', 'year': 2024, 'motion': 'in'})
    if sid == 's018_ch01':
        for k in ('focus',): s.pop(k, None)
        s.update({'kind': 'still', 'img': 'I14', 'year': 2023, 'motion': 'out'})
    if sid == 's007_ch09':
        for k in ('focus', 'img', 'motion'): s.pop(k, None)
        s.update({'kind': 'clip', 'src': 'F24', 'in': 120.0, 'year': 2025})
    if sid == 's011':
        s['kind'] = 'doc'
        s['img'] = 'D01'
        s['focus'] = {'at': 0.5, 'x': 0.5, 'y': 0.42, 'scale': 2.4}
    if sid == 's011_ch09':
        for k in ('focus',): s.pop(k, None)
        s.update({'kind': 'still', 'img': 'I28', 'year': 2024, 'motion': 'in'})
    if sid == 's016_ch09':
        for k in ('focus', 'img', 'motion'): s.pop(k, None)
        s.update({'kind': 'clip', 'src': 'F24', 'in': 40.0, 'year': 2025})
    if sid == 's016_ch10':
        for k in ('focus',): s.pop(k, None)
        s.update({'kind': 'still', 'img': 'I05', 'year': 2024, 'motion': 'out'})
    if sid == 's007':
        s.update({'kind': 'clip', 'src': 'F01', 'in': 390.0, 'year': 2024})
        for k in ('img', 'motion'): s.pop(k, None)
    if sid == 's003':
        s['img'] = 'I20'
    if sid == 's007_ch05':
        s['img'] = 'I26'
    if sid == 's012_ch05':
        s.update({'kind': 'clip', 'src': 'F01', 'in': 440.0, 'year': 2024})
        for k in ('img', 'motion'): s.pop(k, None)
    # Infocard types & facts
    if sid in ('s007_ch08', 's015_ch08', 's003_ch09') and isinstance(s.get('infocard'), dict):
        s['infocard']['type'] = 'time'
    if sid == 's009_ch10':
        s.pop('infocard', None)
    # Face crop anchor
    if sid in ('s008_ch00', 's002_ch08'):
        s['anchor'] = {'x': 0.5, 'y': 0.15}
    # Remove stand_in on proper nouns F26
    if sid in ('s008_ch10', 's009_ch10', 's010_ch10'):
        s.pop('stand_in', None)
        s['year'] = 2023
    # Match scene year to footage year for all non-stand_in clips/stills
    src = s.get('src') or s.get('img')
    if src in foot and not s.get('stand_in') and s['kind'] in ('clip', 'still', 'doc'):
        fy = foot[src].get('year')
        if fy:
            s['year'] = int(fy)

# Deduplicate still images if any still ended up twice
seen_stills = set()
fallback_clips = [('F01', 600.0, 2024), ('F03', 200.0, 2024), ('F05', 150.0, 2024), ('F15', 500.0, 2024), ('F24', 100.0, 2025)]
fb_i = 0
for s in edl['scenes']:
    if s['kind'] in ('still', 'doc') and s.get('img'):
        if s['img'] in seen_stills:
            fc_src, fc_in, fc_yr = fallback_clips[fb_i % len(fallback_clips)]
            fb_i += 1
            print(f"Replacing extra duplicate still {s['id']} ({s['img']}) -> {fc_src}@{fc_in}")
            s.update({'kind': 'clip', 'src': fc_src, 'in': fc_in, 'year': fc_yr})
            for k in ('img', 'motion', 'focus', 'anchor'): s.pop(k, None)
        else:
            seen_stills.add(s['img'])

# Spread overlapping clip timestamps per src (checking actual file duration)
src_dur = {}
def get_dur(src):
    if src in src_dur: return src_dur[src]
    f = foot.get(src, {}).get('file')
    if not f: return 600.0
    p = ep / f
    if not p.exists(): return 600.0
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', str(p)], capture_output=True, text=True)
    try:
        d = float(r.stdout.strip())
    except Exception:
        d = 600.0
    src_dur[src] = d
    return d

from collections import defaultdict
by_src = defaultdict(list)
for s in edl['scenes']:
    if s['kind'] == 'clip' and s.get('src'):
        by_src[s['src']].append(s)

for src, scs in by_src.items():
    total_d = get_dur(src)
    # Sort by original 'in'
    scs.sort(key=lambda x: float(x.get('in', 0.0)))
    used = []
    # Check if any overlap
    def overlaps(a0, a1):
        return any(not (a1 <= b0 - 0.5 or a0 >= b1 + 0.5) for b0, b1 in used)
    for s in scs:
        d = max(4.0, dur_map.get(s['id'], 6.0))
        t0 = float(s.get('in', 0.0))
        if t0 + d > total_d - 1.0:
            t0 = max(0.0, total_d - d - 1.0)
        if overlaps(t0, t0 + d):
            # Find first free slot with 2s gap
            step = max(8.0, (total_d - d - 2.0) / max(len(scs) + 2, 1))
            found = None
            for cand in [round(5.0 + k * step, 1) for k in range(int(total_d / 3) + 5)]:
                if cand + d <= total_d - 1.0 and not overlaps(cand, cand + d):
                    found = cand
                    break
            if found is None:
                for cand in [round(k * 2.0, 1) for k in range(int(total_d / 2))]:
                    if cand + d <= total_d - 1.0 and not overlaps(cand, cand + d):
                        found = cand
                        break
            if found is not None:
                t0 = found
        s['in'] = round(t0, 2)
        used.append((t0, t0 + d))

# Add ~40 subtle SFX (vol 0.06-0.14) at chapter starts, O-Ton starts, and key segment transitions
sfx = []
for ch_i in range(1, 11):
    sfx.append({'name': 'subhit', 'at': f'ch{ch_i:02d}-0.2', 'vol': 0.12})
    sfx.append({'name': 'whoosh', 'at': f'ch{ch_i:02d}+0.0', 'vol': 0.09})
for oi in range(1, 11):
    if oi in (1, 5, 6, 8):
        sfx.append({'name': 'quindar_in', 'at': f'o{oi:02d}-0.15', 'vol': 0.08})
        sfx.append({'name': 'quindar_out', 'at': f'o{oi:02d}$+0.05', 'vol': 0.08})
# Add subtle clunk/whoosh on illus scene entrances
for s in edl['scenes']:
    if s['kind'] == 'illus' and len(sfx) < 42:
        sfx.append({'name': 'whoosh', 'at': s['at'], 'vol': 0.06})
edl['sfx'] = sfx

(ep / 'edl.json').write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"Fixed edl.json ({len(edl['scenes'])} scenes, {len(sfx)} SFX)")
