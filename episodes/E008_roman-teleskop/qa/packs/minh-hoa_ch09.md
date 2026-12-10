# Gói phiên Opus: minh-hoa ch09 · E008
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **24,117 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đoạn minh họa ch09 + dữ kiện | 482 |  |
| Ảnh/asset đã khai (images.yaml) | 12,632 |  |
| Luật sa bàn (sổ tay B.5) | 10,125 |  |
| Kịch bản ch09 + mốc giọng | 878 |  |

## Đoạn minh họa ch09 + dữ kiện
| ch09_1 | Erinnern wir uns an Rochester. Es waren zwei. Einer arbeitet jetzt als… | b: sa bàn kho ch01_1 quay lại, một thân kính bay lên khỏi khung, còn lại một | minh họa | Callback Rochester. F01, F50 |
| ch09_2 | Für den zweiten gab es früh eine Idee. Die NASA schlägt vor, ihn zum M… | a: sa bàn chiều sâu thân kính quay quanh Sao Hỏa, so sánh độ nét x4 với HiRISE bằng hai khung | minh họa | Plan chèn 1 cảnh thật (F24 1:09.9) ở câu "Spionagespiegel" để khối minh họa liền ≤ 30 s. F14 |
| ch09_4 | Keine Pläne also. Zumindest keine bekannten. Laut Scientific American … | b: sa bàn kho tối của ch01_1 (ảnh thật thân kính tách nền), camera lướt qua chỗ thân kính thứ hai dưới tấm phủ; chú thích kỹ thuật "Teleskop 2 · Verbleib unbekannt", dấu nhỏ "kleiner Spiegelfehler" ghi rõ là theo Scientific American, không vẽ vết lỗi | minh họa | GPT: toàn cảnh khách mời không minh họa chuyện các kính còn lại; F82 (HEXAGON) không phải chiếc kính thứ hai → minh họa (không có tư liệu nào về chiếc thứ hai). Nối liền ch09_5 (cùng sa bàn): khối minh họa liền ch09_4-ch09_5 ≈ 23 s (≤ 30 s). Không chiếu gương Roman ở câu "Fehler im Spiegel". F17c |
| ch09_5 | Vielleicht steht es noch in einem Reinraum. Vielleicht nicht. Die NRO … | b: sa bàn kho tối, chỗ trống của thân kính thứ hai, đèn tắt | minh họa | Không đứng thay cho câu NRO. F17c |

Dữ kiện dẫn:


## Ảnh/asset đã khai (images.yaml)
# Ảnh AI của tập (chỉ khi không có tư liệu thật; nằm trong phần tối đa khoảng 25% không phải tư liệu thật; ưu tiên minh họa 4 cách trước ảnh AI trông như thật).
# kind: photoreal (trông như ảnh thật; từ E002 không nhãn trên hình, ghi ở mô tả và bật ô nhãn YouTube) | illustration (minh họa) | sabaan (vật thể đất sét, nền trong suốt)
# refs: ảnh thật hoặc tài liệu để bám (bắt buộc với photoreal, Sếp chốt 2026-12-04); facts: dòng trong facts.md làm căn cứ.
# Luật dựng sa bàn (Sếp chốt 2026-12-06, sổ tay B.5): nền/background sa bàn luôn do 9router tạo (trời sao, địa hình, bề mặt,
# Trái Đất, ánh sáng). Chủ thể: ảnh thật cắt nền > mô hình 3D NASA (khai ở footage.yaml) > 9router (Sếp chốt 2026-12-07: kể cả tàu/thiết bị
# thật có tên khi không có ảnh thật/3D dùng được; BẮT BUỘC refs ảnh/bản vẽ gốc trong prompt + soi "đúng chi tiết" ĐẠT, sai thì làm lại). Mọi PNG nền trong qua check_cutout.py.
# year: năm của cảnh. Không dựng gương mặt nhận diện được của người thật; không dùng cho khoảnh khắc có người chết.
# ai01:
#   kind: photoreal
#   prompt: "..."
#   refs: [media/ref/as13-62-8929.jpg]
#   facts: [F12]
#   year: 1970
#   size: 1536x1024

# --- ch01 (phiên minh-hoa ch01, 2026-12-10) ---
bg_rochester_reinraum:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama illustration, 16:9. A dim, quiet
    aerospace cleanroom storage hall seen at eye level: smooth pale-grey epoxy floor
    with soft reflections, tall matte white wall panels with a row of ceiling HEPA
    filter grilles, a few rolled-up plastic covers and empty equipment stands pushed
    to the far walls, cool blue-grey light falling from above. The CENTER and the left
    third of the frame stay open and uncluttered (empty floor and wall) so a telescope
    model can be placed there. Slightly stylized matte-painted illustration look, muted
    desaturated palette (graphite, slate, cold ice-blue highlights), gentle vignette,
    fine even grain. Not a photograph. No people, no telescope, no machinery in the
    center, no text, no signs, no logos, no flags.'
  refs: []
  facts: [F07, F01]
  year: 2011
  size: 1536x1024
subj_teleskop_body:
  kind: sabaan
  origin: real_cutout
  src: media/raw/F24-NASAsRomanSpaceTelescopeSystemsAssemble-1080-2024-10-02-NASA.mp4
  footage: F24
  at: 184.9
  license: Public Domain (NASA)
  credit: NASA
  url: https://images-assets.nasa.gov/video/NASAsRomanSpaceTelescopeSystemsAssemble_1080/NASAsRomanSpaceTelescopeSystemsAssemble_1080~large.mp4
  note: 'Thân kính quang học (khung tròn đen, nhìn chính diện) của Roman = một trong
    hai thân kính 2,4 m NRO tặng. Tách nền bằng công cụ tách nền, giữ trọn khung tròn
    và thanh giằng, bỏ người/giàn nâng; xuất PNG vuông 1024x1024 nền trong, chủ thể
    giữa, lề trong ~8% (edl đặt h = w*16/9). Qua check_cutout.py (soften nếu viền).
    Dùng ở ch01_s01, ch01_s12, ch02_s01, ch02_s16, ch02_s24 (bộ sa bàn kho Rochester
    xuyên tập theo y_do; mỗi lần khác cỡ/vị trí/camera).'
  facts: [F01, F03, F18]
  year: 2024
  size: 1024x1024
bg_ny_map_dark:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a map diorama, 16:9. Deep near-black slate-blue tabletop
    surface seen from above with a very faint fine survey grid and subtle cool ice-blue
    haze in the middle, soft vignette, fine even grain. Completely empty: no land shapes,
    no map, no coastlines, no objects, no text, no labels, no logos. Muted matte infographic
    look, not a photograph.'
  refs: []
  facts: [F07]
  year: 2011
  size: 1536x1024
subj_ny_relief:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay relief model of the US state of New York ONLY, seen
    from directly above (north up), accurate state outline: Long Island at the lower
    right, the Hudson valley, the long Lake Ontario shoreline along the north-west edge,
    the short Lake Erie edge at the far west, Adirondack mountains as gentle raised
    relief in the north-east. Lakes, oceans, Canada and neighbouring states are NOT
    drawn: they are 100% transparent. A small slightly raised ice-blue dot marks the
    city of Rochester on the southern shore of Lake Ontario, west-central part of the
    state. Soft top-left light with gentle shadows. Model centred, filling about 85%
    of the frame height, generous transparent margin on all sides. Pure transparent
    background (PNG alpha), crisp anti-aliased edges, no text, no labels, no city names,
    no borders of counties, no logos.'
  refs: []
  facts: [F07]
  year: 2011
  size: 1536x1024
  note: 'Soi đúng địa lý (hình bang NY, vị trí Rochester bờ nam hồ Ontario). Sau khi
    tạo, người chạy máy dời neo callout ch01_s06 (ax, ay) về đúng chấm Rochester và
    kiểm hộp nhãn nằm trên vùng trong suốt (hồ Ontario).'
bg_itt_building_geo:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for an architectural diorama, 16:9. A dark night-time
    tabletop ground plane in graphite and slate blue, a faint isometric grid of streets
    and parking lots fading into the distance, low cool haze, one soft spotlight pool
    in the centre, gentle vignette, fine even grain. Completely empty centre: no buildings,
    no vehicles, no people, no text, no signs, no logos. Matte stylized illustration,
    not a photograph.'
  refs: []
  facts: [F07]
  year: 2011
  size: 1536x1024
subj_lagerhalle:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Isometric 3D diorama model in matte white clay of a generic large windowless
    industrial building (flat roof, loading dock doors, rooftop ventilation units), viewed
    from a 3/4 high angle. Part of the roof is cut away like an architectural model,
    revealing one brightly lit interior bay with clean white walls and soft cool-blue
    cleanroom light; the bay is empty except for two small dark round shapes under
    pale protective covers. Generous transparent margin (about 18%) on all sides, building
    centred. Pure transparent background (PNG alpha), crisp anti-aliased edges, no
    text, no company names, no logos, no signs, no flags, no people, no cars.'
  refs: []
  facts: [F07]
  year: 2011
  size: 1536x1024
  note: 'Tòa nhà chung chung, không giả tòa nhà thật của ITT Exelis (không có ảnh
    thật hợp pháp). Neo callout ch01_s07 (1000,360) đặt vào khoang phòng sạch lộ ra
    sau khi có ảnh.'

# --- ch02 (phiên minh-hoa ch02, 2026-12-10) ---
# Dùng lại: bg_rochester_reinraum (ch02_s01, ch02_s24) và subj_teleskop_body (ảnh thật F24 @184.9 cắt nền;
# ch02_s01, ch02_s16, ch02_s24) theo y_do "bộ sa bàn kho Rochester xuyên tập", mỗi cảnh khác cỡ/vị trí/camera.
bg_analyse_tisch:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. A large dark matte slate-grey
    analyst work table seen from almost directly above: very faint fine ice-blue survey
    grid, a few blank pale paper sheets, closed blank cardboard folders and a ruler pushed
    to the outer edges and corners, soft cool overhead light pooling in the centre,
    gentle vignette, fine even grain. The CENTRE of the table (about 45% of the width)
    stays completely empty so a model can be placed there. Muted graphite and slate
    palette with cold ice-blue highlights, stylized matte illustration, not a photograph.
    No writing on any paper, no text, no numbers, no maps, no photos, no logos, no stamps,
    no people, no hands.'
  refs: []
  facts: [F15]
  year: 2012
  size: 1536x1024
