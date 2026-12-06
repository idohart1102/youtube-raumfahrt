Đã nghe trực tiếp toàn bộ 11 file âm thanh từ [ch00.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-voice_20261206-153817/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-voice_20261206-153817/ch10.mp3) và đối chiếu từng mục nghi trong `qa/voice_check.md`, `qa/lexicon_ok.md` và kịch bản `script.de.md`.

### Bảng lỗi phát hiện

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch07_4 | 0.0 s | Nặng | Cắt/sót hoàn toàn từ đầu tiên "Armstrong" (âm thanh bắt đầu thẳng bằng *"hat einen Platz gefunden."*, mất chủ ngữ câu). | Tạo lại đoạn `ch07_4`. |
| ch05_4 | 0.0 s; ~7.0 s | Nhẹ | Tiếng hít hơi khá rõ ở ngay đầu đoạn (trước *"Also bleibt es beim Go."*) và trước câu *"Ihr seid Go für die Landung."*. | Cắt nhẹ đầu đoạn hoặc tạo lại đoạn `ch05_4` nếu muốn sạch tiếng thở hơn (không bắt buộc chặn cổng). |
| ch06_6 | 0.0 s; ~3.8 s; ~10.5 s | Nhẹ | Tiếng hít hơi rõ hơn mặt bằng chung ở đầu đoạn và trước các câu *"Armstrong sieht ihn..."*, *"Am Ende..."*. | Tạo lại đoạn `ch06_6` hoặc giảm nhẹ tiếng thở khi hậu kỳ (không bắt buộc chặn cổng). |

### Xác nhận các mục nghi trong `qa/voice_check.md` (không có lỗi)
- **5 mục nghi nặng của máy (`‼`)**: Đều là báo động giả của Whisper, nghe thực tế đều chuẩn:
  - `ch04_12` (0.58 s): đọc rõ *"Zwölfhundertzwei. Olldrin"* (đúng cách đã duyệt).
  - `ch06_2` (6.86 s) & `ch06_4` (4.72 s): đọc nhất quán *"West Krehter"* theo cách đã duyệt.
  - `ch06_6` (11.2 s): đọc rõ *"setzt er Iegel"* (không thành *"der"* như Whisper ghi).
  - `ch10_5` (10.44 s): đọc liền mượt *"sechsundzwanzigjährigen"*.
- **Các mục báo "thiếu" khác**: `ch08_6` (1.86 s & 7.36 s) đọc rất rõ cả hai lần *"dreizehn Prozent"* (Whisper xuất ký hiệu `%` nên máy so báo thiếu).
- **Tên riêng, số, ngày, giờ**: Tất cả tên trong `qa/lexicon_ok.md` đọc đúng và nhất quán toàn tập — bao gồm `Gene Kranz` (`ch01_6`, `ch03_7` đều 1 âm tiết chuẩn), `Steve Bales`/`Bales`, `Jack Garman`/`Garman`/`Garmans`, `Charlie Duke`/`Duke`/`Dukes`, `Buzz Aldrin`/`Aldrin`, `Richard Koos`/`Koos`, `Same type`, `Lynn Dunseith`, `Houston`, `Eagle`, `MIT`, `Margaret Hamilton`. Các mốc ngày, giờ (`20:17 Uhr`, `21:17 Uhr`, `20. Juli 1969`, `30. September 2026`) và con số (`Zwölfhundertzwei`, `Zwölfhunderteins`, `6400`, `400.000`) chuẩn tiếng Đức.

### Chấm điểm chi tiết (`docs/qc-checklist.md`)
- Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán: **40 / 40**
- Không nuốt chữ, lặp chữ, sót câu: **12 / 25** *(trừ mạnh do lỗi nặng mất từ "Armstrong" ở `ch07_4`)*
- Âm sắc đều, không tiếng thở gắt, không lạc giọng: **18 / 20** *(âm sắc toàn tập rất đều; trừ nhẹ tiếng thở rõ ở `ch05_4`, `ch06_6`)*
- Ngữ điệu: câu hỏi, câu chốt, liệt kê: **15 / 15**

Chỉ cần tạo lại đúng đoạn `ch07_4` (và kiểm tra lại đoạn đó) là đạt cổng giọng.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 85; LỖI NẶNG: 1
