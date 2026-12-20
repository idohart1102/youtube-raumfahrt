# Sửa nội dung Pha 2 — Batch ch04 (E012)

## Nhiệm vụ
Đọc các cảnh bị GPT 6.2 sol gắn cờ dưới đây, rồi ghi file JSON patch vào `episodes/E012_starliner-iss/qa/fix_patches/patch_ch04.json`.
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

### s001_ch04 (`ch04`, `383.63-389.60`, dur=`5.97s`)
- **JSON hiện tại:** `{"id": "s001_ch04", "ch": "ch04", "at": "ch04_1", "kind": "clip", "year": 2024, "src": "F16", "in": 240.0}`
- **Lời đọc (ch04_1):** Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen. Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen. Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen. Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
- **Lỗi GPT:** [major] Cả ba khung là cảnh Starliner tái nhập khí quyển ngày 7/9/2024, ngoài giai đoạn tháng 6–7 đang kể. Hình không minh họa được phép so sánh với việc tháo động cơ máy bay đưa lên bệ thử. Không thấy logo R.
- **Gợi ý GPT:** Đổi sang tư liệu kỹ thuật viên tháo hoặc thử động cơ máy bay, khai stand_in, không gắn nhãn trên hình. Bổ sung logo R.

### s002_ch04 (`ch04`, `389.60-394.57`, dur=`4.97s`)
- **JSON hiện tại:** `{"id": "s002_ch04", "ch": "ch04", "at": "ch04_1:Bei#2", "kind": "clip", "year": 2024, "src": "F16", "in": 5.0}`
- **Lời đọc (ch04_1):** Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen. Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen. Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen. Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
- **Lỗi GPT:** [major] Cả ba khung gần như đen hoàn toàn, không nhận ra mô-đun dịch vụ hay cấu tạo thiếu tấm chắn nhiệt. Tư liệu tái nhập tháng 9 cũng lệch giai đoạn đang kể. Không thấy logo R.
- **Gợi ý GPT:** Thay bằng tư liệu thật cho thấy mặt dưới và cấu tạo mô-đun dịch vụ Starliner, hoặc mô hình 3D kỹ thuật đúng cấu tạo. Bổ sung logo R.

### s003_ch04 (`ch04`, `394.57-400.80`, dur=`6.23s`)
- **JSON hiện tại:** `{"id": "s003_ch04", "ch": "ch04", "at": "ch04_1:Vor", "kind": "clip", "year": 2024, "src": "F29", "in": 163.23, "caption": "Calypso beim Wiedereintritt, 2024"}`
- **Lời đọc (ch04_1):** Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen. Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen. Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen. Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
- **Lỗi GPT:** [major] Nhãn „Calypso beim Wiedereintritt, 2024“ gắn sai sự kiện: nguồn F29 ghi cảnh tiếp cận và ghép nối ISS, không phải tái nhập khí quyển. Cả bốn khung phòng điều khiển không thể hiện việc mô-đun dịch vụ tách khỏi khoang. Logo NASA LIVE còn sót.
- **Gợi ý GPT:** Thay bằng tư liệu hoặc mô hình kỹ thuật thể hiện đúng quá trình tách mô-đun dịch vụ và cháy trong khí quyển. Bỏ nhãn sai, loại logo NASA LIVE và bảo đảm có logo R.

### s004_ch04 (`ch04`, `400.80-406.67`, dur=`5.87s`)
- **JSON hiện tại:** `{"id": "s004_ch04", "ch": "ch04", "at": "ch04_1:Was", "kind": "clip", "year": 2024, "src": "F16", "in": 262.0}`
- **Lời đọc (ch04_1):** Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen. Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild. Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen. Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen. Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.
- **Lỗi GPT:** [major] Tiếp tục dùng cảnh tái nhập ngày 7/9/2024 không có chú thích ngày, trong khi thanh chương đang ở tháng 6–7. Hình không thể hiện việc kỹ sư phải tái tạo sự cố trên mặt đất.
- **Gợi ý GPT:** Đổi sang tư liệu thử nghiệm động cơ đẩy Starliner tại White Sands tháng 7/2024, cho thấy thiết bị và bệ thử thực tế. Bảo đảm logo R hiện đầy đủ.

### s042 (`ch04`, `413.53-417.70`, dur=`4.17s`)
- **JSON hiện tại:** `{"id": "s042", "ch": "ch04", "at": "ch04_2", "kind": "clip", "year": 2019, "src": "F09", "in": 5.0}`
- **Lời đọc (ch04_2):** Das Servicemodul trägt achtundzwanzig kleine Steuertriebwerke für feine Korrekturen. Zwölf weitere sitzen an der Kapsel selbst und arbeiten erst beim Wiedereintritt.
- **Lỗi GPT:** [major] Khung giữa và cuối cho thấy khoang phi hành đoàn Starliner đang được treo trong nhà lắp ráp, không phải mô-đun dịch vụ chứa 28 động cơ điều khiển mà lời đang mô tả. Khung đầu còn đen do chuyển cảnh.
- **Gợi ý GPT:** Chọn đoạn khác trong F09 cho thấy chính mô-đun dịch vụ và các cụm động cơ điều khiển. Rút ngắn hiệu ứng chuyển từ đen để chủ thể xuất hiện ngay.

