Đã nghe toàn bộ 10 file âm thanh (`ch00.mp3` đến `ch09.mp3`, tổng cộng 47 đoạn) và đối chiếu trực tiếp toàn bộ 33 mục trong danh sách nghi của `qa/voice_check.md` cùng đoạn vừa tạo lại `ch08_3`.

### 1. Bảng lỗi phát hiện (theo đoạn)

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| `ch06_4` | 29,0 – 43,0 s | Nhẹ | Có vài nhịp lấy hơi hơi rõ giữa các câu cuối của đoạn dài (nhất là khoảng 37–38 s trước cụm *"Schätzungen zufolge"* – theo ước tính), chưa tới mức thở gắt. | Không bắt buộc tạo lại; có thể cắt nhẹ hoặc giảm âm tiếng lấy hơi lúc trộn âm (hoặc tạo lại đoạn nếu muốn sạch hơn). |
| `ch06_5` | 11,5 – 13,5 s | Nhẹ | Ngữ điệu câu hỏi đóng *"Kommen die drei wieder nach Hause?"* (Ba người họ có trở về nhà được không?) kết hơi phẳng/hạ giọng thay vì lên giọng rõ ở cuối câu. | Không bắt buộc tạo lại vì ngữ cảnh câu trước (*"die eine Frage"* – câu hỏi duy nhất) vẫn rõ ý hỏi; chỉ tạo lại đoạn nếu muốn nhấn cao trào hơn. |

### 2. Kết quả rà soát danh sách nghi (`qa/voice_check.md`) và các hạng mục trọng tâm
- **Danh sách nghi của Whisper (33/33 mục đều đạt):**
  - Toàn bộ 4 mục nghi nặng (`ch04_3`, `ch06_4`, `ch08_5`) đều đọc chuẩn theo từ điển phát âm (`Ortszeit Hiuston` – giờ địa phương Houston; `Um neun Uhr einundfünfzig Ortszeit Hiuston` – lúc 9 giờ 51 giờ địa phương Houston).
  - Các tên riêng và thuật ngữ Whisper ghi lệch chính tả đều đọc chuẩn và nhất quán trên toàn tập: *Borman* (`Bormen`), *Anders* (`Änders`), *Lovell*, *George Low* (`Dschordsch Loh`), *McDivitt* (`Mäk-Diwitt`), *Laitin* (`Leyton`), *Deke Slayton* (`Diek Sleyton`), *Margaret Hamilton* (`Margret Hämilton`), *Transearth* (`Trans-Erth`), *Houston* (`Hiuston`, đều có âm H nhẹ trên cả 15 lần xuất hiện, không còn lỗi mất âm H).
  - Các cụm nối/ghép (*KI-Illustrationen* – hình minh họa AI, *US-Nationalarchiv* – Cục Lưu trữ Quốc gia Mỹ, *Apollo-Raumschiffe* – tàu vũ trụ Apollo, *US-Luftwaffe* – Không quân Mỹ, *US-Marine* – Hải quân Mỹ, *Gemini-Kapsel* – khoang tàu Gemini, *herumlenkt* – bẻ hướng vòng quanh, *Magen-Darm-Virus* – vi-rút đường tiêu hóa, *so weit* – đến lúc, *schiefgeht* – xảy ra trục trặc) đều đọc liền mạch, không vấp.
  - Hai từ dễ nghe nhầm của Whisper: *"Rat"* (lời khuyên) ở `ch05_2` (3,96 s) và *"Bordtonband"* (băng ghi âm trên tàu) ở `ch06_2` (6,32 s) đều phát âm đúng chuẩn tiếng Đức.
- **Đoạn vừa tạo lại (`ch08_3`):** Đọc rõ, mượt, âm sắc khớp liền mạch với `ch08_2` và `ch08_4`. Chữ viết tắt *MIT* đọc chuẩn kiểu Mỹ (`Em-Ai-Ti`) và nhất quán với `ch08_4`; *Programm 01* (chương trình 01) đọc chuẩn *"Programm Null Eins"* nhất quán với `ch08_2`.
- **Viết tắt, số, ngày, giờ:** Đều đọc đúng chuẩn tiếng Đức (*LM-3* → `El-Em-Drei`, *LTA-B* → `El-Te-A-Be`, *TLI* → `Te-El-I`, *USS Yorktown* → `U-S-S Yorktaun`, *Saturn V* → `Saturn Fünf`, *TIME* → `Taim`, *Genesis* – Sáng Thế Ký → `Gehnesis`, *Sond 5* → `Sond Fünf`, `ch03_3` mở đầu *"Um sieben Uhr einundfünfzig"* – lúc 7 giờ 51 – sạch, không còn âm rác). Không có lỗi nuốt chữ, lặp chữ hay đọc sót câu.

### 3. Bảng điểm (theo `docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **40 / 40**
- Không nuốt chữ, lặp chữ, sót câu: **25 / 25**
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **18 / 20** (-2 do nhịp lấy hơi hơi rõ ở nửa sau `ch06_4`)
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **13 / 15** (-2 do câu hỏi đóng ở `ch06_5` hơi phẳng cuối câu)

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
