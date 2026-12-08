Đã nghe toàn bộ 8 file chương (`ch00.mp3` đến `ch07.mp3`) và rà kỹ tất cả các điểm trong danh sách nghi của `qa/voice_check.md`.

### 1. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| ch02_5 | ~8,8 s | Nặng | Đọc „Gemini 6A“ thành kiểu Anh /dʒɛmini/ („Jemini 6A“), khác hẳn cách đã duyệt „Gemmini“ (/gɛmini/) và lệch rõ với các đoạn liền kề (`ch02_3`, `ch02_6`) cũng như toàn tập. | Tạo lại đoạn `ch02_5` (nếu Konrad vẫn kéo `Gemmini` sang /dʒ/ trước `6A`, thử thêm vào lexicon: `"Gemini 6A"` → `"Gem-mini 6A"` hoặc kiểm tra lại bản tạo). |
| ch05_2 | ~4,0 s | Nặng | Không nhất quán ngay trong cùng một câu: „Gemini 6A“ (~1,3 s) đọc đúng /gɛmini/, nhưng „Gemini 7“ (~4,0 s) đọc thành /dʒɛmini/ („Jemini 7“), lệch hẳn cách đã duyệt. | Tạo lại đoạn `ch05_2` (nếu vẫn dao động sang /dʒ/, thử thêm vào lexicon: `"Gemini 7"` → `"Gem-mini 7"` hoặc tạo lại đến khi cả hai đều đọc /gɛmini/). |
| ch05_5 | ~1,6 s | Nặng | Đọc „Houston“ nuốt âm H thành „Justen“ (/ˈjuːstən/), khác cách đã duyệt „Hiuston“ và lệch rõ so với `ch06_7` (~8,2 s, đọc đúng „Hiuston“ có âm H). | Tạo lại đoạn `ch05_5` (kiểm tra việc áp `Houston: Hiuston` vào đoạn; nếu sau giới từ `in` vẫn nuốt âm H, thử thêm vào lexicon: `"in Houston"` → `"in, Hiuston"` hoặc `"in Hjuston"` và nghe kiểm). |
| ch07_2 | ~10,8 s | Nặng | Đọc „Gemini“ (trong cụm „Mercury, Gemini und Apollo“) thành kiểu Anh /dʒɛmini/ („Jemini“), lệch hẳn cách đã duyệt „Gemmini“ (/gɛmini/) do bị kéo theo giọng Anh của từ „Mercury“ ngay trước. | Tạo lại đoạn `ch07_2` (nếu đứng sau „Mercury“ vẫn bị kéo sang /dʒ/, thêm vào lexicon: `"Mercury, Gemini"` → `"Mercury, Gem-mini"` hoặc ngắt nhịp nhẹ rồi tạo lại). |
| ch04_10 | 0,0 s; ~4,3 s; ~8,0 s | Nhẹ | Tiếng hít hơi khá rõ ở đầu đoạn và giữa các câu, âm sắc hơi căng hơn nhẹ so với `ch04_9` và `ch04_11` liền kề. | Tạo lại đoạn `ch04_10` để đều hơi thở và âm sắc (không bắt buộc nếu chấp nhận xử lý nhẹ khi trộn). |
| ch04_8 | ~7,3 s | Nhẹ | Tiếng hít hơi sau „1997.“ hơi dài (máy đo 420 ms), nghe rõ một nhịp lấy hơi dù không gắt hay vỡ tiếng. | Tùy chọn cắt bớt tiếng thở khi ghép hoặc giữ nguyên (không chặn cổng). |

### 2. Rà soát danh sách nghi của máy & các đoạn vừa tạo lại
- **Các chỗ nghi nặng về số/giờ của Whisper**: toàn bộ đều đọc **đúng và đủ chữ** (`ch00_1` 136 / 9:54, `ch00_3` 1,2, `ch01_2` „einer Atlas-Rakete“ có âm cuối tự nhiên, `ch03_1` 1,2, `ch03_5` 136, `ch03_8` Zwanzigfache, `ch03_12` 11:33, `ch05_1` 8:37 / Titan zwei, `ch05_3` hundert, `ch06_5` 10:28, `ch06_8` 9:05). Whisper chỉ chép số hoặc bỏ bớt khi gặp dạng chữ ghép.
- **Các tên riêng đã duyệt khác**: `ch03_9` („China Lake“ → „Tschai-na Lake“) và `ch04_11` („Gemini-Raketen“ → „Gemmini-Raketen“) ở lượt tạo lại này đều **đã ĐẠT**; `Al Bean`, `Guenter Wendt`, `Pad Leader`, `McDonnell`, `Frank Borman`, `Jim Lovell`, `Wally Schirra` (kể cả `ch05_5` ~9,6 s chỉ nối âm tự nhiên với „ist“), `Wostok 3/4`, `BEAT ARMY`, `West Point`, `Little Lady`, `Hohner`, `Trossingen`, `Baden-Württemberg`, `Smithsonian-Museum`, `USS Wasp`, `Roughing It`, `Drums along the Mohawk`, `Sojus 9`, `Skylab` đều đọc đúng và nhất quán.
- **Các mốc tiếng thở còn lại** trong `qa/voice_check.md`: nghe tự nhiên, không gắt, không có âm rác hay vỡ tiếng.
- **Ngữ điệu**: câu hỏi đóng (`ch00_4` „Zieht er?“) lên giọng tốt; câu hỏi W-Frage (`ch00_5`, `ch01_4`, `ch03_7`, `ch04_5`) và câu hỏi lựa chọn (`ch05_3` „Ein Stern oder Gemini 7?“) đúng ngữ điệu tiếng Đức tự nhiên; nhịp liệt kê và câu chốt rõ ràng.

### 3. Bảng điểm chi tiết
| Mục | Điểm | Ghi chú |
|---|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 24 / 40 | 4 lỗi nặng ở nhóm đoạn vừa tạo lại (`ch02_5`, `ch05_2`, `ch07_2` đọc „Gemini“ /dʒ/; `ch05_5` đọc „Houston“ mất âm H thành „Justen“) |
| Không nuốt chữ, lặp chữ, sót câu | 25 / 25 | Đủ chữ, không lặp, không sót câu |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 18 / 20 | Khá đều toàn tập; hít hơi hơi rõ ở `ch04_10` và hơi dài ở `ch04_8` |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 15 / 15 | Tự nhiên, đúng quy tắc ngữ điệu tiếng Đức |
| **Tổng** | **82 / 100** | **4 lỗi nặng** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 82; LỖI NẶNG: 4