bg_werkhalle_nacht:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. A large, empty, dark spacecraft
    assembly hall at night seen from a slightly high angle: smooth dark epoxy floor
    with soft reflections, tall walls with a gantry crane rail near the ceiling, a few
    unused work platforms and rolled-up covers pushed to the far walls, most lights
    switched off, a single cool overhead light pool on the floor left of centre. The
    left and centre of the frame stay open (empty floor) so a model can be placed there.
    Stylized matte-painted illustration, muted graphite and slate palette with cold
    ice-blue highlights, gentle vignette, fine even grain. Not a photograph. No spacecraft,
    no people, no text, no signs, no logos, no flags.'
  refs: []
  facts: [F15]
  year: 1999
  size: 1536x1024
subj_satellit_rohbau:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte white clay diorama model of an UNFINISHED, deliberately GENERIC satellite
    structure standing on a simple low assembly stand, viewed from a 3/4 high angle:
    an open box-shaped truss frame with bare struts, a few loose panels leaning against
    the stand, some cables hanging loose, one empty round opening at the top, no solar
    panels, no antennas, no instruments, no telescope tube. It looks abandoned mid-build.
    It must NOT resemble any real satellite or spacecraft design. Soft top-left light
    with gentle contact shadow under the stand. Model centred, filling about 75% of the
    frame height, generous transparent margin on all sides. Pure transparent background
    (PNG alpha), crisp anti-aliased edges, no text, no labels, no logos, no flags, no
    people.'
  refs: []
  facts: [F15]
  year: 1999
  size: 1536x1024
  note: 'Không có ảnh công khai của FIA: vật chung chung có chủ ý, không phải vật có
    tên nên không cần refs; GPT soi "không giống vệ tinh thật nào" (không giống KH-11/KH-9/Hubble).
    Sau khi có ảnh, người chạy máy dời neo callout ch02_s17 (900,380) và (1150,600)
    vào khung trên/mép phải của khối và kiểm hộp nhãn nằm ngoài mặt nạ alpha.'

# --- ch04 (phiên minh-hoa ch04, 2026-12-10) ---
# Dùng lại subj_teleskop_body (ảnh thật F24 @184.9 cắt nền, khai ở ch01) cho ch04_s09.
bg_us_map_1925:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a map diorama, 16:9. Dark matte relief map of the
    EASTERN HALF of the contiguous United States seen from directly above, north up:
    the Great Lakes at the top, the Gulf of Mexico at the bottom, the Atlantic coast
    on the right. Geographically accurate coastlines and Great Lakes shapes. Framing:
    the south-western tip of Lake Michigan (Chicago area) sits at about 35% from the
    left and 30% from the top of the image; central Tennessee (Nashville area) sits
    at about 40% from the left and 62% from the top. Land in deep slate blue with very
    faint warm brass contour lines and faint thin state borders, water in near-black
    navy, subtle vintage paper grain, gentle vignette. The right third (Atlantic side)
    is darker and calmer. No text, no labels, no city names, no dots, no markers, no
    roads, no logos, no compass rose. Muted matte infographic look, not a photograph.'
  refs: []
  facts: [F35]
  year: 1925
  size: 1536x1024
  note: 'Soi đúng địa lý (Hồ Michigan, Tennessee). Sau khi tạo, người chạy máy dời
    neo ch04_s01 (Nashville 768,694; Chicago 672,284; đường cong trong items) về đúng
    vị trí thật trên ảnh (khung hiển thị: w=1.0, h=1.185, lệch -100 px phía trên),
    giữ đúng chéo 45° và hộp nhãn nằm trên vùng trống.'
sub_roman_1960s:
  kind: sabaan
  origin: real_cutout
  src: media/raw/F85-Nancy-Grace-Roman-in-the-1960s.jpg
  footage: F85
  license: Public Domain (NASA)
  credit: NASA
  url: https://upload.wikimedia.org/wikipedia/commons/1/11/Nancy_Grace_Roman_in_the_1960s_%2841304995814%29.jpg
  note: 'Tách nền chân dung Nancy Grace Roman (đầu, tóc, kính, vai, ngực trên tới
    khoảng ngang khuỷu tay); bỏ giá sách, cuốn sách đang cầm, ghế và cánh tay vươn
    sang trái. Mép dưới mờ dần sang trong suốt (~12% chiều cao) để không có vết cắt
    ngang cứng. Giữ ảnh đen trắng gốc. Xuất PNG vuông 1024x1024 nền trong, chủ thể
    giữa, lề ~8% (edl h = w*16/9). Ảnh đã chỉnh ghi "bearbeitet" ở mô tả. Qua
    check_cutout.py. Dùng ở ch04_s01 (bản đồ Nashville → Chicago, khung 4 góc
    "NASA · 1959").'
  facts: [F35, F36]
  year: 1965
  size: 1024x1024
bg_deep_space_2020:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. Deep dark space: a sparse,
    fine starfield with a few faint distant galaxies and a very soft cool ice-blue haze
    left of centre, graphite-black overall with gentle vignette and fine even grain.
    The centre-right of the frame stays calm and empty so a telescope model can be
    placed there. Stylized matte illustration, not a photograph. No planets, no Earth,
    no Sun, no spacecraft, no recognisable nebula, no text, no logos.'
  refs: []
  facts: [F38]
  year: 2020
  size: 1536x1024
bg_budget_desk:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. A dark matte slate-grey
    government office desk seen from a slightly high angle: a very faint fine ice-blue
    grid on the surface, a closed blank folder and a pen pushed to the far top-right
    corner, soft cool overhead light pooling left of centre, gentle vignette, fine
    even grain. The left half and the right middle of the desk stay empty. Muted graphite
    and slate palette, stylized matte illustration, not a photograph. No writing, no
    text, no numbers, no charts, no seals, no flags, no logos, no people, no hands.'
  refs: []
  facts: [F43]
  year: 2020
  size: 1536x1024
subj_haushalt_band:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay diorama model of a thick generic government budget
    volume: a closed, heavy bound book lying slightly angled, seen from a 3/4 high
    angle, with a few dozen thin pale paper tabs sticking out of the right edge and
    one small cool ice-blue ribbon bookmark. The cover is completely BLANK: no title,
    no seal, no eagle, no emblem. Soft top-left light with a gentle contact shadow.
    Model centred, filling about 70% of the frame height, generous transparent margin
    on all sides. Pure transparent background (PNG alpha), crisp anti-aliased edges,
    no text, no letters, no numbers, no logos, no flags, no people.'
  refs: []
  facts: [F43]
  year: 2020
  size: 1536x1024
  note: 'Vật chung chung có chủ ý (không giả bản ngân sách thật của Nhà Trắng), không
    cần refs. Sau khi có ảnh, người chạy máy dời neo callout ch04_s12 (560,330) lên
    mặt bìa và kiểm hộp "HAUSHALT 2021" nằm ngoài mặt nạ alpha.'

# --- ch05 (phiên minh-hoa ch05, 2026-12-10) ---
# Dùng lại: subj_teleskop_body (F24 @184.9 cắt nền; ch05_s34, ch05_s27) và bg_rochester_reinraum
# (ch05_s27, callback kho Rochester có chủ ý). Khác ch04_s12 (cuốn ngân sách + danh sách dòng): ch05 dùng mappe → búa, trang rò rỉ.
bg_haushalt_ch05:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. A long dark matte graphite
    conference table seen from a slightly high angle, receding into soft darkness, a very
    faint fine ice-blue survey grid on the surface, two soft cool overhead light pools:
    one left of centre and one right of centre, with calm dark space between them. Gentle
    vignette, fine even grain. Muted graphite and slate palette with cold ice-blue highlights,
    stylized matte illustration, not a photograph. No objects on the table, no papers,
    no chairs, no people, no hands, no text, no numbers, no flags, no seals, no logos.'
  refs: []
  facts: [F41, F43]
  year: 2021
  size: 1536x1024
subj_vorschlag_mappe:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay diorama model of a generic proposal folder: a slim closed
    document folder lying flat with a small neat stack of blank pages peeking out of its
    edge and one thin cool ice-blue paper clip, seen from a 3/4 high angle. The cover is
    completely BLANK: no title, no seal, no eagle, no emblem. Soft top-left light with a
    gentle contact shadow. Model centred, filling about 65% of the frame height, generous
    transparent margin on all sides. Pure transparent background (PNG alpha), crisp
    anti-aliased edges, no text, no letters, no numbers, no logos, no flags, no people.'
  refs: []
  facts: [F41, F43]
  year: 2021
  size: 1536x1024
  note: 'Vật chung chung có chủ ý (không giả văn bản thật của Nhà Trắng), không cần refs;
    phải khác hẳn subj_haushalt_band của ch04 (mỏng, mở mép, không phải cuốn sách dày).
    Sau khi có ảnh, người chạy máy dời neo callout ch05_s01 (560,360) lên mép trên
    mappe và kiểm hộp "WEISSES HAUS" ngoài mặt nạ alpha.'
subj_kongress_hammer:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay diorama model of a generic wooden-style gavel resting
    diagonally on its round sound block, seen from a 3/4 high angle, simple clean shapes,
    one thin cool ice-blue band around the gavel handle. Soft top-left light with a gentle
    contact shadow. Model centred, filling about 60% of the frame height, generous transparent
    margin on all sides. Pure transparent background (PNG alpha), crisp anti-aliased edges,
    no text, no letters, no engravings, no seals, no logos, no flags, no people, no hands.'
  refs: []
  facts: [F41, F43]
  year: 2021
  size: 1536x1024
  note: 'Ký hiệu chung cho quyền quyết ngân sách của Quốc hội, không giả tòa nhà/biểu
    tượng thật. Người chạy máy dời neo callout ch05_s01 (1440,440) lên đầu búa, hộp
    "KONGRESS" (lx 1580) ngoài mặt nạ alpha.'
bg_budget_entwurf_ch05:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary diorama, 16:9. A dark matte charcoal-navy
    desk surface seen from above at a slight angle, lit by a single narrow cool ice-blue
    light strip from the upper right, as if from a half-open door, the rest falling off
    into deep shadow; a faint fine survey grid, gentle vignette, fine even grain. The
    centre-left stays empty and calm so a paper sheet model can be placed there. Muted
    graphite and slate palette, stylized matte illustration, not a photograph. No papers,
    no documents, no text, no letters, no numbers, no seals, no logos, no people, no hands.'
  refs: []
  facts: [F40]
  year: 2025
  size: 1536x1024
