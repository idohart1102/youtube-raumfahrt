### Kiểm tra nháp chương `ch00` (tập E007 · `parmitano-eva23`, dài 60,3 s)

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch00_20261208-213500/video.mp4) (1280×720, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch00_20261208-213500/audio.mp3) (48 kHz stereo).

#### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:28–00:32 | nặng | **Hình ngược trạng thái lời ở điểm then chốt của hook**: lời khẳng định *"Dann geht über der Station die Sonne unter, und um ihn herum wird es schwarz"* (Mặt Trời lặn, xung quanh tối đen), nhưng hình lại là cận tay cắm cáp lên vỏ trạm `NOD3/C1-01` **sáng trưng dưới nắng**. Cảnh này cũng trùng góc/thao tác với đoạn `00:41–00:45` ngay sau đó 9 giây. | Đổi đoạn tư liệu sang cảnh Mặt Trời lặn trên quỹ đạo ISS hoặc cảnh EVA trong bóng tối (night pass) để khớp đúng nghĩa tối đen và hết lặp cảnh `NOD3/C1-01`. |
| 00:33–00:36 | nặng | **Hình không khớp lời và lệch bối cảnh/sắc thái ở cao trào hook**: ngay sau câu trời tối đen, lời kể *"Das Wasser schiebt sich über seine Nase"* (nước dâng qua mũi), nhưng hình là ảnh **sáng trưng** phi hành gia cầm máy ảnh `AF NIKKOR` che kín mũi/mặt như đang chụp ảnh. | Đổi sang khung cận mũ/kính bảo hiểm tối màu hoặc ánh sáng yếu (không cầm máy ảnh che mặt), đồng bộ với cảnh trời tối ngay trước đó. |
| 00:41.0 | nhẹ | **Cắt dư đầu tiếng gốc `o01`**: lọt một âm bị cắt cụt (*"...work"*) từ câu đàm thoại trước ngay trước khi Parmitano nói *"And Chris and Shane, FYI..."*. Ngoài ra `o01` chưa khai `speaker_absent` trong `oton.yaml` dù 3 giây đầu chỉ thấy bàn tay cắm cáp (không thấy người nói). | Dời mốc `in` của `o01` tiến thêm ~0,5–0,6 s (từ `192.5` lên khoảng `193.0–193.1`) để cắt sạch chữ thừa đầu; bổ sung `speaker_absent` cho `o01` nếu giữ góc camera mũ. |
| 00:54 | nhẹ | **Nhạc chưa tắt trước cú rẽ `[RẼ]`**: kịch bản đặt `[RẼ]` ở *"Und Parmitano hat recht."*, nhưng nhạc nền vào lại từ `00:50` vẫn chạy liền mạch qua `00:54`, không tạo khoảng lặng/ngắt nhịp trước cú lật. | Giữ nhạc tắt tới sau `00:54` hoặc cắt/hạ nhạc mạnh 1–1,5 s ngay trước câu *"Und Parmitano hat recht."* rồi mới nối lại nhẹ. |
| 00:56–01:00 | nhẹ | **Chữ tư liệu nằm dưới logo R & dải tối dọc mép trái**: trên sơ đồ `Figure 3-1`, các nhãn chữ tư liệu (`Communications carrier assembly`, `Disposable in-suit drink bag`) chạy ngay dưới logo R góc phải trên; mép trái còn dải tối/đen dọc rộng (~25% khung), mép phải bị cắt cụt chữ. | Thay bằng cảnh tư liệu EVA/bộ đồ EMU phủ kín 16:9 (hoặc cắt khung/dựng minh họa tiếng Đức sạch) không có dải đen dọc và không để chữ nằm dưới vùng logo R. |
| 00:56–01:00 | nhẹ | **Chữ tiếng Anh của tài liệu nguồn chiếm >15% khung hình kéo dài >4 s**: tiêu đề lớn (`Figure 3-1. NASA EMU High-Level Description...`) và ~30 nhãn kỹ thuật nhỏ bằng tiếng Anh dày đặc, khó đọc ở cỡ điện thoại, không cần cho lời *"Das Wasser kommt nicht aus seinem Trinkbeutel."* | Bỏ trang sơ đồ tiếng Anh dày chữ này, đổi sang tư liệu cận bộ đồ/túi nước sạch chữ hoặc minh họa tiếng Đức ngắn gọn. |
| 00:02, 00:29, 00:38 | nhẹ | **Vệt sọc ngang đen ngắn** (nhiễu sóng truyền camera mũ NASA), rõ nhất ở `00:38` chạy ngang toàn khung. | `00:29` sẽ tự hết khi thay cảnh `00:28–00:32`; với `00:02` và `00:38`, dịch nhẹ điểm cắt 1–2 khung nếu đoạn gốc kế bên sạch (không bắt buộc nếu là lỗi cố hữu của clip gốc không tránh được). |

#### Kiểm tra riêng các hạng mục bắt buộc
- **Cảnh mở & nhịp cắt đầu**: Cảnh mở `00:00–00:05.7` rõ chủ thể (tay găng phi hành gia ngoài ISS), lần chuyển cảnh đầu ở `~00:05.7` nằm đúng khoảng 5–8 s; không có cảnh dưới 1 s hay chuỗi >3 cảnh dưới 2 s.
- **Logo R**: Hiện liên tục ở góc phải trên mọi khung từ `00:00` đến `01:00` (không báo lỗi tương phản thấp trên nền sáng; chỉ ghi lỗi chữ tư liệu đè dưới logo ở `00:56–01:00`).
- **Thẻ thông tin `00:05.7 s00_02 [time]` (`16. Juli 2013 · ISS`, 3,5 s)**: ĐẠT — đúng dữ kiện kịch bản/`facts.md`, một dòng gọn kiểu phim tài liệu ở góc dưới trái, hợp lệ trong 8 giây đầu, không che hình mở (hiện đúng nhịp chuyển cảnh đầu), không đè phụ đề hay logo R.
- **Chú thích hình & thanh dòng thời gian chương**: `ch00` không có chú thích và không có thanh chương (đúng luật, thanh chương áp từ `ch01`).
- **Phụ đề tiếng gốc `o01` (`00:41–00:49`)**: ĐẠT — đúng lời dịch, ≤ 2 dòng, không ngoặc kép, dòng tên + ngày (`Luca Parmitano · 16. Juli 2013`) chỉ hiện ở khối đầu và đọc rõ trên điện thoại; nhạc tắt sạch suốt `o01`.
- **Đúng thời đại, đúng vật**: Toàn bộ tư liệu chuẩn giai đoạn Expedition 36 / EVA-23 năm 2013 (vỏ `NOD3/C1-01`, cờ Ý của Parmitano, phòng điều khiển Houston có logo `ATV-4`, sơ đồ đúng bộ đồ EMU).
- **Giọng đọc**: Rõ, tự nhiên, đúng số/ngày/năm tiếng Đức (`16. Juli 2013`), các tên riêng (`Luca Parmitano`, `Raumstation ISS`, `ISS`, `Trinkbeutel`) đúng chuẩn đã duyệt trong `qa/lexicon_ok.md`, không lặp hay nuốt chữ.

#### Bảng điểm (thang 100)
- Hình khớp lời, đúng lúc: **14 / 25**
- Âm thanh (nhạc, SFX, tiếng gốc): **17 / 20**
- Chữ trên hình (thẻ thông tin, phụ đề, chữ tư liệu): **11 / 15**
- Chuyển động, điểm cắt, không rác tư liệu: **12 / 15**
- Đúng thời đại, đúng vật: **15 / 15**
- Giọng đọc đúng: **10 / 10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 2
