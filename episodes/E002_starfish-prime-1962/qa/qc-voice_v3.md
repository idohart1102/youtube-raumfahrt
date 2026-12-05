Đã nghe trọn vẹn cả 8 file âm thanh (`ch00.mp3` đến `ch07.mp3`, đủ 46 đoạn) và kiểm tra kỹ toàn bộ 34 mục trong danh sách nghi của `qa/voice_check.md`, cùng 2 đoạn vừa tạo lại (`ch03_3`, `ch06_5`).

### 1. Kết quả kiểm tra danh sách nghi & 2 đoạn mới tạo
- **34/34 mục trong danh sách nghi đều ĐẠT**: đa số do Whisper tách dấu gạch nối (`US-Militärs`, `Westsüdwesten`, `U-Boot-Jagd`, `Van-Allen-Gürtel`, `UN-Sicherheitsrat`…), chuyển chữ số sang chữ số Ả Rập (`neunzigmal` → `90 Mal`, `zehntausend` → `10.000`…), hoặc viết theo chính tả phát âm tiếng Đức (`Thor` → `Tor`, `Dominic` → `Dominik`, `Longmire` → `Longmeier`, `Meer` → `mehr`, `TRAAC` → `Trek`). `Schutzbrillen` ở `ch06_3` (7,08 s) đọc đúng số nhiều, âm `-n` nối tự nhiên sang `nicht`.
- **Các tên riêng mới sửa/đã duyệt (`qa/lexicon_ok.md`)**:
  - `ch03_3` (~6,2 s): `Kwajalein` đọc rõ kiểu `Kwádjelin` (nhấn âm đầu, tròn chữ), khớp bản duyệt.
  - `ch05_5` (~16,9 s): `TRAAC` đọc `Träck`, `Transit 4B` đọc `Transit vier B` (/beː/), khớp bản duyệt.
  - `ch06_5` (~27–37 s): `Karaganda` đọc `Karagandá` (nhấn âm cuối), `Astana` đọc `Astanah` (nhấn âm cuối), `Almaty` rõ chữ, khớp bản duyệt.
  - Toàn bộ tên lặp lại (`Johnston`, `Thor`, `Bluegill`, `Starfish Prime`, `Hawaii`, `Honolulu`, `Christchurch`, `Telstar`, `Kennedy`, `Kasachstan`, `USA`) đều đọc nhất quán giữa các chương.
- Không có lỗi nuốt chữ, lặp chữ, đọc sót câu, lạc giọng hay sai ngữ điệu câu hỏi/câu chốt/liệt kê.

### 2. Bảng lỗi phát hiện (theo đoạn)
| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch01_4 | 0,2 s | Nhẹ | Tiếng hít hơi đầu đoạn nghe khá rõ ngay trước "Die Militärs…" (không gắt/vỡ tiếng). | Không cần tạo lại đoạn; cắt gọn/fade-in ~0,3 s đầu đoạn khi dựng âm thanh (hoặc tạo lại đoạn nếu muốn sạch từ gốc). |
| ch02_4 | 0,2 s | Nhẹ | Tiếng hít hơi đầu đoạn nghe rõ trước "Die Rakete hat alles richtig gemacht." (dễ lộ vì đoạn này đứng sau O-TON o05). | Cắt gọn/fade-in ~0,3 s đầu đoạn khi dựng âm thanh (hoặc tạo lại đoạn). |
| ch04_3 | 17,5 s | Nhẹ | Tiếng hít hơi giữa đoạn nghe khá rõ trước câu "Auch im Süden, bei Samoa und Tonga…". | Giảm nhẹ âm lượng nhịp thở khi trộn âm (hoặc tạo lại đoạn nếu muốn âm sắc liền mạch hơn). |
| ch06_5 | 5,5 s | Nhẹ | Tiếng hít hơi giữa câu nghe rõ sau "über Kasachstan." trước "Am 22. Oktober 1962…". | Giảm nhẹ âm lượng nhịp thở khi trộn âm; không cần tạo lại đoạn. |

### 3. Bảng điểm theo `docs/qc-checklist.md`
| Mục | Điểm | Ghi chú |
|---|---|---|
| Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán | 40/40 | Đúng chuẩn tiếng Đức, khớp `qa/lexicon_ok.md`, nhất quán toàn tập. |
| Không nuốt chữ, lặp chữ, sót câu | 25/25 | Đủ lời theo `script.de.md`, tròn vành rõ chữ. |
| Âm sắc đều, không tiếng thở gắt, không lạc giọng | 17/20 | Âm sắc đều, không lạc giọng, không vỡ tiếng; trừ nhẹ 4 chỗ hít hơi hơi rõ. |
| Ngữ điệu: câu hỏi, câu chốt, liệt kê | 15/15 | Tự nhiên, đúng sắc thái phim tài liệu, các câu hỏi lên/xuống giọng hợp lý. |
| **Tổng** | **97/100** | 0 lỗi nặng, 4 lỗi nhẹ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
