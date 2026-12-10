Đã nghe trực tiếp toàn bộ 10 file âm thanh (`ch00.mp3`–`ch09.mp3`, đủ 95 đoạn từ `ch00_1` đến `ch09_9`) và kiểm kỹ toàn bộ các mốc trong danh sách nghi của `qa/voice_check.md`, đối chiếu với `script.de.md`, `core/lexicon.yaml` và `qa/lexicon_ok.md`.

### 1. Chấm điểm theo bảng kiểm (`docs/qc-checklist.md`)
| Mục | Điểm | Nhận xét |
|---|---:|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 40/40 | Mọi tên riêng, từ viết tắt (`NRO`, `USA`, `KH-11`, `WFIRST`, `JPL`, `CGI`, `PAM`, `ESA`, `HiRISE`), tên người (`Nancy Grace Roman`, `Jared Isaacman`, `Jackie Townsend`, `Julie McEnery`, `Jim Bridenstine`, `Shawn Domagal-Goldman`, `Oliver Krause`, `von Hoerner und Sulger`, `Nicky Fox`), tên thiên thể (`Beta Carinae`, `Carina-Nebel`, `Abell 3128`, `Fornax A`) và ngày/giờ/số (`7. Dezember 2026`, `2,4 m`, `828 kg`, `186`, `7:26 Uhr`, `13:26 Uhr`, `0,8 mal 0,4 Grad`, `40 Millibogensekunden`) đều đọc đúng kiểu Đức, khớp `qa/lexicon_ok.md` và nhất quán xuyên suốt 10 chương. |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 | Đủ chữ, đủ câu toàn tập; không nuốt chữ, không lặp chữ. |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 18/20 | Âm sắc đều, không lạc giọng hay vỡ tiếng. Có 3 vị trí hít hơi đầu đoạn/đầu câu nghe hơi rõ (lỗi nhẹ, không che lời). |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê & độ thật (v5.8) | 15/15 | Ngữ điệu câu hỏi (`ch00_3`, `ch00_5`, `ch01_2`, `ch02_11`, `ch05_8`, `ch08_9`, `ch09_7`), câu chốt và liệt kê tự nhiên. Từ ghép dài (`Weltraumteleskops`, `Spionagesatelliten`, `Nutzlastverkleidung`, `Millibogensekunden`, `Beobachtungsinstrument`) nhấn đúng âm tiết, tự nhiên như người Đức đọc tài liệu, không có chỗ nghe "máy". |

### 2. Xác minh các mục đáng chú ý trong `qa/voice_check.md`
- **`ch01_12` (7,88 s — mục duy nhất máy gắn `khác ‼`):** Đọc `KH-11` thành *„Ka-Ha-Elf“* rõ ràng, khớp `lexicon_ok.md` và nhất quán với `ch02_6` → **Đạt**.
- **2 đoạn vừa tạo lại (`ch01_13`, `ch07_5`):**
  - `ch01_13`: Chữ `Bedingung` (4,52 s) đọc đúng số ít *„Bedingung“* (Whisper chép nhầm `Bedingungen`), chỉ có tiếng hít hơi hơi rõ ở 0,0 s đầu đoạn (ghi lỗi nhẹ bên dưới).
  - `ch07_5`: `Max-Planck-Institut`, `JPL` (*Jot-Pe-El*), `CGI`, `Koronagraphen`, `PAM` (*Peh-A-Em*) đều đọc rõ, khớp `lexicon_ok.md` → **Đạt**.
- **`ch05_5` (4,58 s):** Đọc đủ âm `durchgesickerter` (Whisper rớt âm `r`) → **Đạt**.
- **`ch07_6` (14,78 s):** Đọc đủ và đúng *„von Hörner und Sulger“* (chữ `oe` đọc `ö` đúng tiếng Đức, có đủ chữ `und`) → **Đạt**.
- **`ch08_5` (1,58 s):** Đọc `Beta Carinae` (*Beta Karihnä*) rõ và nhất quán với `ch07_10` → **Đạt**.
- **Các mục `tiếng thở/âm rác` còn lại do máy gắn trong `voice_check.md`:** Nghe thực tế đều là nhịp lấy hơi tự nhiên, nhỏ và êm, không gắt.

### 3. Bảng lỗi phát hiện
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---:|---|---|---|
| ch01_13 | 0,0 s | Nhẹ | Tiếng hít hơi đầu đoạn ngay trước „Klar ist dagegen“ nghe hơi rõ/sắc khi nối sát đoạn trước. | Không bắt buộc chặn cổng; khi trộn âm có thể cắt bỏ ~0,3 s đầu đoạn (fade-in nhẹ) hoặc tạo lại đoạn `ch01_13` nếu muốn sạch tuyệt đối. |
| ch06_1 | 0,0 s & 6,0 s | Nhẹ | Hai nhịp hít hơi trước „Sonntag“ và „Startrampe 39A“ hơi rõ hơn mặt bằng chung. | Cắt nhẹ đầu clip ~0,25 s hoặc hạ âm lượng chỗ lấy hơi khi trộn âm (không cần tạo lại nếu không cần thiết). |
| ch09_6 | 0,0 s | Nhẹ | Tiếng lấy hơi đầu đoạn trước „Zwei Spiegel“ hơi rõ. | Cắt nhẹ ~0,25 s đầu đoạn hoặc fade-in ngắn lúc trộn âm. |

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
