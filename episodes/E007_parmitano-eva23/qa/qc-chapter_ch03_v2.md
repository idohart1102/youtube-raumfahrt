### Báo cáo kiểm nháp chương `ch03` ("Minute 44") – E007 (`parmitano-eva23`)

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch03_20261209-003209/video.mp4) (1280×720, 30 fps, 160,47 s) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch03_20261209-003209/audio.mp3) (160,45 s), đối chiếu với kịch bản `ch03`, `oton.yaml`, `qa/lexicon_ok.md` và [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md).

---

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:16–00:19 | nặng | **Sai thời đại + không khớp lời:** Lời kể hai phi hành gia tách nhau ra ngoài trạm làm việc hai hướng (*„Die beiden trennen sich und arbeiten in verschiedenen Richtungen“*, ngày 16/07/2013, sứ mệnh Volare), nhưng hình là cảnh phỏng vấn Luca Parmitano trong studio (mấp máy môi không tiếng) mặc áo polo ESA mang phù hiệu sứ mệnh **Beyond (2019–2020, Expedition 60/61)** rõ trên ngực. | Đổi sang tư liệu EVA-23 (hoặc cảnh đi bộ ngoài ISS năm 2013) thể hiện phi hành gia di chuyển/tách hướng làm việc ngoài trạm. |
| 00:20–00:22 | nặng | **Sai người / không khớp lời:** Lời gọi đích danh *„Parmitano verlegt Kabel…“*, nhưng hình là ảnh cận cảnh ngực bộ đồ EMU mang **cờ Mỹ** lớn trên vai trái (Chris Cassidy, NASA — không phải Luca Parmitano cờ Ý/ESA) và không có thao tác đi cáp. | Đổi sang video hoặc ảnh thật của Luca Parmitano (bộ đồ trắng không sọc, cờ Ý) đang thao tác cáp ngoài trạm trong EVA-23. |
| 00:58.5 | nhẹ | **Nhạc trước cú rẽ `[RẼ]`:** Nhạc nền tiếp tục chạy đều qua câu rẽ *„Diesmal aber ist er noch draußen, und es hört nicht auf.“* mà không hạ/ngắt thoáng trước cú rẽ. | Hạ mạnh hoặc ngắt nhạc thoáng ~0,8–1 s trước câu *„Diesmal aber…“* rồi đẩy lại để tạo điểm nhấn rẽ mạch. |
| 00:59–01:02 | nặng | **Sai người + lặp tư liệu:** Lời đang nói về Parmitano (*„Diesmal aber ist er noch draußen…“*), nhưng hình dùng lại **chính bức ảnh cận cảnh Chris Cassidy (cờ Mỹ)** vừa xuất hiện ở 00:20–00:22 (chỉ cắt khung gần hơn). | Thay bằng một cảnh tư liệu EVA-23 khác đúng của Luca Parmitano ngoài trạm; không dùng lại ảnh Cassidy. |
| 01:43–01:46 | nhẹ | **Hình không khớp lời:** Lời đang giải thích đồ lót làm mát LCVG (*„Unter dem Anzug trägt jeder Astronaut ein enges Gewebe mit dünnen Schläuchen“*), nhưng hình chiếu mây trắng trên Trái Đất từ quỹ đạo, không liên quan đến lời. | Thay bằng ảnh tư liệu thật của đồ lót làm mát LCVG hoặc minh họa sa bàn/sơ đồ mạng ống nước sát da. |
| 01:52–01:55 | nhẹ | **Chữ nguồn >15% khung, đè dưới logo R, chìm thanh thời gian và lệch ý:** Trang tài liệu NASA (Figure 3-3) còn nguyên đoạn văn tiếng Anh bị cắt ngang mép trên và dày đặc nhãn tiếng Anh (>15% khung, kéo dài 4 s); dòng chữ tư liệu (`Btu/hr and`) nằm trực tiếp dưới logo R góc phải trên; nền trắng xóa làm thanh dòng thời gian chương (`11:57 UTC → 13:05 UTC`) gần như chìm mất; hình vẽ tổng thể EMU/PLSS không thể hiện hệ thống ống nước LCVG lời đang kể. | Thay bằng minh họa tiếng Đức trên nền tối (theo phong cách sa bàn của kênh) chỉ rõ mạng ống nước lạnh LCVG, hoặc phóng cắt sạch phần chữ tiếng Anh phía trên và đặt lớp tối nhẹ ở mép dưới/góc logo. |
| 02:12 | nhẹ | **Nhiễu khung hình tại điểm cắt:** Đầu đoạn chuyển sang cảnh ngoài Node 3 trong O-Ton `o04` bị lỗi giải mã/nhiễu tín hiệu màu vàng-đen nặng chiếm ~20–25% cạnh trái khung hình (ngoài ra có sọc ngang nhiễu tín hiệu rất ngắn ở 00:47 và 01:25). | Cắt bỏ ~0,8–1 s đầu clip tại 02:12 để vào thẳng khung sạch từ 02:13 (có thể cắt tránh thêm 1–2 khung sọc ngang ở 00:47, 01:25 nếu còn biên). |
| 02:22–02:24 | nhẹ | **Minh họa yếu và chữ lặp lời:** Cảnh sa bàn `Wasser wandert nach vorn` dùng lại ảnh tĩnh đầu hình nộm từ 01:03 nhưng không thấy rõ lớp nước đang bò ra phía trước; dòng chữ `Wasser wandert nach vorn` gần như chép lại câu đọc (*„Und das Wasser kriecht weiter nach vorn“*). | Bổ sung chuyển động rõ rệt của mảng/màng nước xanh lan từ gáy qua tai lên phía trước kính mũ và rút gọn/bỏ chữ lặp lời. |
| 02:32–02:35 | nhẹ | **Thẻ thông tin làm lộ câu treo cuối chương + đè chữ tư liệu:** Thẻ `13:05 UTC · EVA Terminate` hiện trước khi lời kết chương buông câu treo giấu từ khóa (*„Aber es ist nicht das Wort, das man erwarten würde“*), làm mất bất ngờ sang chương 4 (`Terminate`); đồng thời chữ thẻ đè trực tiếp lên logo/chữ `MISSION OPERATIONS` ở góc dưới trái khung hình phòng điều khiển. | Đổi nội dung thẻ thành `13:05 UTC · Entscheidung in Houston` (để dành từ `Terminate` cho chương 4) và phóng nhẹ/chỉnh khung hình để logo `MISSION OPERATIONS` không nằm ngay dưới chữ thẻ. |
| 02:36–02:39 | nhẹ | **Hình yếu ở nhịp kết chương:** Câu kết treo kịch tính nói về quyết định ở Houston (*„Aber es ist nicht das Wort, das man erwarten würde“*), nhưng hình cắt rời khỏi Houston sang cảnh phi hành đoàn (Nyberg và phi hành gia Nga) di chuyển bộ đồ trống trong chốt gió trước chuyến EVA (lấy từ cùng đoạn phim đã dùng ở 01:56–01:59), làm giảm độ căng của điểm ngắt chương. | Giữ khung phòng điều khiển Houston (cận cảnh giám đốc bay/bàn điều khiển căng thẳng) hoặc chuyển sang hình Parmitano ngoài trạm đúng nhịp kịch tính. |

