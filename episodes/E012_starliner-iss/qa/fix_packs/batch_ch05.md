# Sửa nội dung Pha 2 — Batch ch05 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch05.json`.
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

### s056 (`ch05`, `477.43-483.40`, dur=`5.97s`)
- **JSON hiện tại:** `{"id": "s056", "ch": "ch05", "at": "ch05_1", "kind": "clip", "year": 2022, "src": "F12", "in": 34.25}`
- **Lời đọc (ch05_1):** Die Ingenieure finden sie in einem Ventil, das den Oxidator in jedes Triebwerk lässt. Darin sitzt eine kleine Dichtung aus Teflon. Feuern die Düsen dicht hintereinander, staut sich die Hitze, und die Dichtung wird weich. Sie quillt auf, wird aus ihrer Form gedrückt und verengt den Weg für den Treibstoff. Zugleich verdampft ein Teil des Oxidators in der Leitung, und Gasblasen stören den Fluss.
- **Lỗi GPT:** [major] Cả ba khung là cảnh đưa Starliner OFT-2 ra bệ năm 2022, không cho thấy van cấp chất oxy hóa mà lời đang nói tới.
- **Gợi ý GPT:** Thay bằng cận cảnh đúng cụm van hoặc mô hình cắt bổ 3D đối chiếu tài liệu kỹ thuật Starliner.

### s056_b (`ch05`, `483.40-489.40`, dur=`6.00s`)
- **JSON hiện tại:** `{"id": "s056_b", "ch": "ch05", "at": 483.4, "kind": "clip", "year": 2022, "src": "F12", "in": 40.55}`
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: mốc «August 2024» đè lên mép thân tàu ở cả ba khung. Cận cảnh vỏ tàu cũng không cho thấy gioăng Teflon trong van.
- **Gợi ý GPT:** Dùng mô hình cắt bổ 3D làm rõ vị trí gioăng; bố trí cụm van ở nửa trên để hai mốc nằm trên nền trống.

### s056_c (`ch05`, `489.40-495.40`, dur=`6.00s`)
- **JSON hiện tại:** `{"id": "s056_c", "ch": "ch05", "at": 489.4, "kind": "clip", "year": 2022, "src": "F12", "in": 46.9}`
- **Lỗi GPT:** [major] Cả ba khung nhìn từ trên xuống chỉ cho thấy Starliner trong tháp, không thể hiện gioăng mềm và biến dạng do nhiệt.
- **Gợi ý GPT:** Nối tiếp mô hình van của cảnh trước, chuyển từ gioăng nguyên dạng sang gioăng biến dạng.

### s056_d (`ch05`, `495.40-497.83`, dur=`2.43s`)
- **JSON hiện tại:** `{"id": "s056_d", "ch": "ch05", "at": 495.4, "kind": "clip", "year": 2019, "src": "F08", "in": 128.6}`
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: mốc «Juli 2024» chạm vùng áo nhân viên. Cảnh phòng điều khiển thử nghiệm năm 2019 không cho thấy đường dòng bị thu hẹp.
- **Gợi ý GPT:** Nối tiếp mô hình cắt bổ, cho thấy gioăng biến dạng lấn vào đường dòng; giữ cụm van phía trên thanh chương.

### s005_ch05 (`ch05`, `504.00-508.97`, dur=`4.97s`)
- **JSON hiện tại:** `{"id": "s005_ch05", "ch": "ch05", "at": "ch05_2", "kind": "clip", "year": 2019, "src": "F09", "in": 0.0}`
- **Lời đọc (ch05_2):** Die Hundehütten sind isoliert, damit die Leitungen in der Kälte des Alls warm bleiben. Beim Dauerfeuer hält dieselbe Isolierung die Wärme fest, wie eine Thermoskanne, die nichts mehr herauslässt. Die großen Triebwerke direkt daneben heizen den Kasten zusätzlich auf.
- **Lỗi GPT:** [major] Cả ba khung đều là slate đầu băng NASA, có chữ nguồn và thông tin liên hệ; không thấy cụm vỏ cách nhiệt mà lời đang mô tả.
- **Gợi ý GPT:** Bỏ toàn bộ slate; dùng cận cảnh đúng cụm vỏ bảo vệ động cơ Starliner hoặc mô hình cắt bổ cho thấy lớp cách nhiệt quanh đường ống.

