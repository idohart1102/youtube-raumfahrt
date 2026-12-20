Đã nghe trực tiếp toàn bộ 11 file âm thanh ([ch00.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-voice_20261218-005933/ch00.mp3) đến [ch10.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-voice_20261218-005933/ch10.mp3)) và rà kỹ mọi mục trong danh sách nghi của `voice_check.md`.

### Tổng quan & Chấm điểm
- **Tên riêng, số, năm, ngày, giờ đọc đúng và nhất quán (30/40):** Phần lớn tên riêng, ngày tháng, con số (bao gồm toàn bộ 11 mục nghi nặng `zweihundert`, `18-mal`, `Crew-8/9/10`, `Starliner-1`, `Artemis I`, cùng `Jacques-Yves Cousteau`, `Doghouses`, `Steve Stich`, `Zena Cardman`, `Nick Hague`, `Alexander Gorbunow`, `Oberpfaffenhofen`, `Lampoldshausen`, `Type-A Mishap`) đều đọc chính xác. Tuy nhiên có **2 lỗi nặng**: `GPS-Signal` bị nuốt âm `s` thành `GPE-Signal` (`ch07_4`) và `Isaacman` đọc lệch giọng Đức `Isakmen` (`ch09_8`) so với giọng Mỹ `Aisäkmen` ở `ch09_6` và `ch09_9`.
- **Không nuốt chữ, lặp chữ, sót câu (18/25):** Đọc đủ kịch bản, không sót câu; nhưng có **1 lỗi nặng** vỡ tiếng/lặp âm rít `s` rõ rệt giữa `"Pressekonferenz"` và `"selbst"` ở `ch07_6`.
- **Âm sắc đều, không tiếng thở gắt, không lạc giọng (16/20):** Giọng Konrad giữ âm sắc đồng đều, độ thật cao xuyên suốt 11 chương; có 2 tiếng hít hơi đầu đoạn khá to và gắt ở `ch10_3` và `ch10_4` (cùng vài nhịp hít hơi hơi rõ nhưng nhẹ ở `ch01_5`, `ch01_6`, `ch05_3`).
- **Ngữ điệu: câu hỏi, câu chốt, liệt kê (15/15):** Ngữ điệu tự nhiên như người dẫn phim tài liệu bản xứ; các câu hỏi (`ch01_6`, `ch05_3`, `ch09_5`) lên/xuống giọng chuẩn tiếng Đức, từ ghép dài (`Lageregelungstriebwerke`, `NASA-Unfallklassifizierung`, `Teflondichtungen`) nhấn đúng trọng âm.

### Bảng lỗi chi tiết

| Đoạn | Giây trong đoạn | Mức | Lỗi | Cách sửa (tạo lại đoạn / thêm vào lexicon: "chữ viết" → "chữ đọc") |
|---|---|---|---|---|
| ch07_4 | 14,1 s | Nặng | Đọc `"GPS-Signal"` thành `"GPE-Signal"` (nuốt mất âm `"s"` của `"Es"` khi nối vào `"Signal"`, lệch hẳn cách đã duyệt `Ge-Pe-Es-Signal`). | Sửa trong lexicon: `"GPS-Signal"` → `"Ge-Pe-Ess, Signal"` (hoặc `"Ge-Pe-Ess Signal"` để giữ rõ âm /s/) rồi tạo lại đoạn `ch07_4`. |
| ch07_6 | 4,0–4,7 s | Nặng | Tiếng hỏng / lặp âm: sau `"Pressekonferenz"` bị ngắt bất thường kèm âm rít `"s"` tách rời trước `"selbst"` (`"Pressekonferenz … s … selbst zu Wort"`). | Tạo lại đoạn `ch07_6` (nếu tái diễn dính âm `-z` + `s-`, thêm dấu phẩy nhẹ sau `"Pressekonferenz"` trong bản gửi TTS). |
| ch09_8 | 0,9 s | Nặng | Tên riêng đọc không nhất quán: đọc `"Isaacman"` kiểu Đức thành `"Isakmen"` (`/ˈiːzakmɛn/`), lệch rõ rệt so với 3 lần đọc `"Aisäkmen"` (`/ˈaɪzəkmən/`) ở `ch09_6` (5,1 s) và `ch09_9` (10,2 s; 16,2 s). | Thêm vào lexicon: `"Isaacman"` → `"Aisäkmen"` rồi tạo lại đoạn `ch09_8`. |
| ch10_3 | 0,0 s | Nhẹ | Tiếng hít hơi đầu đoạn to và gắt ngay trước `"Menschen könnte..."`. | Tạo lại đoạn `ch10_3` (hoặc cắt sát phần hít hơi đầu đoạn khi hậu kỳ). |
| ch10_4 | 0,0 s | Nhẹ | Tiếng hít hơi đầu đoạn to và gắt ngay trước `"Ein Servicemodul..."`. | Tạo lại đoạn `ch10_4` (hoặc cắt sát phần hít hơi đầu đoạn khi hậu kỳ). |
| ch01_5 | 5,5 s | Nhẹ | Tiếng hít hơi hơi rõ trước câu `"Aus einem Lautsprecher..."` (mức nhẹ, không vỡ tiếng). | Giữ hoặc giảm nhẹ khi xử lý hậu kỳ / tạo lại nếu muốn sạch tuyệt đối. |
| ch01_6 | 0,0 s | Nhẹ | Tiếng hít hơi hơi rõ ngay đầu đoạn trước `"Warum versagen..."`. | Giữ hoặc cắt gọn 0,2 s đầu đoạn khi hậu kỳ. |
| ch05_3 | 0,0 s; 9,8 s | Nhẹ | Tiếng hít hơi hơi rõ đầu đoạn và ngay trước câu hỏi `"Halten die Triebwerke..."`. | Giữ hoặc giảm nhẹ khi hậu kỳ. |

### Xác nhận các mục nghi khác trong `voice_check.md` (ĐẠT, không cần sửa)
- Toàn bộ 11 mục nghi nặng (`zweihundert` ở `ch00_1` & `ch10_7`, `18-mal` ở `ch04_3`, `Crew-8` ở `ch06_3`, `Crew-9` ở `ch06_4`/`ch07_7`/`ch08_1`/`ch08_2`, `Crew-10` ở `ch08_6`, `Starliner-1` ở `ch10_2`, `Artemis I` ở `ch10_4`) đều đọc đúng tiếng Đức (`achtzehn Mal`, `Crew acht/neun/zehn`, `Starliner eins`, `Artemis eins`, `zweihundert`).
- Các từ Whisper ghi khác chính tả (`Servicemodul`, `Suni`, `Calypso`, `Leck`/`Heliumlecks`, `Wilmore`, `Hague`, `Gorbunow`, `Lageregelungstriebwerke`, `Lampoldshausen`, `ArianeGroup`) đều phát âm chuẩn, không lỗi.
- Các vị trí máy cảnh báo khoảng lặng > -32 dB trong `voice_check.md` (`ch00_3`, `ch00_4`, `ch01_1`, `ch01_3`, `ch01_4`, `ch02_1`, `ch02_2`, `ch03_1`, `ch04_1`, `ch04_5`, `ch05_4`, `ch06_1`, `ch06_3`, `ch06_5`, `ch07_8`, `ch08_1`, `ch08_4`, `ch09_8`, `ch09_9`, `ch10_2`, `ch10_4`, `ch10_7`) nghe trực tiếp đều là nhịp ngắt/thở tự nhiên, không gắt.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 3