---

### 2. Soi riêng chú thích, thẻ thông tin, thanh dòng thời gian và giọng đọc

- **Tên chương (00:00–00:03):** `Minute 44` — đúng luật (chỉ tên chương, không có „KAPITEL“ hay số chương), đọc rõ.
- **Chú thích hình khó hiểu:**
  - `00:23.4 s289` — `Modul Nauka · ISS, 2021`: **ĐẠT**. Đúng sự thật với hình và `facts.md` (F44: Nauka phóng 2021), thật sự cần thiết để khán giả hiểu đây là mô-đun Nga phóng sau sự kiện 2013, trình bày gọn một dòng, không kiểu slide.
- **Thẻ thông tin:**
  - `00:05.4 ch06_s18` — `11:57 UTC · EVA-23` (3,5 s): **ĐẠT**. Đúng `facts.md` (F17), bổ sung thông tin mới (`EVA-23`), đặt trong 8 giây đầu hợp lệ, gọn, không đè thanh thời gian hay logo.
  - `00:27.4 s376` — `12:41 UTC · Wasser im Helm` (3,5 s): **ĐẠT**. Đúng `facts.md` (F19), bổ sung giờ `12:41 UTC` chưa đọc trong lời, gọn, đọc được.
  - `02:32.1 ch03_s35` — `13:05 UTC · EVA Terminate` (3,4 s): **CẦN SỬA** (đúng `facts.md` F23 nhưng làm lộ từ khóa câu treo kết chương và đè lên chữ `MISSION OPERATIONS` trong tư liệu, đã ghi ở bảng lỗi).
