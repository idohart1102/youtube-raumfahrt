Đã nghe trực tiếp toàn bộ 10 file chương ([ch00.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-170907/ch00.mp3) đến [ch09.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-170907/ch09.mp3), đủ 47 đoạn) và soi kỹ toàn bộ 33 mục trong "Danh sách nghi" của `qa/voice_check.md`.

### 1. Kiểm tra danh sách nghi & đoạn vừa tạo lại (`ch08_3`)
- **Đoạn mới tạo `ch08_3`**: `MIT` đọc rõ, đúng chuẩn **Em-Ai-Ti**, khớp nhất quán với lần nhắc thứ hai ở `ch08_4` (cũng đọc **Em-Ai-Ti**). Chỗ nối *"mitten im simulierten Flug Programm 01 aufruft"* mượt, không còn vỡ tiếng; `Margaret Hamilton` đọc đúng và khớp với `ch08_4`; âm sắc đều với `ch08_2` và `ch08_4`.
- **Tên riêng, viết tắt, ngày giờ, số liệu toàn tập**:
  - `Houston` / `Ortszeit Houston` (15 lần từ `ch00_1` đến `ch09_5`): có âm H tự nhiên, nhất quán toàn tập.
  - `Borman`/`Bormans`, `Lovell`, `Anders`, `George Low`, `McDivitt`, `Michael Collins`, `Joe Laitin`, `Deke Slayton`, `Mount Marilyn`, `USS Yorktown`, `TIME`, `Earthrise`, `Transearth Injection`, `Genesis`, `Sond 5`: phát âm chuẩn và nhất quán.
  - Viết tắt `LM-3` (El-Em-Drei), `LTA-B` (El-Te-A-Be), `TLI` (Te-El-I), `KI-Illustrationen` (Ka-I-Illustrationen), `USA`/`US-...`: đọc rõ, đúng kiểu Đức.
  - Toàn bộ 33 mục Whisper báo nghi trong `qa/voice_check.md` đều là sai khác chính tả/dấu cách của Whisper hoặc thay đổi chủ ý theo `core/lexicon.yaml` (`Houstoner Zeit` → `Ortszeit Hiuston`), giọng đọc thực tế chính xác (kể cả `ch03_3` mở đầu *"Um sieben Uhr einundfünfzig"* sạch, không còn âm rác; `ch08_5` *"Um neun Uhr einundfünfzig Ortszeit Houston"* rõ ràng).

### 2. Bảng lỗi phát hiện
Không có lỗi nặng. Chỉ có 2 lỗi nhẹ:

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch06_4 | ~31,0 s; ~35,0 s; ~40,0 s | Nhẹ | Có vài tiếng hít hơi khá rõ ở khoảng nghỉ cuối các câu *"Beim ersten Buch der Bibel."*, *"Flugplan."* và *"Mondlandschaft."* (do đoạn dài 47,2 s) | Giữ nguyên (không bắt buộc tạo lại; có thể hạ nhẹ âm hít hơi khi trộn âm hoặc tạo lại đoạn `ch06_4` nếu muốn sạch tuyệt đối) |
| ch06_5 | ~11,0 s | Nhẹ | Câu hỏi đóng *"Kommen die drei wieder nach Hause?"* cuối câu hơi ngang/xuống giọng thay vì lên giọng câu hỏi rõ hơn | Giữ nguyên (ngữ cảnh *"steht immer noch die eine Frage"* vẫn rõ ý hỏi; chỉ cần tạo lại đoạn `ch06_5` nếu muốn nhấn cao độ câu hỏi mạnh hơn) |

### 3. Chấm điểm theo `docs/qc-checklist.md`
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán**: 40/40
- **Không nuốt chữ, lặp chữ, sót câu**: 25/25
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng**: 18/20 *(trừ 2 điểm nhẹ cho tiếng hít hơi cuối đoạn `ch06_4`)*
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê**: 14/15 *(trừ 1 điểm nhẹ cho cao độ câu hỏi đóng ở `ch06_5`)*

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