subj_entwurf_blatt:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte off-white clay diorama model of a single portrait A4 paper sheet lying
    almost flat with one corner slightly curled up, seen from a high angle (nearly top-down,
    small tilt). On the sheet there are ONLY abstract raised grey bars in place of text:
    one short thick bar at the top as a heading, then about 12 thin horizontal bars of
    varying length evenly spaced as lines; the bar at about 65% of the sheet height is
    slightly darker. Absolutely no readable letters, words, numbers, seals or logos. Soft
    top-left light with a gentle contact shadow. Sheet centred, filling about 85% of the
    frame height, transparent margin on all sides. Pure transparent background (PNG alpha),
    crisp anti-aliased edges, no text, no people, no hands.'
  refs: []
  facts: [F40]
  year: 2025
  size: 1536x1024
  note: 'Trang đồ họa rõ là sa bàn, không giả tài liệu thật (y_do, F40). Sau khi có ảnh,
    người chạy máy dời khung 4 góc đỏ ch05_s15 (620,535,380x54) và neo callout thứ 2
    (1000,562) về đúng thanh đậm ở ~65% chiều cao trang; neo callout 1 (990,230) về góc
    trên phải trang; kiểm hai hộp nhãn (lx 1150/1160) nằm ngoài mặt nạ alpha.'
subj_roman_observatorium:
  kind: sabaan
  origin: real_cutout
  src: media/raw/F55-Roman-Space-Telescope-Rotate-to-Vertical-2026-06-25-KSC-2026.jpg
  footage: F55
  license: Public Domain (NASA)
  credit: NASA
  url: https://images-assets.nasa.gov/image/KSC-20260625-PH-SER01_0001/KSC-20260625-PH-SER01_0001~large.jpg
  note: 'Tách nền đài quan sát Roman hoàn chỉnh (thân bọc bạc, tấm pin mặt trời nâu đỏ,
    khối tàu mẹ phía dưới) tới vòng nối ngay trên giá xoay trắng; bỏ giá xoay KOIKE, người,
    cờ, logo trên tường. Xoay khoảng -25° cho trục dọc đứng thẳng (kính "đứng một mình").
    Mép dưới ở vòng nối mờ dần sang trong suốt (~8% chiều cao) để không có vết cắt cứng.
    Xuất PNG vuông 1024x1024 nền trong, chủ thể giữa, lề ~8% (edl h = w*16/9). Nền gốc
    trắng sáng: soi kỹ viền bạc/trắng, chạy check_cutout.py --soften nếu viền sáng. Ảnh
    chụp KSC 2026 của chính chiếc kính đã xong; dùng ở ch05_s27 (giả định "kính xong mà
    không phóng", 2025) chỉ như sa bàn, không khẳng định là cảnh thật năm 2025. Không
    dùng F63 vì F63 vừa hiện ở ch05_s26 ngay trước.'
  facts: [F40, F07]
  year: 2026
  size: 1024x1024

# --- ch06 (phiên minh-hoa ch06, 2026-12-10) ---
# Dùng lại: subj_roman_observatorium (F55 cắt nền, đài quan sát hoàn chỉnh) ở ch06_s15 (w 0.19), ch06_s21 (w 0.09,
# đang bay), ch06_s22 (w 0.26, tiền cảnh tại L2): sau khi tách khỏi tên lửa, chủ thể đúng là cả đài quan sát, không chỉ
# thân kính F24. Ba cảnh khác cỡ/vị trí/camera.
bg_earth_orbit_dark:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary space diorama, 16:9. Deep black space with
    a sparse, fine starfield in the upper two thirds. Along the bottom fifth of the frame
    the large curved limb of planet Earth: dark ocean and faint cloud bands, a soft
    day-night terminator with a little sunlight on the far right, and a thin cool blue
    atmospheric glow line tracing the curve. The upper and middle area stays calm and
    empty so two spacecraft models can be placed there. Stylized matte illustration with
    a slight graphite tint, gentle vignette, fine even grain, not a photograph. No spacecraft,
    no rocket, no Moon, no Sun disc, no city lights, no text, no labels, no logos.'
  refs: []
  facts: [F49]
  year: 2026
  size: 1536x1024
  note: 'Trái Đất chung chung (không vẽ châu lục nhận ra được để khỏi khẳng định vị trí
    lúc tách). Rìa Trái Đất nằm ở 1/5 dưới, chủ thể (tầng trên, Roman) đặt cao hơn, cách
    đáy >= 180 px.'
subj_fh_oberstufe:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Diorama model, slightly stylized, of the upper (second) stage of a SpaceX Falcon
    Heavy rocket floating in space after payload separation, matching the reference launch
    photos: a long slender WHITE cylindrical propellant tank, at its top end a short open
    conical payload adapter ring (empty, nothing mounted on it), small grey cold-gas
    thruster pods near the top, and at the bottom a single Merlin Vacuum engine with a
    very large, long, dark charcoal-grey bell-shaped nozzle extension. No fairing, no first
    stage, no side boosters, no grid fins, no landing legs. The stage lies diagonally,
    engine at the lower left, payload adapter pointing to the upper right at about 35
    degrees. Soft cool sunlight from the upper right with gentle shading, matte surfaces.
    Model centred, filling about 80% of the frame width, generous transparent margin on all
    sides. Pure transparent background (PNG alpha), crisp anti-aliased edges, no text, no
    letters, no SpaceX logo, no flags, no numbers, no exhaust plume.'
  refs:
    - media/raw/F49-Nancy-Grace-Roman-Space-Telescope-Launch-2026-08-30-NHQ20260.jpg
    - media/raw/F44-Nancy-Grace-Roman-Space-Telescope-Launch-2026-08-30-NHQ20260.jpg
  facts: [F49, F72]
  year: 2026
  size: 1536x1024
  note: 'Vật có tên, không có ảnh thật tầng trên trong vũ trụ: 9router + refs ảnh phóng
    (tỉ lệ thân trắng, động cơ), bắt buộc soi "đúng chi tiết" (một động cơ chân không
    loe lớn, thân trắng, không chụp mũi, không logo). Sau khi có ảnh, người chạy máy dời
    neo callout ch06_s15 (880,430) lên vòng nối tải ở đầu tầng và đầu đường tách
    (930,410); kiểm hộp "OBERSTUFE" (lx 760, ey 350) nằm ngoài mặt nạ alpha.'
bg_deep_space_l2:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary astronomy diagram, 16:9. Deep navy-black
    space with a sparse, fine starfield, a strong warm golden sunlight glow coming in from
    beyond the far LEFT edge (the Sun itself is outside the frame, only a soft bright
    edge glow fading across the left fifth), the rest calm and dark, gentle vignette, fine
    even grain. The centre and right side stay empty. Stylized matte illustration, not a
    photograph. No planets, no Earth, no Moon, no Sun disc, no spacecraft, no nebula, no
    grid, no text, no labels, no logos.'
  refs: []
  facts: [F50, F72]
  year: 2026
  size: 1536x1024
  note: 'Ánh Mặt Trời từ mép trái = phía Mặt Trời; L2 ở phía phải (phía khuất Mặt Trời).
    Dùng ở ch06_s21 và ch06_s22.'
subj_erde:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'A small model of planet Earth as a single sphere seen from space, blue oceans,
    soft white cloud swirls, no clearly recognisable continent outlines, lit by sunlight
    coming from the LEFT: the left half bright, a soft terminator, the right half in deep
    shadow, a thin blue atmospheric rim. Sphere centred, diameter about 80% of the frame
    HEIGHT, the rest fully transparent. Pure transparent background (PNG alpha), crisp
    anti-aliased round edge, no stars, no Moon, no text, no labels, no logos, no grid.'
  refs: []
  facts: [F50, F72]
  year: 2026
  size: 1536x1024
  note: 'Đường kính Trái Đất trên khung = 0,533 x w x 1920 px (ch06_s21 ~170 px, ch06_s22
    ~120 px). Bóng tối nằm bên phải, khớp Mặt Trời ở mép trái bg_deep_space_l2.'
subj_mond:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'A small model of the Moon as a single grey sphere with soft crater shading,
    lit by sunlight from the LEFT (left side bright, right side in shadow). Sphere
    centred, diameter about 80% of the frame HEIGHT, the rest fully transparent. Pure
    transparent background (PNG alpha), crisp anti-aliased round edge, no stars, no Earth,
    no text, no labels, no logos.'
  refs: []
  facts: [F72]
  year: 2026
  size: 1536x1024
  note: 'Đặt trên vòng quỹ đạo Mặt Trăng (SVG r 210 quanh tâm Trái Đất 700,520) ở ch06_s21;
    tỉ lệ Trái Đất/Mặt Trăng ~3,7.'
subj_webb_klein:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Small diorama model of the James Webb Space Telescope fully deployed in space,
    matching the reference photo of its real mirror: a hexagonal primary mirror made of
    18 gold hexagonal segments, a thin tripod holding the small secondary mirror in front
    of it, mounted above a large flat five-layer kite-shaped silvery-lilac sunshield seen
    at a 3/4 angle from slightly above. Soft light, matte surfaces. Model centred, filling
    about 70% of the frame width, generous transparent margin. Pure transparent background
    (PNG alpha), crisp anti-aliased edges, no stars, no text, no labels, no logos, no flags.'
  refs:
    - media/raw/F40-Dr-Nancy-Grace-Roman-visits-James-Webb-Space-Telescope-JWST-.jpg
  facts: [F72]
  year: 2026
  size: 1536x1024
  note: 'Vật có tên: ảnh thật F40 chỉ có gương vàng trong phòng sạch (2017), không có ảnh
    Webb đã mở trong vũ trụ hợp pháp sẵn trong tập: 9router + refs F40, soi "đúng chi tiết"
    (18 ô gương lục giác vàng, tấm chắn hình diều nhiều lớp). Trên khung chỉ rộng ~115 px.
    Người chạy máy dời neo callout ch06_s22 (1660,700) lên gương Webb, kiểm hộp
    "WEBB-TELESKOP" (lx 1540, ey 790) ngoài mặt nạ alpha của subj_roman_observatorium.'

# --- ch07 (phiên minh-hoa ch07, 2026-12-10) ---
# Không dùng lại subj_roman_observatorium (đã 3 cảnh ở ch06) và subj_teleskop_body (thân kính nhìn chính diện, không chứa
# phần ESA): ch07_s21 cần khối tàu mẹ, nên cắt ảnh thật mới F54 (góc nhìn từ dưới lên, khác mọi cảnh trước).
bg_ch07_esa_space:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary space diorama, 16:9. Deep graphite-navy space with
    a sparse, very fine starfield and a very faint ice-blue technical blueprint grid fading
    out towards the edges, a soft cool light pool left of centre and a second, smaller
    one right of centre, calm dark gap between them, gentle vignette, fine even grain.
    The left-centre and right-centre stay empty so two models can be placed there. Stylized
    matte illustration, not a photograph. No spacecraft, no planets, no Earth, no Sun,
    no nebula, no text, no numbers, no labels, no logos.'
  refs: []
  facts: [F33]
  year: 2026
  size: 1536x1024
