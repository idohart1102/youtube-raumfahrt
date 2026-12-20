# Sửa nội dung Pha 2 — Batch ch02 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch02.json`.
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

### s040 (`ch02`, `157.23-163.88`, dur=`6.65s`)
- **JSON hiện tại:** `{"id": "s040", "ch": "ch02", "at": "ch02_1", "kind": "clip", "year": 2024, "src": "F03", "in": 292.73}`
- **Lời đọc (ch02_1):** Die NASA sucht damals Raumschiffe, die Astronauten zur ISS bringen, und vergibt dafür gleich zwei Aufträge. Boeing erhält 4,2 Milliarden Dollar, der jüngere Konkurrent SpaceX 2,6 Milliarden. Beide Verträge haben einen festen Preis. Wird es teurer, zahlt die Firma die Differenz selbst, wie ein Handwerker, der einen Pauschalpreis zugesagt hat.
- **Lỗi GPT:** [major] Cả cảnh là đếm ngược chuyến CFT năm 2024, trong khi lời kể việc NASA trao hai hợp đồng Commercial Crew năm 2014. Mốc sự kiện ghi 2024 cũng sai.
- **Gợi ý GPT:** Sửa năm sự kiện thành 2014 và dùng tư liệu NASA về buổi công bố hai hợp đồng hoặc văn bản trao thầu năm đó.

### s040_p2 (`ch02`, `163.88-170.53`, dur=`6.65s`)
- **JSON hiện tại:** `{"id": "s040_p2", "ch": "ch02", "at": 163.88, "kind": "clip", "year": 2024, "src": "F03", "in": 278.0}`
- **Lỗi GPT:** [major] Cú phóng CFT năm 2024 không phải sự kiện trao 4,2 tỷ USD cho Boeing và 2,6 tỷ USD cho SpaceX năm 2014; các khung cuối còn mất chủ thể trong khói.
- **Gợi ý GPT:** Sửa năm sự kiện thành 2014. Thay cú phóng bằng tài liệu trao thầu hoặc hình buổi công bố năm 2014 xác nhận cả hai khoản tiền.

### s053 (`ch02`, `170.53-181.40`, dur=`10.87s`)
- **JSON hiện tại:** `{"id": "s053", "ch": "ch02", "at": "ch02_1:Beide", "kind": "clip", "year": 2024, "src": "F03", "in": 404.13}`
- **Lời đọc (ch02_1):** Die NASA sucht damals Raumschiffe, die Astronauten zur ISS bringen, und vergibt dafür gleich zwei Aufträge. Boeing erhält 4,2 Milliarden Dollar, der jüngere Konkurrent SpaceX 2,6 Milliarden. Beide Verträge haben einen festen Preis. Wird es teurer, zahlt die Firma die Differenz selbst, wie ein Handwerker, der einen Pauschalpreis zugesagt hat.
- **Lỗi GPT:** [major] Cả bốn khung dùng bãi phóng CFT năm 2024 mà không khai đứng thay, trong khi lời đang giải thích điều khoản giá cố định của hai hợp đồng năm 2014.
- **Gợi ý GPT:** Sửa năm sự kiện thành 2014 và ưu tiên tài liệu hợp đồng gốc. Nếu giữ cảnh bãi phóng dưới câu giải thích chung về giá cố định, khai stand_in và không gắn nhãn riêng cho cảnh.

### s001 (`ch02`, `186.43-193.23`, dur=`6.80s`)
- **JSON hiện tại:** `{"id": "s001", "ch": "ch02", "at": "ch02_2:Borduhr", "kind": "clip", "year": 2019, "src": "F10", "in": 765.0}`
- **Lời đọc (ch02_2):** Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr um elf Stunden falsch. Die Kapsel verbrennt Treibstoff zur falschen Zeit und verfehlt die Station. Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf.
- **Lỗi GPT:** [major] Các khung luồng phụt từ tư liệu phóng OFT-1 dễ bị hiểu là hình ghi lại chính lần Starliner đốt động cơ sai thời điểm trên quỹ đạo.
- **Gợi ý GPT:** Thay bằng trang báo cáo điều tra OFT-1 của NASA hoặc Boeing về lỗi đồng hồ nhiệm vụ và hệ quả không tới được ISS.

