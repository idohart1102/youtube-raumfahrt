Đã nghe trực tiếp toàn bộ 8 file âm thanh (`ch00.mp3` đến `ch07.mp3`, đủ các đoạn từ `ch00_1` đến `ch07_5`) và kiểm tra kỹ tất cả các mốc nghi trong `qa/voice_check.md` cũng như 6 đoạn vừa tạo lại (`ch02_5`, `ch05_2`, `ch05_3`, `ch05_5`, `ch05_11`, `ch07_2`).

### 1. Nhận xét chung
- **Đạt tốt**: Toàn bộ ngày tháng, giờ giấc (`9:54`, `11:33`, `8:37`, `10:28`, `9:05`), con số (`136`, `1,2`, `Zwanzigfache`, `100`, `206`, `330`…), tên đã duyệt (`Schirra`, `Stafford`, `Borman`, `Lovell`, `Guenter Wendt`, `Al Bean`, `China Lake`, `Wostok`, `Sojus`, `Skylab`, `Trossingen`, `Baden-Württemberg`, `Roughing It`, `Drums along the Mohawk`…) đều đọc rõ và chuẩn; `ch05_5` (`in Houston`) đã hết lỗi mất âm H và đọc rõ `Hiuston`, `Schirra` đọc rõ (Whisper chép nhầm `Chirat`).
- **Lỗi nặng tập trung vào đúng 4 đoạn vừa tạo lại (`ch02_5`, `ch05_2`, `ch05_11`, `ch07_2`)**: Quy tắc gạch nối `Gem-mini` mới thêm vào `core/lexicon.yaml` làm Konrad tách `Gem` thành từ tiếng Anh (`/dʒɛm/`) rồi nhấn sang `Mini` → nghe thành **„Dschem-Mini“** (vừa lạc sang âm `/dʒ/` kiểu Anh, vừa tách đôi tên riêng), lệch hẳn với cách đọc chuẩn `/ˈgɛmini/` („Gemmini“, âm `/g/` cứng tiếng Đức) ở hơn 20 lần xuất hiện còn lại trong tập. Riêng `ch05_2` tại `1,8 s` (`Im Orbit liegt Gemini 6A`), dù dùng `Gemmini`, vẫn bị ngữ cảnh từ `Orbit` kéo sang âm `/dʒ/` („Dschemmini“). (Lưu ý: `ch05_3` tại `3,5 s` cũng dính quy tắc `von Gem-mini 6A` nhưng lần tạo này vẫn giữ được âm `/g/` cứng, nghe tự nhiên nên không cần tạo lại.)

### 2. Bảng lỗi theo đoạn
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch02_5 | 9,2 s | Nặng | Đọc „Gemini 6A“ thành „Dschem-Mini sechs A“ (âm `/dʒ/` kiểu Anh và tách làm 2 từ do gạch nối `Gem-mini`), lệch rõ với cách đọc chuẩn „Gemmini“ (`/g/` cứng) toàn tập | Sửa lexicon: đổi `"von Gemini 6A"` → `"von Gämmini 6A"` (bỏ gạch nối `Gem-mini`, dùng `ä` khóa âm `/g/` cứng + `/ɛ/` ngắn kiểu Đức) rồi tạo lại đoạn `ch02_5` |
| ch05_2 | 1,8 s | Nặng | Đọc „Gemini 6A“ trong „Im Orbit liegt Gemini 6A“ thành „Dschemmini sechs A“ (âm `/dʒ/` kiểu Anh), không nhất quán với toàn tập | Thêm vào lexicon: `"liegt Gemini 6A"` → `"liegt Gämmini 6A"` rồi tạo lại đoạn `ch05_2` |
| ch05_2 | 5,3 s | Nặng | Đọc „hinter Gemini 7“ thành „hinter Dschem-Mini sieben“ (âm `/dʒ/` kiểu Anh + tách đôi do `Gem-mini`), lệch rõ với toàn tập | Sửa lexicon: đổi `"hinter Gemini 7"` → `"hinter Gämmini 7"` rồi tạo lại đoạn `ch05_2` |
| ch05_11 | 1,7 s | Nặng | Đọc „von Gemini 6A“ thành „von Dschem-Mini sechs A“ (âm `/dʒ/` kiểu Anh + tách đôi do `Gem-mini`), lệch rõ với toàn tập | Dùng mục lexicon đã sửa `"von Gemini 6A"` → `"von Gämmini 6A"` rồi tạo lại đoạn `ch05_11` |
| ch07_2 | 10,3 s | Nặng | Đọc „Mercury, Gemini und Apollo“ thành „Mercury, Dschem-Mini und Apollo“ (âm `/dʒ/` kiểu Anh + tách đôi do `Gem-mini`), lệch rõ với toàn tập | Sửa lexicon: đổi `"Mercury, Gemini"` → `"Mercury, Gämmini"` rồi tạo lại đoạn `ch07_2` |
| ch05_11 | 6,4 s | Nhẹ | Hơi nuốt âm `-t` cuối ở „Schlagt die Army“ (nghe gần thành „Schlag die Army“) | Kiểm tra lại khi tạo lại đoạn `ch05_11` (có thể tạo lại cùng lượt sửa lỗi nặng ở trên) |
| ch04_3 | 0,0 s; 6,0 s | Nhẹ | Có tiếng hít hơi nghe khá rõ ở đầu đoạn (trước „Am nächsten Morgen“) và trước „Eine Staubschutzkappe“ | Không bắt buộc tạo lại (nhẹ); có thể cắt/giảm âm lượng hơi thở khi dựng hoặc tạo lại nếu muốn sạch tuyệt đối |
| ch04_10 | 0,0 s | Nhẹ | Có tiếng hít hơi nghe rõ ngay đầu đoạn trước „Der Stecker“ | Không bắt buộc tạo lại (nhẹ); giảm nhẹ đầu clip khi dựng |

### 3. Xác nhận các mục nghi nặng của máy (đều ĐẠT)
- `ch00_1` (`8,34 s`, `15,8 s`–`17,66 s`), `ch00_3` (`3,08 s`), `ch01_2` (`9,42 s`), `ch02_5` (`6,6 s`), `ch03_1` (`7,44 s`), `ch03_5` (`20,76 s`), `ch03_8` (`6,72 s`), `ch03_12` (`13,76 s`–`15,5 s`), `ch05_1` (`3,64 s`–`5,64 s`, `10,52 s`), `ch05_3` (`18,88 s`), `ch06_5` (`3,92 s`–`5,74 s`), `ch06_8` (`1,66 s`–`2,56 s`): tất cả đều đọc rõ, đúng số/giờ/ngữ pháp (chỉ do Whisper chép thành chữ số hoặc chuẩn hóa chính tả).

### 4. Điểm chi tiết
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **24/40** (trừ 16 điểm do 5 vị trí lỗi nặng tên `Gemini` ở 4 đoạn)
- Không nuốt chữ, lặp chữ, sót câu: **23/25** (trừ 2 điểm do nuốt nhẹ `-t` ở `ch05_11`)
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **18/20** (trừ 2 điểm do tiếng hít hơi hơi rõ ở `ch04_3`, `ch04_10`)
- Ngữ điệu (câu hỏi, câu chốt, liệt kê): **15/15**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 5
