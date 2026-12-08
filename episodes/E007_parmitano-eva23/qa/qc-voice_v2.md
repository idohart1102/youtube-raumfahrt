Đã nghe trực tiếp toàn bộ 11 file âm thanh ([ch00.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-voice_20261208-144811/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-voice_20261208-144811/ch10.mp3)) và rà kỹ toàn bộ danh sách nghi trong `qa/voice_check.md`.

## Danh sách lỗi

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch00_1 | ~7,3 s | Nặng | Đọc `"ISS"` thành `"I-Ace-Es"` (`/iː-eɪs-ɛs/`, chữ `S` đầu bị Anh hóa/léo), lệch rõ so với cách đọc đã duyệt (`"Ih-Äss-Äss"` /iː-ɛs-ɛs/) ở `ch00_3`, `ch02_4`, `ch04_5`, `ch09_1`, `ch10_5` | Tạo lại đoạn `ch00_1` (nếu vẫn bị bật thành `"I-Ace-Es"`, thử đổi mục lexicon `"ISS"` → `"Ih-Ess-Ess"` rồi kiểm lại) |
| ch02_1 | ~16,4 s | Nặng | Đọc `"Houston"` thành `"Justen"` (nuốt hẳn âm `H` đầu), khác cách đã duyệt `"Hiuston"` và lệch với 6 lần đọc có âm `H` rõ (`ch02_3`, `ch03_8`, `ch04_4`, `ch05_5`, `ch06_4`, `ch10_1`) | Tạo lại đoạn `ch02_1` (nếu vẫn nuốt âm `H` sau `"in"`, thêm vào lexicon: `"in Houston"` → `"in Hjuuston"`) |
| ch02_3 | ~8,8 s | Nặng | Đọc `"ESA-Ausbildung"` (khóa đào tạo ESA) thành `"I-Es-A-Ausbildung"` (chữ `E` đầu đọc kiểu Anh thành `I`, nghe như `"ISA"`), sai tên viết tắt và lệch với `"ESA"` (`E-S-A`) ở `ch02_1`, `ch05_1`, `ch10_1` | Sửa trong lexicon: `"ESA-Ausbildung"` → `"E-S-A-Ausbildung"` (hoặc `"Eh-Es-A-Ausbildung"`) rồi tạo lại đoạn `ch02_3` |
| ch03_6 | ~21,5 s | Nặng | Đọc `"Houston"` thành `"Justen"` (nuốt hẳn âm `H` đầu), khác cách đã duyệt `"Hiuston"` và lệch với các đoạn còn lại | Tạo lại đoạn `ch03_6` (nếu vẫn nuốt âm `H` đầu câu, thêm vào lexicon: `"Houston fragt"` → `"Hjuuston fragt"`) |
| ch06_1 | ~14,7 s | Nặng | Mất hẳn cụm cuối câu `"sondern das Ende."` (mà là dấu chấm hết); giọng dừng đột ngột ngay sau `"Vorher wäre es kein Rettungsmanöver"` rồi nối thẳng sang `ch06_2` | Tạo lại đoạn `ch06_1`, kiểm tra đọc đủ trọn vẹn `"sondern das Ende."` |
| ch09_7 | ~21,2 s | Nặng | Đọc `"ESA-Astronaut"` (phi hành gia ESA) thành `"I-Es-A-Astronaut"` (nghe như `"ISA-Astronaut"`), sai tên viết tắt và lệch với `"ESA"` (`E-S-A`) | Sửa trong lexicon: `"ESA-Astronaut"` → `"E-S-A-Astronaut"` (hoặc `"Eh-Es-A-Astronaut"`) rồi tạo lại đoạn `ch09_7` |
| ch10_2 | ~8,3 s | Nặng | Đọc `"ESA-Mission"` (sứ mệnh ESA) thành `"I-Es-A-Mission"` (nghe như `"ISA-Mission"`), sai hẳn so với cách đọc đã duyệt và lệch ngay với `"ESA"` (`E-S-A`) ở đoạn trước `ch10_1` | Sửa trong lexicon: `"ESA-Mission"` → `"E-S-A-Mission"` (hoặc `"Eh-Es-A-Mission"`) rồi tạo lại đoạn `ch10_2` |

*(Ghi chú kỹ thuật cho người sửa: 3 lỗi `ESA-Ausbildung`, `ESA-Astronaut`, `ESA-Mission` cùng một nguyên nhân — trong `core/lexicon.yaml`, mục đơn `ESA: E-S-A` được Konrad đọc chuẩn `/eː-ɛs-aː/` ở cả 3 lần `ch02_1`, `ch05_1`, `ch10_1`, nhưng 3 mục ghép viết `E-Es-A-...` làm TTS đọc chữ `E-` đầu theo âm Anh thành `/iː/`.)*

## Xác nhận các mục nghi khác trong `qa/voice_check.md` (ĐẠT, không lỗi)
- **Các mục nghi nặng còn lại của máy**:
  - `ch03_5` (7,14 s, `13:00`): Đọc rõ `"Um dreizehn Uhr"` — ĐẠT (Whisper chép tắt thành `13`).
  - `ch07_4` (9,18 s, `EVA-22`): Đọc rõ `"E-Vau-A zweiundzwanzig"` đúng chuẩn đã duyệt — ĐẠT.
  - `ch10_5` (24,64 s, `AMS-02`): Đọc rõ `"A-Em-Es Null-Zwei"` đúng chuẩn đã duyệt — ĐẠT.
- **Tên riêng, số, ngày, giờ, đơn vị khác**: `Paternò`, `Köln-Porz`, `Hervé Stevenin`, `Sojus TMA-09M`, `3011` (`dreißig elf`), `David Korth`, `innere Luke`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `Fan-Pump-Separator`, `FPS`, `ALCLR`, `ISS-Programms`, `HAP`, `Rick Mastracchio`, `Reid Wiseman`, `Tim Kopra` / `Kopras` (đọc rõ âm `K`, không phải `Cobra`), `Tim Peake`, `Raja Chari`, `Mission Beyond`, `RWTH Aachen`, `KIT`, `0,7 Millimeter`, `acht Zentimeter`, `19.000`, `28.000` đều đọc đúng, rõ, khớp danh mục đã duyệt.
- **Tiếng thở / âm rác**: Toàn bộ các mốc máy cảnh báo `>-32 dB` trong khoảng lặng đều là tiếng hít hơi tự nhiên giữa câu, không gắt, không vỡ tiếng hay lẫn âm rác.

## Chấm điểm chi tiết (`docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **24/40** (6 lỗi nặng ở `ISS`, `Houston`, `ESA-*`).
- Không nuốt chữ, lặp chữ, sót câu: **17/25** (1 lỗi nặng sót cụm cuối câu ở `ch06_1`).
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **19/20** (âm sắc ổn định toàn tập).
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **15/15** (câu hỏi, lời trích và nhịp ngắt rất tự nhiên).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 75; LỖI NẶNG: 7
