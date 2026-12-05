Đã nghe trực tiếp toàn bộ 10 file chương (`ch00.mp3` – `ch09.mp3`, đủ 47 đoạn từ `ch00_1` đến `ch09_5`) và kiểm tra kỹ toàn bộ 38 mục trong danh sách nghi của `qa/voice_check.md`, bao gồm hai đoạn vừa tạo lại (`ch07_2`, `ch08_3`).

### 1. Xác minh danh sách nghi của máy (`qa/voice_check.md`)
- **6 chỗ máy báo nghi nặng (`ch03_3`, `ch04_3`, `ch06_4`, `ch08_5`) đều là báo nhầm của Whisper, giọng đọc thực tế đúng:**
  - `ch03_3` (0,34 s & 1,7 s): đọc rõ ràng *"Um sieben Uhr einundfünfzig Ortszeit"* (lúc 7 giờ 51 phút giờ địa phương), không sót số; Whisper tự gộp thành `7.51`.
  - `ch08_5` (9,2 s & 10,64 s): đọc rõ ràng *"Um neun Uhr einundfünfzig Ortszeit Houston"* (lúc 9 giờ 51 phút giờ địa phương Houston), không sót số.
  - `ch04_3` (7,96 s) & `ch06_4` (0,6 s): đã áp từ điển thành *"Ortszeit Houston"* (giờ địa phương Houston), đọc tròn vành, tự nhiên.
- **Hai đoạn mới tạo (`ch07_2`, `ch08_3`):**
  - `ch07_2`: đọc sạch, đủ câu, đúng ngữ điệu câu hỏi *"Was, wenn es nicht zündet?"* (Điều gì xảy ra nếu nó không đánh lửa?).
  - `ch08_3`: đọc sạch hoàn toàn; chỗ nối *"mitten im simulierten Flug, Programm Null Eins auf"* (giữa chuyến bay mô phỏng gọi Chương trình 01) không còn vỡ tiếng; tên *"Margaret Hamilton"* ("Margret Hämilton") và *"Lauren"* ("Loren") đọc đúng và nhất quán.
- **Các mục còn lại trong danh sách nghi** (`KI-Illustrationen`, `US-Nationalarchiv`, `hundert`, `George Low`, `Apollo-Raumschiffe`, `US-Luftwaffe`, `US-Marine`, `Gemini-Kapsel`, `Anders`, `McDivitt`, `Borman`, `herumlenkt`, `Magen-Darm-Virus`, `so weit`, `Rat`, `Bordtonband`, `Laitin`, `Transearth`, `schiefgeht`): tất cả đều đọc đúng, rõ, nhất quán giữa các chương; sai khác chỉ do Whisper tách gạch nối hoặc viết lệch chính tả tên tiếng Anh.
- **Tên riêng, viết tắt, số, năm, ngày, giờ toàn tập:** `LM-3` (El-Em-Drei), `LTA-B` (El-Te-A-Be), `TLI` (Te-El-I), `MIT` (Em-I-Te), `USS Yorktown`, `Saturn V` (Saturn Fünf), `Sond 5`, `Deke Slayton`, `Michael Collins`, `Joe Laitin`, `Genesis` (Gehnesis), `TIME` (Taim), `Mount Marilyn`, `Earthrise` và toàn bộ mốc năm/ngày/số liệu đọc chuẩn kiểu Đức, không nuốt chữ, không lặp chữ, không sót câu.

### 2. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch04_2 | 8,0–9,8 s | Nhẹ | Câu hỏi có/không *"Ist der Kommandant krank genug, um umzukehren?"* (Chỉ huy có ốm đến mức phải quay về không?) hạ giọng cuối câu giống câu trần thuật, hơi thiếu độ lên giọng đặc trưng của câu hỏi có/không tiếng Đức. | Chấp nhận được; nếu muốn trau chuốt ở vòng sau có thể tạo lại đoạn `ch04_2`. |
| ch02_4 | 0,0–0,3 s | Nhẹ | Có tiếng hít hơi nghe khá rõ ngay đầu đoạn trước câu *"Am Morgen des 21. Dezember..."* (Vào sáng ngày 21 tháng 12...). | Cắt gọn ~0,2 s đầu file khi trộn âm (không cần tạo lại đoạn). |
| ch01_3 | 0,0–0,3 s | Nhẹ | Có tiếng hít hơi nhẹ ngay đầu đoạn trước *"Am 9. August 1968..."* (Ngày 9 tháng 8 năm 1968...). | Cắt gọn ~0,15 s đầu file khi trộn âm (không cần tạo lại đoạn). |
| ch09_3 | 0,0–0,3 s | Nhẹ | Có tiếng hít hơi nhẹ ngay đầu đoạn trước *"Und das Foto vom Erdaufgang..."* (Và bức ảnh Trái Đất mọc...). | Cắt gọn ~0,15 s đầu file khi trộn âm (không cần tạo lại đoạn). |
| Toàn tập (`ch00_1`, `ch01_3`, `ch03_3`, `ch04_2`, `ch04_3`, `ch05_1`, `ch05_3`, `ch06_4`, `ch07_1`, `ch07_3`, `ch08_5`, `ch09_5` so với `ch05_4`, `ch08_4`) | Nhiều mốc | Nhẹ | Từ *"Houston"* phần lớn đọc âm H rất nhẹ/lược H kiểu `/ˈjuːstən/` (chấp nhận được trong tiếng Đức thông dụng), riêng `ch05_4` (7,5 s) và `ch08_4` (7,5 s) có âm H rõ hơn `/ˈhjuːstən/`. Không gây hiểu nhầm nhưng hơi thiếu đồng nhất nhẹ. | Giữ nguyên (không thêm vào lexicon vì cách viết ép âm H trước đó từng gây lỗi đánh vần). |

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán (40 điểm):** 38/40 *(trừ 2 điểm biến thể âm H rất nhẹ ở từ "Houston")*
- **Không nuốt chữ, lặp chữ, sót câu (25 điểm):** 25/25
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng (20 điểm):** 18/20 *(trừ 2 điểm tiếng hít hơi nhẹ ở đầu vài đoạn `ch02_4`, `ch01_3`, `ch09_3`)*
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê (15 điểm):** 13/15 *(trừ 2 điểm ngữ điệu câu hỏi ở `ch04_2`)*

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