subj_roman_bus_unten:
  kind: sabaan
  origin: real_cutout
  src: media/raw/F54-Roman-Space-Telescope-Lift-to-Work-Stand-2026-06-26-KSC-2026.jpg
  footage: F54
  license: Public Domain (NASA)
  credit: NASA
  url: https://images-assets.nasa.gov/image/KSC-20260626-PH-SER01_0007/KSC-20260626-PH-SER01_0007~large.jpg
  note: 'Tách nền đài quan sát Roman treo trên cẩu, nhìn từ dưới lên: giữ trọn khối tàu
    mẹ bọc bạc (lục giác, các khối đỡ đỏ), vòng nối và đĩa ăng-ten đen ở đầu dưới, tấm
    pin nâu đỏ và tấm chắn bạc phía trên tới mép trên của tấm chắn; bỏ trần, đèn, tường,
    dây cáp/dây treo trắng (xóa cả đoạn dây chạy ngang qua đĩa đen), biển EDERER. Xuất
    PNG vuông 1024x1024 nền trong, chủ thể giữa, lề ~8% (edl h = w*16/9). Nền gốc trắng
    sáng: soi kỹ viền bạc, chạy check_cutout.py --soften nếu viền sáng. Dùng ở ch07_s21
    (x 0.36, w 0.30). Sau khi có ảnh, người chạy máy dời khung 4 góc (470,420,440x320)
    ôm đúng khối tàu mẹ lục giác + đĩa đen (phần cảm biến sao, pin nằm ở khối này theo
    F33; chú thích neo ở góc khung, noAnchor, không chỉ vào linh kiện cụ thể), kiểm hộp
    STERNSENSOREN (lx 390, ey 370) và BATTERIEN (lx 390, ey 790) ngoài mặt nạ alpha.'
  facts: [F33]
  year: 2026
  size: 1024x1024
subj_detektor_chip:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay diorama model of a deliberately GENERIC small square image
    sensor in a simple flat package: a square dark slate sensor surface with a faint fine
    pixel grid texture, framed by a thin plain metal rim on a slightly larger square base
    plate with a few short pins on two sides, seen from a 3/4 high angle, the sensor face
    tilted towards the LEFT. One thin cool ice-blue edge highlight on the sensor face.
    Soft top-left light with a gentle contact shadow. Model centred, filling about 60%
    of the frame height, generous transparent margin on all sides. Pure transparent background
    (PNG alpha), crisp anti-aliased edges, no text, no letters, no numbers, no logos,
    no flags, no circuit board traces, no people, no hands.'
  refs: []
  facts: [F33]
  year: 2026
  size: 1536x1024
  note: 'Vật chung chung có chủ ý (F33 không nêu loại/hình dạng máy dò; không giả máy dò
    thật của ESA), rõ là sa bàn đất sét, không cần refs. Mặt cảm biến quay sang trái để
    đón chuỗi chấm photon SVG (1020-1200, y ~473). Sau khi có ảnh, người chạy máy dời neo
    DETEKTOR CGI (1335,470) lên mặt cảm biến, đầu đường photon (x2 1230) chạm mép trái
    mặt cảm biến; kiểm hộp (lx 1450, ey 300) ngoài mặt nạ alpha.'
bg_ch07_aus_map:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a map diorama, 16:9. A dark matte near-black navy ocean
    tabletop seen from above, with a very faint fine latitude-longitude graticule in ice-blue,
    subtle soft wave-like texture, a gentle cool light pool slightly right of centre,
    gentle vignette, fine even grain. Completely empty: no land, no continents, no islands,
    no coastlines, no text, no labels, no numbers, no compass rose, no logos. Muted matte
    infographic look, not a photograph.'
  refs: []
  facts: [F33]
  year: 2026
  size: 1536x1024
subj_australien_relief:
  kind: sabaan
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Matte light-grey clay relief model of the Australian mainland ONLY, seen from
    directly above (north up), geographically accurate outline: Cape York peninsula at
    the top right, the Gulf of Carpentaria, the Top End, the broad west coast bulge, the
    Great Australian Bight along the south, the south-east coast and the Great Dividing
    Range as gentle raised relief along the east. Tasmania may be included as a small
    separate island at the bottom right. Oceans and other countries are NOT drawn: they
    are 100% transparent. A small slightly raised ice-blue dot marks a point in the far
    south-west, about 120 km north of Perth and a little inland from the west coast. Soft
    top-left light with gentle shadows. Model centred, filling about 85% of the frame
    height, generous transparent margin on all sides. Pure transparent background (PNG
    alpha), crisp anti-aliased edges, no text, no labels, no city names, no state borders,
    no logos, no flags.'
  refs: []
  facts: [F33]
  year: 2026
  size: 1536x1024
  note: 'Soi đúng địa lý (hình nước Úc, chấm New Norcia ở tây nam, ~31° Nam, phía bắc
    Perth). Sau khi tạo, người chạy máy dời neo callout ch07_s22 (820,597) và đầu đường
    thu dữ liệu (x2,y2) về đúng chấm, giữ đoạn chéo 45°, kiểm hộp "NEW NORCIA" (lx 680,
    ey 497) nằm trên vùng trong suốt (Ấn Độ Dương).'
bg_ch07_carina_sky:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'Background plate for a documentary astronomy diagram, 16:9. Deep navy-black
    southern night sky: a fine, natural starfield of many faint stars of slightly varied
    colour, a very soft diffuse band of the Milky Way crossing diagonally from lower left
    to upper right, the area around the centre a little calmer with only faint stars,
    gentle vignette, fine even grain. No single bright dominant star, no nebula close-up,
    no planets, no Moon, no constellation lines, no grid, no text, no labels, no logos.
    Stylized matte illustration, not a photograph.'
  refs: []
  facts: [F63]
  year: 2026
  size: 1536x1024
subj_beta_carinae_stern:
  kind: illustration
  origin: ai
  tool: 9router/cx/gpt-image-2.6-sunburst
  prompt: 'A single bright blue-white star as seen through a telescope, isolated: a small
    intense white core with a soft round blue-white glow falling off smoothly, plus four
    thin faint symmetric diffraction spikes (horizontal and vertical). Centred, the glow
    about 40% of the frame height, the spikes reaching about 70% of the frame width. Everything
    outside the glow is 100% transparent. Pure transparent background (PNG alpha) with a
    smooth alpha falloff, no hard edges, no other stars, no nebula, no planets, no text,
    no labels, no logos.'
  refs: []
  facts: [F63]
  year: 2026
  size: 1536x1024
  note: 'Beta Carinae chỉ là điểm sáng (không có chi tiết bề mặt): sao chung chung, không
    cần refs. Lõi sao phải nằm đúng tâm (998,454 trên khung) để khớp neo BETA CARINAE và
    tâm ngắm khung 4 góc hẹp (930,386,136x136); khung rộng (760,250,476x408) và hộp
    "KEIN PLANET BEKANNT" (lx 680, ey 708) nằm ngoài quầng sáng. Alpha mềm: không chạy
    --soften nếu check_cutout báo viền do quầng mờ là chủ ý; ghi log.md.'


## Luật sa bàn (sổ tay B.5)
## B. Hình và âm thanh
Mặc định là **phong cách B**, Sếp duyệt ngày 2026-12-04 sau bản test Apollo 13. Gemini so 3 bản cạnh nhau: B 8,5, bản chỉ có tư liệu và nhạc 7,0, bản không nhạc 5,5. Chi tiết ở `research/apollo13-test/ket-qua.md`; bộ mẫu dựng dùng chung ở `core/remotion/` (bộ áo theo kênh: `docs/bo-ao.md`). Phong cách B gồm:
- Tư liệu gốc là nền.
- Sa bàn giải thích chỗ cơ chế khó (B.3).
- Tiếng gốc làm điểm ngắt nhịp.
- Nhạc tự hạ khi có giọng và tắt đúng lúc.
- SFX gắn với cảnh.

### B.1 Hình
- Tư liệu thật từ khoảng 75% thời lượng, cả tập và 6 phút đầu; mỗi đoạn 6 phút sau từ khoảng 70% (hiến pháp 5.0, từ E003; E001-E002 luật 80% cũ). Từ 2026-12-06 (Sếp chốt, mọi tập đang làm): tư liệu thật = video tư liệu **cộng** ảnh chụp thật và trang tài liệu thật đúng vật, đúng năm/đúng sự kiện (ảnh gốc, bản ghi, tài liệu gốc) **có chuyển động camera**; **không cộng**: sa bàn (kể cả dựng từ ảnh thật cắt nền), đồ họa, minh họa, ảnh 9router/AI, thẻ chữ, ảnh đứng yên (`motion: "none"`), ảnh/tài liệu đứng thay; máy xét ở `rz.archive_still_problem`, `edl.json` `archival: false` để loại ảnh gốc không chắc (ảnh vẽ khái niệm). Video thuần vẫn được in riêng; đầu tập vẫn ưu tiên phim. Phần còn lại là minh họa (B.3). Một nguồn cắt thành nhiều cảnh, mỗi đoạn dùng một lần.
- **Logo góc (bug)** (Sếp chốt 2026-12-06, hiến pháp Điều 7; phương án gốc `research/brand/logo-r/on-video.md`):
  - Mọi tập từ E002: logo R **3 màu** `raumzeugen-r-bug-color-256.png` (bóng mềm xanh đêm), góc phải trên, cạnh ảnh 88 px ở 1080p, lề phải 52 px, lề trên 44 px, đậm 0,80 (Sếp đổi từ 0,85 ngày 2026-12-06), đứng yên, không mờ vào/ra. Không bay, không xoay, không ident.
  - Cảnh có vùng quanh logo sáng (độ sáng trung bình từ 130/255, máy đo trên tư liệu) thì logo tự thêm quầng tối xanh đêm để đủ tương phản (GPT soi E002: logo trơn thiếu tương phản trên trời sáng). Không đổi cỡ, màu, độ đậm.
  - **Hiện liên tục từ khung đầu tới khung cuối** (Sếp sửa 2026-12-06): cả hook, tên chương, lời trích, sa bàn, màn nguồn, end screen. Không ẩn ở đâu, không mờ vào/ra. Phần tử đồ họa nào (thẻ, tên chương, màn nguồn, nhãn sa bàn) đụng góc phải trên thì dời phần tử đó, không dời hay ẩn logo. Tư liệu có chữ thật nằm dưới logo: chọn cảnh/khung khác. (Luật cũ chỉ áp cho E002 bản trong kho.)
  - Máy làm sẵn, **bật mặc định**: thông số ở bộ áo (`core/remotion/src/skins.ts`, ô `logo`), cảnh cần quầng tối ở `core/scripts/logo.py` (timeline.py ghi vào `episode.json`), bộ vẽ `components/LogoBug.tsx`. Tắt một tập: `status.yaml` `logo: false`; tắt cả hệ: `config.yaml` `brand.logo: false`. E001 tắt cố định (cờ legacy).
  - Thumbnail không có logo (`title-thumbnail-rules.md` 3.3). Watermark kênh của YouTube Studio (góc phải dưới) do Sếp bật khi đăng, file `raumzeugen-r-watermark-150.png`.
  - Kiểm: GPT 6.2 sol soi ảnh ghép khung có logo (cảnh sáng, cảnh tối, cảnh có chữ góc phải, giây đầu, thẻ chương, màn nguồn, end screen): logo rõ, có mặt ở mọi khung, không đè chữ.