### s057 (`ch05`, `521.60-535.00`, dur=`13.40s`)
- **JSON hiện tại:** `{"id": "s057", "ch": "ch05", "at": "ch05_3", "kind": "still", "year": 2024, "img": "I04", "motion": "in"}`
- **Lời đọc (ch05_3):** Vor dem Flug hatte man die Düsen einzeln getestet. Eine komplette Hundehütte mit allen Hitzezyklen eines echten Anflugs hat vor dem Start niemand im Ganzen geprüft. Halten die Triebwerke den Heimweg aus?
- **Lỗi GPT:** [major] Ảnh tĩnh suốt 13,4 giây cho thấy người quan sát vụ phóng CFT ngày 5/6/2024, không thể hiện việc thử riêng từng động cơ hay cấu trúc cụm động cơ chưa được kiểm nghiệm đầy đủ trước chuyến bay. Không khớp nội dung kỹ thuật then chốt.
- **Gợi ý GPT:** Thay bằng tư liệu thử động cơ Starliner trước chuyến bay, kết hợp hình cận hoặc mô hình 3D kỹ thuật đúng cấu trúc cụm động cơ doghouse. Chỉ dùng ảnh vụ phóng khi lời chuyển sang sự kiện phóng.

### s062 (`ch05`, `535.00-542.82`, dur=`7.82s`)
- **JSON hiện tại:** `{"id": "s062", "ch": "ch05", "at": "ch05_4", "kind": "clip", "year": 2024, "src": "F17", "in": 47.41}`
- **Lời đọc (ch05_4):**  Sieben Wochen nach dem Andocken zünden die Teams die Triebwerke direkt an der Station. Bis auf eines laufen alle Steuertriebwerke, und ihr Schub liegt fast im Normalbereich. Boeing hält das für ausreichend, um die Crew mit Calypso heimzubringen.
- **Lỗi GPT:** [major] Cả bốn khung là hoạt động nghiên cứu bên trong ISS; khung cuối ghi rõ Metal 3D Printer. Đây không phải thiết bị động cơ Starliner hay cuộc thử động cơ tại trạm được lời kể xác định cụ thể.
- **Gợi ý GPT:** Thay bằng tư liệu cuộc thử động cơ Starliner khi đang ghép nối ISS ngày 27/7/2024, hoặc tài liệu kỹ thuật gốc ghi nhận chính cuộc thử này.

### s016 (`ch05`, `542.82-551.83`, dur=`9.01s`)
- **JSON hiện tại:** `{"id": "s016", "ch": "ch05", "at": 542.82, "kind": "clip", "year": 2024, "src": "F01", "in": 840.0}`
- **Lỗi GPT:** [major] Cả bốn khung là hoạt họa logo NASA và Launch America trên nền đen, lọt nguyên phần nhận diện của phim nguồn. Không thể hiện kết quả lực đẩy hay đánh giá của Boeing về khả năng đưa tổ bay trở về bằng Calypso.
- **Gợi ý GPT:** Cắt bỏ toàn bộ đoạn logo nguồn. Thay bằng tư liệu Starliner Calypso đang ghép nối ISS, dữ liệu thử động cơ hoặc phát biểu đúng thời điểm của đại diện Boeing về phương án trở về.

### s010_ch05 (`ch05`, `565.13-570.47`, dur=`5.33s`)
- **JSON hiện tại:** `{"id": "s010_ch05", "ch": "ch05", "at": "ch05_5:Bei#3", "kind": "clip", "year": 2024, "src": "F14", "in": 64.3}`
- **Lời đọc (ch05_5):** Die Ingenieure der NASA widersprechen, weil sich das Verhalten der Teflondichtungen nicht vorhersagen lässt. Unklar bleibt, wie die Ventile beim Bremsmanöver vor dem Wiedereintritt reagieren und beim Abtrennen des Servicemoduls. Bei diesen Manövern gibt es keine Station mehr, an der man warten und neu zünden könnte. Mit Wilmore und Williams an Bord gäbe es in diesem Moment keinen zweiten Versuch.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Cả ba khung có bảng tên Norm Knight của tư liệu đè lên thân người.
- **Gợi ý GPT:** Dùng đoạn cận Norm Knight không có bảng tên gốc. Nếu cần giữ tên, đặt thẻ ở khoảng nền trống bên trái, không chạm người hoặc thanh chương.

### s017 (`ch05`, `576.30-584.53`, dur=`8.23s`)
- **JSON hiện tại:** `{"id": "s017", "ch": "ch05", "at": "ch05_6", "kind": "clip", "year": 2025, "anchor": {"x": 0.42, "y": 0.6}, "src": "F22", "in": 38.9}`
- **Lời đọc (ch05_6):** Am Harmony-Modul hängt Calypso, startklar nach Ansicht von Boeing, für die NASA ein ungelöstes Rätsel.
- **Lỗi GPT:** [major] Cả bốn khung là sơ đồ tiếp cận ISS của Crew-10 năm 2025, không phải Calypso đang đậu ở Harmony năm 2024. LỖI NẶNG CẤM SVG: Sơ đồ dùng nét phẳng để biểu diễn ISS thay cho mô hình kỹ thuật.
- **Gợi ý GPT:** Dùng tư liệu NASA năm 2024 cho thấy đúng Calypso đang đậu ở Harmony và sửa năm sự kiện thành 2024. Nếu cần minh họa, dùng PNG nền trong của mô hình 3D 9router có ảnh tham chiếu, lưu vào asset_library, hoặc ảnh NASA/ESA tách nền.
