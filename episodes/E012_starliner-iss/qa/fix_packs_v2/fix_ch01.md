# Sửa nội dung vòng 2 theo phiếu QC — ch01 (E012)

## Nhiệm vụ
Đọc phiếu QC bên dưới và `catalog_v2.md` (CHỈ chứa tư liệu sạch chưa dùng).
Xuất DUY NHẤT một khối ` ```json ... ``` ` dạng `{"<scene_id>": <object cảnh mới HOẶC mảng object nếu tách>}` cho các cảnh bị **lỗi nặng** (và lỗi nhẹ dễ sửa như bỏ thẻ sai, thêm `EDT`, chỉnh `anchor`/`y`).
### Luật BẮT BUỘC:
1. **CHỈ chọn clip/ảnh từ `catalog_v2.md`** (hoặc giữ nguyên clip/ảnh cũ và chỉ sửa `anchor`/`hero`/`infocard`/`in`). Đảm bảo `in + dur <= end` của shot/group và `in + dur <= thật - 0.12`.
2. **KHÔNG thêm `stand_in` vào cảnh có tên riêng trong câu lời** (F4 v5.2 chặn: NASA, ISS, Boeing, SpaceX, Starliner, Calypso, Wilmore, Williams, Crew-9, Artemis, CNN, Teflon, Oberpfaffenhofen...). Đặt `year` bằng đúng năm của nguồn trong `catalog_v2.md`.
3. **KHÔNG dùng `reuse_ok`**, **KHÔNG dùng `kind: "oton"`**, **KHÔNG dùng SVG**, **KHÔNG dùng `P11-P17`**.
4. **Cảnh bị lỗi `v5.9` chữ đè chủ thể:** nếu là `hero` trên `s002_ch00` đổi `pos` sang `"bl"` (chỉ hỗ trợ `"bl"` hoặc `"tl"`). Nếu là `s011_ch01` cutout Starliner đáy < 180px, nâng `y` của layer chủ thể lên (giảm `y`, vd `0.38`) hoặc giảm `w`/`scale`. Nếu là `infocard` đè người/tàu (`s010_ch02`, `s108`, ...), bỏ `infocard` hoặc sửa text (`20. Mai 2022`).
5. **Cảnh mở chương** phải dài ≥ 3.2s. Cảnh tách mới đặt `at` = số giây chính xác (nằm trong khoảng `[start+1.6, end-1.6]`), `id = orig_id + "_r2"`.
6. **KHÔNG ghi file, KHÔNG chạy Bash, KHÔNG read_file ảnh/video.**

