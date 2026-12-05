Đã nghe toàn bộ 10 file chương (`ch00.mp3`–`ch09.mp3`, đủ 47 đoạn) và đối chiếu kỹ toàn bộ danh sách nghi trong `qa/voice_check.md` với `script.de.md` và `core/lexicon.yaml`.

### Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---:|---|---|---|
| ch06_4 | ~22,3 s | Nặng | Tên riêng **Laitin** đọc không nhất quán giữa hai lần liền kề: lần 1 (~21,4 s, *"Joe Laitin"*) đọc chuẩn kiểu Anh là `"Leyt'n"` (`/ˈleɪtən/`), nhưng ngay câu kế tiếp (~22,3 s, *"Laitin sucht..."* — Laitin tìm kiếm...) lại đọc kéo dài âm cuối thành `"Ley-tiin"` (`/ˈleɪtiːn/`). | Thêm/sửa trong lexicon: `"Laitin" → "Leyton"` (tương tự `Slayton: Sleyton` đang đọc rất chuẩn ở `ch08_1`), sau đó tạo lại đoạn `ch06_4`. |
| ch08_3 | ~19,5–20,5 s | Nặng | Vỡ âm / khựng tiếng tổng hợp (glitch) nghe rõ ngay trên từ **"Flug"** (*chuyến bay*) trong câu *"Lauren spielt am Simulator und ruft mitten im simulierten Flug Programm 01 auf"* (Lauren chơi ở máy mô phỏng và gọi Chương trình 01 giữa chuyến bay mô phỏng), nghe bị ngắt thành `"Flu-ug"`. | Tạo lại đoạn `ch08_3`. |
| ch04_2 | ~8,0–10,0 s | Nhẹ | Ngữ điệu câu hỏi Có/Không *"Ist der Kommandant krank genug, um umzukehren?"* (Chỉ huy có ốm đủ nặng để quay về không?) bị tụt/phẳng ở cuối từ `"umzukehren"`, nghe hơi giống câu kể (trong khi câu hỏi ngay sau *"Ein Magen-Darm-Virus?"* — virus đường ruột? — lên giọng rõ). | Không bắt buộc; có thể tạo lại đoạn `ch04_2` nếu muốn ngữ điệu câu hỏi sắc nét hơn. |

### Kết quả kiểm tra danh sách nghi của máy (`qa/voice_check.md`) và các mục còn lại
- **6 mốc nghi nặng của máy đều là báo giả (audio đọc đúng)**:
  - `ch03_3` (`0,34 s`, `1,7 s`): đọc đúng hoàn toàn *"Um sieben Uhr einundfünfzig Ortszeit"* (lúc 7 giờ 51 giờ địa phương); Whisper tự gộp thành `7.51`.
  - `ch08_5` (`9,2 s`, `10,64 s`): đọc đúng hoàn toàn *"Um neun Uhr einundfünfzig Ortszeit Houston"* (lúc 9 giờ 51 giờ địa phương Houston); Whisper tự gộp `9.51` và lexicon đã thay `"Houstoner Zeit"` bằng `"Ortszeit Houston"`.
  - `ch04_3` (`7,96 s`) và `ch06_4` (`0,66 s`): đọc cụm `"Ortszeit Houston"` (giờ địa phương Houston) trôi chảy, tự nhiên, hết lỗi `"Justoner"` cũ.
- **Tên riêng, viết tắt, số, năm, ngày, giờ khác**: Đều đọc đúng kiểu Đức và nhất quán xuyên suốt (`Borman`/`Bormans`, `Lovell`, `Anders`, `George Low`, `McDivitt`, `Michael Collins`, `Deke Slayton`, `Margaret Hamilton`, `Lauren`, `LM-3`, `LTA-B`, `Saturn V`, `TLI`, `MIT`, `USS Yorktown`, `TIME`, `Genesis`, `Transearth Injection`, `Earthrise`, `Mount Marilyn`, `Programm 01`, `Sond 5`, `KI-Illustrationen`, `US-Nationalarchiv`, `Bordtonband`, `Rat`…). Lưu ý nhỏ: từ `"Houston"` phần lớn đọc âm H mềm/lược kiểu Đức phổ biến (`/ˈjuːstən/`), riêng ở `ch05_4` và `ch08_4` nghe rõ âm H hơn (`/ˈhjuːstən/`), cả hai đều tự nhiên trong tiếng Đức nên không tính lỗi.
- **Độ đủ câu và âm sắc**: Đủ 100% câu chữ ở cả 47 đoạn, không sót câu, không lặp chữ, không nuốt chữ, không có tiếng thở gắt hay lạc giọng.

### Chấm điểm theo `docs/qc-checklist.md`
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **34/40** (trừ 6 điểm lỗi `Laitin` đọc 2 kiểu liền nhau ở `ch06_4`).
- Không nuốt chữ, lặp chữ, sót câu: **25/25**.
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **15/20** (trừ 5 điểm lỗi vỡ tiếng từ `"Flug"` ở `ch08_3`).
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **14/15** (trừ 1 điểm nhẹ câu hỏi ở `ch04_2`).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 88; LỖI NẶNG: 2