- **Ảnh AI khi không tìm được tư liệu** (Sếp chốt 2026-12-04):
  - **Không nhãn báo AI trên hình** (Sếp chốt 2026-12-05, từ E002; E001 giữ nguyên): bỏ nhãn "KI-Illustration" (E001 dùng góc trên phải, mờ 70%). Phân loại `photoreal` / `illustration` trong `images.yaml` vẫn giữ để soi hình và để quyết ô nhãn YouTube.
  - Thumbnail không ghi nhãn (`title-thumbnail-rules.md`). Mọi trường hợp đều ghi việc dùng ảnh AI trong mô tả video (C.1); ảnh AI trông như thật về người hoặc sự kiện có thật thì bật ô nhãn nội dung tổng hợp của YouTube (C.2).
  - Sa bàn bằng vật thể AI (B.3) là trường hợp được phép theo hiến pháp Điều 3 mục 3, vì đó là phần minh họa cơ chế, không có tư liệu thay thế.
  - **Bám tham chiếu thật** (Sếp chốt 2026-12-05, hiến pháp Điều 3 mục 3):
    - Mỗi ảnh AI khai trong `images.yaml` kèm ảnh tham chiếu thật (`refs`) và dòng dữ kiện (`facts`). Ảnh trông như thật bắt buộc có tham chiếu.
    - Ảnh tham chiếu là vật hoặc nơi liên quan. Nếu đã có ảnh thật của đúng cảnh thì dùng ảnh thật, vì ảnh AI sẽ chỉ chép lại nó.
  - Mặc định:
    - Khi đủ ý thì dùng phong cách minh họa (ví dụ vật thể đất sét trắng trên sa bàn). Cần cảnh cụ thể trông như thật thì dùng ảnh trông như thật, kèm nhãn.
    - Không dựng gương mặt người thật nhận diện được. Nếu cần người thì dùng dáng, bóng, góc sau lưng.
    - Thiết bị và trang phục đúng thời đại.
    - Không dùng cho khoảnh khắc có người chết.
  - **[S]** Lý do: lời chê nặng nhất với đối thủ là ảnh AI sai, ví dụ phi hành gia mất mũ trên Mặt Trăng, von Braun sai mặt.
  - **GPT 6.2 sol** soát từng ảnh AI và toàn bộ ảnh ghép (sai thời đại so với câu lời, nhãn, ảnh có trông như thật không), theo bộ máy bản 4.
  - Có sơ đồ hoặc ảnh gốc của NASA cho cùng ý (ví dụ sơ đồ huấn luyện, hình trong Mission Report) thì ưu tiên dùng hình gốc.
- Không dùng AI để làm nét, tô màu hay "phục chế" tư liệu gốc. Lý do: giữ đúng lời hứa "Originalaufnahmen", và tránh diện nội dung bị chỉnh sửa.
- Đồ họa dữ liệu (quỹ đạo, dòng thời gian, so sánh) chỉ ở chỗ lời khó hình dung. Cơ chế kỹ thuật thì dùng sa bàn (B.3).
- **Thẻ** theo `card-rules.md`.
  - Ánh xạ 5 hồi của card-rules (mở đầu, chuẩn bị, cao trào, cú lật, kết) sang các mốc ở A.4: mở giữa cảnh và đảo khung → con người và bối cảnh → đơn vị 1 và 2 → lật lớn → hệ quả, ý nghĩa và kết.
  - Ngân sách theo nhóm độ dài ở `card-rules.md` (15-20 phút khoảng 13 thẻ; từ 20 phút khoảng 18 thẻ), mỗi chương tối đa 2 thẻ, cách nhau ít nhất 30 giây.
  - Không đặt thẻ khi đang chạy phụ đề tiếng gốc.
- **Phụ đề tiếng gốc**: chữ trắng, nền đen mờ, giữa phía dưới. Lần đầu xuất hiện ghi tên người nói và năm.
  - Kiểu phụ đề TV Đức (rà "khuôn mẫu" 2026-12-06, Fable 5.2 SỬA; bộ dựng tự làm): không ngoặc kép bao ngoài; mỗi khối tối đa 2 dòng, ≤ 84 ký tự, câu dài tự chia theo câu/dấu phẩy; tên người nói + ngày ("Tên · ngày", ≤ 36 ký tự, không tên phim) chỉ ở **khối phụ đề đầu tiên** của lời trích, và chỉ ở lời trích **quan trọng**: (1) lần đầu người đó nói; (2) lời trích then chốt của tập (đỉnh, cú lật) do Opus đánh dấu `edl.json` → `otons: {"<id>": {"speaker": true}}`, tối đa 3 mỗi tập; (3) người đó nói lại sau khi đã có người khác nói (tiếng gốc khác xen giữa) hoặc cách lần trước trên ~60 giây. Người đọc lời phim vô danh không ghi tên. Máy tự quyết (`timeline.who_plan`), `plan_lint` kiểm trần và id (Sếp chốt 2026-12-06, hiệu lực ngay); `oton.yaml` `who` của người đọc vô danh để trống.
  - **Từ E003** (Sếp chốt 2026-12-06; `card-rules.md` mục 6.6): người nói không rõ tên (thuyết minh phim, phóng viên…) ghi `Vai trò, nguồn · năm` trong `oton.yaml` `who`, ví dụ „Sprecher, US-Militärfilm · 1962“; hiện ở khối đầu lần đầu nói, không lặp trừ khi người khác xen giữa hoặc cách > 60 s. Dòng tên/vai trò IBM Plex Mono 34 px chữ trắng (E002: 24 px xanh băng, khó đọc trên điện thoại).
  - Khối tiếng gốc của người có tên mở bằng **hình người đó** trong 3 giây đầu (cảnh khai `speaker_shot: true`; khác `otons.<id>.speaker` là cờ lời trích then chốt); không có hình thì khai `speaker_absent: "<lý do>"` trong `oton.yaml` (từ E003, `plan_lint`).
