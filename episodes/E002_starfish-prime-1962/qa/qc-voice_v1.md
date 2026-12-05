Đã nghe trực tiếp toàn bộ 8 file âm thanh của tập E002 từ [ch00.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-voice_20261205-194019/ch00.mp3) đến [ch07.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-voice_20261205-194019/ch07.mp3) (đủ 46 đoạn) và kiểm tra kỹ toàn bộ 35 mục trong danh sách nghi của `qa/voice_check.md`.

### 1. Bảng lỗi theo đoạn

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa |
|---|---|---|---|---|
| `ch05_5` | 18,4 s | Nặng | Đọc `Transit 4B` thành "Transit vier Bay" (âm chữ `B` bị đọc theo nguyên âm đôi tiếng Anh `/beɪ/` như từ "Bay", thay vì âm `/beː/` kiểu Đức; Whisper cũng nghe thành `4 Bay.`). | Sửa lexicon: `"Transit 4B"` → `"Transit vier-B"` (hoặc thử `"Transit vier B"` và nghe kiểm lại do đứng ngay sau từ gốc Anh `"Träck"`), rồi tạo lại đoạn `ch05_5`. |
| `ch01_4` | 0,0 s và 3,5 s | Nhẹ | Hai tiếng hít thở gắt nghe rõ ở đầu đoạn (trước `Die Militärs` – giới quân sự) và giữa đoạn (trước `Was macht eine Atomexplosion` – một vụ nổ hạt nhân làm gì). | Tạo lại đoạn `ch01_4`. |
| `ch02_4` | 0,0 s | Nhẹ | Tiếng hít thở gắt, khá to ngay đầu đoạn (trước `Die Rakete hat alles richtig gemacht` – tên lửa đã làm đúng mọi thứ), dễ gây chú ý vì đoạn này nối ngay sau tiếng gốc `o05`. | Tạo lại đoạn `ch02_4` (hoặc cắt sạch khoảng thở ~0,3 s đầu đoạn nếu không muốn tạo lại). |
| `ch04_3` | ~18,0 s | Nhẹ | Tiếng hít hơi hơi rõ ngay trước câu `Auch im Süden` (ở phía nam cũng vậy). | Tạo lại đoạn `ch04_3` nếu làm cùng lượt sửa (không bắt buộc nếu chấp nhận mức nhẹ). |

### 2. Rà soát danh sách nghi và chất lượng tổng thể

- **34/35 mục còn lại trong danh sách nghi đều ĐẠT** (chỉ là khác biệt cách tách chữ/chính tả của Whisper):
  - Tên riêng và địa danh: `Dominic`, `Thor` (đọc nhất quán kiểu Đức "Tor" ở mọi lần xuất hiện), `Kwajalein` ("Kwadschalin"), `Kauai` ("Kau-a-i"), `Samuel und Ruth Neff` ("Sämjuel und Rut Neff"), `Van-Allen-Gürtel` (vành đai Van Allen), `AT&T`, `TRAAC` ("Träck"), `Urraca`, `Conrad Longmire`, `Christchurch`, `Johnston`, `Oahu`, `Kasachstan`, `Karaganda`, `Astana`, `Almaty` đều đọc chuẩn và nhất quán.
  - Từ ghép, số, năm, ngày, giờ: `Westsüdwesten` (tây tây nam), `US-Militärs` (quân đội Mỹ), `US-Regierung` (chính phủ Mỹ), `US-Bundesstaat` (bang của Mỹ), `US-Senat` (Thượng viện Mỹ), `UN-Sicherheitsrat` (Hội đồng Bảo an LHQ), `U-Boot-Jagd` (săn tàu ngầm), `Fotometer` (quang kế), các mốc ngày/giờ và chữ số (`neunzigmal` – 90 lần, `Neunundfünfzig` – 59, `siebenundzwanzig` – 27, `Dreizehn` – 13, `einundvierzig` – 41, `zweiundachtzig` – 82, `Tausend` – 1.000, `zehntausend` – 10.000) đọc chuẩn kiểu Đức, không tách số.
  - Hai mục dễ nhầm trên văn bản: `Schutzbrillen` (kính bảo hộ, số nhiều) ở `ch06_3` đọc đúng số nhiều, âm cuối `-n` nối tự nhiên sang `nicht` (không); `Meer` (biển) ở `ch06_6` đồng âm với `mehr` (hơn) trong tiếng Đức, phát âm đúng.
- **Độ đầy đủ và âm sắc**: Không có đoạn nào sót câu, lặp chữ, nuốt chữ hay đổi âm sắc đột ngột.
- **Ngữ điệu**: Câu hỏi (`ch00_4`, `ch01_4`, `ch04_3`, `ch06_5`, `ch07_8`), câu chốt (`ch02_4`, `ch02_7`, `ch04_5`, `ch05_5`, `ch07_8`) và liệt kê (`ch02_6`, `ch06_6`, `ch07_1`, `ch07_7`) tự nhiên, đúng nhịp phim tài liệu tiếng Đức.

### 3. Chấm điểm theo `docs/qc-checklist.md`

| Mục | Điểm | Ghi chú |
|---|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 35/40 | Trừ 5 điểm cho 1 lỗi nặng `Transit 4B` → "vier Bay" ở `ch05_5`. |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 | Sạch hoàn toàn trên cả 46 đoạn. |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 16/20 | Trừ 4 điểm cho các tiếng hít thở gắt ở `ch01_4`, `ch02_4` và tiếng hít hơi ở `ch04_3`. |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 15/15 | Tự nhiên, rõ ý. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 91; LỖI NẶNG: 1
