import json, pathlib, sys, yaml
sys.path.insert(0, 'core/scripts')
import rz

ep = rz.episode_dir('E012')
edl = json.load(open(ep / 'edl.json'))

# 1. Convert 13 illus scenes where real NASA footage is better or lacks exact internal refs
# to genuine unused NASA clips/stills (boosts real footage ratio & eliminates AI inaccuracy)
to_real = {
    's001_ch02': {'kind': 'clip', 'src': 'F03', 'in': 120.0, 'year': 2024},       # Commercial Crew Starliner vs Dragon (use F03 + F20)
    's014_ch02': {'kind': 'clip', 'src': 'F20', 'in': 15.0, 'year': 2024},        # Crew Dragon
    's006_ch04': {'kind': 'clip', 'src': 'F09', 'in': 55.0, 'year': 2019},        # Starliner SM real hardware
    's011_ch06': {'kind': 'clip', 'src': 'F20', 'in': 120.0, 'year': 2024},       # Crew Dragon cabin/crew
    's012_ch06': {'kind': 'still', 'img': 'I27', 'year': 2022, 'motion': 'in'},   # Boeing/Starliner hardware/suits
    's017_ch07': {'kind': 'clip', 'src': 'F27', 'in': 200.0, 'year': 2024},       # ISS/Starliner
    's019_ch07': {'kind': 'clip', 'src': 'F01', 'in': 650.0, 'year': 2024},       # Starliner docked ISS
    's040_ch07': {'kind': 'still', 'img': 'I23', 'year': 2024, 'motion': 'out'},  # Crew-9 Freedom
    's009_ch08': {'kind': 'still', 'img': 'I25', 'year': 2019, 'motion': 'in'},   # ISS Columbus
    's010_ch08': {'kind': 'clip', 'src': 'F17', 'in': 120.0, 'year': 2024},       # ISS science/US segment
    's011_ch08': {'kind': 'clip', 'src': 'F18', 'in': 60.0, 'year': 2025},        # Crew-9
    's013_ch08': {'kind': 'clip', 'src': 'F21', 'in': 120.0, 'year': 2024},       # Freedom docked
    's005_ch10': {'kind': 'still', 'img': 'I16', 'year': 2024, 'motion': 'out'},  # Starliner uncrewed undocking
}
for s in edl['scenes']:
    if s['id'] in to_real:
        for k in ('illus', 'illus_method', 'illus_reason', 'src', 'img', 'in', 'motion', 'depth'):
            s.pop(k, None)
        s.update(to_real[s['id']])

# 2. Check remaining unique illus images
keep_imgs = set()
for s in edl['scenes']:
    if s['kind'] == 'illus':
        for l in s['illus']['layers']:
            keep_imgs.add(l['img'])
print("Remaining illus images:", sorted(keep_imgs))

# 3. Log & delete dropped PNGs from media/img/
img_dir = ep / 'media' / 'img'
dropped = []
for p in sorted(img_dir.glob('*.png')):
    if p.stem not in keep_imgs:
        rz.log(ep, f"Xóa ảnh AI bị loại/không dùng: media/img/{p.name} (nguồn: 9router/cx/gpt-image-2.6-sunburst; lý do: trượt gpt_review asset vòng 1 hoặc đã đổi sang tư liệu thật NASA PD để nâng tỉ lệ thật & tránh sai chi tiết kỹ thuật)")
        p.unlink()
        dropped.append(p.name)
print(f"Deleted {len(dropped)} dropped PNGs")

# 4. Write clean revised images.yaml (3 already PASSED + 8 retry #2 with pure transparent CAD style, NO dark halo!)
old_images = rz.load_yaml(ep / 'images.yaml')
passed = {'e012_bg_orbit_dark', 'e012_bg_studio_dark', 'e012_oxline_vapor_bubbles_3d'}

CAD_STYLE = (
    "Stylized isometric 3D technical CAD cutaway studio model (engineering blueprint diorama, matte-satin untextured clay/polymer render, "
    "clearly NOT a photograph, NO photorealistic reflections, NO film grain, NO lens flare). "
    "Soft even studio lighting with a subtle crisp thin ice-blue (#8fd3ff) edge highlight ONLY on the model's silhouette surface. "
    "CRITICAL: isolated on a 100% completely empty, flat, pure transparent alpha background — NO dark background, NO colored gradient, "
    "NO outer glow halo, NO drop shadow, NO floor plane, NO frame, NO borders, NO text, NO letters, NO numbers, NO watermarks."
)