- **Tư liệu chạy thẳng** (rà "khuôn mẫu" 2026-12-06, Fable 5.2 SỬA, bộ dựng từ core mới): clip đứng yên ở 1,03 (đủ cắt mép), không zoom chậm mặc định; đẩy chậm 1,03 → 1,06 chỉ khi cảnh khai `push: true`, cảnh từ 6 s, tối đa 1/5 số clip. Viền tối nhẹ (0,25). Hình hiện đại (nguồn từ 1990) và mô phỏng (`simulation: true`): không lọc màu, không viền tối, không hạt phim. Viền đen phim cũ dò ở từng cảnh, cắt thêm 1% mép (`prep_assets`).
- **Tài liệu gốc** (`doc`): phải đẩy vào dòng được kể (`focus.scale` ≥ 2,2, bắt đầu trong 1,5 s đầu), tối đa 2 cảnh tài liệu mỗi chương, không sepia giả (từ E003, `plan_lint`).
- **Hình đứng thay**: một nguồn đứng thay ≤ 8% thời lượng tư liệu, ≤ 3 cảnh liền nhau cùng nguồn; trần đứng thay 20% là **lỗi** (MrBeast quyết theo phiếu Fable, từ E003; E002 lặp một hoạt hình khoảng 30 cảnh).
- **Săn ảnh đúng sự kiện trước khi lập kế hoạch (F3 v5.2, từ E008)**: ở bước `tu-lieu`, với mỗi đoạn của `coverage.md` loại "đúng" mà chỉ có ảnh (đề ít video kiểu E007), bắt buộc tra kho ảnh NASA PD theo ngày/sứ mệnh (mã `S-`, `ISS0xx-E-`, `AS-`) và trang báo cáo gốc (MIB, PAO, Mission Report), ghi kèm `time_of_day` (ngày/đêm, trong/ngoài trạm) và `event_date` trong `footage.yaml` (trần tìm 45 phút). `coverage.py` và `plan_lint.py` cảnh báo khi `stand_in` > 15% thời lượng một chương (`v52.stand_in_max_ratio_ch`). Cảnh `stand_in` không được nằm ở câu có tên riêng hoặc mốc giờ (`plan_lint`, F4).
- **Nhãn góc khi mở chương**: bộ dựng không vẽ nhãn góc khi tên chương đang hiện; nhãn cần thiết thì đặt ở cảnh sau.
- **Góc dưới trái** có thể có cùng lúc nhãn thời điểm và thẻ hạng B (từ E002 không còn nhãn "Symbolbild"). Khung dựng xếp chồng: nhãn sát mép, thẻ đặt phía trên nhãn. Đang có phụ đề tiếng gốc thì nhãn chuyển lên góc trên trái.
- **Nhãn trên ảnh tư liệu**: chữ nhỏ IBM Plex Mono ở góc dưới trái khi ảnh chụp ở thời điểm khác lời đang kể (ví dụ "17. April 1970"; từ E003 không tiền tố "Foto:" và không chữ nguồn, credit, giấy phép nào trên hình trên ảnh khoang dịch vụ hỏng, khi lời đang kể vụ nổ ngày 13).
- **Nhãn kiểu phim tài liệu** (Sếp chốt 2026-12-06, hiệu lực ngay; `card-rules.md` mục 6, `plan_lint` bắt): nhãn Mono chỉ ghi **người, nơi, thời điểm**, chỉ ở **lần đầu** người/nơi đó xuất hiện (E001 lặp "Mondoberfläche, Apollo 8, Dezember 1968" hơn 20 lần là kiểu kênh khuôn mẫu); không chữ giải thích loại hình ("Fernsehbild", "Testbild", "Aufnahme", "Animation", "Visualisierung"); hình đứng thay không mang nhãn nào; dấu FALSCH / X đỏ tối đa 1 mỗi tập, để cho cú lật lớn nhất.
- **Chú thích hình khó hiểu** (Sếp chốt 2026-12-06, áp từ E003; `card-rules.md` mục 6.7, `plan_lint.caption_checks`): chỉ khi người xem khó tự hiểu hình (vật lạ, sơ đồ kỹ thuật, nơi không rõ, người không quen mặt, ảnh kỹ thuật như quang kế, radome); hình tự rõ thì không. Một dòng ≤ 10 chữ, ≤ 70 ký tự (không tính năm/số; Sếp sửa 2026-12-06, thay 6), Mono nhỏ góc dưới trái, không hộp to, không gạch đầu dòng, không tiêu đề, không icon, mờ vào/ra ~3,5 s đầu cảnh. Nội dung là sự thật của hình („Radarstation Andover, Maine“, „Photometer, Neuseeland 1962“), không nhãn loại hình, không credit. Hình đứng thay: chỉ mô tả đúng cái trong hình. Tối đa 3 trong mỗi phút, không 2 trong 10 s, không trong 8 s đầu. Khai `caption` trên cảnh `edl.json`.
- **Thẻ thông tin + thanh dòng thời gian chương** (Sếp chốt 2026-12-07, áp từ E006; `card-rules.md` mục 7, `plan_lint.infocard_checks`): thẻ nhân vật, mốc, tàu/thiết bị một dòng ≤ 10 chữ góc dưới trái 3-4 s; cảnh quan trọng được có thẻ khi mang thông tin mới; trần 4 lớp chữ mỗi phút chung với chú thích; được có thẻ trong 8 s đầu nhưng không trên cảnh mở; mỗi chương từ chương 1 có thanh dòng thời gian mảnh ở mép dưới. Khai `infocard` trên cảnh và `chapter_bars` trong `edl.json`.
- **Không có chữ báo giọng tổng hợp trên hình** (Sếp chốt 2026-12-04). Từ E002 lời đọc cũng không nhắc (Sếp chốt 2026-12-05); chỉ ghi trong mô tả và nhãn YouTube.
- **Màu và font theo bộ áo của kênh** (`docs/bo-ao.md`). Nghĩa của màu thì giữ chung cho mọi bộ áo: một màu thông tin, một màu nguy hiểm/sai/cái chết, chữ sáng trên nền tối. Hai mục dưới là của **bộ áo raumzeugen**.
- **Màu** (bộ áo raumzeugen): nền `#05080f`; xanh băng `#8fd3ff` cho thông tin; đỏ `#ff5a4f` cho nguy hiểm hoặc sai; trắng `#e9eef5`.
- **Font trong video** (bộ áo raumzeugen; Google Fonts, giấy phép OFL, dùng thương mại được, đủ chữ Đức ä ö ü ß và ngoặc kép „…“; Sếp chốt 2026-12-04):
  - **Tên chương**: Barlow Condensed SemiBold, cùng họ font với thumbnail để nhận diện thống nhất. Trên hình **chỉ ghi tên chương**, không dòng "KAPITEL n" hay số chương (Sếp chốt 2026-12-06, hiệu lực ngay; kiểu phim tài liệu); vạch xanh băng ngắn trên tên chương giữ làm dấu mở chương. Danh sách chương trong mô tả (C.1) giữ nguyên.
  - **Chữ chính trên thẻ, phụ đề tiếng gốc**: IBM Plex Sans (Medium cho dòng chính, Regular cho dòng phụ).
  - **Nhãn** (thời điểm, nơi chốn, tên vật trên sa bàn, số liệu): IBM Plex Mono. Từ E002 không có nhãn "KI-Illustration" hay "Symbolbild"; hình đứng thay khai `stand_in` trong kế hoạch cảnh.
  - **Lời trích**: IBM Plex Serif Italic, ngoặc kép „…“.
  - Lý do: họ IBM Plex mang chất kỹ thuật, hồ sơ và điện văn của ngành vũ trụ, hợp với giọng "điều tra quanh nhân chứng". Bản Mono gợi bản ghi điện văn NASA. Cả họ đồng bộ nét, đọc rõ trên điện thoại.
  - Thay cho Avenir Next, Menlo, Georgia (font hệ điều hành, giấy phép thương mại chưa rõ).
- Không dùng màu cam hoặc vàng hổ phách, thẻ "?" của Sternenakte, hay khuôn của Tiefe & Ferne.
- Tư liệu cũ giữ màu gốc, phủ một lớp hạt nhẹ.
- Độ dài cảnh: 3-6 giây ở đoạn kịch tính; 6-10 giây ở cảnh tư liệu dài, đoạn giải thích hoặc có tiếng gốc. **Nhịp cảnh** (Sếp chốt 2026-12-06, từ E002 bản dựng lại; thay luật cấm cảnh dưới 3 giây): cấm cảnh dưới 1 giây; không quá 3 cảnh dưới 2 giây liền nhau, trừ đoạn dựng nhanh có chủ ý mà mọi cảnh trong chuỗi khai `montage_ok: "<lý do>"` (bỏ `short_ok`). **Mở đầu** (Sếp chốt 2026-12-06): cảnh mở là hình ấn tượng nhất, có tính hook nhất của tập (ứng viên ở `hook.yaml`, GPT 6.2 sol xếp hạng, cảnh mở là hạng 1); lần chuyển cảnh đầu nằm trong giây 5-8, sang cú máy khác; lời đọc trên cảnh mở không khẳng định hình là nơi/sự việc khác (khai `stand_in` nếu cần); hình mở được dùng lại ở cao trào 1 lần (`hook_reuse`, khác mốc hoặc khác khung). Một tập 27 phút cần khoảng 200-400 cảnh video không lặp, nên kiểm kê kho tư liệu ngay khi chọn đề.
- **Bài học E001** (sổ lỗi 41): kiểm ngay từ bước tư liệu có hình chuyển động của **nhân vật chính** với giấy phép rõ; độ dài đoạn kể về một người hoặc vật vừa với lượng hình hợp lệ của họ. Mỗi ảnh tĩnh hoặc sa bàn dùng 1 lần cả tập. 6 phút đầu không dồn ảnh tĩnh: tỉ lệ tư liệu thật tính cho từng đoạn 6 phút (75% đoạn đầu, 70% đoạn sau, từ E003; ảnh/tài liệu gốc có chuyển động được cộng từ 2026-12-06 nhưng ảnh đứng yên, đứng thay thì không), không chỉ cả tập; đầu tập ưu tiên phim (huấn luyện, phóng, họp báo).
- **Cuối video**: màn hình kết (từ E003 không còn màn hình ghi nguồn; nguồn ở mô tả) 15-20 giây dẫn tới một tập liên quan. Chưa có tập liên quan thì dẫn tới tập mới nhất kèm nút đăng ký. Các phần tử màn hình kết gắn lúc đăng theo kênh được chọn; video trong kho chỉ để trống vùng 15-20 giây cuối (hiến pháp Điều 7a).
- **Soát clip**: lập ảnh ghép khung mỗi 1-3 giây quanh mỗi mốc cắt. Phim 1970 hay có khung nhiễu băng VHS, bảng đo phim, chữ của đài truyền hình. Ảnh ghép mỗi 40 giây không bắt được các lỗi này.
- Phim 4:3 nằm trong khung 16:9: dò viền đen một lần cho mỗi nguồn ở một cảnh sáng (cảnh tối làm cropdetect sai), cắt viền rồi phóng kín khung.

### B.2 Âm thanh
- Giọng Konrad theo `docs/voice-konrad.md` (`eleven_multilingual_v2`, khoảng 130 chữ/phút). Mốc từng từ bằng mlx-whisper; mọi mốc cắt hình, thẻ, SFX và nhạc neo vào chữ trong lời (`edl.json` → `timeline.py`).
- **Năm lớp**:

  | Lớp | Mức so với giọng | Ghi chú |
  |---|---|---|
  | Giọng | 0 dB | |
  | Tiếng gốc | Ngang giọng | Lọc nhẹ (thông dải khoảng 250-3.800 Hz), phụ đề tiếng Đức |
  | Nhạc | Dưới giọng **16-18 dB** khi có giọng, lên khoảng 6 dB khi giọng nghỉ quá 1 giây | Tự hạ theo mốc từng từ. **[D]** Kênh cùng kiểu (Sternenakte) để nhạc dưới giọng 15-17 dB; các phim có người đọc thật để 8-10 dB |
  | Tiếng nền | Khoảng -28 dB | Tiếng ù khoang tàu, nhiễu radio, chạy dưới đoạn lặng để lặng không thành "chết tiếng" |
  | SFX | Theo cảnh | Xem dưới |

- **Nhạc**:
  - Nguồn: YouTube Audio Library, loại "Attribution not required" (Sếp chốt 2026-12-04). Kiểm Content ID ở chế độ riêng tư.
  - Không bỏ nhạc: bản test không nhạc bị chấm thấp nhất vì giọng tổng hợp lộ nhịp máy, SFX nghe trơ.
  - Đổi bài ở cú rẽ lớn, khoảng 2,5-3 phút một bài.
  - **Tắt nhạc** khoảng 1 giây trước câu lật lớn, và trong lúc phát tiếng gốc quan trọng. Theo Gemini, đây là điểm đắt nhất của bản B.
  - Không dùng violin bi lụy kéo dài. **[S]** Nhạc to và nhạc violin từng bị chê.
- **SFX**: khoảng 1,5-3 điểm/phút, phần lớn là âm "thật" gắn với cảnh:
  - Tiếng bíp Quindar (2525 Hz mở kênh, 2475 Hz đóng kênh, 250 ms) quanh câu của CAPCOM.
  - Nhiễu radio lấy từ chính băng NASA.
  - Tiếng gầm lấy từ phim phóng tàu.
  - Tiếng trầm đục khi nói tới va chạm hoặc nổ. Tiếng nổ trong chân không không dùng tiếng vang như phim.
  - Whoosh và tiếng va ở sa bàn để nhỏ. Gemini chê to là "màu trailer"; đã hạ 4 dB.
  - SFX tự tổng hợp bằng ffmpeg thì không vướng giấy phép.
- **Tiếng gốc**: làm điểm ngắt nhịp khoảng 2-3 phút một lần.
  - **Kiểm người nói** bằng cách chép lời riêng từng clip, rồi đối chiếu bản ghi lời AFJ. Whisper cắt theo câu đã gán nhầm câu của Swigert thành của Lovell.
