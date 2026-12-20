# Sửa nội dung Pha 2 — Batch ch00_ch01 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch00_ch01.json`.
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

### s002_ch00 (`ch00`, `6.30-13.00`, dur=`6.70s`)
- **JSON hiện tại:** `{"id": "s002_ch00", "ch": "ch00", "at": "ch00_1+5.5", "kind": "clip", "year": 2024, "src": "F28", "in": 20.0, "hero": {"at": 0.3, "pos": "bl", "kicker": "6. Juni 2024 · 200 m vor der ISS", "head": "5 Triebwerke aus", "tone": "danger"}}`
- **Lời đọc (ch00_1):** Rund zweihundert Meter vor der Internationalen Raumstation hängt ein Raumschiff im All und kommt nicht mehr weiter. Es ist Boeings Starliner, der an diesem 6. Juni 2024 im Auftrag der NASA zum ersten Mal Menschen zur ISS bringt. Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Khung 2–3, thẻ hook «5 TRIEBWERKE AUS» và dòng ngày tháng chạm vùng thân dưới và đèn xanh của Starliner. Logo NASA LIVE cũng chồng lên vùng logo R.
- **Gợi ý GPT:** Giữ thẻ hook bắt buộc nhưng dịch sang vùng không gian đen bên phải, tránh thân tàu, đèn và kết cấu ISS. Cắt hoặc che logo NASA LIVE, giữ logo R.

### s004_ch00 (`ch00`, `17.43-24.20`, dur=`6.77s`)
- **JSON hiện tại:** `{"id": "s004_ch00", "ch": "ch00", "at": "ch00_1:Kommandant", "kind": "clip", "year": 2024, "src": "F01", "in": 75.0}`
- **Lời đọc (ch00_1):** Rund zweihundert Meter vor der Internationalen Raumstation hängt ein Raumschiff im All und kommt nicht mehr weiter. Es ist Boeings Starliner, der an diesem 6. Juni 2024 im Auftrag der NASA zum ersten Mal Menschen zur ISS bringt. Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt.
- **Lỗi GPT:** [major] Lời lần đầu giới thiệu chỉ huy Butch Wilmore và hành động chuyển sang điều khiển thủ công, nhưng cả bốn khung chỉ cho thấy một bóng tàu rất nhỏ trên nền Trái Đất. Không nhận diện được Wilmore, cũng không thể hiện thao tác điều khiển.
- **Gợi ý GPT:** Mở cảnh bằng tư liệu thật đúng Butch Wilmore thuộc sứ mệnh CFT 2024, ưu tiên hình trong khoang Starliner. Sau đó cắt sang cảnh tàu giữ vị trí trước ISS ngày 6/6/2024.

### s008_ch00 (`ch00`, `43.33-48.57`, dur=`5.23s`)
- **JSON hiện tại:** `{"id": "s008_ch00", "ch": "ch00", "at": "ch00_3", "kind": "still", "year": 2024, "img": "I08", "anchor": {"x": 0.5, "y": 0.15}, "motion": "in", "infocard": {"type": "person", "text": "Butch Wilmore · Suni Williams · Kommandant · Pilotin", "at": 0.8}}`
- **Lời đọc (ch00_3):** Geplant waren rund acht Tage an der Station. Tatsächlich kehren Wilmore und seine Pilotin erst nach 286 Tagen zurück – und nicht mit Boeing.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Thẻ tên và chức vụ nằm đè ngang phần chân hai phi hành gia. Thứ tự tên trên thẻ cũng không tương ứng vị trí nhân vật từ trái sang phải: Suni Williams đứng trái, Butch Wilmore đứng phải.
- **Gợi ý GPT:** Thu nhỏ và bố trí lại ảnh để tạo vùng trống riêng cho thẻ. Sắp xếp tên và chức vụ theo đúng vị trí hai người.

### s012_ch01 (`ch01`, `73.87-79.50`, dur=`5.63s`)
- **JSON hiện tại:** `{"id": "s012_ch01", "ch": "ch01", "at": "ch01_1:Vier", "kind": "clip", "year": 2024, "src": "F07", "in": 144.87}`
- **Lời đọc (ch01_1):** In Houston suchen die Flugleiter nach einem Ausweg, während Wilmore die Kapsel ruhig hält. Sie schicken kurze Testimpulse an die abgeschalteten Triebwerke, um sie wieder zum Zünden zu bringen. Vier der fünf springen wieder an, das letzte bleibt bis zum Ende des Fluges aus.
- **Lỗi GPT:** [major] Sai bối cảnh sự kiện. Cả ba khung là tư liệu huấn luyện mặt đất có Wilmore và Williams, trong khi lời kể và thanh chương đang nói về việc khôi phục bốn động cơ đẩy ngày 6/6/2024, lúc hai phi hành gia đang ở trên Starliner ngoài không gian.
- **Gợi ý GPT:** Thay bằng tư liệu Starliner tiếp cận ISS hoặc phòng điều khiển Houston đúng ngày xảy ra sự cố. Nếu thiếu tư liệu phù hợp, dựng minh họa kỹ thuật bằng asset PNG nền trong thể hiện bốn động cơ được khôi phục và một động cơ vẫn ngừng hoạt động.

