Đã nghe trực tiếp toàn bộ 11 file âm thanh (`ch00.mp3` đến `ch10.mp3`, tổng cộng 60 đoạn) và kiểm tra kỹ từng mốc trong danh sách nghi của `qa/voice_check.md` cùng bảng tên đã duyệt `qa/lexicon_ok.md`.

### Bảng lỗi

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch00_1 | 7,2 | Nặng | Từ viết tắt "ISS" (Trạm vũ trụ quốc tế) đọc lệch thành kiểu Anh-Đức lai **"I-Ace-S"** (/iː eɪs ɛs/), khác hẳn cách đã duyệt ("Ih-Äss-Äss") và không nhất quán với 5 lần còn lại trong tập (`ch00_3`, `ch02_4`, `ch04_5`, `ch09_1`, `ch10_5` đều đọc chuẩn "I-Ess-Ess"). Nằm ngay giây thứ 7 của đoạn mở đầu. | Tạo lại đoạn `ch00_1` (với mục `ISS: Ih-Äss-Äss` hiện có đã đọc đúng ở 5 đoạn kia; nếu tạo lại vẫn bị trượt âm "Ace" thì đổi trong lexicon: `"ISS" → "I-Ess-Ess"` rồi thử lại). |
| ch08_1 | 9,0 | Nặng | Từ viết tắt "FPS" (Fan-Pump-Separator — bộ tách bơm quạt) bị đánh vần thành 5 chữ cái **"E-F-P-E-S"** (/eː ɛf peː eː ɛs/) thay vì 3 chữ cái "Ef-Pe-Es", do `Ef` và `Es` trong lexicon bị máy tách đọc từng chữ cái `E-F`, `E-S`. | Sửa trong lexicon: `"FPS" → "F-P-S"` (hoặc `"Eff-Peh-Ess"`, nghe thử trước để chắc chắn đọc đúng 3 âm tiết tiếng Đức) rồi tạo lại đoạn `ch08_1`. |
| ch10_1 | 29,1 | Nặng | Từ viết tắt "FPS" ở cuối đoạn lặp lại đúng lỗi của `ch08_1`: bị đánh vần thành 5 chữ cái **"E-F-P-E-S"**. | Sửa trong lexicon: `"FPS" → "F-P-S"` (hoặc `"Eff-Peh-Ess"`) rồi tạo lại đoạn `ch10_1`. |

### Kiểm tra các mục nghi còn lại trong `qa/voice_check.md`
- **Các tên riêng / viết tắt nghi khác đều ĐẠT** (Whisper chỉ chép khác chính tả hoặc tách dấu gạch nối):
  - `ch02_3` (6,62 s): `Hervé Stevenin` đọc đúng `"Erweh Stewenäng"` theo `qa/lexicon_ok.md`; `ESA-Ausbildung` (8,66 s) đọc rõ `"E-S-A-Ausbildung"`.
  - `ch03_5` (7,14 s): `13:00 Uhr` đọc chuẩn tiếng Đức `"Um dreizehn Uhr"`.
  - `ch07_4` (9,18 s): `EVA-22` đọc rõ `"E-Vau-A zweiundzwanzig"`.
  - `ch09_7` (20,06 s): `ESA-Astronaut` đọc rõ `"E-S-A-Astronaut"`.
  - `ch10_1` (5,56 s; 10,54 s; 22,08 s): `Tim Kopra` / `Kopras` đọc rõ, đúng âm `K`/`p`.
  - `ch10_5` (24,64 s): `AMS-02` đọc rõ `"A-Em-Es Null-Zwei"`.
  - Các tên `Paternò`, `Köln-Porz`, `Sojus TMA-09M`, `David Korth`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `Fan-Pump-Separator`, `ISS-Programms`, `Reid Wiseman`, `Raja Chari`, `ESA-Mission` đều đọc đúng và nhất quán.
- **Đoạn vừa tạo lại `ch06_1`**: đọc mượt, đầy đủ chữ, câu cuối (`"...sondern das Ende"`) kết trọn vẹn, không còn bị cắt đuôi.
- **Các mốc báo tiếng thở / âm rác trong khoảng lặng**: toàn bộ đều là nhịp lấy hơi nhẹ tự nhiên giữa câu, không có tiếng thở gắt, rè hay âm rác.

### Bảng điểm chi tiết
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 25/40 (3 lỗi nặng ở 2 từ viết tắt `ISS` và `FPS`).
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25.
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 20/20.
- **Ngữ điệu (câu hỏi, câu chốt, liệt kê)**: 15/15.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 85; LỖI NẶNG: 3
