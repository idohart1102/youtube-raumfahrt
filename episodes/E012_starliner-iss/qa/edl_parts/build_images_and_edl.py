import json, pathlib, sys, yaml
sys.path.insert(0, 'core/scripts')
import rz

ep = rz.episode_dir('E012')
edl = json.load(open(ep / 'qa/edl_parts/merged_v2.json'))
foot = rz.load_yaml(ep / 'footage.yaml')

# Clean unnecessary stand_in flags where coverage.md verified 'đúng'
keep_stand_in = {'s008_ch02', 's009_ch02', 's008_ch03', 's009_ch03', 's010_ch03', 's012_ch04', 's013_ch04', 's008_ch10', 's009_ch10', 's010_ch10'}
for s in edl['scenes']:
    if s['id'] not in keep_stand_in:
        s.pop('stand_in', None)
    if s['id'] in ('s008_ch10', 's009_ch10', 's010_ch10'):
        s['year'] = 2023
        s['stand_in'] = 'ESA ESM test 2023'
    # Ensure scene year matches footage year if not stand_in and clip/still
    src = s.get('src') or s.get('img')
    if src in foot and not s.get('stand_in') and s['kind'] in ('clip', 'still'):
        fy = foot[src].get('year')
        if fy and abs(int(fy) - int(s.get('year', fy))) > 2:
            s['year'] = int(fy)

# Collect all unique illus image ids
needed = {}
for s in edl['scenes']:
    if s['kind'] == 'illus':
        for l in s['illus']['layers']:
            needed[l['img']] = l.get('role', 'subject')

# Extract Opus hints from all_illus.json
all_specs = json.load(open(ep / 'qa/edl_parts/all_illus.json'))
hints = {}
for sp in all_specs:
    if not isinstance(sp, dict): continue
    if 'layers' in sp and isinstance(sp['layers'], list):
        for ly in sp['layers']:
            if isinstance(ly, dict):
                k = str(ly.get('img') or ly.get('id') or '').replace('img/', '').replace('.png', '')
                if k: hints[k] = ly
    k = str(sp.get('img') or sp.get('id') or sp.get('id_slug') or '').replace('img/', '').replace('.png', '')
    if k:
        hints[k] = sp

REF_MAP = {
    'starliner': 'media/raw/I01-Starliner-approaches-ISS-2024.jpg',
    'doghouse': 'media/raw/I15-Starliner-CFT-service-module-mate-2.jpg',
    'sm': 'media/raw/I26-KSC-20220312-PH-BOE01_0002.jpg',
    'iss': 'media/raw/I03-Starliner-docked-ISS-Harmony.jpg',
    'dragon': 'media/raw/I23-KSC-20240924-SPX01_0003.jpg',
}

def pick_refs(name):
    n = name.lower()
    refs = []
    if any(w in n for w in ('doghouse', 'sm_', 'rcs', 'valve', 'oxline', 'whitesands')):
        refs.append(REF_MAP['doghouse'])
    if any(w in n for w in ('starliner', 'calypso', 'contracts', 'boeing')):
        refs.append(REF_MAP['starliner'])
    if any(w in n for w in ('iss', 'harmony', 'pma', 'columbus')):
        refs.append(REF_MAP['iss'])
    if any(w in n for w in ('dragon', 'freedom', '4sitze', 'seat', 'contracts')):
        refs.append(REF_MAP['dragon'])
    return list(dict.fromkeys(refs))[:2] or [REF_MAP['starliner']]

STYLE_SABAAN = (
    "3D Technical Studio Model cutaway/diorama on a pure transparent background (alpha channel). "
    "Matte-satin realistic aerospace materials, soft two-point studio lighting with crisp cool ice-blue rim light (#8fd3ff) "
    "so it blends seamlessly over a #05080f dark background. Clean architectural/engineering visualization model, "
    "100% clearly a technical 3D studio model — NO photorealistic film grain, NO lens flare, NO text labels, NO letters, NO numbers, NO watermarks."
)
STYLE_BG = (
    "Minimalist dark aerospace documentary background plate in deep midnight navy-black (#05080f) "
    "with very subtle soft volumetric haze, faint cool ice-blue radial ambient glow (#8fd3ff at low opacity), "
    "and delicate fine atmospheric grain. No text, no logos, no foreground objects, 16:9 widescreen composition."
)

images = {}
for img_id, role in sorted(needed.items()):
    h = hints.get(img_id, {})
    if role == 'bg':
        if 'orbit' in img_id:
            prompt = (
                "Dark deep-space orbital background plate centered on #05080f void with a very soft, subtle curved Earth horizon limb "
                "glowing pale ice-blue (#8fd3ff) in the far lower-right distance, sparse tiny crisp stars. " + STYLE_BG
            )
        else:
            prompt = "Dark technical studio backdrop for a space engineering 3D model, subtle deep blue-slate gradient vignette into #05080f. " + STYLE_BG
        images[img_id] = {
            'kind': 'illustration',
            'origin': 'ai',
            'tool': '9router/cx/gpt-image-2.6-sunburst',
            'prompt': prompt,
            'year': 2024,
            'size': '1536x1024',
            'facts': ['F15'],
            'refs': [REF_MAP['iss']],
        }
    else:
        raw_desc = (h.get('prompt') or h.get('desc') or h.get('subject') or h.get('prompt_hint') or
                    f"Technical 3D studio model illustrating {img_id.replace('_', ' ')} for Boeing Starliner CFT mission to ISS (2024)")
        mats = h.get('materials')
        if isinstance(mats, (list, dict)):
            mats = json.dumps(mats, ensure_ascii=False)
        if not mats:
            mats = "matte-satin white ceramic thermal protection tiles, dark slate anodized aluminum, muted brushed titanium, cobalt-blue solar array cells, dark graphite thruster nozzles, subtle matte gold MLI foil accents"
        is_abstract = any(w in img_id for w in ('fixed_price', 'cost_column'))
        kind = 'sabaan_abstract' if is_abstract else 'sabaan'
        if is_abstract:
            prompt = f"Minimalist matte white/light-gray architectural clay-style 3D comparison diagram blocks: {raw_desc}. Clean isometric studio view, subtle soft shadows, transparent background, NO text, NO numbers."
        else:
            prompt = f"{raw_desc}. {STYLE_SABAAN}"
        images[img_id] = {
            'kind': kind,
            'origin': 'ai',
            'tool': '9router/cx/gpt-image-2.6-sunburst',
            'prompt': prompt,
            'materials': str(mats),
            'refs': pick_refs(img_id),
            'facts': ['F15'],
            'year': 2024,
            'size': '1024x1024',
        }

(ep / 'edl.json').write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding='utf-8')
with (ep / 'images.yaml').open('w', encoding='utf-8') as f:
    f.write("# Auto-assembled from Opus ke-hoach-chuong specs (E012 Starliner, v5.4 / E011+ 3D Technical Studio Model)\n")
    yaml.safe_dump(images, f, allow_unicode=True, sort_keys=True, width=140)

print(f"Wrote edl.json ({len(edl['scenes'])} scenes) and images.yaml ({len(images)} entries)")
