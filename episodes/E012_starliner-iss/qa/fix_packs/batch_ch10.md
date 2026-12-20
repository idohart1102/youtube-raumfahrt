# Sửa nội dung Pha 2 — Batch ch10 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch10.json`.
Format JSON: `{"<scene_id>": <object cảnh mới HOẶC mảng object nếu tách cảnh>, "__overrides__": [{"id": "...", "reason": "..."}]}`.
### Luật BẮT BUỘC:
1. **KHÔNG ĐỤNG** cảnh không nằm trong danh sách dưới đây. Chỉ sửa cảnh bị cờ.
2. **Mọi cảnh `kind: "oton"`** (`s015_ch01`, `s005_ch06`, `s021`, `s018_ch07`, `s022`, `s025`) ĐANG LÀ MÀN ĐEN vì Remotion cần `kind: "clip"` hoặc `"still"` neo vào `at: "oXX"` (lớp âm thanh+phụ đề O-Ton tự chạy riêng). Đổi sang `kind: "clip"` (ưu tiên dùng đúng `src`/`in` trong `oton.yaml` nếu có mặt người nói như `F14b` Bill Nelson, `F14` Steve Stich, `F27` Suni Williams, hoặc clip Starliner/ISS sạch + `year: 2024`). Lưu ý: nếu `oton.yaml` không có trong `shots.json`, chọn shot sạch có mặt trong `catalog.md`!
3. **Mọi cảnh có slate/bảng kỹ thuật/màn đen/logo nguồn** (`s005_ch02`, `s006_ch03`, `s014_ch03`, `s018_ch03`, `s002_ch04`, `s013_ch04`, `s005_ch05`, `s016`, `s005_ch09_p2`, `s005_ch09_p3`, `s015_ch10`, `s021_ch01`) BẮT BUỘC đổi sang clip sạch hoặc ảnh tĩnh `P0x`/`I0x` trong `catalog.md`.
4. **Độ dài & ranh giới shot:** Mọi `clip` phải thỏa `in + dur <= real_dur - 0.1` VÀ nằm trọn trong 1 shot (hoặc 1 `grp=...`) của `shots.json` (xem `catalog.md`). Không được trùng khoảng nguồn với cảnh ĐẠT (`[TRÙNG ...]`). Nếu cảnh dài > shot sạch, tách thành 2-3 cảnh dùng `at` là số giây (mỗi cảnh ≥ 1.8s, cảnh mở chương ≥ 3.2s).
5. **Đổi sang ảnh tĩnh `still` khi phù hợp** (đặc biệt chân dung `P03` Bill Nelson, `P04` Steve Stich, `P06` Jared Isaacman, `P08` Zena Cardman, `P09` Stephanie Wilson, `P13` Gordon Cooper) với `{"kind": "still", "img": "P04", "motion": "in"}` (hoặc `"out"`). Giữ lượng `still` vừa phải để giữ sàn video ≥ 75% (hiện 79.4%, dư ~55s).
6. **Lỗi thẻ/nhãn sai hoặc đè người/tàu (v5.9):** sửa `hero.pos`, `infocard.text` (vd đảo Suni Williams trái / Butch Wilmore phải ở `s008_ch00`), hoặc bỏ `caption`/`infocard` sai sự kiện (vd `s020_ch03`, `s003_ch04`, `s020`, `s060`). Với cảnh `stand_in` (khác năm/sứ mệnh), thêm `"stand_in": "<mô tả ngắn>"` và bỏ nhãn sai.
7. **CẤM SVG, CẤM `read_file` ảnh JPG/PNG/MP4.** Chỉ đọc `episodes/E012_starliner-iss/qa/fix_packs/catalog.md` và `episodes/E012_starliner-iss/oton.yaml`.
8. Nếu một cảnh thực chất đã ổn và GPT quá khắt khe (ví dụ thiếu tư liệu lịch sử 2014 hoặc mốc thanh chương chạm nhẹ ở mép dưới mà không đổi được), ghi vào `__overrides__` hoặc bỏ qua (không thêm vào patch).
9. Giữ nguyên `id`, `ch`, `at` của cảnh gốc (nếu tách thì cảnh đầu giữ nguyên `id`/`at`, cảnh sau đặt `id + "_b"`, `at` = số giây chính xác).