- **Âm lượng thành phẩm**: -14 LUFS, đỉnh dưới -1,5 dBTP (ffmpeg `loudnorm` sau khi render).
- **Chuẩn file xuất** theo khuyến nghị tải lên của YouTube cho 1080p SDR (`support.google.com/youtube/answer/1722171`, Sếp chốt 2026-12-05):
  - MP4, moov ở đầu file, không edit list.
  - H.264 High, progressive, 30 fps, 2 B-frame, GOP đóng 15 khung, CABAC, VBR 8 Mbps, 4:2:0, BT.709.
  - AAC-LC 48 kHz stereo, đặt 384 kbps.
  - `render.py --final` tự kiểm từng mục.

### B.3 Sa bàn giải thích (từ E003 là một dạng của minh họa B.4)
- **Khi nào dùng**: chỗ cơ chế kỹ thuật khó hình dung (ví dụ hộp lọc vuông không lắp vừa lỗ tròn).
  - Mỗi tập 1-3 khối, mỗi khối 8-15 giây.
  - Tính vào phần khoảng 25% không phải tư liệu thật.
- **Phong cách**:
  - Nền `#05080f`, lưới xanh băng mờ, máy quay đẩy chậm.
  - Vật thể đất sét trắng (ảnh AI qua 9router, nền trong suốt) hoặc hình vẽ bằng code. **Từ luật dựng sa bàn (Sếp chốt 2026-12-06, B.5)**: chủ thể là asset PNG nền trong theo thứ tự ảnh thật cắt nền → mô hình 3D NASA → 9router (nền luôn 9router; chủ thể không có ảnh thật/3D NASA cũng 9router, kể cả vật có tên khi có ref + soi đúng chi tiết; 2026-12-07); code chỉ vẽ camera, mũi tên, quỹ đạo, nhãn.
  - Khung nét đứt xanh băng để chỉ hình dạng. Dấu X đỏ cho chỗ "không được", tối đa 1 dấu X/FALSCH mỗi tập (Sếp chốt 2026-12-06).
  - Nhãn tên vật ngắn, font IBM Plex Mono, ví dụ KOMMANDOKAPSEL, MONDFÄHRE.
- **Chuyển động** theo mốc từng từ:
  - Vật hiện ra đúng lúc lời nhắc tới.
  - Khung nét đứt hiện ở chữ chỉ hình dạng.
  - Va và X đỏ ngay sau chữ chốt.
- **Hướng nâng cấp** (Gemini góp ý, chờ thử):
  - Đổi sang nét bản vẽ kỹ thuật cho hợp chất phim 1970.
  - Thêm 3-4 giây sơ đồ luồng khí hoặc cơ chế giải pháp. Ví dụ dùng sơ đồ gốc NASA-S-70-5826.

---

### B.4 Minh họa (luồng v3, Sếp chốt 2026-12-06, từ E003)
- **Khi nào**: thứ tự cho một câu: (1) tư liệu đúng; (2) **minh họa** khi câu kể nơi, người, sự việc cụ thể mà không có tư liệu đúng, hoặc khi câu giải thích cơ chế, khoảng cách, quỹ đạo, số liệu; (3) tư liệu đứng thay chỉ dưới câu **không** khẳng định cụ thể; (4) ảnh AI trông như thật là cách cuối. Gán ở bảng phủ tư liệu theo câu (`coverage.py`), trước cổng kịch bản.
- **Luật "câu khẳng định cụ thể không dùng hình đứng thay"** (MrBeast chốt 2026-12-06). Trần hình đứng thay 20% thời lượng tư liệu: **cảnh báo** cho tới khi thử trên kịch bản E002 đạt (không báo giả ở câu đã ĐẠT), sau đó là lỗi.
- **4 cách**, ghi `illus_method` (a/b/c/d) và `illus_reason` trong `edl.json`:
  - a. Dựng bằng code/Remotion: bản đồ động, quỹ đạo, sơ đồ cắt lớp, dòng thời gian, so sánh số liệu. Dữ liệu có dòng `facts.md`.
  - b. Ảnh thật tách nền + chuyển động (parallax, xoay, ghép lên sa bàn). Chỉ ảnh phạm vi công cộng hoặc CC BY (không CC BY-SA); người chỉ đứng yên, không ghép hành động. Ghi link gốc + giấy phép trong `images.yaml` và `log.md`.
  - c. Vật thể PNG qua 9router + chuyển động; ghi prompt + model; không trông như ảnh chụp.
  - d. 3D: sa bàn, mô hình tên lửa, vệ tinh, bệ phóng, Trái Đất.
- **Phong cách**: rõ là minh họa (nền đồ họa hoặc lưới, màu và font bộ áo), không hạt phim, không viền phim, không giả ảnh/phim thật. Không nhãn, không câu báo AI.
- **Bắt buộc**: ≥ 1 cảnh sa bàn hoặc minh họa có chiều sâu (máy quay 3D, ≥ 2 lớp parallax, hoặc bản đồ nghiêng) dài 6-15 giây, bắt đầu trước 2:00 (khuyên 0:20-1:45, sau cảnh mở bằng tư liệu thật), gắn với một câu trong lời. Khai trong `edl.json` bằng `depth: true` cho cảnh `sabaan` hoặc `illus`.
- **Mật độ**: tư liệu thật (video + ảnh/tài liệu gốc có chuyển động camera, B.1) ≥ 75% cả tập và 6 phút đầu, ≥ 70% mỗi đoạn 6 phút sau; sa bàn không cộng; một khối minh họa liền ≤ 30 giây; 8-15 khối mỗi tập 17-20 phút là mức thường.
- **Chữ trong minh họa**: tiếng Đức, ngắn, không chép lời; tối đa 4 nhãn và 8 chữ mỗi khối; không tính vào ngân sách thẻ (MrBeast chốt 2026-12-06).
- **Không giống tập cũ**: mỗi tập khác góc máy, chuyển động, màu/ánh sáng, bố cục; máy kiểm trùng giữa các tập (sổ minh họa dùng chung, đợt 0B).
- **Ai làm, ai chấm**: Opus viết code minh họa mỗi tập trong khâu kế hoạch cảnh; khối dựng dùng chung do worker code làm. Cảnh minh họa qua `plan_lint`, ảnh ghép GPT 6.2 sol (đúng vật, đúng địa lý, tỉ lệ, số liệu, không giống ảnh thật; từ luật B.5 thêm "đúng chi tiết" và "đồng bộ"), Neon High ở chương và bản cuối.
- **Sa bàn** (cảnh `sabaan`, hoặc `illus` có chiều sâu) theo luật dựng sa bàn B.5; luật B.5 đứng trên các dòng B.3, B.4 nói về cách vẽ chủ thể và hạt.

### B.5 Luật dựng sa bàn / minh họa (Sếp chốt 2026-12-06, hiệu lực ngay)
**Áp dụng**: E003 (đang dựng bản cuối) chỉ cảnh phải sửa mới; E004 các cảnh còn soi/sửa; E005 trở đi từ đầu. E001, E002 giữ nguyên. Máy (`config.yaml` khối `sabaan_assets`, `from: 5`) chặn từ E005; E003-E004 chỉ cảnh báo, Opus chạy kiểm tay cho cảnh sửa. Tập nhận phần máy qua `status.py upgrade-core` (luật cứng 16).
1. **Asset PNG + Remotion lo chuyển động.** Sa bàn minh họa dựng bằng asset PNG nền trong; Remotion chỉ lo camera đẩy/lia, mũi tên, quỹ đạo, nhãn. Không để Remotion tự vẽ khối, đường, mặt phẳng làm **chủ thể** (lộ đồ họa máy). `plan_lint` (`sabaan_asset_checks`): cảnh minh họa có chiều sâu mà không có lớp PNG nào là lỗi từ E005.
   - **Thứ tự lớp**: mỗi lớp PNG trong `edl.json` `illus.layers[]` khai `role`: `"bg"` = nền (địa hình, bầu trời, Trái Đất) vẽ **dưới** SVG nên nhãn, mũi tên, đường bay luôn nổi trên; `"subject"` (mặc định khi không khai, như cũ) = vẽ trên SVG. Máy ghi lớp nền vào `illus.under` của `episode.json`.
2. **Thứ tự lấy asset**: (a) ảnh thật (NASA/phạm vi công cộng hoặc CC hợp lệ) cắt chủ thể, nền trong; (b) mô hình 3D chính thức của NASA (miễn phí, công cộng, `footage-sources.md`) chụp ra PNG, nếu có; (c) PNG nền trong tạo bằng 9router.
3. **9router (Sếp chốt 2026-12-07, thay luật 2026-12-06; từ E006 từ đầu, E005 chỉ cảnh còn đang làm/sửa, không dựng lại cảnh đã đạt)**:
   - **Nền/background** của sa bàn và minh họa do 9router tạo (trời sao, địa hình, bề mặt Mặt Trăng/hành tinh, Trái Đất nhìn từ quỹ đạo, phòng/không gian chung, ánh sáng, khí quyển).
   - **Chủ thể** giữ thứ tự: ảnh thật cắt nền → mô hình 3D NASA → 9router. Thứ không tìm được ảnh thật và không có 3D NASA dùng được thì 9router tạo, **kể cả tàu/thiết bị thật có tên** (Saturn V, LM Eagle, Vostok...). Với vật có tên bắt buộc: đưa ảnh/bản vẽ/sơ đồ kỹ thuật tham chiếu vào prompt (`refs` trong `images.yaml`), rồi qua soi "đúng chi tiết" (`review-brief.md` Soi hình mục 11: hình dáng, tỉ lệ, số bộ phận, màu, logo/cờ); sai thì làm lại, không dùng.
   - Giữ nguyên: Remotion chỉ lo chuyển động/mũi tên/quỹ đạo/nhãn; kiểm mép cắt; lớp phủ + soi "đồng bộ"; nhìn rõ là sa bàn/minh họa, không giả ảnh/cảnh quay thật, không nhãn minh họa trên hình; ảnh 9router không tính vào sàn 75%; không lặp cảnh giữa các tập; không dùng AI tạo người thật có tên để giả làm họ.
   - Ghi nguồn gốc asset AI trong hồ sơ tập (`images.yaml`: prompt, model, refs, kết quả soi; `log.md`).
