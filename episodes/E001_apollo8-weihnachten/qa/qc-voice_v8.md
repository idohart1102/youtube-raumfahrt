Đã nghe trực tiếp toàn bộ 10 file giọng (`ch00.mp3` đến `ch09.mp3`, đủ 47 đoạn từ `ch00_1` đến `ch09_5`) và kiểm tra kỹ từng mốc trong **Danh sách nghi** của `qa/voice_check.md` cũng như đoạn vừa tạo lại (`ch03_3`).

### 1. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| `ch06_4` | ~29,8s; ~35,2s; ~40,5s; ~45,3s | Nhẹ | Bốn nhịp hít hơi giữa các câu ở nửa sau đoạn (đoạn dài 47,2s) nghe lộ rõ hơn mặt bằng chung các đoạn còn lại, tuy chưa đến mức thở gắt. | Không bắt buộc tạo lại vì nhạc nền có thể che tốt; nếu muốn mượt tuyệt đối khi dựng thì giảm nhẹ âm lượng ở các khe lấy hơi khi trộn âm, hoặc tạo lại đoạn `ch06_4`. |

*(Không phát hiện lỗi nặng ở bất kỳ đoạn nào trong 47 đoạn.)*

### 2. Kiểm tra riêng đoạn vừa sửa và Danh sách nghi (`qa/voice_check.md`)
- **Đoạn vừa tạo lại `ch03_3`**: Mở đầu *"Um 7 Uhr 51 Ortszeit hebt Apollo 8 ab"* (Lúc 7 giờ 51 giờ địa phương, Apollo 8 cất cánh) đọc rõ *"Um sieben Uhr einundfünfzig"*, sạch hoàn toàn âm rác đầu đoạn; *"in Houston"* và *"Michael Collins"* đọc chuẩn, liền mạch.
- **Nhất quán tên riêng & từ điển phát âm (`core/lexicon.yaml`)**:
  - **Houston** (15 lần xuất hiện, gồm cả cụm *"Houstoner Zeit"* → *"Ortszeit Hiuston"* ở `ch04_3`, `ch06_4`, `ch08_5`): đều đọc nhất quán *"Hiuston"* có âm H nhẹ tự nhiên, không còn hiện tượng nuốt H (*"Justen"*).
  - **Tên người**: *Borman* (*"Bormen"*, kể cả *Bormans* ở `ch02_2`), *Lovell* (*"Lavel"*), *Anders* (*"Änders"*), *George Low* (*"Dschordsch Loh"*), *McDivitt* (*"Mäk-Diwitt"*), *Michael Collins* (*"Maikel Kollins"*), *Joe Laitin* (*"Leyton"* nhất quán 2 lần ở `ch06_4`), *Deke Slayton* (*"Diek Sleyton"*), *Margaret Hamilton* (*"Margret Hämilton"* nhất quán ở `ch08_3` và `ch08_4`), *Lauren* (*"Loren"* nhất quán 2 lần ở `ch08_3`) đều đọc tự nhiên, nhất quán.
  - **Tên kỹ thuật, viết tắt, số, ngày giờ**: *LM-3*, *LTA-B*, *Saturn V*, *TLI*, *MIT*, *USS Yorktown*, *TIME*, *Sond 5*, *Genesis*, *Transearth Injection*, *Programm 01*, *KI-Illustrationen*, *US-Nationalarchiv/Luftwaffe/Marine*, *9 Uhr 51* (giờ 9:51 — Whisper gộp thành `9.51` nhưng giọng đọc chuẩn *"neun Uhr einundfünfzig"*), các năm 1926–2026 và số liệu đều đọc chuẩn kiểu Đức.
- **Các mục còn lại trong Danh sách nghi**: toàn bộ 36 mục đều là khác biệt chính tả/ngắt dấu gạch nối/đồng âm của Whisper (*hundert/100*, *Rat/Rad* — lời khuyên/bánh xe, *Bordtonband/Bohrtonband* — băng ghi âm trên tàu, *herumlenkt*, *schiefgeht*, *so weit*), thực tế âm thanh đọc chính xác, không nuốt chữ, không sót câu, không lặp từ, ngữ điệu câu hỏi (kể cả câu hỏi lựa chọn ở `ch04_2`) và câu chốt đều tự nhiên.

### 3. Bảng điểm (theo `docs/qc-checklist.md` mục Giọng)
| Mục | Điểm | Ghi chú |
|---|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 40/40 | Đúng kiểu Đức và nhất quán toàn tập. |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 | Đủ chữ, tròn vành, khớp kịch bản. |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 18/20 | Âm sắc đồng đều; trừ nhẹ 2 điểm do vài nhịp hít hơi hơi lộ ở nửa sau `ch06_4`. |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 15/15 | Tự nhiên, đúng sắc thái phim tài liệu. |

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