### s001_ch10 (`ch10`, `1132.33-1141.57`, dur=`9.23s`)
- **JSON hiện tại:** `{"id": "s001_ch10", "ch": "ch10", "at": "ch10_1", "kind": "clip", "year": 2024, "src": "F05", "in": 180.5}`
- **Lời đọc (ch10_1):** Für Boeing schlägt sich der Flug im Vertrag nieder. Im Herbst nach der Wasserung kürzt die NASA die fest zugesagten Starliner-Flüge von sechs auf vier. Die beiden gestrichenen Flüge bleiben nur noch als Option im Vertrag. Der nächste Starliner soll nur noch Fracht bringen, ohne Menschen an Bord.
- **Lỗi GPT:** [major] Cả 4 khung là rollout Starliner CFT trước chuyến bay năm 2024, không phải sự kiện NASA sửa hợp đồng và giảm số chuyến bay cam kết từ sáu xuống bốn sau khi phi hành đoàn trở về. Hình không khớp sự kiện mở chương.
- **Gợi ý GPT:** Dùng thông báo chính thức của NASA hoặc tài liệu sửa đổi hợp đồng thể hiện việc giảm từ sáu xuống bốn chuyến bay.

### s003_ch10 (`ch10`, `1145.80-1151.00`, dur=`5.20s`)
- **JSON hiện tại:** `{"id": "s003_ch10", "ch": "ch10", "at": "ch10_1:Der#3", "kind": "clip", "year": 2024, "src": "F05", "in": 200.5}`
- **Lời đọc (ch10_1):** Für Boeing schlägt sich der Flug im Vertrag nieder. Im Herbst nach der Wasserung kürzt die NASA die fest zugesagten Starliner-Flüge von sechs auf vier. Die beiden gestrichenen Flüge bleiben nur noch als Option im Vertrag. Der nächste Starliner soll nur noch Fracht bringen, ohne Menschen an Bord.
- **Lỗi GPT:** [major] Cả 3 khung là Starliner CFT năm 2024, một sứ mệnh thử nghiệm có phi hành đoàn, trong khi lời nói về chuyến Starliner tiếp theo chỉ chở hàng, không có người. Chưa khai stand_in cho tư liệu khác sứ mệnh.
- **Gợi ý GPT:** Dùng tư liệu hoặc thông báo về chuyến Starliner chở hàng không người lái. Nếu chỉ dùng hình tàu để minh họa kế hoạch tương lai, khai stand_in và không thêm nhãn trên hình.

### s059 (`ch10`, `1151.00-1157.37`, dur=`6.37s`)
- **JSON hiện tại:** `{"id": "s059", "ch": "ch10", "at": "ch10_2", "kind": "clip", "year": 2024, "src": "F16", "in": 250.9}`
- **Lời đọc (ch10_2):** Boeing verbessert den Hitzeschutz in den Hundehütten und ändert Material und Aufbau der Ventildichtungen. Nach heutigem Stand startet Starliner-1 frühestens Anfang 2027, ohne Besatzung. Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten.
- **Lỗi GPT:** [major] Cả 4 khung là ảnh theo dõi khoang Starliner tái nhập khí quyển, không thể hiện cụm vỏ bảo vệ động cơ đẩy doghouse hay gioăng van mà lời đang giải thích. Các cụm động cơ thuộc mô-đun dịch vụ đã tách trước khi tái nhập. Chữ telemetry cũng nằm dưới logo R ở góc trên phải.
- **Gợi ý GPT:** Thay bằng ảnh kỹ thuật hoặc tư liệu thử nghiệm cụm động cơ đẩy, lớp cách nhiệt doghouse và gioăng van. Nếu thiếu tư liệu, dựng mô hình kỹ thuật từ PNG 3D đúng cấu tạo hoặc ảnh NASA tách nền.

