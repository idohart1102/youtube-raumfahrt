# Sửa nội dung Pha 2 — Batch ch08 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch08.json`.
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

### s001_ch08 (`ch08`, `858.23-865.97`, dur=`7.73s`)
- **JSON hiện tại:** `{"id": "s001_ch08", "ch": "ch08", "at": "ch08", "kind": "still", "year": 2024, "img": "P02", "anchor": {"x": 0.45, "y": 0.35}, "motion": "in"}`
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: chữ mốc thời gian phía dưới đè lên vùng tay của Suni Williams. Đúng nhân vật và sắc thái, nhưng ảnh tháng 11/2024 không phải thời điểm bàn giao quyền chỉ huy tháng 9/2024.
- **Gợi ý GPT:** Dùng tư liệu lễ bàn giao quyền chỉ huy ISS ngày 22/9/2024. Chọn bố cục có vùng trống dưới hai đầu thanh chương để chữ không chạm người.

### s002_ch08 (`ch08`, `865.97-871.80`, dur=`5.83s`)
- **JSON hiện tại:** `{"id": "s002_ch08", "ch": "ch08", "at": "ch08_1:Oleg", "kind": "still", "year": 2022, "img": "P10", "anchor": {"x": 0.5, "y": 0.15}, "motion": "in", "infocard": {"type": "person", "text": "Oleg Kononenko · Kosmonaut", "at": 0.3}}`
- **Lời đọc (ch08_1):** Kurz vor dem Start von Crew-9 übernimmt Suni Williams das Kommando über die ISS, zum zweiten Mal in ihrer Laufbahn. Oleg Kononenko übergibt ihr die Station, und sie behält das Kommando bis in den März.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: thẻ Oleg Kononenko – Kosmonaut đè lên vai và bộ đồ vũ trụ của nhân vật. Chân dung đúng người, nhưng năm sự kiện khai 2022 không đúng với cuộc bàn giao quyền chỉ huy tháng 9/2024.
- **Gợi ý GPT:** Thu nhỏ và bố trí chân dung lệch phải để đặt thẻ trong vùng trống bên trái, hoặc dùng ảnh lễ bàn giao ngày 22/9/2024 có bố cục phù hợp. Sửa năm sự kiện thành 2024.

### s026 (`ch08`, `871.80-877.70`, dur=`5.90s`)
- **JSON hiện tại:** `{"id": "s026", "ch": "ch08", "at": "ch08_2", "kind": "clip", "year": 2025, "src": "F18", "in": 69.43}`
- **Lời đọc (ch08_2):** Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen. Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.
- **Lỗi GPT:** [major] Hai khung đầu không thể hiện rõ tàu chở hàng hay hoạt động tiếp tế ISS; khung cuối chỉ là toàn cảnh Trái Đất. Hai khung đầu còn sót watermark NASA chồng dưới logo R của kênh.
- **Gợi ý GPT:** Thay bằng tư liệu tàu chở hàng Cargo Dragon hoặc Cygnus của Mỹ và Progress của Nga tiếp cận, ghép nối hoặc tiếp tế ISS trong giai đoạn 2024–2025. Chọn bản tư liệu sạch watermark.

### s004_ch08 (`ch08`, `877.70-880.20`, dur=`2.50s`)
- **JSON hiện tại:** `{"id": "s004_ch08", "ch": "ch08", "at": "ch08_2:Zusammen", "kind": "clip", "year": 2025, "src": "F18", "in": 12.0}`
- **Lời đọc (ch08_2):** Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen. Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Ở khung cuối, mốc trái của thanh chương đè lên phần thân dưới của phi hành gia.
- **Gợi ý GPT:** Đổi điểm ra hoặc chỉnh bố cục để mốc trái nằm trên vùng nền trống, không chạm người; giữ nguyên độ cao thanh chương.

### s027 (`ch08`, `882.70-887.10`, dur=`4.40s`)
- **JSON hiện tại:** `{"id": "s027", "ch": "ch08", "at": "ch08_2:Zusammen+5.0", "kind": "clip", "year": 2025, "src": "F18", "in": 4.0}`
- **Lời đọc (ch08_2):** Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen. Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Thẻ tên NASA gốc đè lên phần thân dưới của Nick Hague ở khung 2–3.
- **Gợi ý GPT:** Dùng đoạn cùng cú máy chưa hiện thẻ hoặc bản sạch. Nếu cần giữ tên, đặt thẻ mới ở vùng trống bên trái, phía trên thanh chương và không chạm người.

