Đã nghe trực tiếp toàn bộ 11 file âm thanh từ `ch00.mp3` đến `ch10.mp3` (60 đoạn) và đối chiếu từng điểm trong danh sách nghi của `qa/voice_check.md`, kịch bản `script.de.md` và danh sách đã duyệt `qa/lexicon_ok.md`.

### 1. Chấm điểm theo mục (`docs/qc-checklist.md`)
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán:** **22/40** (đọc sai số `3011` → `3010` ở `ch10_1`; `ISS` đọc lệch giữa tiếng Anh `"Ai-Es-Es"` và tiếng Đức `"I-Es-Es"`; `Houston` nuốt âm H thành `"Justen"` ở 2/8 lần; từ ghép `ESA-` đọc `"Esa-"` thay vì `"E-S-A"`. Các tên khó khác trong `lexicon_ok.md`, ngày, giờ, năm đều đọc chuẩn).
- **Không nuốt chữ, lặp chữ, sót câu:** **15/25** (`ch06_1` mất hẳn cụm cuối `"sondern das Ende."`; `ch06_4` đọc danh từ tiếng Đức `"Luke"` thành tên tiếng Anh `"Luk"`, nuốt âm tiết `-e`).
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng:** **19/20** (âm sắc Konrad ổn định xuyên suốt, không lạc giọng, không vỡ tiếng; các mốc máy nghi tiếng thở trong `voice_check.md` đều là nhịp thở nhẹ tự nhiên, riêng `ch06_2` có vài nhịp hít hơi hơi rõ nhưng không gắt).
- **Ngữ điệu (câu hỏi, câu chốt, liệt kê):** **15/15** (ngữ điệu câu hỏi, ngắt nghỉ kịch tính và câu chốt rất tự nhiên).

### 2. Bảng lỗi theo đoạn
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch00_1 | 6,5 | Nặng | Đọc `ISS` theo tiếng Anh `"Ai-Es-Es"`, lệch rõ với cách đọc tiếng Đức `"I-Es-Es"` ở `ch04_5` và `"Ih-Äss-Äss-Programms"` ở `ch09_1` | thêm vào lexicon: `"ISS"` → `"Ih-Äss-Äss"` rồi tạo lại đoạn `ch00_1` |
| ch00_3 | 2,5 | Nặng | Đọc `ISS` theo tiếng Anh `"Ai-Es-Es"`, lệch rõ với `ch04_5` và `ch09_1` | dùng mục lexicon `"ISS"` → `"Ih-Äss-Äss"` rồi tạo lại đoạn `ch00_3` |
| ch02_1 | 16,5 | Nặng | Đọc `Houston` mất âm H thành `"Justen"`, lệch với cách đọc đã duyệt `"Hiuston"` (đọc đúng ở `ch02_3`, `ch03_8`, `ch04_4`, `ch05_5`, `ch06_4`, `ch10_1`) | tạo lại đoạn `ch02_1` (kiểm tra rõ âm H của `"Hiuston"`) |
| ch02_3 | 8,7 | Nhẹ | Từ ghép `ESA-Ausbildung` đọc liền `"Esa-Ausbildung"`, chưa đồng nhất với `"E-S-A"` đánh vần khi đứng riêng (`ch02_1`, `ch05_1`, `ch10_1`) | thêm vào lexicon: `"ESA-Ausbildung"` → `"E-Es-A-Ausbildung"` rồi tạo lại đoạn `ch02_3` |
| ch02_4 | 7,0 | Nặng | Đọc `ISS` theo tiếng Anh `"Ai-Es-Es"`, lệch rõ với `ch04_5` và `ch09_1` | dùng mục lexicon `"ISS"` → `"Ih-Äss-Äss"` rồi tạo lại đoạn `ch02_4` |
| ch03_6 | 22,0 | Nặng | Đọc `Houston` đầu câu mất âm H thành `"Justen"`, lệch với cách đọc đã duyệt `"Hiuston"` | tạo lại đoạn `ch03_6` (kiểm tra rõ âm H của `"Hiuston"`) |
| ch06_1 | 14,7 | Nặng | Đọc sót hẳn cụm cuối câu `"sondern das Ende."` (âm thanh kết thúc ngay sau `"Vorher wäre es kein Rettungsmanöver."`) | tạo lại đoạn `ch06_1` |
| ch06_4 | 8,5 | Nặng | Đọc danh từ tiếng Đức `"Luke"` (trong `"die innere Luke"`) thành tên tiếng Anh `"Luk"` (nuốt âm tiết `-e`, lệch với `"Außenluke"` đọc đúng ở `ch06_1`) | thêm vào lexicon: `"innere Luke"` → `"innere Luhke"` rồi tạo lại đoạn `ch06_4` |
| ch09_7 | 22,4 | Nhẹ | Từ ghép `ESA-Astronaut` đọc liền `"Esa-Astronaut"`, chưa đồng nhất với `"E-S-A"` đứng riêng | thêm vào lexicon: `"ESA-Astronaut"` → `"E-Es-A-Astronaut"` rồi tạo lại đoạn `ch09_7` |
| ch10_1 | 22,9 | Nặng | Đọc sai số `3011` thành `"dreitausendzehn"` (**3010**), sai sự thật và lệch hẳn với `"dreißig elf"` ở `ch02_7`, `ch07_3` | thêm vào lexicon: `"3011"` → `"dreißig elf"` rồi tạo lại đoạn `ch10_1` |
| ch10_2 | 7,8 | Nhẹ | Từ ghép `ESA-Mission` đọc liền `"Esa-Mission"`, chưa đồng nhất với `"E-S-A"` đứng riêng | thêm vào lexicon: `"ESA-Mission"` → `"E-Es-A-Mission"` rồi tạo lại đoạn `ch10_2` |
| ch10_5 | 13,3 | Nặng | Đọc `ISS` theo tiếng Anh `"Ai-Es-Es"`, lệch rõ với `ch04_5` và `ch09_1` | dùng mục lexicon `"ISS"` → `"Ih-Äss-Äss"` rồi tạo lại đoạn `ch10_5` |

### 3. Xác nhận các điểm nghi nặng khác của máy (đều ĐÚNG, không phải lỗi)
- `ch03_5` (7,14 s, `13:00`): đọc đúng `"Um dreizehn Uhr"` (Whisper chỉ ghi tắt `"13"`).
- `ch07_4` (9,18 s, `EVA-22`): đọc đúng `"E-Vau-A zweiundzwanzig"`, khớp `lexicon_ok.md`.
- `ch10_5` (24,9 s, `AMS-02`): đọc đúng `"A-Em-Es Null-Zwei"`, khớp `lexicon_ok.md`.
- Các tên khác trong danh sách nghi (`Paternò`, `Köln-Porz`, `Hervé Stevenin`, `Sojus TMA-09M`, `David Korth`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `Fan-Pump-Separator`, `FPS`, `ISS-Programms`, `Reid Wiseman`, `Tim Kopra`, `Tim Peake`) đều đọc đúng theo `lexicon_ok.md`.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 9