4. **Kiểm mép cắt tự động** mọi PNG cắt nền: `check_cutout.py` (viền trắng/tối, răng cưa, chủ thể chạm biên khung). `prep_assets.py` tự chạy cho mọi lớp/vật sa bàn, minh họa của tập (`qa/cutout.json`, chặn từ E005). Mép xấu: `check_cutout.py ep <mã> --soften` (khử viền, mềm alpha, ghi `log.md`), vẫn trượt thì đổi ảnh. **Từ E008 (F6 v5.2)**: `gen_images.py` tự chạy `check_cutout --soften` ngay sau khi tạo cho asset nền trong/sa bàn (và `prep_assets.py` tự `--soften` nếu còn viền/răng cưa); **trần lượt mỗi asset AI = 2** (`v52.asset_retry_max: 2`, không đặt trần tổng số asset của tập): trượt lần 2 thì máy chặn, phải đổi cách theo B.5 — (a) vẽ code/Remotion, (b) ảnh thật cắt nền / mô hình 3D NASA, hoặc bỏ cảnh minh họa dùng tư liệu thật.
5. **Đồng bộ**: một lớp phủ chung (màu + hạt nhẹ đều) cho cả sa bàn, đồ thị và thẻ chữ, nhãn nằm trên chúng: `config.yaml sabaan_assets.unify` (bật mặc định từ E005; ghi đè theo tập ở `edl.json`/`status.yaml` `unify`, theo cảnh bằng `unify` của cảnh, `false` = tắt). Đây là lớp hòa asset khác nguồn, không phải giả phim cũ: không viền phim, không rung, không xước (thay dòng "không hạt phim" của B.4 cho sa bàn). Ảnh ghép soi thêm mục "đồng bộ" (hướng sáng, tỉ lệ, độ hạt).
6. **Kho asset chung của niche**: asset PNG đạt đưa vào `config.yaml paths.asset_library` (ngoài Git, luật cứng 9) bằng `check_cutout.py lib-add` (đòi nguồn + giấy phép từng file, chặn asset chưa đạt kiểm mép, 9router cho vật có tên phải khai `--named --refs ... --review-ok` (có ref + soi đúng chi tiết ĐẠT)); `index.yaml` trong kho ghi nguồn, giấy phép, cách làm, chỉnh sửa. Tập sau tìm trong kho trước khi cắt hay tạo mới.
7. **Ảnh CC đã cắt/chỉnh**: ghi công trong mô tả như luật hiện hành (C.1 mục 11: tác giả, nguồn, tên đầy đủ giấy phép, không link), kèm "bearbeitet".
   - **Trường nguồn `origin` trong `images.yaml`** (sổ lỗi 80, hiệu lực ngay, mọi tập đang làm): mỗi mục khai `origin: real_cutout` (ảnh thật PD/CC cắt nền, kèm `src`/`source`/`url` + `license`), `nasa3d` (mô hình 3D NASA chụp ra PNG) hoặc `ai` (ảnh 9router, kèm `tool: 9router/<model>`). Chỉ mục `ai` là ảnh AI: `meta_check` chỉ đòi câu báo ảnh KI ở Transparenz khi có mục `ai`; **thiếu `origin` thì máy cảnh báo và coi như ảnh AI** (không lỡ giấu ảnh AI); khai thật mà có `prompt`, `kind: photoreal` hay chữ 9router vẫn bị coi là AI. Ảnh CC cắt nền: `meta_check` đòi mô tả có "Creative Commons …" và "bearbeitet" (và trường `credit`/`author` nếu khai). Khai cho tập có sẵn: `images_origin.py <mã>` (xem đề xuất) rồi `--apply` (chèn chữ, giữ chú thích; mã băm cổng plan-lint/prep-assets bỏ qua `origin`/`tool` nên không mất ĐẠT, không đổi băm render). `check_cutout.py lib-add` ghi cùng trường vào `index.yaml` của kho asset chung; chép asset từ kho vào tập thì chép cả `origin`/`tool`.
8. **Tính sàn tư liệu thật** (sửa 2026-12-06, Sếp chốt): sàn 75/75/70% (`plan_lint.py` mục 1) đếm video tư liệu **và** ảnh chụp / trang tài liệu gốc đúng sự kiện có chuyển động camera (B.1). Cảnh sa bàn dựng từ ảnh thật là tư liệu thật được dùng lại (nguồn hợp pháp ở `footage.yaml`, không phải ảnh AI, không tính vào phần "ảnh AI"), nhưng **không** cộng vào sàn: nó nằm trong phần tối đa khoảng 25% minh họa. Asset cắt nền khai `cutout: true` nên dù dùng làm cảnh `still` cũng không cộng. Asset 9router không bao giờ tính là tư liệu thật. Asset ảnh thật/3D NASA khai ở `footage.yaml` (có `license`, `url`, `cutout: true` hoặc `nasa3d: true`); asset 9router khai ở `images.yaml`.
9. **Dọn đồ bị loại** (luật cứng 13) vẫn áp: asset/PNG bị loại đã có bản thay đạt, không còn trong danh sách cảnh: ghi `log.md` (tên file, nguồn, lý do) rồi xóa ngay (`prune.py`).


### B.6 Đồ họa & thẻ v5.9 (Sếp duyệt 2026-12-09, áp từ E008; `card-rules.md` mục 8)
1. **Nhãn trên sa bàn / minh họa chỉ bằng `callouts`** (neo + đoạn chéo 45° + đoạn ngang + hộp nhãn ở vùng trống) và **`brackets`** (khung 4 góc). Không `tag: "text"` đặt tay, không `circle` nét đứt (máy chặn). Chú thích ≤ 22 ký tự, ≤ 2 cùng lúc, ≤ 3 mỗi cảnh (`until` để tắt trước khi bật cái tiếp).
2. **Bố cục chừa đáy**: chủ thể sa bàn / minh họa cách đáy ≥ 180 px; 40 px đáy không chữ. Kế hoạch cảnh đặt `y`, `w`, `camera` sao cho vật nằm trên dải thanh chương + thẻ Cấp 2.
3. **Ảnh nền phức tạp** (ảnh thật, phông 9router, `under`): khai `keepout` (hộp px hoặc đa giác) quanh vật để máy kiểm chữ đè; PNG nền trong máy tự đo bằng mặt nạ alpha từng điểm.
4. **Thẻ hook Cấp 1 bắt buộc**: cảnh mở sạch, cắt sang cảnh thứ hai ở 5,0-6,5 s, `hero` bật từ cut + 0,3 s, chậm nhất 7,0 s; dòng chính là con số / sự việc gây tò mò nhất có trong `facts.md`. Cấp 1 cho mốc trọng đại tối đa 1 mỗi 120 s.
5. **Thẻ Cấp 2 3-6 s**: bỏ trống `dur` để máy tự tính theo độ dài chữ và co vào cuối cảnh.
6. Mẫu: `research/visual-v59-proto/frames/*.jpg` (01 sa bàn chú thích không đè, 02 cỡ và độ cao thẻ, 03 chú thích kỹ thuật, 04 thẻ hook + mốc năm, 05 kiểm 480p).

## Kịch bản ch09 + mốc giọng
### ch09 Der zweite Spiegel
[ch09_1] {ch09_1.s1 @0.0s ~6.1s `ch09_1`} Erinnern wir uns an Rochester. Es waren zwei. Einer arbeitet jetzt als Roman am Punkt L2.
[ch09_2] {ch09_2.s1 @0.0s ~5.2s `ch09_2`} Für den zweiten gab es früh eine Idee. Die NASA schlägt vor, ihn zum Mars zu schicken. {ch09_2.s2 @5.5s ~7.7s `ch09_2:Von`} Von dort aus könnte er die Oberfläche etwa viermal schärfer fotografieren als die Kamera HiRISE der Sonde Mars Reconnaissance Orbiter. {ch09_2.s3 @13.2s ~6.4s `ch09_2:Ein#2`} Ein Spionagespiegel, der einen anderen Planeten beobachtet. Die Idee hat etwas für sich. {ch09_2.s4 @19.5s ~4.2s `ch09_2:Nach`} Nach unten schauen kann so ein Spiegel ja. Nur eben nicht auf die Erde.
[ch09_3] {ch09_3.s1 @0.0s ~6.9s `ch09_3`} Bei einer Pressekonferenz im Juli 2026 kommt die Frage nach dem zweiten Spiegel noch einmal auf. {ch09_3.s2 @7.3s ~2.5s `ch09_3:Shawn`} Shawn Domagal-Goldman antwortet knapp.
[O-TON o04]
[ch09_4] {ch09_4.s1 @0.0s ~7.7s `ch09_4`} Keine Pläne also. Zumindest keine bekannten. Laut Scientific American hat die NASA später auf die übrige Hardware verzichtet. {ch09_4.s2 @8.0s ~7.7s `ch09_4:Also#2`} Also auf das zweite Teleskop und die Teile für ein drittes. Eines der übrigen Teleskope hatte einen kleinen Fehler im Spiegel. {ch09_4.s3 @15.9s ~3.8s `ch09_4:Wo`} Wo das zweite Teleskop heute ist, ist öffentlich nicht bekannt.
[ch09_5] {ch09_5.s1 @0.0s ~5.5s `ch09_5`} Vielleicht steht es noch in einem Reinraum. Vielleicht nicht. Die NRO sagt dazu nichts.
[ch09_6] {ch09_6.s1 @0.0s ~8.7s `ch09_6`} Zwei Spiegel, ein Lager, ein Geheimdienst. Von einem der beiden kennen wir jetzt die ganze Geschichte. Vom anderen nur den Anfang. {ch09_6.s2 @9.0s ~6.2s `ch09_6:Und`} Und dieser Anfang ist derselbe: gebaut für einen Auftrag, der nie öffentlich wurde, dann aussortiert.
[ch09_7] {ch09_7.s1 @0.0s ~8.9s `ch09_7`} Deshalb die Frage an euch. Was hättet ihr mit dem zweiten Spiegel gemacht: zum Mars schicken, ein zweites Roman bauen oder im Lager lassen?
[PAUSE 1.5s]
[ch09_8] {ch09_8.s1 @0.0s ~5.5s `ch09_8`} Der erste Spiegel hat seine Antwort gefunden. Er stammt von einer Behörde, die nach unten schaut. {ch09_8.s2 @5.8s ~3.5s `ch09_8:Jetzt`} Jetzt schaut er in jede Richtung. Nur nicht nach Hause.
[ch09_9] {ch09_9.s1 @0.0s ~5.9s `ch09_9`} Dass ein Spiegel von 2,4 Metern ein ganzes Teleskop beinahe scheitern lassen kann, zeigt Hubble. {ch09_9.s2 @5.9s ~3.0s `ch09_9:Wie`} Wie knapp das war, seht ihr in diesem Video.