### s015_ch01 (`ch01`, `88.93-93.80`, dur=`4.87s`)
- **JSON hiện tại:** `{"id": "s015_ch01", "ch": "ch01", "at": "o01", "kind": "oton", "year": 2024}`
- **Lỗi GPT:** [major] Khung trích lời Wilmore chỉ có nền tối, logo R và thanh chương; không có hình minh họa hoặc chữ trích dẫn cho đoạn tiếng gốc dài 4,9 giây.
- **Gợi ý GPT:** Xác minh nguồn tiếng radio ngày 6/6/2024, đặt trên tư liệu ghép nối đúng ngày và thêm phụ đề lời Wilmore ở vùng trống, không đè tàu.

### s016_ch01 (`ch01`, `93.80-100.93`, dur=`7.13s`)
- **JSON hiện tại:** `{"id": "s016_ch01", "ch": "ch01", "at": "ch01_3", "kind": "still", "year": 2024, "img": "I03", "anchor": {"x": 0.5, "y": 0.15}, "motion": "in"}`
- **Lời đọc (ch01_3):** An Bord ist auch Pilotin Suni Williams. Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen. Daraus werden mehr als neun Monate, und heim fliegen sie in einer Kapsel von SpaceX.
- **Lỗi GPT:** [major] Ảnh tĩnh đúng tàu Starliner, đúng giai đoạn ghép nối và không lệch sắc thái, nhưng không có Suni Williams trong khung khi lời giới thiệu bà là phi công.
- **Gợi ý GPT:** Mở cảnh bằng tư liệu NASA có Suni Williams trong chuyến CFT năm 2024, rồi chuyển về ảnh Starliner khi lời nói đến kế hoạch trở về bằng chính khoang đó.

### s017_ch01 (`ch01`, `100.93-106.80`, dur=`5.87s`)
- **JSON hiện tại:** `{"id": "s017_ch01", "ch": "ch01", "at": "ch01_3:Daraus", "kind": "clip", "year": 2024, "src": "F20", "in": 57.33}`
- **Lời đọc (ch01_3):** An Bord ist auch Pilotin Suni Williams. Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen. Daraus werden mehr als neun Monate, und heim fliegen sie in einer Kapsel von SpaceX.
- **Lỗi GPT:** [major] Cả ba khung là Crew-9 phóng lên năm 2024, trong khi lời kể Wilmore và Williams trở về bằng khoang SpaceX sau hơn chín tháng.
- **Gợi ý GPT:** Thay bằng tư liệu Crew Dragon của Crew-9 đáp biển hoặc được thu hồi ngày 18/3/2025; sửa năm sự kiện trong dữ liệu cảnh thành 2025.

### s018_ch01 (`ch01`, `106.80-114.23`, dur=`7.43s`)
- **JSON hiện tại:** `{"id": "s018_ch01", "ch": "ch01", "at": "ch01_4", "kind": "still", "year": 2023, "img": "I14", "anchor": {"x": 0.5, "y": 0.14}, "motion": "out"}`
- **Lời đọc (ch01_4):** Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest. Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte. Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.
- **Lỗi GPT:** [major] Ảnh đúng khoang Starliner và có sắc thái trung tính, nhưng chụp lúc lắp ráp dưới đất năm 2023, không minh họa sự cố trước ISS năm 2024 hay báo cáo chính thức công bố sau đó.
- **Gợi ý GPT:** Dùng tư liệu tiếp cận ISS ngày 6/6/2024 ở vế đầu, rồi chuyển sang trang báo cáo chính thức có chuyển động máy ở vế sau; bỏ mốc sự kiện 2023 khỏi dữ liệu cảnh.

### s019_ch01 (`ch01`, `114.23-121.93`, dur=`7.70s`)
- **JSON hiện tại:** `{"id": "s019_ch01", "ch": "ch01", "at": "ch01_4:Wilmore", "kind": "clip", "year": 2024, "src": "F17", "in": 30.0}`
- **Lời đọc (ch01_4):** Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest. Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte. Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.
- **Lỗi GPT:** [major] Khung 1 cắt mất một phần mặt ở góc trên phải; cả đoạn B-roll thao tác trong ISS không cho thấy rõ Wilmore đang hồi tưởng sự cố.
- **Gợi ý GPT:** Thay bằng đoạn Wilmore kể lại sự cố, chọn khung thấy trọn mặt và ghi đúng ngày ghi hình nếu khác ngày sự cố.