- **Thanh dòng thời gian chương:** `11:57 UTC → 13:05 UTC` — đúng mốc hai đầu của chương và `facts.md`, mảnh, gọn, không kiểu slide, không đè phụ đề tiếng gốc (chỉ bị chìm nền trắng tại 01:52–01:55).
- **Tiếng gốc (O-Ton) và phụ đề:** Cả 4 đoạn (`o03` 00:41–00:51, `o02` 01:22–01:28, `o04` 02:07–02:16, `o05` 02:25–02:27) nhạc đều tắt sạch, tiếng rõ, đúng người nói (gồm cả `o02` giọng Chris Cassidy khớp nhãn `Chris Cassidy · 16. Juli 2013`), phụ đề tối đa 2 dòng, không ngoặc kép, tần suất hiện tên người nói + ngày đúng luật, đọc rõ ở cỡ điện thoại.
- **Logo R và nhãn cấm:** Logo R có mặt liên tục từ 00:00 đến 02:39 (chỉ vướng chữ tư liệu nằm dưới logo ở 01:52–01:55). Không có `Symbolbild`, không có nhãn báo AI, không có credit/nguồn trên hình.
- **Giọng đọc (Konrad):** Đọc chuẩn xác 100% toàn bộ câu chữ, giờ giấc (`11:57`, `13:00`, `13:02`, `13:05`), ngày tháng (`16. Juli 2013`, `9. Juli`), ngữ điệu câu hỏi tự nhiên, tên riêng (`Parmitano`, `Cassidy`, `Nauka`, `Houston`, `Trinkbeutel`) khớp `qa/lexicon_ok.md`, không nuốt hay lặp chữ.

---

### 3. Bảng điểm theo `docs/qc-checklist.md` (mục Chương)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 14 | 25 | Lệch nặng ở 00:16–00:19, 00:20–00:22, 00:59–01:02; lệch nhẹ ở 01:43–01:46, 01:52–01:55, 02:22–02:24, 02:36–02:39 |
| Âm thanh | 19 | 20 | Trộn giọng/nhạc tốt, tắt nhạc sạch ở 4 O-Ton, tiếng gốc rõ; chỉ thiếu ngắt nhạc thoáng trước `[RẼ]` ở 00:58.5 |
| Chữ trên hình | 10 | 15 | Tên chương, chú thích Nauka, 2 thẻ đầu và phụ đề O-Ton đạt; trừ điểm thẻ 02:32 làm lộ câu treo + đè logo nền, chữ nguồn tiếng Anh >15% và đè dưới logo R ở 01:52–01:55, chữ lặp lời ở 02:22–02:24 |
| Chuyển động, điểm cắt, không rác tư liệu | 11 | 15 | Nhịp cắt ổn, không cảnh <1 s; trừ điểm lặp nguyên ảnh 00:20/00:59, nhiễu giải mã 02:12 (và sọc thoáng 00:47, 01:25), chữ tư liệu dưới logo R ở 01:52–01:55 |
| Đúng thời đại, đúng vật | 7 | 15 | Sai thời đại nặng ở 00:16–00:19 (áo sứ mệnh Beyond 2019 trong cảnh 2013) và sai người ở 00:20–00:22, 00:59–01:02 (ảnh Cassidy cờ Mỹ cho Parmitano) |
| Giọng đọc đúng | 10 | 10 | Tròn trịa, tự nhiên, không lỗi phát âm |
| **Tổng** | **71** | **100** | **Còn 3 lỗi nặng nên KHÔNG ĐẠT** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 3