### s042_b (`ch04`, `417.70-421.60`, dur=`3.90s`)
- **JSON hiện tại:** `{"id": "s042_b", "ch": "ch04", "at": 417.7, "kind": "clip", "year": 2019, "src": "F09", "in": 15.0}`
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Ở khung đầu, chữ mốc của thanh chương đè lên mép dưới vỏ khoang Starliner.
- **Gợi ý GPT:** Đổi sang góc cận vẫn thấy vỏ khoang nhưng chừa nền trống ở hai góc dưới; giữ nguyên vị trí thanh chương.

### s007_ch04 (`ch04`, `424.83-428.10`, dur=`3.27s`)
- **JSON hiện tại:** `{"id": "s007_ch04", "ch": "ch04", "at": "ch04_3", "kind": "clip", "year": 2019, "src": "F09", "in": 31.6}`
- **Lời đọc (ch04_3):** Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines. Die meisten Düsen stecken gebündelt in Kästen, die außen am Modul hervorstehen. Die Ingenieure nennen sie Doghouses, Hundehütten.
- **Lỗi GPT:** [major] Cả ba khung tập trung vào khoang phi hành đoàn đang được hạ xuống, trong khi lời chuyển sang 20 động cơ lớn của mô-đun dịch vụ.
- **Gợi ý GPT:** Đổi sang đoạn F09 quay rõ mô-đun dịch vụ và các cụm động cơ lớn của nó.

### s007_ch04_b (`ch04`, `428.10-431.40`, dur=`3.30s`)
- **JSON hiện tại:** `{"id": "s007_ch04_b", "ch": "ch04", "at": 428.1, "kind": "clip", "year": 2019, "src": "F09", "in": 36.9}`
- **Lỗi GPT:** [major] Cả ba khung nối gần như nguyên góc lắp ráp cảnh trước và vẫn tập trung vào khoang phi hành đoàn, không cho thấy hai loại vòi đẩy mà lời đang so lực.
- **Gợi ý GPT:** Dùng góc cận đúng mô-đun dịch vụ cho thấy hai loại vòi đẩy, hoặc dùng sa bàn kỹ thuật để so sánh lực đẩy.

### s008_ch04 (`ch04`, `431.40-433.90`, dur=`2.50s`)
- **JSON hiện tại:** `{"id": "s008_ch04", "ch": "ch04", "at": "ch04_3:Die", "kind": "clip", "year": 2019, "src": "F09", "in": 9.55}`
- **Lời đọc (ch04_3):** Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines. Die meisten Düsen stecken gebündelt in Kästen, die außen am Modul hervorstehen. Die Ingenieure nennen sie Doghouses, Hundehütten.
- **Lỗi GPT:** [major] LỖI NẶNG v5.9: Chữ mốc trái của thanh chương đè lên áo người tiền cảnh. Góc toàn cũng không cho thấy các hộp gom vòi đẩy.
- **Gợi ý GPT:** Đổi sang góc cận các hộp vòi đẩy trên mô-đun dịch vụ, chừa nền trống ở hai góc dưới cho mốc chương.

### s008_ch04_b (`ch04`, `433.90-436.67`, dur=`2.77s`)
- **JSON hiện tại:** `{"id": "s008_ch04_b", "ch": "ch04", "at": 433.9, "kind": "clip", "year": 2022, "src": "F12", "in": 30.1}`
- **Lỗi GPT:** [major] Cả ba khung chỉ thấy tháp và thân tên lửa ULA, không thấy các hộp nhô ra trên mô-đun dịch vụ Starliner. Dấu góc phải trông như chữ K thay vì R.
- **Gợi ý GPT:** Đổi sang góc quay OFT-2 năm 2022 thấy rõ các hộp nhô trên mô-đun dịch vụ; kiểm tra và khôi phục logo R chuẩn ở góc phải trên.

### s055 (`ch04`, `441.20-449.03`, dur=`7.83s`)
- **JSON hiện tại:** `{"id": "s055", "ch": "ch04", "at": "ch04_4", "kind": "clip", "year": 2024, "src": "F15", "in": 913.0}`
- **Lời đọc (ch04_4):**  Auf dem NASA-Testgelände White Sands in New Mexico spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand. Sie feuern es mit derselben Impulsfolge, die Starliner beim Anflug auf die Station durchlaufen hat, Hunderte Zündimpulse hintereinander. Wilmore und Williams warten derweil an Bord der Station auf das Ergebnis.
- **Lỗi GPT:** [major] Cả 4 khung là tư liệu Starliner rời ISS ngày 6/9/2024, không phải kỹ thuật viên lắp động cơ lên bệ thử tại White Sands. Sai sự kiện, sai địa điểm và không khai hình đứng thay.
- **Gợi ý GPT:** Thay bằng tư liệu chuẩn bị thử nghiệm động cơ Starliner tại White Sands tháng 7/2024 hoặc sa bàn kỹ thuật đúng thiết bị và bệ thử.