## Các cảnh hiện tại của chương ch01
- `s011_ch01` (`62.20-73.87`, dur=`11.67s`): `{"id": "s011_ch01", "ch": "ch01", "at": "ch01_1", "kind": "illus", "year": 2024, "illus": {"method": "b", "layers": [{"img": "e012_bg_orbit_dark", "role": "bg", "x": 0.5, "y": 0.5, "w": 1.0, "depth": 0}, {"img": "ch01_1_starliner_cutout", "role": "subject", "x": 0.5, "y": 0.1804, "w": 0.3089, "depth": 2}], "camera": {"from": {"x": 0, "y": 0, "s": 1.0, "tilt": 0}, "to": {"x": -0.02, "y": 0, "s": 1.08, "tilt": 10}}}, "illus_method": "b", "illus_reason": "fallback v5.3: ảnh thật NASA PD tách nền (I03) + nền quỹ đạo 3D (e012_bg_orbit_dark) có chiều sâu trước 2:00", "depth": true}`
- `s012_ch01` (`73.87-77.00`, dur=`3.13s`): `{"id": "s012_ch01", "ch": "ch01", "at": 73.87, "kind": "clip", "year": 2024, "src": "F03", "in": 211.64}`
- `s128_b` (`77.00-79.50`, dur=`2.50s`): `{"id": "s128_b", "ch": "ch01", "at": 77.0, "kind": "clip", "year": 2024, "src": "F07", "in": 139.05}`
- `s013_ch01` (`79.50-84.73`, dur=`5.23s`): `{"id": "s013_ch01", "ch": "ch01", "at": "ch01_2", "kind": "clip", "year": 2024, "src": "F28", "in": 55.0}`
- `s014_ch01` (`84.73-88.93`, dur=`4.20s`): `{"id": "s014_ch01", "ch": "ch01", "at": "ch01_2:Über", "kind": "clip", "year": 2024, "src": "F28", "in": 70.0}`
- `s103` (`88.93-93.80`, dur=`4.87s`): `{"id": "s103", "ch": "ch01", "at": "o01", "kind": "clip", "year": 2024, "src": "F28", "in": 83.55}`
- `s001_ch08` (`93.80-97.40`, dur=`3.60s`): `{"id": "s001_ch08", "ch": "ch01", "at": "ch01_3", "kind": "still", "year": 2024, "img": "P02", "motion": "in"}`
- `s104` (`97.40-100.93`, dur=`3.53s`): `{"id": "s104", "ch": "ch01", "at": 97.4, "kind": "clip", "year": 2025, "src": "F18", "in": 50.15}`
- `s017_ch01` (`100.93-103.87`, dur=`2.94s`): `{"id": "s017_ch01", "ch": "ch01", "at": 100.93, "kind": "clip", "year": 2024, "src": "F05", "in": 45.77}`
- `s017_ch01_x1` (`103.87-106.80`, dur=`2.93s`): `{"id": "s017_ch01_x1", "ch": "ch01", "at": 103.87, "kind": "clip", "year": 2024, "src": "F16", "in": 258.37}`
- `s136` (`106.80-110.50`, dur=`3.70s`): `{"id": "s136", "ch": "ch01", "at": 106.8, "kind": "clip", "year": 2025, "src": "F22", "in": 50.85, "stand_in": "khoang tàu trắng trên quỹ đạo"}`
- `s130_b` (`110.50-114.23`, dur=`3.73s`): `{"id": "s130_b", "ch": "ch01", "at": 110.5, "kind": "clip", "year": 2025, "src": "F24", "in": 11.54}`
- `s019_ch01` (`114.23-121.93`, dur=`7.70s`): `{"id": "s019_ch01", "ch": "ch01", "at": "ch01_4:Wilmore", "kind": "clip", "year": 2024, "src": "F17", "in": 30.0}`
- `s020_ch01` (`121.93-127.43`, dur=`5.50s`): `{"id": "s020_ch01", "ch": "ch01", "at": "ch01_4:Damit", "kind": "clip", "year": 2024, "src": "F05", "in": 125.72}`
- `s021_ch01` (`127.43-133.00`, dur=`5.57s`): `{"id": "s021_ch01", "ch": "ch01", "at": "ch01_5", "kind": "clip", "year": 2024, "src": "F01", "in": 719.5}`
- `s022_ch01` (`133.00-140.00`, dur=`7.00s`): `{"id": "s022_ch01", "ch": "ch01", "at": "ch01_5:Aus", "kind": "clip", "year": 2024, "src": "F05", "in": 179.55}`
- `s023_ch01` (`140.00-145.47`, dur=`5.47s`): `{"id": "s023_ch01", "ch": "ch01", "at": "ch01_6", "kind": "clip", "year": 2024, "src": "F28", "in": 27.9}`
- `s024_ch01` (`145.47-149.83`, dur=`4.37s`): `{"id": "s024_ch01", "ch": "ch01", "at": "ch01_6:Weshalb", "kind": "clip", "year": 2024, "src": "F14", "in": 63.3}`
- `s025_ch01` (`149.83-157.23`, dur=`7.40s`): `{"id": "s025_ch01", "ch": "ch01", "at": "ch01_6:Spur", "kind": "still", "year": 2023, "img": "I15", "anchor": {"x": 0.5, "y": 0.5}, "motion": "in"}`

