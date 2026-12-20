import json, pathlib, shutil, sys, yaml
sys.path.insert(0, 'core/scripts')
import rz

ep = rz.episode_dir('E012')
edl = json.load(open(ep / 'edl.json'))
img_dir = ep / 'media' / 'img'

# 1. Copy clean NASA PD cutout for ch01_1 (Priority #2, method b, real_cutout)
src_cut = ep / 'goi-dang' / 'thumb-nhap' / 'starliner-i03-tilted-v2.png'
dst_cut = img_dir / 'ch01_1_starliner_cutout.png'
shutil.copy2(src_cut, dst_cut)
print("Copied NASA PD cutout ->", dst_cut.name)

# 2. Update s011_ch01 (depth diorama < 2:00) to method 'b' real cutout + passed orbit bg
# and convert the 7 other 2/2-rejected illus scenes to real NASA PD clips/stills
fallback_real = {
    's002_ch02': {'kind': 'clip', 'src': 'F03', 'in': 280.0, 'year': 2024},       # Commercial Crew contract / Starliner
    's016_ch02': {'kind': 'clip', 'src': 'F05', 'in': 220.0, 'year': 2024},       # Starliner rollout / cost context
    's010_ch04': {'kind': 'clip', 'src': 'F08', 'in': 120.0, 'year': 2019, 'stand_in': 'White Sands Starliner SM test 2019'},
    's001_ch05': {'kind': 'clip', 'src': 'F09', 'in': 75.0, 'year': 2019},        # Starliner SM real hardware
    's006_ch05': {'kind': 'still', 'img': 'I04', 'year': 2024, 'motion': 'in'},   # Starliner CFT liftoff / thermal
    's020_ch07': {'kind': 'clip', 'src': 'F27', 'in': 400.0, 'year': 2024},       # ISS / Starliner audio context
    's004_ch10': {'kind': 'clip', 'src': 'F09', 'in': 95.0, 'year': 2019},        # Starliner SM / doghouse hardware
}

for s in edl['scenes']:
    sid = s['id']
    if sid == 's011_ch01':
        s['kind'] = 'illus'
        s['depth'] = True
        s['illus_method'] = 'b'
        s['illus_reason'] = 'fallback v5.3: ảnh thật NASA PD tách nền (I03) + nền quỹ đạo 3D (e012_bg_orbit_dark) có chiều sâu trước 2:00'
        s['illus'] = {
            'method': 'b',
            'layers': [
                {'img': 'e012_bg_orbit_dark', 'role': 'bg', 'x': 0.5, 'y': 0.5, 'w': 1.0, 'depth': 0},
                {'img': 'ch01_1_starliner_cutout', 'role': 'subject', 'x': 0.5, 'y': 0.44, 'w': 0.58, 'depth': 2},
            ],
            'camera': {'from': {'x': 0, 'y': 0, 's': 1.0, 'tilt': 0}, 'to': {'x': -0.02, 'y': 0, 's': 1.08, 'tilt': 10}},
        }
    elif sid in fallback_real:
        for k in ('illus', 'illus_method', 'illus_reason', 'src', 'img', 'in', 'motion', 'depth', 'stand_in'):
            s.pop(k, None)
        s.update(fallback_real[sid])

# 3. Delete the 9 rejected 2/2 PNGs with log lines
keep = {'e012_bg_orbit_dark', 'e012_bg_studio_dark', 'e012_oxline_vapor_bubbles_3d', 'ch01_1_starliner_cutout'}
for p in sorted(img_dir.glob('*.png')):
    if p.stem not in keep:
        rz.log(ep, f"Xóa ảnh AI trượt trần 2/2 (fallback v5.3): media/img/{p.name} (nguồn: 9router/cx/gpt-image-2.6-sunburst; lý do: trượt gpt_review asset 2/2 do quầng/răng cưa viền alpha, đã chuyển sang ảnh thật NASA PD / cutout I03 theo luật v5.3)")
        p.unlink()
        print("Deleted", p.name)

# 4. Update images.yaml (3 passed AI + 1 real_cutout NASA PD)
old_images = rz.load_yaml(ep / 'images.yaml')
new_images = {k: old_images[k] for k in ('e012_bg_orbit_dark', 'e012_bg_studio_dark', 'e012_oxline_vapor_bubbles_3d') if k in old_images}
new_images['ch01_1_starliner_cutout'] = {
    'kind': 'sabaan',
    'origin': 'real_cutout',
    'source': 'NASA Public Domain (I03-Starliner-docked-ISS-Harmony.jpg, bearbeitet: freigestellt)',
    'license': 'Public Domain (NASA)',
    'refs': ['media/raw/I03-Starliner-docked-ISS-Harmony.jpg'],
    'facts': ['F15'],
    'year': 2024,
    'size': '1024x1024',
}

(ep / 'edl.json').write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding='utf-8')
with (ep / 'images.yaml').open('w', encoding='utf-8') as f:
    f.write("# E012 Starliner — Assets (v3 fallback v5.3: 3 PASSED AI + 1 NASA PD real_cutout)\n")
    yaml.safe_dump(new_images, f, allow_unicode=True, sort_keys=True, width=140)
print(f"Updated edl.json and images.yaml ({len(new_images)} entries)")
