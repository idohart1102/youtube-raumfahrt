Đã nghe toàn bộ 8 file âm thanh (`ch00.mp3` đến `ch07.mp3`, đủ 70 đoạn) và kiểm tra kỹ toàn bộ danh sách nghi trong `qa/voice_check.md`.

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch02_5 | ~8,8 s | Nặng | Đọc `Gemini 6A` thành âm `/dʒ/` kiểu Anh ("Dschemini 6A"), lệch rõ với ~27 lần đọc âm cứng `/g/` ("Gemmini") trong toàn tập và ngay đoạn sau `ch02_6`. | Tạo lại đoạn `ch02_5` (nếu vẫn đọc `/dʒ/` thì thử lại seed hoặc kiểm tra cách áp mục `Gemini: Gemmini`). |
| ch03_9 | ~12,4 s | Nặng | Đọc `China Lake` sai nguyên âm thành "Cheyna Lake" (`/ˈtʃeɪ̯na leɪk/`, Whisper chép thành "Chana") do `Tschaina` đứng cạnh `Lake` bị đọc theo kiểu từ tiếng Anh "chain". | Đổi mục lexicon: `"China Lake" → "Tscheina Lake"` (hoặc `"Tschai-na Lake"`, nghe thử để bảo đảm nguyên âm `/aɪ/`) và tạo lại đoạn `ch03_9`. |
| ch03_9 | ~13,5 s | Nhẹ | Tiếng hít hơi rất gắt và to ngay sau "China Lake." (trước "Aber dort war die Kapsel..."). | Tự xử lý khi tạo lại đoạn `ch03_9` ở trên. |
| ch04_3 | ~0,0 s; ~5,6 s | Nhẹ | Tiếng hít hơi khá rõ ở đầu đoạn (trước "Am nächsten Morgen") và trước câu "Eine Staubschutzkappe aus Kunststoff.". | Tạo lại đoạn `ch04_3` (hoặc cắt nhẹ tiếng hít hơi ở đầu đoạn/khoảng lặng). |
| ch04_8 | ~7,3 s | Nhẹ | Tiếng lấy hơi kéo dài hơi rõ sau "1997." (máy báo 420 ms > -32 dB). | Cắt gọn khoảng thở hoặc tạo lại đoạn `ch04_8`. |
| ch04_10 | ~0,0 s | Nhẹ | Tiếng hít hơi gắt ngay đầu đoạn (trước "Der Stecker"), đồng thời âm sắc cả đoạn hơi căng/sát mic hơn so với `ch04_9` ngay trước đó (cũng có hơi thở khá rõ quanh ~6,8 s và ~11,4 s). | Tạo lại đoạn `ch04_10` để sạch tiếng thở và đều âm sắc với `ch04_9`. |
| ch04_11 | ~1,1 s | Nặng | Đọc `Gemini-Raketen` thành âm `/dʒ/` kiểu Anh ("Dschemini-Raketen"), lệch rõ với toàn tập và với `ch04_12` ngay sau đó ("Gemmini 7"). | Tạo lại đoạn `ch04_11` (nếu lặp lại thì thêm mục `"Gemini-Raketen" → "Gemmini-Raketen"` hoặc kiểm tra việc khớp từ ghép có dấu gạch nối). |
| ch05_2 | ~3,8 s | Nặng | Trong cùng một câu, `Gemini 6A` (~1,1 s) đọc cứng `/g/` ("Gemmini 6A") nhưng `Gemini 7` (~3,8 s) đổi sang mềm `/dʒ/` ("Dschemini 7"). | Tạo lại đoạn `ch05_2`. |
| ch05_5 | ~1,5 s | Nặng | Đọc `Houston` mất hoàn toàn âm H thành "Justen" (`/ˈjuːstən/`), trái với cách đọc đã duyệt (`Houston: Hiuston` trong `lexicon_ok.md`) và lệch rõ với `ch06_7` (~7,6 s: "aus Houston" có âm H rõ). | Tạo lại đoạn `ch05_5` (nếu vẫn mất H sau chữ `in`, thêm mục `"in Houston" → "in Hiuston"` hoặc thử viết tách nhẹ). |
| ch07_2 | ~10,5 s | Nặng | Đọc `Gemini` trong cụm "Mercury, Gemini und Apollo" thành âm `/dʒ/` kiểu Anh ("Dschemini"), lệch rõ với toàn tập (khả năng bị kéo theo giọng Anh từ chữ `Mercury` ngay trước). | Tạo lại đoạn `ch07_2`. |
| ch07_4 | ~0,0 s | Nhẹ | Tiếng hít hơi khá rõ ngay đầu đoạn trước "Am Anfang". | Cắt gọn đầu đoạn hoặc tạo lại đoạn `ch07_4`. |

### 2. Xác nhận các mục nghi nặng của máy (`qa/voice_check.md`)
- Toàn bộ **18 chỗ nghi nặng (`‼`)** của Whisper đã được nghe trực tiếp và **đều đọc đúng**: 17 chỗ về số/giờ (`ch00_1` 136 / 9:54, `ch00_3` 1,2, `ch03_1` 1,2, `ch03_5` 136, `ch03_8` Zwanzigfache, `ch03_12` 11:33, `ch05_1` 8:37 / Titan II, `ch05_3` hundert, `ch06_5` 10:28, `ch06_8` 9:05) chỉ do Whisper xuất chữ số; `ch01_2` 9,42 s đọc đúng chuẩn Đức `"auf einer Atlas-Rakete"`.
- Các tên riêng đã duyệt trong `qa/lexicon_ok.md` còn lại (`Wally Schirra`, `Tom Stafford`, `Frank Borman` / `Borman`, `Jim Lovell`, `Guenter Wendt`, `Al Bean`, `Pad Leader`, `McDonnell`, `Spirit of ’76`, `Aerojet`, `Baltimore`, `Martin`, `Chris Kraft`, `Wostok`, `BEAT ARMY`, `West Point`, `Jingle Bells`, `Little Lady`, `Hohner`, `Trossingen`, `Baden-Württemberg`, `Smithsonian-Museum`, `USS Wasp`, `Roughing It`, `Drums along the Mohawk`, `Sojus 9`, `Skylab`) đọc rõ, tự nhiên và nhất quán.

### 3. Chấm điểm theo bảng kiểm (`docs/qc-checklist.md`)
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán:** 22/40 (số/ngày/giờ rất chuẩn, nhưng có 6 lỗi nặng tên riêng: 4 lần `Gemini` lệch `/dʒ/`, 1 lần `China Lake` sai nguyên âm, 1 lần `Houston` mất H thành "Justen").
- **Không nuốt chữ, lặp chữ, sót câu:** 25/25 (đủ lời, sạch, không sót hay lặp).
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng:** 15/20 (2 tiếng thở gắt rõ ở `ch03_9`, `ch04_10` kèm hơi lệch âm sắc ở `ch04_10`, và vài tiếng hít hơi nhẹ ở `ch04_3`, `ch04_8`, `ch07_4`).
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê:** 15/15 (tự nhiên, đúng ngữ điệu câu hỏi và câu chốt kiểu phim tài liệu tiếng Đức).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 6