## Phiếu QC gốc (`qc-chapter_ch01_v1.md`)

# Báo cáo QC chương `ch01` — „Der Haltepunkt“ (tập E012)

**Thông số kiểm tra (`ffprobe`):**
- [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch01_20261219-001310/video.mp4): 1280×720, 30 fps, H.264 + AAC 48 kHz stereo, thời lượng **95,033 s** (01:35).
- [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch01_20261219-001310/audio.mp3): MP3 48 kHz stereo, thời lượng **95,033 s**.
- *Phạm vi quan sát:* Đã xem trực tiếp hình ảnh `video.mp4` (lấy mẫu 1 khung/giây từ `00:00` đến `01:34`) và nghe trọn vẹn âm thanh của cả hai file. Không thấy khung đen hay nhiễu băng ở các khung lấy mẫu 1 fps; không thể kết luận các lỗi nháy lẻ 1–2 frame giữa hai giây.

---

## Bảng lỗi

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:11` | nhẹ | Cảnh zoom chậm mô hình Starliner kéo dài liên tục ~12 s; câu *„In Houston suchen die Flugleiter…“* (Ở Houston các giám sát bay tìm lối thoát…) và *„Testimpulse…“* (xung thử nghiệm…) không có hình phòng điều khiển hay chỉ dấu động cơ. | Cắt bớt hoặc chèn cảnh phòng điều khiển Houston (đúng ngày 6/6/2024) và/hoặc góc cận cụm động cơ mô-đun dịch vụ. |
| `00:10–00:11` | nặng | **LỖI NẶNG v5.9:** Khi zoom vào, phần đáy mô hình Starliner tụt xuống thấp (< 180 px theo thang 1080p, ước ~115–130 px), hơi sát thanh dòng thời gian chương. | Nâng vị trí chủ thể Starliner lên cao hơn hoặc giảm biên độ zoom để đáy tàu luôn cách mép dưới khung ≥ 180 px (ở 1080p). |
| `00:12–00:14` | nặng | (`s012_ch01`) Sai bối cảnh/sự kiện: chiếu bãi phóng trên Trái Đất dưới lời kể 4/5 động cơ hoạt động trở lại gần ISS. | Thay bằng tư liệu NASA quay Starliner tiếp cận ISS ngày 6/6/2024 hoặc phòng điều khiển Houston đúng lúc khôi phục động cơ. |
| `00:15–00:16` | nặng | Sai bối cảnh/thời điểm: chiếu Wilmore và Williams ngồi trong phòng huấn luyện/mô phỏng trên Trái Đất (không nhãn thời điểm) trong khi lúc này cả hai đang ở trên tàu Starliner ngoài quỹ đạo. | Thay bằng cảnh phòng điều khiển Houston (không có 2 phi hành gia) hoặc tư liệu Starliner giữ vị trí gần ISS ngày 6/6/2024. |
| `00:17–00:31` | nặng | (`s103`) Rác tư liệu: logo `NASA + LIVE` của luồng phát gốc nằm **chồng thẳng lên logo R** của kênh ở góc phải trên. | Dùng bản tư liệu sạch không có watermark/logo `NASA + LIVE`, hoặc phóng cắt nhẹ/dịch khung để loại bỏ hoàn toàn logo gốc khỏi góc phải trên. |
| `00:23–00:31` | nặng | (`s103`) **LỖI NẶNG v5.9:** Chữ `200 m vor ISS` của thanh chương góc dưới phải đè lên phần cụm ghép nối/vỏ tàu Starliner. | Đổi góc máy hoặc dịch bố cục (`anchor`/phóng nhẹ) để phần tàu và cụm ghép nối nằm gọn phía trên, không chạm chữ thanh chương. |
| `00:32–00:34` | nặng | (`s001_ch08`) **LỖI NẶNG v5.9:** Chữ `200 m vor ISS` góc dưới phải đè lên bàn tay trái của Suni Williams. | Thay ảnh hoặc đổi bố cục (`anchor`/phóng nhẹ) để toàn bộ bàn tay nhân vật nằm ngoài vùng chữ thanh chương. |
| `00:32–00:34` | nhẹ | (`s001_ch08`) Ảnh Suni Williams chụp trong ISS tháng 11/2024 (không nhãn thời điểm), không phải trong khoang Starliner ngày 6/6/2024; sắc thái tươi cười hơi lệch nhẹ với mạch căng thẳng vừa qua. | Ưu tiên đổi sang ảnh Suni Williams trong khoang Starliner thuộc chuyến CFT tháng 6/2024 (hoặc gắn nhãn thời điểm nếu giữ ảnh khác ngày). |
| `00:35–00:38` | nhẹ | Hình là hai phi hành gia thao tác bảo trì trong ISS, chưa ăn khớp chặt với câu *„Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen“* (Chính khoang tàu đó đáng lẽ đưa hai người về sau khoảng một tuần). | Thay bằng cảnh Starliner đang ghép với ISS hoặc cảnh hai phi hành gia cạnh/trong khoang Starliner. |
| `00:39–00:41` | nhẹ | Hình tên lửa đứng trên bệ phóng không khớp với câu *„Daraus werden mehr als neun Monate“* (Điều đó kéo dài thành hơn chín tháng) và lặp mô-típ bệ phóng. | Đổi sang tư liệu sinh hoạt/làm việc của hai phi hành gia trên ISS trong giai đoạn kéo dài hoặc toàn cảnh ISS trên quỹ đạo. |
| `00:42–00:44` | nặng | (`s017_ch01_x1`) Sai tàu và sự kiện: lời khẳng định *„heim fliegen sie in einer Kapsel von SpaceX“* (họ bay về trong một khoang tàu của SpaceX), nhưng hình là Starliner tái nhập khí quyển (7/9/2024). | Thay bằng tư liệu Crew Dragon của Crew-9 tái nhập khí quyển hoặc đáp biển ngày 18/3/2025, nhận diện rõ khoang tàu. |
| `00:42–00:44` | nặng | (`s017_ch01_x1`) Rác tư liệu / v5.9: chữ đo đạc HUD của camera gốc (`03:56:14.5`, `WARR`…) chồng thẳng lên logo R góc phải trên; chữ `6. Juni 2024` đè lên vòng tròn radar HUD góc dưới trái. | Khi thay sang clip Crew-9 sạch (như trên), đảm bảo không có chữ đo đạc HUD đè lên logo R hay thanh chương. |
| `00:45–00:47` | nặng | (`s136`) Sai tàu và sự kiện: lời khẳng định cụ thể *„in diesen Minuten vor der Station“* (trong những phút này trước trạm — Starliner 6/6/2024), nhưng hình là Crew Dragon của Crew-10 (năm 2025) kèm khung hình-trong-hình (PiP) và chữ `LAUNCH AMERICA` ở mép trên của luồng phát gốc; 2 giây đầu chưa thấy rõ tàu. | Thay bằng tư liệu sạch của Starliner CFT tiếp cận ISS ngày 6/6/2024, nhìn rõ khoang tàu ngay từ đầu cảnh. |
| `00:48–00:51` | nặng | (`s130_b`) Không khớp lời then chốt: lời nhắc *„ein offizieller Bericht“* (một bản báo cáo chính thức, tháng 2/2026), nhưng hình là họp báo hậu sứ mệnh Crew-9 (tháng 3/2025), không có báo cáo/tài liệu và không khai hình đứng thay. | Thay bằng trang bìa hoặc đoạn kết luận của đúng báo cáo chính thức PIT (có chuyển động máy nhẹ). |
| `00:52–00:59` | nặng | (`s019_ch01`) Sai người / không khớp lời then chốt: lời dẫn *„Wilmore erzählt später…“* (Wilmore kể lại sau đó…) và nêu sự cố suýt mất lái, nhưng hình là Suni Williams thao tác nắp cửa sập trong ISS, không thấy Wilmore và không phải sự cố điều khiển. | Mở đầu bằng đoạn Wilmore thuật lại sự cố (từ họp báo Crew-9), rồi cắt sang tư liệu Starliner tiếp cận ISS đúng lượt ghép nối. |
| `01:00–01:04` | nặng | (`s020_ch01`) Sai bối cảnh/sự kiện: chiếu tên lửa Atlas V trên bệ phóng trước ngày bay dưới lời kể tạm miễn quy tắc bay lúc Starliner đang tiếp cận ISS. | Thay bằng tư liệu Starliner giữ vị trí gần ISS hoặc cảnh điều hành phòng điều khiển đúng lượt tiếp cận ngày 6/6/2024. |
| `01:05–01:10` | nặng | (`s021_ch01`) **LỖI NẶNG v5.9:** Chữ `200 m vor ISS` góc dưới phải đè lên phần dưới bộ đồ xanh của phi hành gia (Wilmore). | Thay bằng cảnh khác (xem dòng dưới) hoặc chỉnh bố cục để phần nhân vật không nằm dưới thanh chương. |
| `01:05–01:10` | nhẹ | (`s021_ch01`) Sắc thái ngược và chưa khớp lời: lời nhắc tít báo thế giới về *„zwei gestrandete Astronauten“* (hai phi hành gia mắc kẹt), hình lại là cảnh chào đón cười đùa vui vẻ, không có tít báo. | Thay bằng cảnh các tít báo đương thời về hai phi hành gia (bố cục chữ ở phía trên, chừa vùng trống cho thanh chương). |
| `01:11–01:17` | nặng | (`s022_ch01`) Sai bối cảnh/sự kiện: chiếu tên lửa trên bệ phóng (lặp lần thứ **4** trong chương 95 s) dưới lời kể tiếng lạ phát từ loa trên Starliner khi tàu đã ở ISS. | Thay bằng tư liệu Starliner đang ghép với ISS đúng giai đoạn kết hợp đồ họa/hình liên quan đến liên lạc radio (không lấy thiết bị khác làm loa). |
| `01:17` | nhẹ | Nhạc nền chạy đều, chưa tạo khoảng lặng hoặc giảm nhẹ để nhấn nhịp trước câu hỏi lớn mở mạch tập. | Hạ hoặc ngắt nhạc nhẹ khoảng 0,5–1 s ngay trước câu *„Warum versagen…“* (Vì sao lại hỏng…). |
| `01:18–01:22` | nặng | Rác tư liệu: dùng lại clip ghép nối có logo `NASA + LIVE` **chồng thẳng lên logo R** góc phải trên (và phần cấu trúc góc dưới phải chạm sát chữ `200 m vor ISS`). | Thay bằng clip sạch không watermark (hoặc xử lý khung như ở `s103`). |
| `01:18–01:22` | nhẹ | Lặp lại cùng góc máy/đoạn tư liệu ghép nối đã dùng ở `00:17–00:31`. | Ưu tiên chọn góc máy khác của Starliner hoặc hình cận mô-đun dịch vụ/động cơ. |
| `01:23–01:26` | nặng | (`s024_ch01`) **LỖI NẶNG v5.9 / rác tư liệu:** Bảng tên gốc tiếng Anh lớn của NASA (`NORM KNIGHT / DIRECTOR, NASA FLIGHT OPERATIONS DIRECTORATE`) đè ngang thân người và chạm sát chữ `6. Juni 2024` của thanh chương. | Dùng bản sạch hoặc góc họp báo không có bảng tên gốc; nếu cần giữ tên, dùng thẻ thông tin mới ở vùng nền trống bên trái, tránh người và thanh chương. |
| `01:28–01:34` | nhẹ | (`s025_ch01`) Ảnh chỉ thấy khoang chở người Starliner trong nhà xưởng, chưa thấy mô-đun dịch vụ và 4 cụm hộp (*„vier Kästen am Servicemodul“*) như lời nêu; không có hình tài liệu/hợp đồng khi chuyển sang vế *„Vertrag“* (hợp đồng). | Đổi sang ảnh kỹ thuật thấy rõ mô-đun dịch vụ Starliner và vị trí 4 cụm hộp (có chuyển động máy), sau đó cắt sang tài liệu hợp đồng gốc. |

---

## Ghi nhận tích cực & điểm không lỗi
- **Giọng đọc (Konrad):** Phát âm tiếng Đức và toàn bộ tên riêng (`Houston`, `Wilmore`, `Suni Williams`, `Starliner`, `SpaceX`, `ISS`, `NASA`, `Boeing`) rõ ràng, tự nhiên, đúng `lexicon_ok.md`, không lặp chữ hay nuốt chữ.
- **Tiếng gốc (`o01`, `00:26–00:31`):** Nhạc nền tắt sạch, tiếng radio của Butch Wilmore rõ ràng. Phụ đề đúng 2 dòng, không ngoặc kép, dòng tên `Butch Wilmore · 6. Juni 2024` đúng và đọc rõ. Việc không hiện mặt người nói đã khai lý do `speaker_absent` trong `oton.yaml` nên hợp lệ.
- **Luật cấm SVG & nhãn:** Không thấy đồ họa vẽ bằng SVG hay vòng tròn nét đứt/hộp phẳng (cảnh `00:00` dùng PNG tách nền/3D Starliner). Tên chương *„Der Haltepunkt“* đúng luật (không chữ „KAPITEL“ hay số chương). Không có nhãn `Symbolbild`, `KI-Illustration` hay chữ nguồn/credit.

---

## Bảng điểm (thang 100 — `docs/qc-checklist.md`)

| Mục | Điểm | Nhận xét ngắn |
|---|---|---|
| Hình khớp lời, đúng lúc | **5 / 25** | Phần lớn các cảnh chuyển từ ảnh ghép vẫn sai bối cảnh/sự kiện (bệ phóng 4 lần, Crew-10, Starliner tái nhập, họp báo Crew-9, Williams thay Wilmore). |
| Âm thanh | **18 / 20** | Nhạc êm dưới giọng, tắt sạch ở `o01`, tiếng gốc rõ; chỉ thiếu chút ngắt nhịp trước câu hỏi lớn. |
| Chữ trên hình | **5 / 15** | Tên chương và phụ đề `o01` tốt, nhưng vướng nhiều lỗi nặng v5.9 (chữ thanh chương đè tàu, tay, bộ đồ; bảng tên gốc chạm thanh chương; đáy tàu zoom < 180 px; logo/chữ HUD chồng logo R). |
| Chuyển động, điểm cắt, không rác tư liệu | **5 / 15** | Lặp cảnh bệ phóng 4 lần, lặp cảnh ghép nối 2 lần; nhiều rác phát sóng gốc (`NASA + LIVE`, HUD đo đạc, khung PiP + `LAUNCH AMERICA`, bảng tên gốc). |
| Đúng thời đại, đúng vật | **5 / 15** | Sai tàu/sự kiện nghiêm trọng (Starliner tái nhập thay SpaceX, Crew-10 thay Starliner, cảnh huấn luyện mặt đất, ảnh thiếu mô-đun dịch vụ). |
| Giọng đọc đúng | **10 / 10** | Không lỗi đọc, ngữ điệu tự nhiên, khớp `lexicon_ok.md`. |
| **Tổng** | **48 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 48; LỖI NẶNG: 16
