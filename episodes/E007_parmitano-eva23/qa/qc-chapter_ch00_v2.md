### Báo cáo kiểm nháp chương `ch00` (Mở đầu / Hook) — Tập E007 (`parmitano-eva23`)

Đã xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch00_20261209-002845/video.mp4) (59,8 giây, 1280×720, 30 fps) và nghe trực tiếp [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch00_20261209-002845/audio.mp3) (59,8 giây). *(Lưu ý phạm vi quan sát: luồng hình trực tiếp hiển thị theo mẫu 1 khung/giây nên ở cảnh rất ngắn tại mốc `00:54` không đo được chính xác phần mười giây xem cảnh có dưới 1,0 giây hay không.)*

#### 1. Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:02 | nhẹ | Xuất hiện một vạch sọc đen ngang mảnh cắt toàn khung hình (nhiễu đường quét/mất dòng tín hiệu từ băng nguồn NASA TV) ngay giữa cảnh mở đầu. | Dời điểm cắt `in`/`out` của cảnh mở tránh khung bị vạch đen, hoặc cắt bỏ/thay vài khung nhiễu. |
| 00:09–00:10 | nhẹ | Trên góc trên khung hình thoáng lộ lá cờ Mỹ trên vai bộ đồ EVA (đồng đội Chris Cassidy, dù cùng chuyến EVA-23 ngày 16/7/2013) trong khi lời vẫn đang theo mạch đại từ *"Er"* nói về Luca Parmitano (cờ Ý hiện ngay ở 00:15). | Đổi hoặc cắt ngắn đoạn `00:09–00:10` sang góc quay không lộ cờ Mỹ (hoặc góc quay có cờ Ý của Parmitano). |
| 00:33–00:36 | nhẹ | Lời cao trào nói *"Das Wasser schiebt sich über seine Nase."* (Nước trượt lên phủ mũi), nhưng hình minh họa đầu mô hình trong mũ bảo hiểm hoàn toàn khô ráo, không thể hiện lớp hay khối nước nào quanh mũi/mặt. | Bổ sung lớp hiệu ứng/đồ họa nước dâng phủ lên vùng mũi trên nền minh họa mũ bảo hiểm, hoặc đổi sang cảnh minh họa có yếu tố nước rõ ràng hơn. |
| 00:38 | nhẹ | Xuất hiện một vạch sọc đen ngang mảnh cắt toàn khung hình ở khoảng 1/4 phía trên (nhiễu đường quét băng nguồn NASA TV). | Dời nhẹ điểm cắt `in`/`out` vài khung để tránh khung có vạch đen. |
| 00:53 | nhẹ | Tại điểm cú rẽ `[RẼ]` trước câu *"Und Parmitano hat recht."*, nhạc nền vẫn chạy liên tục từ `00:49` tới hết chương, không tắt hẳn trước cú lật theo tờ luật. | Tạo khoảng lặng tắt nhạc gọn khoảng 0,5–1 giây ngay trước *"Und Parmitano hat recht."* rồi vào lại nhạc nhẹ. |
| 00:54 | nhẹ | Ảnh chân dung studio Luca Parmitano cười tươi ngược sắc thái với câu *"beinahe ertrunken"* (suýt chết đuối) ngay trước đó; đồng thời cảnh rất ngắn (trên mẫu 1 khung/giây chỉ thấy ở đúng mốc `00:54`, không thấy ở `00:53` hay `00:55`), tạo cảm giác chớp vội. | Kiểm tra độ dài thực tế trong `edl.json` đảm bảo ≥ 1,0 giây; nên thay bằng hình tư liệu/chân dung sắc thái nghiêm túc hơn (hoặc kéo dài ~2,5–3 giây/bỏ hẳn để nối thẳng sang trang báo cáo NASA). |

#### 2. Đánh giá chi tiết từng mục (theo `docs/qc-checklist.md`)

- **Hình khớp lời, đúng lúc (22/25):** Mạch hình chung bám sát lời đọc (POV ngoài ISS → toàn cảnh EVA-23 → cận mặt Parmitano trong mũ có cờ Ý → EVA-23 → bộ đồ → Trái Đất ban đêm khi Mặt Trời lặn → O-Ton thao tác cáp → phòng điều khiển 2013 → báo cáo điều tra NASA). Trừ 3 điểm cho cảnh minh họa `00:33–00:36` thiếu hình ảnh nước phủ mũi và cảnh `00:54` ảnh cười tươi lệch sắc thái nghiêm trọng.
- **Âm thanh (19/20):** Giọng Konrad rõ ràng, nhạc nền trầm vừa phải và luôn nằm dưới giọng; SFX tiết chế; nhạc tắt hẳn sạch sẽ trong toàn bộ tiếng gốc `o01` (`00:41–00:48.5`), tiếng gốc Luca Parmitano rõ ràng. Trừ 1 điểm do nhạc chưa tắt hẳn ở cú rẽ `[RẼ]` lúc `00:53`.
- **Chữ trên hình (15/15):**
  - Thẻ thông tin `16. Juli 2013 · ISS` (`00:05.7`, ~3,5 giây): khớp chính xác kịch bản/`facts.md`, mang thông tin mới, xuất hiện sau cú cắt mở đầu nên không che hình mở, một dòng gọn góc dưới trái kiểu phim tài liệu, dễ đọc, không va logo.
  - Phụ đề tiếng gốc `o01` (`00:42–00:48`): đúng nội dung tiếng gốc, tối đa 2 dòng/khối, không ngoặc kép; tên + ngày `Luca Parmitano · 16. Juli 2013` hiện đúng ở khối đầu, rõ ràng, không lặp ở khối 2.
  - Không có nhãn cấm (`Symbolbild`, nhãn AI, credit/nguồn), không có thẻ chương hay thanh dòng thời gian (đúng luật cho `ch00`).
- **Chuyển động, điểm cắt, không rác tư liệu (13/15):** Cảnh mở ấn tượng, lần chuyển cảnh đầu ở `~00:05.7` (đạt chuẩn 5–8 giây); chuyển động camera trên ảnh tĩnh mượt; Logo R hiện liên tục ở mọi khung từ `00:00` đến `00:59` (kể cả trên nền sáng `00:24–00:27` và `00:55–00:59`). Trừ 2 điểm cho 2 khung có vạch đen ngang (`00:02`, `00:38`) và nhịp cắt chớp ngắn ở `00:54`.
- **Đúng thời đại, đúng vật (14/15):** Toàn bộ tư liệu đúng năm 2013 và đúng sứ mệnh Expedition 36 / EVA-23 (kể cả phòng điều khiển ở `00:49–00:53` có phù hiệu `MISSION OPERATIONS` và `ATV-4 Albert Einstein / ESA` năm 2013; trang `1.4 Executive Summary` đúng báo cáo NASA MIB). Trừ 1 điểm cho chi tiết thoáng lộ cờ Mỹ của Cassidy ở `00:09–00:10`.
- **Giọng đọc đúng (10/10):** Đọc trôi chảy, tự nhiên, đúng ngày/số tiếng Đức (`16. Juli 2013`, `anderthalb Liter`), không nuốt hay lặp chữ; các tên riêng `Luca Parmitano`, `Raumstation ISS`, `ISS`, `Trinkbeutel` phát âm chuẩn khớp hoàn toàn với `qa/lexicon_ok.md`.

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
