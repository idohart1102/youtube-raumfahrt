Đã nghe trực tiếp toàn bộ 8 file âm thanh (`ch00.mp3`–`ch07.mp3`, đủ các đoạn từ `ch00_1` đến `ch07_5`) và kiểm tra kỹ danh sách nghi trong `qa/voice_check.md`.

### 1. Kiểm tra danh sách nghi và các đoạn vừa tạo lại
- **19 chỗ nghi nặng (‼) của máy**: toàn bộ là báo giả do Whisper ghi số/giờ bằng chữ số (`136`, `9.54`, `1,2`, `2`, `20-fache`, `11.33`, `8.37`, `100`, `10.28`, `9.05`) hoặc chép lệch nhẹ âm cuối `-er` (`ch01_2` ở 9,4 s thực tế đọc tự nhiên *„auf einer Atlas-Rakete“*). Không có lỗi đọc sai số, giờ, ngày hay sót chữ.
- **5 đoạn vừa tạo lại (`ch02_5`, `ch05_2`, `ch05_3`, `ch05_11`, `ch07_2`)**: tất cả các cụm *Gemini / Gemini 6A / Gemini 7* đều đọc nhất quán âm /g/ cứng (*Gämmini/Gemmini*), đồng bộ hoàn toàn với phần còn lại của tập; âm sắc liền mạch với các đoạn kề bên.
- **Tên riêng đã duyệt (`qa/lexicon_ok.md`)**: *Wally Schirra, Tom Stafford, Guenter Wendt, Frank Borman, Jim Lovell, Al Bean, China Lake, Pad Leader, Agena, McDonnell, Spirit of ’76, VW Käfer, Aerojet, Baltimore, Chris Kraft, Houston, Wostok 3/4, BEAT ARMY, West Point, Jingle Bells, Little Lady, Hohner, Trossingen, Baden-Württemberg, Smithsonian-Museum, USS Wasp, Roughing It, Drums along the Mohawk, Sojus 9, Skylab* đều đọc rõ, khớp cách đã duyệt và nhất quán. (*ch05_5* có ngắt hơi rất nhẹ giữa *„in“* và *„Houston“* do dấu phẩy trong từ điển, nghe tự nhiên và rõ âm H.)
- **Ngữ điệu**: các câu hỏi (*ch00_4*, *ch00_5*, *ch01_4*, *ch03_7*, *ch04_5*, *ch05_3*), liệt kê *Erstens / Zweitens / Drittens* (*ch03_8*–*ch03_10*) và câu chốt đều tự nhiên, đúng giọng phim tài liệu.

### 2. Bảng lỗi ghi nhận
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch04_3 | 0,0 / 6,2 | Nhẹ | Tiếng lấy hơi đầu đoạn và trước câu „Eine Staubschutzkappe aus Kunststoff“ hơi nghe rõ (không gắt, không vỡ tiếng) | Không bắt buộc sửa; nếu muốn sạch hơn có thể cắt nhẹ khoảng lặng đầu đoạn khi trộn âm hoặc tạo lại đoạn |
| ch04_8 | 7,3 | Nhẹ | Tiếng hít thở sau „1997.“ nghe rõ hơn mức trung bình (khớp cảnh báo 420 ms của máy), nhưng không gắt | Không bắt buộc sửa; hạ nhẹ biên độ khoảng thở ở bước trộn âm hoặc tạo lại đoạn |
| ch04_10 | 0,0 / 4,5 / 8,0 | Nhẹ | Tiếng lấy hơi giữa các câu hơi rõ so với hai đoạn kề bên (`ch04_9`, `ch04_11`), không vỡ tiếng | Không bắt buộc sửa; xử lý nhẹ ở bước trộn âm nếu cần |

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 40/40
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 18/20 (trừ 2 điểm cho các tiếng lấy hơi hơi rõ ở `ch04_3`, `ch04_8`, `ch04_10`)
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê**: 15/15

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