### s048 (`ch08`, `902.60-911.17`, dur=`8.57s`)
- **JSON hiện tại:** `{"id": "s048", "ch": "ch08", "at": "ch08_4", "kind": "still", "year": 2019, "img": "I25", "motion": "in"}`
- **Lời đọc (ch08_4):** Auch im europäischen Labor Columbus arbeiten die beiden, betreut rund um die Uhr vom DLR-Kontrollzentrum in Oberpfaffenhofen bei München. Europas Astronauten erreichen die Station über Plätze der amerikanischen Seite. Solange Boeing keine Menschen fliegt, laufen alle diese Plätze über Crew Dragon. Für Alexander Gerst, Matthias Maurer oder den Schweizer Marco Sieber zählt damit jeder Platz.
- **Lỗi GPT:** [major] Ảnh Columbus năm 2019 không cho thấy Williams hay Wilmore, trong khi lời kể hai người làm việc tại đây trong giai đoạn Crew-9.
- **Gợi ý GPT:** Thay bằng tư liệu xác minh có Williams hoặc Wilmore trong Columbus giai đoạn 2024–2025 và sửa năm sự kiện trong khai báo. Nếu không có, đổi lời sang mô tả chung về Columbus rồi khai ảnh 2019 là stand_in.

### s051 (`ch08`, `929.93-946.80`, dur=`16.87s`)
- **JSON hiện tại:** `{"id": "s051", "ch": "ch08", "at": "ch08_5:mit", "kind": "clip", "year": 2024, "src": "F21", "in": 126.87}`
- **Lời đọc (ch08_5):**  Knapp fünf Wochen vor der Landung spricht Wilmore mit dem US-Sender CNN über die Schlagzeilen von den Gestrandeten. Im Interview widerspricht er klar: Sie fühlten sich nicht im Stich gelassen, säßen nicht fest und seien nicht gestrandet. Man solle die Geschichte anders erzählen, mit den Worten vorbereitet und entschlossen. Die Schlagzeilen vom Sommer passen längst nicht mehr zu dem, was an Bord passiert.
- **Lỗi GPT:** [major] Cả 4 khung là cảnh phóng Crew-9 năm 2024, trong khi lời kể về cuộc phỏng vấn CNN của Wilmore khoảng tháng 2/2025, gần năm tuần trước khi hạ cánh. Sai sự kiện và thời điểm, không khai stand_in.
- **Gợi ý GPT:** Thay bằng bản ghi đúng cuộc phỏng vấn CNN của Wilmore năm 2025. Đồng thời sửa năm sự kiện trong dữ liệu cảnh thành 2025.

### s015_ch08 (`ch08`, `952.50-962.90`, dur=`10.40s`)
- **JSON hiện tại:** `{"id": "s015_ch08", "ch": "ch08", "at": "ch08_6", "kind": "clip", "year": 2025, "src": "F22", "in": 300.0, "push": true, "infocard": {"type": "time", "text": "16. März 2025 · Ankunft Crew-10", "at": 0.3}}`
- **Lời đọc (ch08_6):** Mitte März trifft mit Crew-10 die Ablösung ein. Zwei Tage später legt Freedom mit Hague, Gorbunow, Wilmore und Williams ab. Vor der Küste von Tallahassee im Golf von Mexiko wassert die Kapsel am 18. März 2025, und Delfine ziehen ihre Kreise um sie.
- **Lỗi GPT:** [major] Các khung minh họa Crew-10 đến ISS ngày 16/3/2025, phù hợp với nửa đầu lời kể. Tuy nhiên, hình vẫn giữ nguyên khi lời chuyển sang sự kiện tàu Freedom rời ISS ngày 18/3/2025. Hai sự kiện và hai tàu khác nhau.
- **Gợi ý GPT:** Tách cảnh tại câu «Zwei Tage später legt Freedom…». Dùng tư liệu Crew-9 Freedom thực sự tách khỏi ISS ngày 18/3/2025 cho phần sau, giữ mốc Crew-10 chỉ trên phần tàu đến trạm.