revised_prompts = {
    'ch01_1_iss_pma_ida': (
        "sabaan",
        f"Isometric 3/4 side-cutaway conceptual 3D engineering model of an International Space Station cylindrical docking node (Harmony forward end) with its conical PMA adapter and flat IDA docking ring. {CAD_STYLE}",
        "matte light-gray ceramic shell, muted brushed-aluminum adapter cone, dark charcoal docking ring, thin ice-blue rim edge",
        ['media/raw/I03-Starliner-docked-ISS-Harmony.jpg']
    ),
    'ch01_1_starliner_cft': (
        "sabaan",
        f"Isometric 3/4 side-cutaway conceptual 3D engineering model of the Boeing Starliner gumdrop-shaped crew capsule attached to its smooth white cylindrical service module (with flat dark-blue solar panel disk ONLY on the flat bottom rear face, NOT wrapped around the sides) and four small white blister pods around the cylinder sides. {CAD_STYLE}",
        "matte white ceramic shell, dark slate interior cutaway, flat cobalt-blue rear solar disk, dark graphite tiny thruster bells",
        ['media/raw/I01-Starliner-approaches-ISS-2024.jpg']
    ),
    'e012_ch02_fixed_price_blocks': (
        "sabaan_abstract",
        f"Minimalist abstract matte white and cool light-gray architectural clay 3D stacked blocks representing a flat fixed-price contract cap (left side: two neat equal stacks; right side: one stack capped by a thin matte slate horizontal slab). {CAD_STYLE}",
        "matte white architectural clay, pale cool gray polymer, muted slate cap",
        ['media/raw/I01-Starliner-approaches-ISS-2024.jpg']
    ),
    'e012_ch02_starliner_cost_column': (
        "sabaan_abstract",
        f"Minimalist abstract matte white and cool gray architectural clay 3D vertical bar columns stepping upward from left to right showing escalating cost, with the tallest final segment accented in muted matte amber-orange. {CAD_STYLE}",
        "matte white clay, muted cool gray, muted matte amber accent on top block",
        ['media/raw/I01-Starliner-approaches-ISS-2024.jpg']
    ),
    'e012_whitesands_teststand_3d': (
        "sabaan",
        f"Conceptual isometric 3D technical CAD cutaway of a single small spacecraft reaction-control thruster mounted inside a clean matte-gray horizontal steel laboratory test frame (principle illustration, not a specific room). {CAD_STYLE}",
        "matte brushed-steel test frame, dark graphite miniature thruster nozzle, matte white insulation sleeve",
        ['media/raw/I15-Starliner-CFT-service-module-mate-2.jpg']
    ),
    'e012_oxvalve_teflon_cutaway_3d': (
        "sabaan",
        f"Single conceptual isometric 3D technical CAD cross-section cutaway of a cylindrical aerospace propellant check valve showing a swollen white matte Teflon polymer seal ring narrowing the narrow internal fluid passage channel. {CAD_STYLE}",
        "matte titanium valve body, pure matte-white Teflon seal ring, subtle pale-amber internal fluid channel",
        ['media/raw/I15-Starliner-CFT-service-module-mate-2.jpg']
    ),
    'e012_doghouse_single_vs_full_3d': (
        "sabaan",
        f"Conceptual isometric 3D technical CAD cutaway comparing heat dissipation: one small matte-graphite thruster nozzle mounted open on the left vs an identical nozzle enclosed inside a thick matte-white insulated rectangular thermal box on the right with subtle warm matte-amber tint inside the box cavity. {CAD_STYLE}",
        "matte white ceramic thermal box, matte-graphite thruster nozzles, subtle muted warm-amber interior tint",
        ['media/raw/I15-Starliner-CFT-service-module-mate-2.jpg']
    ),
    'ch07_2b_feedback_loop': (
        "sabaan_abstract",
        f"Conceptual isometric 3D technical diagram of two minimalist matte-gray spacecraft cabin speaker/microphone units facing across a short open cylindrical tunnel, with subtle concentric matte-white 3D sound-wave arc rings looping between them. {CAD_STYLE}",
        "matte cool-gray polymer, matte-white 3D arc rings, muted ice-blue edge accents",
        ['media/raw/I01-Starliner-approaches-ISS-2024.jpg']
    ),
    'e012_starliner_sm_doghouse_cutaway': (
        "sabaan",
        f"Conceptual isometric 3D technical CAD cutaway of a single rectangular matte-white insulated spacecraft thruster housing pod opened on the front to reveal layered thermal blanket insulation and a compact dark-graphite manifold block inside. {CAD_STYLE}",
        "matte white outer shell, layered matte-gold and silver MLI foil cutaway, dark graphite manifold block",
        ['media/raw/I15-Starliner-CFT-service-module-mate-2.jpg']
    ),
}

new_images = {}
for k in sorted(keep_imgs):
    if k in passed and k in old_images:
        new_images[k] = old_images[k]
    elif k in revised_prompts:
        kind, prompt, mats, refs = revised_prompts[k]
        new_images[k] = {
            'kind': kind,
            'origin': 'ai',
            'tool': '9router/cx/gpt-image-2.6-sunburst',
            'prompt': prompt,
            'materials': mats,
            'refs': refs,
            'facts': ['F15'],
            'year': 2024,
            'size': '1024x1024',
        }
    elif k in old_images:
        new_images[k] = old_images[k]

(ep / 'edl.json').write_text(json.dumps(edl, ensure_ascii=False, indent=2), encoding='utf-8')
with (ep / 'images.yaml').open('w', encoding='utf-8') as f:
    f.write("# E012 Starliner — 3D Technical CAD Assets (v2, 3 PASSED + 9 retry #2)\n")
    yaml.safe_dump(new_images, f, allow_unicode=True, sort_keys=True, width=140)
print(f"Updated edl.json and images.yaml ({len(new_images)} entries, redo={len(keep_imgs - passed)})")
