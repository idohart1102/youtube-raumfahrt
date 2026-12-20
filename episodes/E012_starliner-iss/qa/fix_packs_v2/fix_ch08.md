# Sửa nội dung vòng 2 theo phiếu QC — ch08 (E012)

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

## Các cảnh hiện tại của chương ch08
- `s122` (`858.23-865.97`, dur=`7.73s`): `{"id": "s122", "ch": "ch08", "at": "ch08", "kind": "clip", "year": 2024, "src": "F21", "in": 179.05}`
- `s002_ch08` (`865.97-871.80`, dur=`5.83s`): `{"id": "s002_ch08", "ch": "ch08", "at": "ch08_1:Oleg", "kind": "still", "year": 2022, "img": "P10", "anchor": {"x": 0.5, "y": 0.15}, "motion": "out"}`
- `s026` (`871.80-877.70`, dur=`5.90s`): `{"id": "s026", "ch": "ch08", "at": "ch08_2", "kind": "clip", "year": 2025, "src": "F18", "in": 69.43}`
- `s004_ch08` (`877.70-880.20`, dur=`2.50s`): `{"id": "s004_ch08", "ch": "ch08", "at": "ch08_2:Zusammen", "kind": "clip", "year": 2025, "src": "F18", "in": 14.6}`
- `s006_ch08` (`880.20-882.70`, dur=`2.50s`): `{"id": "s006_ch08", "ch": "ch08", "at": "ch08_2:Zusammen+2.5", "kind": "clip", "year": 2025, "src": "F18", "in": 26.9}`
- `s027` (`882.70-887.10`, dur=`4.40s`): `{"id": "s027", "ch": "ch08", "at": "ch08_2:Zusammen+5.0", "kind": "clip", "year": 2025, "src": "F18", "in": 4.0}`
- `s007_ch08` (`887.10-893.13`, dur=`6.03s`): `{"id": "s007_ch08", "ch": "ch08", "at": "ch08_3", "kind": "clip", "year": 2025, "src": "F19", "in": 44.5, "infocard": {"type": "time", "text": "30. Januar 2025 · Außeneinsatz US-EVA 92", "at": 0.3}}`
- `s008_ch08` (`893.13-902.60`, dur=`9.47s`): `{"id": "s008_ch08", "ch": "ch08", "at": "ch08_3:Danach", "kind": "still", "year": 2025, "img": "I06", "anchor": {"x": 0.55, "y": 0.5}, "motion": "in"}`
- `s048` (`902.60-911.17`, dur=`8.57s`): `{"id": "s048", "ch": "ch08", "at": "ch08_4", "kind": "still", "year": 2019, "img": "I25", "motion": "in"}`
- `s049` (`911.17-920.77`, dur=`9.60s`): `{"id": "s049", "ch": "ch08", "at": "ch08_4:Europas", "kind": "clip", "year": 2024, "src": "F17", "in": 120.82}`
- `s050` (`920.77-927.33`, dur=`6.57s`): `{"id": "s050", "ch": "ch08", "at": "ch08_4:Für", "kind": "clip", "year": 2024, "src": "F05", "in": 38.23}`
- `s012_ch08` (`927.33-929.93`, dur=`2.60s`): `{"id": "s012_ch08", "ch": "ch08", "at": "ch08_5", "kind": "clip", "year": 2025, "src": "F18", "in": 18.7}`
- `s051` (`929.93-934.03`, dur=`4.10s`): `{"id": "s051", "ch": "ch08", "at": "ch08_5:mit", "kind": "clip", "year": 2025, "src": "F24", "in": 328.6}`
- `s139` (`934.03-936.55`, dur=`2.52s`): `{"id": "s139", "ch": "ch08", "at": 934.03, "kind": "clip", "year": 2024, "src": "F20", "in": 46.87}`
- `s139_x1` (`936.55-939.06`, dur=`2.51s`): `{"id": "s139_x1", "ch": "ch08", "at": 936.55, "kind": "clip", "year": 2024, "src": "F20", "in": 63.47}`
- `s139_x2` (`939.06-941.58`, dur=`2.52s`): `{"id": "s139_x2", "ch": "ch08", "at": 939.06, "kind": "clip", "year": 2024, "src": "F01", "in": 661.22}`
- `s124` (`941.58-946.80`, dur=`5.22s`): `{"id": "s124", "ch": "ch08", "at": 941.58, "kind": "clip", "year": 2025, "src": "F24", "in": 15.82, "stand_in": "Williams, Crew-9-Pressekonferenz 31.03.2025"}`
- `s014_ch08` (`946.80-952.50`, dur=`5.70s`): `{"id": "s014_ch08", "ch": "ch08", "at": "ch08_5:Die#3", "kind": "clip", "year": 2024, "src": "F17", "in": 180.5}`
- `s015_ch08` (`952.50-962.90`, dur=`10.40s`): `{"id": "s015_ch08", "ch": "ch08", "at": "ch08_6", "kind": "clip", "year": 2025, "src": "F22", "in": 300.0, "push": true, "infocard": {"type": "time", "text": "16. März 2025 · Ankunft Crew-10", "at": 0.3}}`
- `s016_ch08` (`962.90-971.10`, dur=`8.20s`): `{"id": "s016_ch08", "ch": "ch08", "at": "ch08_6:Vor", "kind": "clip", "year": 2025, "src": "F30", "in": 60.5}`
- `s017_ch08` (`971.10-981.00`, dur=`9.90s`): `{"id": "s017_ch08", "ch": "ch08", "at": "ch08_6:Delfine", "kind": "clip", "year": 2025, "src": "F30", "in": 121.0}`

