# Sửa nội dung Pha 2 — Batch ch09 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch09.json`.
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

### s003_ch09 (`ch09`, `999.60-1005.00`, dur=`5.40s`)
- **JSON hiện tại:** `{"id": "s003_ch09", "ch": "ch09", "at": "ch09_3", "kind": "clip", "year": 2025, "src": "F24", "in": 15.77, "infocard": {"type": "time", "text": "31. März 2025 · Pressekonferenz", "at": 0.3}}`
- **Lời đọc (ch09_3):** Knapp zwei Wochen nach der Landung tritt Wilmore im Johnson Space Center in Houston vor die Presse. Als es um die Verantwortung geht, beginnt er nicht bei Boeing.
- **Lỗi GPT:** [major] Cả ba khung tập trung vào người cầm micro dưới hàng ghế, không phải Wilmore, đúng lúc lời nói Wilmore ra trước báo giới.
- **Gợi ý GPT:** Cắt sang góc bục họp báo ngày 31/3/2025 ngay khi lời gọi tên Wilmore; giữ thẻ ngày ở vùng trống góc dưới trái.

### s005_ch09_p2 (`ch09`, `1030.04-1036.22`, dur=`6.18s`)
- **JSON hiện tại:** `{"id": "s005_ch09_p2", "ch": "ch09", "at": 1030.04, "kind": "clip", "year": 2024, "src": "F03", "in": 123.87}`
- **Lỗi GPT:** [major] Khung đầu đen; ba khung sau hiện bảng kỹ thuật đầu đoạn phim nguồn «PAO GROUND – TRT: 0:21». Không có hình sự kiện hoặc người đang phát biểu tiếng gốc.
- **Gợi ý GPT:** Loại toàn bộ bảng kỹ thuật. Thay bằng đoạn Butch Wilmore phát biểu câu trích dẫn tại buổi họp báo, ưu tiên hình đồng bộ với tiếng gốc.

### s005_ch09_p3 (`ch09`, `1036.22-1042.97`, dur=`6.75s`)
- **JSON hiện tại:** `{"id": "s005_ch09_p3", "ch": "ch09", "at": 1036.22, "kind": "clip", "year": 2024, "src": "F03", "in": 204.6}`
- **Lỗi GPT:** [major] Khung đầu đen; ba khung sau hiện bảng kỹ thuật «OSB II – TRT: 0:24». Toàn cảnh 6,8 giây không có hình tư liệu sử dụng được.
- **Gợi ý GPT:** Dời điểm vào nguồn F03 qua toàn bộ bảng kỹ thuật để lấy cảnh phóng Starliner thật, hoặc nối tiếp đoạn Wilmore phát biểu nếu tiếng gốc còn tiếp diễn.

### s030 (`ch09`, `1052.63-1064.07`, dur=`11.43s`)
- **JSON hiện tại:** `{"id": "s030", "ch": "ch09", "at": "ch09_6", "kind": "clip", "year": 2025, "anchor": {"x": 0.5, "y": 0.12}, "src": "F24", "in": 120.0}`
- **Lời đọc (ch09_6):** Mit dem Bericht vom 19. Februar 2026 stuft NASA-Chef Jared Isaacman den Flug als Type-A Mishap ein, die höchste Stufe der NASA-Unfallklassifizierung. Die Einstufung gilt einem Flug, von dem alle Beteiligten wohlbehalten zurückkamen. Als technische Ursachen nennt der Bericht verformte Teflondichtungen und Oxidator, der in heißen Leitungen verdampfte.
- **Lỗi GPT:** [major] Cả bốn khung là Suni Williams tại họp báo năm 2025, trong khi lời chuyển sang Jared Isaacman và báo cáo phân loại tai nạn Type-A ngày 19/2/2026. Sai người, thời điểm và sự kiện; góc máy còn kéo dài từ cảnh trước.
- **Gợi ý GPT:** Thay bằng hình Jared Isaacman liên quan đến công bố ngày 19/2/2026 hoặc trang báo cáo NASA chính thức thể hiện phân loại Type-A Mishap, có chuyển động camera.

### s033 (`ch09`, `1090.87-1095.80`, dur=`4.93s`)
- **JSON hiện tại:** `{"id": "s033", "ch": "ch09", "at": "ch09_7:Erst", "kind": "still", "year": 2024, "img": "I28", "anchor": {"x": 0.5, "y": 0.3}, "motion": "in"}`
- **Lời đọc (ch09_7):** Darin steht auch, was vor der Station geschah, denn Starliner hatte vorübergehend die Steuerung in allen sechs Freiheitsgraden verloren. Damals hieß es nur, einige Triebwerke seien abgeschaltet worden. Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.
- **Lỗi GPT:** [major] Khung tĩnh là buổi thử White Sands năm 2024, trong khi lời đã chuyển sang việc công bố phát hiện trong báo cáo chính thức gần hai năm sau.
- **Gợi ý GPT:** Dùng trang kết luận của báo cáo NASA năm 2026 có đoạn ghi về việc mất điều khiển ở cả sáu bậc tự do, thay vì lặp lại bìa ở s032.