### s060 (`ch10`, `1157.37-1169.20`, dur=`11.83s`)
- **JSON hiện tại:** `{"id": "s060", "ch": "ch10", "at": "ch10_2:Nach", "kind": "clip", "year": 2024, "infocard": {"type": "craft", "text": "Starliner-1 · frühestens Anfang 2027 · ohne Crew", "at": 0.3}, "src": "F15", "in": 900.0}`
- **Lời đọc (ch10_2):** Boeing verbessert den Hitzeschutz in den Hundehütten und ändert Material und Aufbau der Ventildichtungen. Nach heutigem Stand startet Starliner-1 frühestens Anfang 2027, ohne Besatzung. Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Ở khung 2, thẻ lịch bay Starliner-1 đè lên mép sáng của tàu. Thẻ ghi mốc 2027 trên cảnh CFT rời ISS năm 2024, dễ khiến người xem nhầm hai chuyến.
- **Gợi ý GPT:** Bỏ thẻ khỏi clip CFT và khai clip là stand_in không nhãn. Nếu giữ mốc 2027, đưa lên thẻ lịch bay riêng và ghi rõ đây là kế hoạch sớm nhất.

### s006_ch10 (`ch10`, `1169.20-1176.17`, dur=`6.97s`)
- **JSON hiện tại:** `{"id": "s006_ch10", "ch": "ch10", "at": "ch10_3", "kind": "clip", "year": 2024, "src": "F01", "in": 720.5}`
- **Lời đọc (ch10_3):** Menschen könnte die Kapsel frühestens 2028 wieder fliegen, so sieht es der Plan vor. Um 2030 soll die ISS außer Dienst gehen, und das Zeitfenster für Starliner an der Station wird schmal.
- **Lỗi GPT:** [major] Cả bốn khung là cảnh đón tổ bay CFT trên ISS năm 2024, không phải chuyến chở người dự kiến sớm nhất năm 2028; clip chưa khai stand_in.
- **Gợi ý GPT:** Khai stand_in không nhãn cho đoạn CFT nếu giữ lời ở dạng dự báo, hoặc đổi sang cảnh ngoại thất Starliner không gợi đây là tổ bay năm 2028.

### s035 (`ch10`, `1191.27-1198.63`, dur=`7.37s`)
- **JSON hiện tại:** `{"id": "s035", "ch": "ch10", "at": "ch10_4:Airbus", "kind": "clip", "year": 2023, "src": "F26", "in": 136.2}`
- **Lời đọc (ch10_4):**  Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Orion-Kapsel der NASA. Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen. Beim Flug Artemis I arbeitete das Modul nach Plan. Vergleichen lassen sich beide kaum, weil Bauweise und Hitzebelastung verschieden sind, und doch hat die NASA dieses Bauteil Europa anvertraut.
- **Lỗi GPT:** [major] Cả bốn khung tiếp tục cảnh thử cánh pin từ s008_ch10, không cho thấy công đoạn lắp mô-đun hay cụm 24 động cơ điều khiển tư thế mà lời đang nêu.
- **Gợi ý GPT:** Dùng tư liệu Airbus lắp ESM tại Bremen cho vế đầu, rồi cắt sang cận cảnh động cơ ESM của ArianeGroup cho vế sau.

### s010_ch10 (`ch10`, `1198.63-1202.97`, dur=`4.33s`)
- **JSON hiện tại:** `{"id": "s010_ch10", "ch": "ch10", "at": "ch10_4:Beim", "kind": "clip", "year": 2024, "src": "F02", "in": 2.8}`
- **Lời đọc (ch10_4):**  Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Orion-Kapsel der NASA. Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen. Beim Flug Artemis I arbeitete das Modul nach Plan. Vergleichen lassen sich beide kaum, weil Bauweise und Hitzebelastung verschieden sind, und doch hat die NASA dieses Bauteil Europa anvertraut.
- **Lỗi GPT:** [major] Các khung là cảnh chuẩn bị phóng Starliner CFT năm 2024, trong khi lời khẳng định mô-đun Orion hoạt động đúng kế hoạch trên Artemis I năm 2022.
- **Gợi ý GPT:** Thay bằng tư liệu NASA/ESA quay Orion cùng mô-đun dịch vụ trong chuyến Artemis I và sửa năm sự kiện thành 2022.