## Phiếu QC gốc (`qc-chapter_ch08_v1.md`)

Đã xem toàn bộ hình ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch08_20261219-004309/video.mp4), 1280×720, 30 fps, 122,77 s) và nghe toàn bộ tiếng ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch08_20261219-004309/audio.mp3), 122,75 s) của chương **ch08 – „Neun Monate“** (Chín tháng).

### Bảng lỗi chi tiết

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:14–00:18 (`s026`) | nặng | **Hình không khớp lời + rác tư liệu:** Quay thiết bị/thao tác trên ISS và Trái Đất mờ dần, không có tàu vận tải tiếp tế Mỹ/Nga nào khi lời nói *„Frachter aus den USA und aus Russland…“*. Đồng thời **logo NASA nguồn chồng trực tiếp lên logo R của kênh** ở góc phải trên. | Thay bằng tư liệu sạch watermark quay tàu Cargo Dragon/Cygnus (Mỹ) hoặc Progress (Nga) tiếp cận/ghép nối ISS giai đoạn 2024–2025. |
| 00:25–00:26 (`s027`) | nặng | **LỖI NẶNG v5.9 (rác tư liệu đè chủ thể):** Thẻ lower-third tiếng Anh của nguồn (`NICK HAGUE – NASA ASTRONAUT` kèm logo NASA) hiện lên đè phần thân dưới phi hành gia và chạm sát thanh dòng thời gian chương (`Okt. 2024`). | Chọn đoạn clip sạch trước khi thẻ nguồn hiện, hoặc đổi bản tư liệu không lower-third. |
| 00:44–00:52 (`s048`) | nặng | **Sai người, sai thời điểm:** Ảnh tĩnh một phi hành gia khác trong phòng thí nghiệm Columbus năm 2019 (không phải Wilmore hay Williams), trong khi lời khẳng định cụ thể *„Auch im europäischen Labor Columbus arbeiten die beiden“* và chưa khai `stand_in`. | Thay bằng ảnh/video Wilmore và Williams làm việc tại Columbus năm 2024–2025, hoặc chèn tư liệu trung tâm điều khiển Columbus tại Oberpfaffenhofen (DLR) khi lời nhắc tới. |
| 00:53–01:02 | nhẹ | **Nhịp cảnh hơi dài / trễ nhịp:** Cảnh tĩnh trong ISS kéo dài ~10 s; đoạn 00:58–01:02 lời đã nhắc *„Crew Dragon“* nhưng tới 01:03 mới cắt sang tàu. | Cắt sớm cảnh Crew Dragon (01:03) về khoảng 00:59–01:00 cho khớp từ khóa. |
| 01:08–01:09 | nhẹ | **Chuyển nhịp nhạc (`[RẼ]`):** Ngay trước đoạn chuyển sang phỏng vấn CNN (*„Knapp fünf Wochen vor der Landung“*), nhạc nền vẫn giữ nhịp nhẹ liên tục chứ chưa ngắt hẳn một khoảng lặng nhỏ. | Hạ/tắt nhạc ngắn (~0,5–1 s) ngay trước câu 01:09 rồi mới vào lại nhẹ hơn. |
| 01:12–01:15 (`s051`) | nặng | **Sai sự kiện, sai thời điểm:** Đúng Butch Wilmore nhưng là cảnh họp báo hậu sứ mệnh trên Trái Đất (31/03/2025, rèm xanh, micro để bàn, chai nước), trong khi lời kể cuộc phỏng vấn CNN *„knapp fünf Wochen vor der Landung“* (khi còn trên ISS). | Thay bằng đoạn Wilmore trả lời phỏng vấn từ ISS (đúng giai đoạn CNN tháng 2/2025), sạch watermark. |
| 01:16–01:17 (`s139`) | nặng | **Sai người, sai sự kiện:** Cảnh Hague và Gorbunov mặc đồ bay SpaceX ngồi trong khoang Crew Dragon lúc phóng Crew-9, trong khi lời đang thuật lại Wilmore trả lời phỏng vấn bác bỏ tin bị bỏ rơi. | Thay bằng tư liệu phỏng vấn gốc hoặc cảnh Wilmore/Williams sinh hoạt/làm việc trên ISS (đúng bối cảnh). |
| 01:18–01:20 (`s139_x1`) | nặng | **Sai sự kiện, không khớp lời:** Cảnh tên lửa Crew-9 rời bệ phóng trong lúc lời vẫn dẫn ý phỏng vấn; chưa khai `stand_in` và lặp cùng sự kiện phóng với cảnh mở đầu chương (00:00–00:07). | Tiếp tục đoạn phỏng vấn hoặc cảnh sinh hoạt trên ISS (nếu dùng minh họa lời dẫn phải khai `stand_in` đúng loại). |
| 01:21–01:22 (`s139_x2`) | nặng | **Sai thời điểm/sự kiện:** Cảnh 9 phi hành gia chào đón, rung chuông khi Starliner mới ghép trạm tháng 6/2024 (nguồn F01), dùng cho đoạn phỏng vấn tháng 2/2025 (*„und seien nicht gestrandet“*) mà chưa khai `stand_in` và không có nhãn thời điểm. | Thay bằng tư liệu Wilmore và Williams trên ISS đúng giai đoạn tháng 2/2025 (hoặc khai `stand_in` cho F01, không gắn nhãn riêng). |
| 01:23–01:28 (`s124`) | nặng | **Sai người / gây hiểu nhầm:** Quay cận cảnh một phóng viên mặc vest cầm micro đặt câu hỏi suốt 6 giây trong lúc lời đang dẫn phát biểu của phi hành gia (*„vorbereitet und entschlossen“*), dễ khiến người xem quy nhầm lời nói. | Cắt bỏ góc máy phóng viên; thay bằng cảnh Williams/Wilmore phát biểu (ví dụ nguồn F24 ngày 31/03/2025) hoặc cảnh trên ISS. |
| 01:38–01:44 (`s015_ch08`) | nhẹ | **Giữ hình quá lâu qua mốc sự kiện:** Khung chia đôi ảnh Crew-10 đến (16/03/2025) giữ nguyên ~11 s (01:34–01:44). Khi lời đã chuyển sang *„Zwei Tage später legt Freedom… ab“* (~01:38), hình vẫn chưa đổi sang cảnh tách trạm. | Giữ khung Crew-10 đến + thẻ 16/03 ở 01:34–01:38; cắt sang tư liệu NASA ghi cảnh Freedom tách ISS ngày 18/03/2025 ngay tại 01:38. |
| 01:45–02:02 | nặng | **Rác tư liệu đè logo kênh:** **Logo NASA nguồn chồng trực tiếp lên logo R của kênh** ở góc phải trên xuyên suốt cảnh khoang Freedom đáp biển (01:45–01:52) và cảnh flycam đàn cá heo + đoạn O-Ton `o08` (01:53–02:02). *(Lỗi phát sinh ngoài danh sách ảnh ghép chuyển sang.)* | Phóng cắt nhẹ (crop/zoom ~10–15% để đẩy logo NASA ra khỏi góc phải trên) hoặc thay bằng bản feed sạch không watermark. |
| 01:56–02:00 (`o08`) | nhẹ | **Chi tiết phụ đề O-Ton:** Nhãn ghi `Sprecher, NASA · 2025` (giống đực) trong khi giọng thực tế trên băng là giọng **nữ** (*„And splashdown, Crew-9 back on Earth!“*). Ngoài ra, ở 01:58–02:00 khoang tàu trôi xuống sát/sau hộp phụ đề. | Đổi nhãn thành `Sprecherin, NASA · 2025` (nếu không bắt buộc giữ nguyên quy ước `oton.yaml`); chấp nhận vị trí phụ đề chuẩn đáy hoặc dịch nhẹ khung hình lên khi crop logo NASA. |