### s005_ch02 (`ch02`, `193.23-199.10`, dur=`5.87s`)
- **JSON hiện tại:** `{"id": "s005_ch02", "ch": "ch02", "at": "ch02_2:Ein", "kind": "clip", "year": 2019, "src": "F10", "in": 5.0}`
- **Lời đọc (ch02_2):** Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr um elf Stunden falsch. Die Kapsel verbrennt Treibstoff zur falschen Zeit und verfehlt die Station. Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf.
- **Lỗi GPT:** [major] Hai khung đầu đen hoàn toàn; khung cuối lọt bảng kỹ thuật đầu cuộn phim «4101 SOUTH TOWER TRT - 0:38». Không minh họa nội dung NASA và Boeing đưa ra 80 khuyến nghị.
- **Gợi ý GPT:** Loại toàn bộ đoạn đen và bảng kỹ thuật. Thay bằng tài liệu đánh giá OFT-1, hình nhóm điều tra NASA–Boeing hoặc tư liệu Starliner phù hợp.

### s006_ch02 (`ch02`, `199.10-207.17`, dur=`8.07s`)
- **JSON hiện tại:** `{"id": "s006_ch02", "ch": "ch02", "at": "ch02_3", "kind": "still", "year": 2019, "img": "I20", "motion": "in", "infocard": {"type": "time", "text": "22. Dezember 2019 · White Sands, New Mexico", "at": 0.5}}`
- **Lời đọc (ch02_3):** Suni Williams tauft diese Kapsel noch im selben Monat. Sie nennt sie Calypso, nach dem Forschungsschiff von Jacques-Yves Cousteau. Dieselbe Kapsel soll Jahre später mit Menschen fliegen.
- **Lỗi GPT:** [major] Đúng người, đúng tàu, đúng thời điểm và sắc thái phù hợp. Tuy nhiên, LỖI NẶNG v5.9: thẻ «22. Dezember 2019 – White Sands, New Mexico» đè lên thân người ở bên trái và giữa ảnh.
- **Gợi ý GPT:** Giữ ảnh gốc nhưng điều chỉnh bố cục, tạo khoảng trống riêng để đặt thẻ ngày và địa điểm, không chạm người hoặc khoang Starliner.

### s002 (`ch02`, `217.17-222.90`, dur=`5.73s`)
- **JSON hiện tại:** `{"id": "s002", "ch": "ch02", "at": "ch02_4:Feuchtigkeit", "kind": "clip", "year": 2021, "src": "F13", "in": 245.0, "stand_in": "OFT-2 2022"}`
- **Lời đọc (ch02_4):** Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Antrieb fest. Feuchtigkeit hat mit dem Oxidator Salpetersäure gebildet, und die Säure hat die Ventile angegriffen. Die Station erreicht die Kapsel erst im Jahr darauf, mit Störungen an Triebwerken und an der Kühlung.
- **Lỗi GPT:** [major] Cả ba khung là tư liệu Starliner diễn tập tiếp cận và lùi khỏi ISS năm 2022, không phù hợp lời giải thích phản ứng hóa học gây ăn mòn van năm 2021. Bảng tiếng Anh «DEMO 6» còn chiếm phần lớn bên phải khung. Khai hình đứng thay không khắc phục được sự khác biệt về nội dung và bối cảnh kỹ thuật.
- **Gợi ý GPT:** Thay bằng ảnh hệ thống van, đường dẫn chất oxy hóa hoặc tài liệu điều tra sự cố năm 2021. Nếu thiếu tư liệu, dựng minh họa kỹ thuật bằng mô hình PNG 3D đúng cấu tạo van, thể hiện cơ chế ăn mòn do axit nitric.