### s012_ch09 (`ch09`, `1095.80-1104.23`, dur=`8.43s`)
- **JSON hiện tại:** `{"id": "s012_ch09", "ch": "ch09", "at": "ch09_8", "kind": "still", "year": 2026, "img": "P06", "anchor": {"x": 0.33, "y": 0.6}, "motion": "in", "infocard": {"type": "person", "text": "Jared Isaacman · NASA-Administrator", "at": 0.3}}`
- **Lời đọc (ch09_8):** Dann richtet Isaacman den Blick auf die eigene Behörde. Der NASA sei es wichtig gewesen, zwei Anbieter für Flüge ins All zu haben. Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste, vor allem während und direkt nach der Mission.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: thẻ tên trong khung tĩnh đè lên phần thân dưới của Jared Isaacman và bục phát biểu. Ảnh đúng người và đúng bối cảnh.
- **Gợi ý GPT:** Dùng lại ảnh P06 với bố cục rộng hơn để tạo vùng trống góc dưới trái, đặt thẻ ở đó, tách hẳn khỏi Isaacman, bục và thanh chương.

### s013_ch09 (`ch09`, `1104.23-1114.03`, dur=`9.80s`)
- **JSON hiện tại:** `{"id": "s013_ch09", "ch": "ch09", "at": "ch09_8:Die#2", "kind": "still", "year": 2025, "img": "I19", "anchor": {"x": 0.5, "y": 0.35}, "motion": "in"}`
- **Lời đọc (ch09_8):** Dann richtet Isaacman den Blick auf die eigene Behörde. Der NASA sei es wichtig gewesen, zwei Anbieter für Flüge ins All zu haben. Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste, vor allem während und direkt nach der Mission.
- **Lỗi GPT:** [major] Khung tĩnh cho thấy người xem theo dõi Crew-9 hạ cánh năm 2025, không phải bối cảnh NASA ra quyết định kỹ thuật và vận hành trong hoặc ngay sau chuyến bay thử Starliner.
- **Gợi ý GPT:** Thay bằng tư liệu điều hành hoặc họp báo NASA về các quyết định đối với Starliner CFT, đúng giai đoạn lời kể.

### s015_ch09 (`ch09`, `1121.50-1127.10`, dur=`5.60s`)
- **JSON hiện tại:** `{"id": "s015_ch09", "ch": "ch09", "at": "ch09_9:Wilmore", "kind": "clip", "year": 2024, "src": "F06", "in": 80.0}`
- **Lời đọc (ch09_9):** Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abgenommen und zwei Astronauten damit ins All geschickt. Wilmore zeigt auf sich selbst, Isaacman auf seine Behörde, und beide nennen Boeing. „Wir korrigieren diese Fehler“, schreibt Isaacman zum Schluss.
- **Lỗi GPT:** [major] Cả 3 khung là cảnh đi ô tô trong đợt rollout CFT năm 2024, không thể hiện phát biểu nhận trách nhiệm của Wilmore và Isaacman. Không nhận diện được Isaacman; sắc thái hình cũng không phù hợp với lời.
- **Gợi ý GPT:** Dùng tư liệu Wilmore phát biểu và văn bản hoặc tuyên bố chính thức của Isaacman về trách nhiệm của NASA và Boeing.

### s034 (`ch09`, `1127.10-1132.33`, dur=`5.23s`)
- **JSON hiện tại:** `{"id": "s034", "ch": "ch09", "at": "ch09_9:Wir", "kind": "clip", "year": 2025, "anchor": {"x": 0.5, "y": 0.5}, "src": "F24", "in": 40.0}`
- **Lời đọc (ch09_9):** Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abgenommen und zwei Astronauten damit ins All geschickt. Wilmore zeigt auf sich selbst, Isaacman auf seine Behörde, und beide nennen Boeing. „Wir korrigieren diese Fehler“, schreibt Isaacman zum Schluss.
- **Lỗi GPT:** [major] Cả 3 khung là Suni Williams (P02) phát biểu, trong khi lời đang trích dẫn tuyên bố bằng văn bản của Jared Isaacman (P06). Sai người.
- **Gợi ý GPT:** Thay bằng văn bản gốc chứa câu trích dẫn của Isaacman, có chuyển động camera, hoặc tư liệu đúng Isaacman kèm câu trích dẫn.