### Kiểm tra các mục đạt
- **Tên chương & thanh dòng thời gian:** `Neun Monate` (00:00–00:02) đúng chuẩn (không chữ „KAPITEL“ hay số chương), đọc rõ. Thanh `Okt. 2024 ——— 18. März 2025` gọn, mảnh, chạy suốt từ 00:03.
- **Thẻ thông tin:** `30. Januar 2025 · Außeneinsatz US-EVA 92` (00:29) và `16. März 2025 · Ankunft Crew-10` (01:35) đúng chuẩn 1 dòng Mono, mang thông tin ngày/mã mới, đọc được, không va logo.
- **Luật cấm SVG (E011+):** Không phát hiện đồ họa vẽ bằng SVG hay vòng tròn/hộp phẳng.
- **Âm thanh & giọng đọc:** Nhạc nền cân bằng dưới giọng, tắt sạch khi vào tiếng gốc `o08` (01:55–02:01). Giọng Konrad đọc chuẩn, tự nhiên toàn bộ tên riêng, số, ngày và thuật ngữ khớp `lexicon_ok.md` và kịch bản (không đọc sai, nuốt chữ hay lặp chữ).

### Bảng điểm (thang 100)
- Hình khớp lời, đúng lúc: **10 / 25**
- Âm thanh (nhạc, SFX, tiếng gốc): **19 / 20**
- Chữ trên hình (tên chương, thẻ, nhãn, phụ đề): **10 / 15**
- Chuyển động, điểm cắt, không rác tư liệu: **7 / 15**
- Đúng thời đại, đúng vật: **6 / 15**
- Giọng đọc đúng: **10 / 10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 62; LỖI NẶNG: 9
