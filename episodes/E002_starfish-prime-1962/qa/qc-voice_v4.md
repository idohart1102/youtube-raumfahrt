Đã nghe trực tiếp toàn bộ 8 file âm thanh (`ch00.mp3` đến `ch07.mp3`, đủ 46 đoạn) và đối chiếu với `script.de.md`, `qa/voice_check.md` và `qa/lexicon_ok.md`.

### 1. Kết quả kiểm tra danh sách nghi (`qa/voice_check.md`)
Toàn bộ 33 mốc trong danh sách nghi của Whisper đều **đọc đúng**, không có lỗi phát âm hay sai số/tên:
- Các cụm nối chữ và số (`Westsüdwesten` – tây tây nam, `US-Militärs` – quân đội Mỹ, `US-Regierung` – chính phủ Mỹ, `US-Bundesstaat` – bang của Mỹ, `US-Senat` – Thượng viện Mỹ, `UN-Sicherheitsrat` – Hội đồng Bảo an LHQ, `Mittelstreckenrakete` – tên lửa tầm trung, `U-Boot-Jagd` – săn tàu ngầm, `Delta-Rakete` – tên lửa Delta, `neunzigmal` – 90 lần, `Neunundfünfzig` – 59, `siebenundzwanzig` – 27, `Dreizehn` – 13, `einundvierzig` – 41, `neunzig` – 90, `zweiundachtzig` – 82, `zehntausend` – 10.000, `so weit` – tới lúc): đọc rõ, đúng chuẩn tiếng Đức.
- Các tên riêng (`Dominic`, `Thor`, `Kwajalein` đọc *Kwádjelin*, `Van-Allen-Gürtel` – vành đai Van Allen, `AT&T`, `TRAAC` đọc *Träck*, `Urraca`, `Conrad Longmire`, cũng như `Kauai` đọc *Kau-a-i*, `Samuel und Ruth Neff` đọc *Sämjuel und Rut Neff*, `Transit 4B` đọc *Transit vier B*, `Kasachstan` – Kazakhstan): khớp cách đọc đã duyệt trong `qa/lexicon_ok.md` và nhất quán xuyên suốt các chương.
- `ch06_3` (7,08 s): `Schutzbrillen` (kính bảo hộ, số nhiều) đọc đủ âm cuối `-n`, nối tự nhiên với `nicht` (không); Whisper ghi nhầm thành số ít.
- `ch06_6` (3,12 s): `Meer` (biển) đọc chuẩn (đồng âm với `mehr` – hơn trong tiếng Đức).
- Hai đoạn mới tạo (`ch06_5`, `ch06_6`): âm sắc khớp mượt với phần còn lại, ngữ điệu câu hỏi `"Und die Sowjetunion?"` (Còn Liên Xô thì sao?) và câu chốt `"Zwischen Starfish Prime und Hawaii lag vor allem Meer."` (Giữa Starfish Prime và Hawaii chủ yếu là biển.) tự nhiên.

### 2. Bảng lỗi ghi nhận theo đoạn
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch01_4 | 0,2 s | Nhẹ | Có tiếng hít hơi nghe hơi rõ ngay đầu đoạn trước `"Die Militärs..."` (Quân đội...); không gắt, không vỡ tiếng. | Không cần tạo lại đoạn; cắt gọn nhẹ phần hít hơi ở đầu đoạn khi trộn âm (hoặc giữ tự nhiên). |
| ch02_4 | 0,2 s | Nhẹ | Có tiếng hít hơi nghe rõ ngay đầu đoạn trước `"Die Rakete hat alles richtig gemacht."` (Tên lửa đã làm đúng mọi thứ.), ngay sau vị trí nối tiếng gốc `[O-TON o05]`. | Không bắt buộc tạo lại đoạn; nên cắt gọn 0,3–0,4 s đầu đoạn khi trộn âm để mối nối sau tiếng gốc sạch hơn. |
| ch06_5 | 5,7 s | Nhẹ | Tiếng hít hơi hơi rõ giữa câu sau `"über Kasachstan."` (trên bầu trời Kazakhstan) trước `"Am 22. Oktober 1962..."` (Vào ngày 22/10/1962...); không gắt, giọng đều. | Không cần tạo lại đoạn; giữ hoặc hạ nhẹ mức âm lượng điểm thở khi trộn âm. |

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 40/40
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 18/20 (trừ nhẹ 2 điểm cho các điểm hít hơi hơi rõ nêu trên)
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê**: 15/15

KẾT LUẬN: ĐẠT; ĐIỂM: 98; LỖI NẶNG: 0