### s015_ch10 (`ch10`, `1231.43-1237.80`, dur=`6.37s`)
- **JSON hiện tại:** `{"id": "s015_ch10", "ch": "ch10", "at": "ch10_6:Sie", "kind": "clip", "year": 2024, "src": "F03", "in": 285.73}`
- **Lời đọc (ch10_6):** Williams geht zum Jahresende 2025 in den Ruhestand, nach 27 Jahren und insgesamt 608 Tagen im All. Sie hat Calypso getauft, er hat sie geflogen, nach Hause gebracht hat sie keiner von beiden.
- **Lỗi GPT:** [major] Khung 1 đen hoàn toàn; khung 2–4 chứa bảng kỹ thuật của tư liệu gốc «FLAG SHOT — TRT: 0:44». Không có hình Calypso như lời kể. Lỗi rác tư liệu nghiêm trọng.
- **Gợi ý GPT:** Dời điểm vào của clip F03 qua toàn bộ bảng kỹ thuật và khung đen. Ưu tiên tư liệu Starliner Calypso trở về và hạ cánh không người lái tháng 9/2024.

### s038 (`ch10`, `1237.80-1242.57`, dur=`4.77s`)
- **JSON hiện tại:** `{"id": "s038", "ch": "ch10", "at": "ch10_7", "kind": "clip", "year": 2024, "src": "F05", "in": 150.0}`
- **Lời đọc (ch10_7):** Die Protokolle jener Minuten vor der Station stehen heute im Bericht der NASA. Rund zweihundert Meter vor dem Ziel hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte.
- **Lỗi GPT:** [major] Cả 3 khung là Starliner trên bệ phóng trước chuyến bay, trong khi lời kết nói về biên bản những phút tiếp cận ISS được ghi trong báo cáo NASA. Đúng tàu nhưng sai giai đoạn sự kiện và không khớp nội dung then chốt.
- **Gợi ý GPT:** Thay bằng tư liệu Starliner tiếp cận ISS ngày 6/6/2024 hoặc hình tài liệu báo cáo NASA chứa nội dung về sự cố tiếp cận trạm, có chuyển động camera.

### s017_ch10 (`ch10`, `1242.57-1255.97`, dur=`13.40s`)
- **JSON hiện tại:** `{"id": "s017_ch10", "ch": "ch10", "at": "ch10_7:Rund", "kind": "clip", "year": 2024, "src": "F28", "in": 77.0}`
- **Lời đọc (ch10_7):** Die Protokolle jener Minuten vor der Station stehen heute im Bericht der NASA. Rund zweihundert Meter vor dem Ziel hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: mốc “2028” ở đầu phải thanh chương đè lên cụm ghép nối Starliner. Logo NASA Live cũng chồng vùng logo R.
- **Gợi ý GPT:** Đổi sang góc tiếp cận Starliner năm 2024 có khoảng tối ở góc dưới phải cho mốc “2028”; dùng bản sạch NASA Live và giữ logo R.

### s039_p2 (`ch10`, `1263.56-1271.74`, dur=`8.18s`)
- **JSON hiện tại:** `{"id": "s039_p2", "ch": "ch10", "at": 1263.56, "kind": "clip", "year": 2025, "src": "F23", "in": 42.6}`
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: dòng số đo thấp nhất của HUD ở góc dưới phải lọt vào dải 40 px sát đáy.
- **Gợi ý GPT:** Dùng bản sạch hoặc đổi góc quay Crew-9 tái nhập năm 2025 không có chữ sát đáy; giữ khoang trong khung và chừa góc trên phải cho logo R.