### s010_ch02 (`ch02`, `222.90-229.70`, dur=`6.80s`)
- **JSON hiện tại:** `{"id": "s010_ch02", "ch": "ch02", "at": "ch02_4:Die#3", "kind": "clip", "year": 2022, "src": "F12", "in": 100.8, "infocard": {"type": "time", "text": "19. Mai 2022 · Testflug OFT-2", "at": 0.5}}`
- **Lời đọc (ch02_4):** Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Antrieb fest. Feuchtigkeit hat mit dem Oxidator Salpetersäure gebildet, und die Säure hat die Ventile angegriffen. Die Station erreicht die Kapsel erst im Jahr darauf, mit Störungen an Triebwerken und an der Kühlung.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: thẻ «19. Mai 2022 – Testflug OFT-2» ở khung thứ hai đè lên phần kết cấu chân tháp. Ngoài ra, tư liệu đưa tàu ra bệ phóng chưa thể hiện rõ việc Starliner đến ISS và gặp trục trặc động cơ, hệ thống làm mát.
- **Gợi ý GPT:** Ưu tiên chuyển sang tư liệu Starliner tiếp cận hoặc ghép nối ISS trong chuyến OFT-2 tháng 5/2022. Đặt thẻ thời điểm chính xác vào vùng không gian trống, không chạm tàu hoặc thiết bị.

### s013 (`ch02`, `235.77-240.73`, dur=`4.97s`)
- **JSON hiện tại:** `{"id": "s013", "ch": "ch02", "at": "ch02_5:Zudem", "kind": "clip", "year": 2024, "src": "F01", "in": 600.0}`
- **Lời đọc (ch02_5):** Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen weniger Last aushalten als berechnet. Zudem kann ein Klebeband um die Kabelbündel unter bestimmten Bedingungen brennen. Der erste Crewflug wird auf unbestimmte Zeit verschoben.
- **Lỗi GPT:** [major] Cả ba khung là cảnh chào đón sau khi Starliner ghép ISS năm 2024, không cho thấy băng quấn bó dây. Cảnh ôm chào dễ bị hiểu nhầm là hình minh họa trực tiếp cho lỗi kỹ thuật trong giai đoạn trước chuyến bay.
- **Gợi ý GPT:** Thay bằng cận cảnh bó dây Starliner hoặc tư liệu kỹ thuật về băng quấn; nếu không có ảnh đúng, dùng sa bàn kỹ thuật với asset PNG nền trong. Kiểm tra logo R ở góc trên phải khi xuất lại.

### s013_ch02 (`ch02`, `240.73-244.80`, dur=`4.07s`)
- **JSON hiện tại:** `{"id": "s013_ch02", "ch": "ch02", "at": "ch02_5:Der#2", "kind": "clip", "year": 2024, "src": "F07", "in": 125.8}`
- **Lời đọc (ch02_5):** Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen weniger Last aushalten als berechnet. Zudem kann ein Klebeband um die Kabelbündel unter bestimmten Bedingungen brennen. Der erste Crewflug wird auf unbestimmte Zeit verschoben.
- **Lỗi GPT:** [major] Cả ba khung là tư liệu huấn luyện CFT ghi nguồn 2024, không phải cảnh thông báo hoãn chuyến bay có người lái đầu tiên vì lỗi dù và băng quấn năm 2023.
- **Gợi ý GPT:** Dùng tư liệu họp báo, thông báo hoãn hoặc tài liệu gốc tháng 6/2023; sửa năm sự kiện trong metadata.

### s041 (`ch02`, `244.80-249.93`, dur=`5.13s`)
- **JSON hiện tại:** `{"id": "s041", "ch": "ch02", "at": "ch02_6", "kind": "clip", "year": 2024, "src": "F20", "in": 13.63}`
- **Lời đọc (ch02_6):**  Bei SpaceX fliegen da schon seit 2020 Astronauten im regulären Dienst. Boeing dagegen bucht bis Anfang 2025 mehr als zwei Milliarden Dollar Verlust auf Starliner. Jede weitere Verzögerung geht auf Boeings eigene Rechnung.
- **Lỗi GPT:** [major] Ba khung là Crew-9 năm 2024, trong khi lời lấy năm 2020 làm mốc SpaceX bắt đầu chở phi hành gia thường lệ. Cảnh chưa khai đứng thay.
- **Gợi ý GPT:** Đổi sang tư liệu Crew-1 năm 2020; nếu giữ Crew-9 để minh họa hoạt động thường lệ, khai stand_in và không gắn nhãn trên hình.
