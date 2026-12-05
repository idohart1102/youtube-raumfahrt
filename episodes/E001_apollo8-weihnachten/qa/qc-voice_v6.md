Đã nghe toàn bộ 10 file âm thanh từ [ch00.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-113404/ch00.mp3) đến [ch09.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-voice_20261205-113404/ch09.mp3) (đủ 47 đoạn) và đối chiếu toàn bộ "Danh sách nghi" trong `qa/voice_check.md`.

### 1. Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch00_1 | ~4,0 s | Nặng | Đọc "in Houston" mất âm H thành "in Justen", không nhất quán với 8 lần đọc có âm H ("Hiuston"/"Hjuusten") trong cùng tập (ngay câu mở đầu) | Thêm mục chung vào lexicon: `"Houston" → "Hiuston"` (bỏ các cụm riêng lẻ), tạo lại đoạn `ch00_1` |
| ch03_3 | ~9,5 s | Nặng | Đọc "in Houston" mất âm H thành "in Justen", không nhất quán | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch03_3` |
| ch05_1 | ~3,4 s | Nặng | Đọc "verabschiedet sich Houston" mất âm H thành "Justen", không nhất quán | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch05_1` |
| ch05_3 | ~0,5 s | Nặng | Đọc "In Houston kann niemand helfen" mất âm H thành "In Justen", lệch ngay với đoạn kế tiếp `ch05_4` ("für Hjuusten") | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch05_3` |
| ch07_1 | ~4,3 s | Nặng | Đọc "in Houston" mất âm H thành "in Justen", không nhất quán | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch07_1` |
| ch07_3 | ~0,5 s | Nặng | Đọc "In Houston kann wieder niemand zusehen" mất âm H thành "In Justen", không nhất quán | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch07_3` |
| ch09_5 | ~4,0 s | Nặng | Đọc "in Houston" mất âm H thành "in Justen" ở câu kết, không nhất quán | Dùng mục lexicon `"Houston" → "Hiuston"`, tạo lại đoạn `ch09_5` |
| ch06_4 | ~30,5 s; ~34,5 s; ~39,5 s; ~44,5 s | Nhẹ | Tiếng hít hơi gắt lặp lại 3–4 lần liên tiếp ở nửa sau đoạn (rõ nhất trước câu "Schätzungen zufolge..." lúc ~39,5 s) do đoạn dài 47,2 s | Tạo lại đoạn `ch06_4` (có thể tách thành 2 đoạn ngắn hơn nếu vẫn bị tiếng thở gắt) |
| ch06_5 | ~12,0 s | Nhẹ | Ngữ điệu câu hỏi Có/Không "Kommen die drei wieder nach Hause?" ("Ba người có trở về nhà không?") bị hạ giọng cuối câu như câu khẳng định | Tạo lại đoạn `ch06_5` để cuối câu hỏi lên giọng tự nhiên hơn |

### 2. Xác minh các mục trong "Danh sách nghi" (`qa/voice_check.md`) và các đoạn mới tạo

- **5 đoạn mới tạo (`ch01_3`, `ch04_2`, `ch04_3`, `ch06_4`, `ch08_5`)**: Tất cả các chỗ có "Houston" / "Ortszeit Houston" (theo lexicon `Hiuston`) đều phát âm rõ âm H, tự nhiên. Riêng `ch06_4` có tiếng hít hơi gắt ở nửa sau như đã ghi ở bảng trên.
- **6 chỗ nghi nặng của Whisper**:
  - `ch03_3` (0,34 s & 1,7 s): đọc chuẩn giờ Đức "sieben Uhr einundfünfzig" (7 giờ 51) — **không lỗi**.
  - `ch08_5` (9,18 s & 10,76 s): đọc chuẩn "neun Uhr einundfünfzig Ortszeit Hiuston" (9 giờ 51 giờ địa phương Houston) — **không lỗi**.
  - `ch04_3` (7,94 s) và `ch06_4` (0,72 s): đọc đúng theo lexicon "Ortszeit Hiuston", tự nhiên — **không lỗi**.
- **Tên riêng, viết tắt và từ ghép còn lại trong danh sách nghi**: `KI-Illustrationen` (`ch00_4`), `US-Nationalarchiv` (`ch00_4`), `hundert` (`ch01_1`), `George Low` (`ch01_3`), `Apollo-Raumschiffe/-s` (`ch01_3`, `ch01_5`), `US-Luftwaffe`, `US-Marine`, `Gemini-Kapsel` (`ch02_1`), `McDivitt` (`ch02_2`), `Borman` và `Anders` (toàn tập), `herumlenkt` (`ch03_5`), `Magen-Darm-Virus?` (`ch04_2`), `so weit` (`ch04_3`), `Rat` (`ch05_2`), `Bordtonband` (`ch06_2`), `Laitin` (`ch06_4`), `Transearth` (`ch07_1`), `schiefgeht` (`ch08_1`), `Margaret` và `Lauren` (`ch08_3`) đều đọc rõ, đúng chuẩn Đức và nhất quán.
- **Các chỗ đáng chú ý khác đã kiểm**: `LM-3` ("El-Em-Drei"), `LTA-B`, `TLI`, `MIT`, `USS Yorktown`, `Deke Slayton`, `Genesis`, `simulierten Flug Programm 01` (`ch08_3`, đã mượt, không vỡ tiếng), `Houston` ở `ch05_4` (~6,5 s) và `ch08_4` (~7,0 s) đều có âm H tự nhiên — **không lỗi**.

### 3. Chấm điểm theo thang `docs/qc-checklist.md`

- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán (40 điểm)**: **26/40** — số, năm, ngày, giờ và toàn bộ tên riêng khác rất tốt, nhưng "Houston" đọc mất âm H thành "Justen" ở 7/15 lần (gồm cả câu mở và câu kết), không nhất quán với 8 lần có âm H.
- **Không nuốt chữ, lặp chữ, sót câu (25 điểm)**: **25/25** — đủ câu, rõ chữ toàn tập.
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng (20 điểm)**: **17/20** — âm sắc đều, không lạc giọng; trừ tiếng hít hơi gắt lặp lại ở `ch06_4`.
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê (15 điểm)**: **13/15** — nhịp tốt, đa số câu hỏi tự nhiên; trừ 1 câu hỏi Có/Không hạ giọng ở `ch06_5`.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 7