### s055_p2 (`ch04`, `449.03-458.07`, dur=`9.04s`)
- **JSON hiện tại:** `{"id": "s055_p2", "ch": "ch04", "at": 449.03, "kind": "clip", "year": 2025, "src": "F24", "in": 21.77}`
- **Lỗi GPT:** [major] Cả 4 khung chiếu buổi họp báo Crew-9 năm 2025, trong khi lời tiếp tục mô tả thử nghiệm hàng trăm xung đánh lửa tại White Sands năm 2024. Sai thời điểm và không khớp hành động.
- **Gợi ý GPT:** Thay bằng cảnh thử động cơ tại White Sands năm 2024 hoặc minh họa kỹ thuật chuỗi xung đánh lửa bằng mô hình PNG 3D đúng cấu tạo động cơ.

### s015 (`ch04`, `458.07-463.03`, dur=`4.97s`)
- **JSON hiện tại:** `{"id": "s015", "ch": "ch04", "at": "ch04_4:Wilmore", "kind": "clip", "year": 2024, "src": "F01", "in": 250.0}`
- **Lời đọc (ch04_4):**  Auf dem NASA-Testgelände White Sands in New Mexico spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand. Sie feuern es mit derselben Impulsfolge, die Starliner beim Anflug auf die Station durchlaufen hat, Hunderte Zündimpulse hintereinander. Wilmore und Williams warten derweil an Bord der Station auf das Ergebnis.
- **Lỗi GPT:** [major] Cả 3 khung là màn hình theo dõi quá trình ghép nối Starliner, thuộc giai đoạn trước khi Wilmore và Williams chờ kết quả thử nghiệm trên ISS. Không thấy hai phi hành gia mà lời đang nói tới; sai giai đoạn sự kiện.
- **Gợi ý GPT:** Thay bằng tư liệu Butch Wilmore và Suni Williams sinh hoạt hoặc làm việc bên trong ISS trong tháng 6–7/2024.

### s012_ch04 (`ch04`, `463.03-470.17`, dur=`7.13s`)
- **JSON hiện tại:** `{"id": "s012_ch04", "ch": "ch04", "at": "ch04_5", "kind": "clip", "year": 2019, "src": "F08", "in": 90.0, "stand_in": "Lần đốt thử mô-đun dịch vụ Starliner ở White Sands ngày 22/5/2019, không phải lần thử năm 2024; lời không khẳng định đây là lần thử 2024."}`
- **Lời đọc (ch04_5):** In der Wüste passiert dasselbe wie im Orbit. Der Schub des Testtriebwerks bricht ein, so wie vor der Station. Der Ausfall lässt sich am Boden wiederholen, nur die Ursache steckt noch irgendwo in der Hundehütte.
- **Lỗi GPT:** [major] Cả 4 khung là thử nghiệm đốt động cơ năm 2019. Dù đã khai hình đứng thay, lời đang khẳng định sự cố trên quỹ đạo năm 2024 được tái hiện tại White Sands. Hình dễ khiến người xem hiểu nhầm đây là chính lần tái hiện sự cố.
- **Gợi ý GPT:** Dùng tư liệu thử nghiệm tháng 7/2024 hoặc minh họa kỹ thuật quá trình tái hiện sự cố. Nếu giữ F08, điều chỉnh lời thành mô tả thử nghiệm động cơ nói chung, không gắn trực tiếp hình này với kết quả năm 2024.

### s013_ch04 (`ch04`, `470.17-477.43`, dur=`7.27s`)
- **JSON hiện tại:** `{"id": "s013_ch04", "ch": "ch04", "at": "ch04_5:Der#4", "kind": "clip", "year": 2019, "src": "F08", "in": 5.0, "stand_in": "F08 2019 như trên; cắt trước 106.0 (thẻ chữ phim gốc từ khoảng 106.5)."}`
- **Lời đọc (ch04_5):** In der Wüste passiert dasselbe wie im Orbit. Der Schub des Testtriebwerks bricht ein, so wie vor der Station. Der Ausfall lässt sich am Boden wiederholen, nur die Ursache steckt noch irgendwo in der Hundehütte.
- **Lỗi GPT:** [major] Cả 4 khung lọt thẻ chữ tiếng Anh của phim nguồn năm 2019, gồm tiêu đề, thông tin liên hệ và nội dung thử nghiệm hủy phóng. Chữ nguồn chiếm phần lớn khung, không minh họa việc tái hiện lỗi động cơ năm 2024. Điểm cắt tránh thẻ chữ đã khai chưa được thực hiện.
- **Gợi ý GPT:** Loại toàn bộ thẻ chữ gốc. Thay bằng tư liệu thử nghiệm đúng năm 2024 hoặc mô hình kỹ thuật giải thích việc tái hiện lỗi động cơ trên mặt đất. Kiểm tra lại điểm in/out để không lọt thẻ chữ nguồn.
