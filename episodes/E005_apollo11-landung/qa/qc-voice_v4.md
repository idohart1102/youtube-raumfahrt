Đã nghe trọn bộ 11 file chương ([ch00.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-voice_20261207-210905/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-voice_20261207-210905/ch10.mp3)) và đối chiếu kỹ toàn bộ danh sách nghi trong `qa/voice_check.md` cùng `qa/lexicon_ok.md`.

### 1. Xác minh các chỗ máy nghi nặng (`khác ‼`, `thiếu`) và tên riêng
- **5 chỗ `khác ‼`** đều là sai khác chính tả của Whisper, máy đọc **đúng**:
  - `ch04_12` (0,58 s): đọc rõ *„Zwölfhundertzwei. Olldrin…“* (khớp `lexicon_ok.md`).
  - `ch06_2` (6,86 s) & `ch06_4` (4,72 s): đọc rõ *„West Krehter“* (khớp `lexicon_ok.md`).
  - `ch06_6` (11,2 s): đọc rõ *„setzt er Iegel“* (nối âm tự nhiên *setzt er*, không bị đọc thành *der*).
  - `ch10_5` (10,44 s): đọc trơn *„sechsundzwanzigjährigen“* (khớp `lexicon_ok.md`).
- **3 chỗ `thiếu`** đều **không sót chữ**:
  - `ch07_4` (1,06 s): đọc rõ *„Nun hat Armstrong einen Platz gefunden.“* (khớp mục xử lý chủ ý trong `core/lexicon.yaml`, không còn mất chữ đầu).
  - `ch08_6` (1,86 s & 7,36 s): đọc rõ cả hai lần *„dreizehn Prozent“* (Whisper ghi ký hiệu `%`).
- **Tên riêng, số, ngày, giờ**: Toàn bộ tên riêng (*Steve Bales / Behls*, *Jack Garman / Garmen*, *Gene Kranz / Djihn Kranz*, *Charlie Duke / Djuk*, *Buzz Aldrin / Olldrin*, *Richard Koos / Kuhs*, *Eagle / Iegel*, *Houston / Hiuston*, *Lynn Dunseith / Linn Danssies*, *Margaret Hamilton*, *MIT*, *Richard Nixon*, *Ottumwa / Iowa*, *Same type*) đọc đúng chuẩn đã duyệt trong `qa/lexicon_ok.md` và nhất quán xuyên suốt tập. Ngày tháng, năm (*1969, 2001, 2016, 2026*), giờ (*20:17 Uhr*, *21:17 Uhr*), số đếm và đơn vị đọc chuẩn kiểu Đức.
- **Nhịp, âm sắc, ngữ điệu**: Âm sắc đều giữa các đoạn, không lạc giọng, không vỡ tiếng, không nuốt chữ hay sót câu. Ngữ điệu câu hỏi (*ch02_11, ch03_2, ch03_9, ch07_1, ch08_1, ch08_8, ch09_1*), liệt kê và câu chốt tự nhiên.

### 2. Bảng lỗi phát hiện (theo đoạn)

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch02_11 | 0,0 s | Nhẹ | Tiếng hít hơi nghe rõ ngay đầu đoạn (trước *„In Houston schaut Bales…“*) | Cắt bớt ~0,2 s đầu đoạn khi trộn âm (hoặc tạo lại đoạn nếu lộ trên nền nhạc) |
| ch05_4 | 0,0 s và ~7,3 s | Nhẹ | Hai tiếng hít hơi hơi gắt, to hơn mặt bằng chung (trước *„Also bleibt es beim Go.“* và *„Ihr seid Go für die Landung.“*) | Giảm/cắt dịu hai nhịp hít hơi khi trộn âm, hoặc tạo lại đoạn `ch05_4` |
| ch06_6 | 0,0 s và ~3,7 s | Nhẹ | Tiếng hít hơi nghe rõ trước *„Kurz darauf…“* và *„Armstrong sieht ihn…“* | Cắt dịu đầu đoạn / giảm tiếng hít khi trộn âm (nhẹ, không chặn) |
| ch08_7 | 0,0 s | Nhẹ | Tiếng hít hơi hơi gắt ngay đầu đoạn (trước *„Das Bitterste daran:“*) | Cắt bớt ~0,2 s đầu đoạn khi trộn âm (hoặc tạo lại đoạn nếu cần) |
| ch10_4 | 0,0 s | Nhẹ | Tiếng hít hơi nghe rõ ngay đầu đoạn (trước *„Steve Bales bleibt…“*) | Cắt bớt ~0,2 s đầu đoạn khi trộn âm |

*(Các mốc `tiếng thở/âm rác` khác trong `qa/voice_check.md` như `ch00_1`, `ch01_1`, `ch02_1`, `ch03_1`, `ch10_1` đều là nhịp lấy hơi rất nhẹ, tự nhiên, không gây khó chịu.)*

### 3. Chấm điểm chi tiết (`docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **40/40**
- Không nuốt chữ, lặp chữ, sót câu: **25/25**
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **17/20** (trừ 3 điểm cho vài nhịp hít hơi rõ/hơi gắt ở đầu đoạn và trong `ch05_4`)
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **15/15**

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
