Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-114819/video.mp4) (720p, 103 giây) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-114819/audio.mp3) (103 giây) của chương **ch01 – Der Graben** (tập E005).

### Bảng lỗi ghi nhận

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:28–00:47 & 01:31–01:38 | Nhẹ | Chân dung tách nền Steve Bales bị cháy sáng / gắt tương phản (khuôn mặt trắng bệch, mắt và miệng bệt đen, mép má phải hơi gắt), lệch chất lượng và tông sắc rõ so với chân dung Garman, Kranz, Duke. | Thay bằng bản ảnh gốc NASA có đủ dải xám trung tính hơn, cắt nền lại và làm mềm mép (`check_cutout.py --soften`), chỉnh lớp đồng bộ tông/hạt chung. |
| 00:50–00:59 | Nhẹ | Lặp ảnh tư liệu: dùng lại đúng tấm ảnh bàn điều khiển vừa chiếu toàn màn hình ở 00:18–00:27 (cách nhau chỉ 23 giây). Ngoài ra, đồ họa `NEBENRÄUME` chỉ là khung dây trống và không có đường nối sang `KONTROLLRAUM` để minh họa cho câu lời „sprechen über eine eigene Leitung mit ihren Kollegen vorn“. | Đổi ảnh phần `KONTROLLRAUM` sang một ảnh phòng điều khiển khác chưa dùng; thêm đường nối có mũi tên/nhịp tín hiệu giữa `NEBENRÄUME` và `KONTROLLRAUM` (hoặc dùng ảnh cắt nền/tư liệu phòng sau) để khớp ý „eigene Leitung“. |
| 01:31–01:38 | Nhẹ | Sơ đồ chuỗi 4 người mất cân đối tỉ lệ: chân dung Charlie Duke to hơn rõ (~1,4–1,5 lần cỡ đầu) và đặt thấp hơn so với Garman, Bales, Kranz, kiểu mờ viền bầu dục cũng khác 3 ảnh còn lại. | Chuẩn hóa cùng cỡ đầu, cùng đường căn ngang và cùng kiểu cắt/mờ chân ảnh cho cả 4 nhân vật. |
| 01:36–01:38 | Nhẹ | Lời đọc „Duke zum Mond“ nhưng sơ đồ chuỗi dừng lại ở chữ `DUKE`, không có đường nối/mũi tên hướng sang phải tới Mặt Trăng (`MOND`). | Thêm nét nối sang biểu tượng/nhãn `MOND` ở mép phải vào mốc 01:37 để khép trọn chuỗi quyết định khớp lời. |

### Nhận xét nhanh theo từng mục

- **Hình khớp lời & tỉ lệ tư liệu thật**: Tư liệu thật (video + ảnh gốc có chuyển động camera) đạt ~59/103 giây (~57%, đạt sàn riêng ≥ 55% của tập E005); khối đồ họa dài nhất 20 giây (00:28–00:47, trong giới hạn ≤ 30 giây). Cảnh đổi đúng nhịp kể; 01:05–01:09 dùng ảnh Jack Garman bắt tay lúc trẻ (nhận ra rõ nhờ chi tiết „24 Jahre alt“). Không có chú thích hình khó hiểu và các hình đều tự rõ, đúng luật.
- **Âm thanh**: Nhạc nền êm, giữ dưới giọng tốt suốt 103 giây, không lấn giọng; SFX ở các nhịp hiện mốc thời gian/chuỗi rất tiết chế; chương này không có tiếng gốc (`[O-TON]`).
- **Chữ trên hình & Logo R**: Tên chương `Der Graben` (00:00–00:02) đúng luật (không chữ „KAPITEL“, không số chương), đọc rõ. Các chữ trên đồ họa (`1942`, `1964`, `1966`, `KONTROLLRAUM`, `NEBENRÄUME`, `GARMAN`, `BALES`, `KRANZ`, `DUKE`) rõ, không chép lời, không nhãn AI, không „Symbolbild“, không chữ nguồn/credit. Logo R góc phải trên hiện liên tục từ 00:00 đến hết 01:42, không bị chữ đè.
- **Chuyển động, điểm cắt & thời đại**: Không khung đen, không nhiễu băng, không viền đen 4:3, không cảnh dưới 1 giây hay cảnh tư liệu dài quá 12 giây. Toàn bộ tư liệu phòng điều khiển Houston, phòng máy tính IBM và 4 nhân vật (Bales, Garman, Kranz, Duke) đúng thời đại Apollo 1969.
- **Giọng đọc**: Rõ, tự nhiên, không vấp/nuốt chữ; mọi tên riêng (`Houston`, `Trench`, `Guidance Officer`, `GUIDO`, `Steve Bales`, `Ottumwa`, `Iowa`, `Jack Garman`, `Gene Kranz`, `Capcom`, `Charlie Duke`/`Duke`) khớp đúng và nhất quán với cách đọc đã duyệt trong `qa/lexicon_ok.md`.

### Bảng điểm (thang 100 – mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 23 / 25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 / 20 |
| Chữ trên hình | 15 / 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 11 / 15 |
| Đúng thời đại, đúng vật | 15 / 15 |
| Giọng đọc đúng | 10 / 10 |
| **Tổng** | **94 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
