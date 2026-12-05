### Báo cáo kiểm duyệt giọng (`qc-voice`) — Tập E001

Đã nghe trọn bộ 10 file (`ch00.mp3` đến `ch09.mp3`, đủ 47 đoạn) và đối chiếu toàn bộ danh sách nghi trong `qa/voice_check.md` với `script.de.md` và `core/lexicon.yaml`.

#### 1. Bảng lỗi phát hiện
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch03_3 | 0,0 s | Nặng | Đọc sai / dính âm rác đầu đoạn: *"Um 7 Uhr 51"* nghe thành **"Som 7 Uhr 51"** (có âm *s/z* lạ ghép trước *"Um"*). | Tạo lại đoạn `ch03_3` |
| ch06_4 | ~31,0 s; ~40,0 s | Nhẹ | Tiếng hít hơi hơi rõ và khô trước câu *"Der Text kommt..."* và *"Schätzungen zufolge..."*. | Không bắt buộc; có thể tạo lại đoạn `ch06_4` hoặc dọn nhẹ khi trộn âm |
| ch06_5 | ~12,0 s | Nhẹ | Ngữ điệu câu hỏi *"Kommen die drei wieder nach Hause?"* hạ giọng cuối câu, nghe giống câu trần thuật hơn là câu hỏi nghi vấn. | Không bắt buộc (kiểu câu hỏi tu từ trầm); nếu muốn lên giọng hỏi rõ thì tạo lại đoạn `ch06_5` |

#### 2. Xác minh danh sách nghi của máy (`qa/voice_check.md`)
- **Chỗ nghi nặng có lỗi thật (1/6):**
  - `ch03_3` (0,0 s): đúng lỗi nặng (*"Um"* thành *"Som"*).
- **Các chỗ nghi nặng đã nghe kỹ và ĐẠT (5/6):**
  - `ch03_3` (2,0 s): *"7 Uhr 51 Ortszeit"* đọc đủ và chuẩn (*"sieben Uhr einundfünfzig Ortszeit"*), Whisper chỉ gộp vào `7.51`.
  - `ch04_3` (7,94 s), `ch06_4` (0,72 s), `ch08_5` (9,18 s & 10,76 s): đọc chuẩn *"Ortszeit Houston"* đúng theo `lexicon.yaml` (`Houstoner Zeit` → `Ortszeit Hiuston`), giờ *"9 Uhr 51"* đọc chuẩn.
- **Các chỗ nghi nhẹ còn lại:** Toàn bộ tên riêng (*Houston, Borman, Anders, Lovell, George Low, McDivitt, Michael Collins, Deke Slayton, Joe Laitin, Margaret Hamilton, Lauren, Mount Marilyn, USS Yorktown*), từ viết tắt (*LM-3, LTA-B, TLI, MIT, TIME, KI-Illustrationen, US-*), từ ghép (*Bordtonband, Transearth, herumlenkt, Magen-Darm-Virus, schiefgeht*), và *Rat* đều đọc rõ, chuẩn kiểu Đức và nhất quán xuyên suốt toàn tập (bao gồm cả chữ *"Houston"* ở tất cả các đoạn cũ lẫn 9 đoạn mới tạo).

#### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán:** 40/40
- **Không nuốt chữ, lặp chữ, sót câu:** 17/25 *(trừ 8 điểm do lỗi nặng ở `ch03_3` giây 0,0)*
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng:** 19/20 *(trừ 1 điểm tiếng hít hơi nhẹ ở `ch06_4`)*
- **Ngữ điệu (câu hỏi, câu chốt, liệt kê):** 14/15 *(trừ 1 điểm ngữ điệu câu hỏi đi xuống ở `ch06_5`)*

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 90; LỖI NẶNG: 1