### s020_ch01 (`ch01`, `121.93-127.43`, dur=`5.50s`)
- **JSON hiện tại:** `{"id": "s020_ch01", "ch": "ch01", "at": "ch01_4:Damit", "kind": "clip", "year": 2024, "src": "F28", "in": 93.0}`
- **Lời đọc (ch01_4):** Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest. Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte. Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: chữ «200 m vor ISS» chạm phần vỏ Starliner ở góc dưới phải trong cả ba khung. Dấu NASA LIVE cũng nằm dưới logo R.
- **Gợi ý GPT:** Dùng góc tiếp cận cùng sự kiện có nền tối trống ở vị trí mốc phải; chọn bản sạch hoặc cắt bỏ dấu NASA LIVE mà không xén tàu.

### s021_ch01 (`ch01`, `127.43-133.00`, dur=`5.57s`)
- **JSON hiện tại:** `{"id": "s021_ch01", "ch": "ch01", "at": "ch01_5", "kind": "clip", "year": 2024, "src": "F27", "in": 0.0}`
- **Lời đọc (ch01_5):** Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All zurückgelassen. Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch, über das man rund um den Globus rätselt.
- **Lỗi GPT:** [major] Cả ba khung là bảng chờ họp báo NASA ngày 13/9, không phải các tiêu đề báo chí mà lời đang kể; bảng chữ nguồn đứng yên suốt cảnh.
- **Gợi ý GPT:** Thay bằng các trang báo thật năm 2024 có tiêu đề về hai phi hành gia, dùng chuyển động máy nhẹ và giữ thanh chương ngoài vùng chữ báo.

### s022_ch01 (`ch01`, `133.00-140.00`, dur=`7.00s`)
- **JSON hiện tại:** `{"id": "s022_ch01", "ch": "ch01", "at": "ch01_5:Aus", "kind": "clip", "year": 2024, "src": "F27", "in": 421.0}`
- **Lời đọc (ch01_5):** Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All zurückgelassen. Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch, über das man rund um den Globus rätselt.
- **Lỗi GPT:** [major] Cả bốn khung là buổi họp báo của hai phi hành gia, không phải tư liệu về lần Wilmore báo tiếng lạ phát từ loa trên Starliner.
- **Gợi ý GPT:** Dùng bản liên lạc gốc lúc Wilmore báo tiếng lạ, kèm tư liệu Starliner đang ghép ISS đúng giai đoạn và mốc ngày 31/8/2024 ở vùng trống.

### s024_ch01 (`ch01`, `145.47-149.83`, dur=`4.37s`)
- **JSON hiện tại:** `{"id": "s024_ch01", "ch": "ch01", "at": "ch01_6:Weshalb", "kind": "clip", "year": 2024, "src": "F28", "in": 100.0}`
- **Lời đọc (ch01_6):** Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Ziel die Triebwerke? Weshalb holt die NASA ihre Crew danach nicht mit Boeing zurück? Die Spur führt zu vier Kästen am Servicemodul und zu einem Vertrag, der zehn Jahre älter ist.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: chữ «200 m vor ISS» chạm vỏ Starliner ở góc dưới phải cả ba khung. Cú máy còn lặp s020 và vẫn là cảnh tiếp cận khi lời đã chuyển sang quyết định đưa tổ bay về.
- **Gợi ý GPT:** Thay bằng tư liệu NASA công bố quyết định cho Starliner trở về không người lái ngày 24/8/2024; chọn khung có vùng trống cho chữ, không chạm người hay thiết bị.

### s025_ch01 (`ch01`, `149.83-157.23`, dur=`7.40s`)
- **JSON hiện tại:** `{"id": "s025_ch01", "ch": "ch01", "at": "ch01_6:Spur", "kind": "still", "year": 2023, "img": "I15", "anchor": {"x": 0.5, "y": 0.5}, "motion": "in"}`
- **Lời đọc (ch01_6):** Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Ziel die Triebwerke? Weshalb holt die NASA ihre Crew danach nicht mit Boeing zurück? Die Spur führt zu vier Kästen am Servicemodul und zu einem Vertrag, der zehn Jahre älter ist.
- **Lỗi GPT:** [major] Ảnh tĩnh cho thấy Starliner trong nhà lắp ráp, không thấy rõ bốn hộp trên mô-đun dịch vụ. Thẻ «200 m vor ISS» biến ảnh mặt đất thành hình của pha tiếp cận ISS.
- **Gợi ý GPT:** Bỏ thẻ tiếp cận ISS. Thay bằng ảnh Boeing/NASA đúng mô-đun dịch vụ, có góc nhìn cho thấy vị trí bốn hộp; nếu đánh dấu, dùng khung bốn góc và đặt chữ ở vùng trống.
