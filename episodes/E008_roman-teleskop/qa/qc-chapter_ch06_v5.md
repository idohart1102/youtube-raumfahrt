Báo cáo kiểm nháp chương **ch06** („7:26 Uhr, Startrampe 39A“, thời lượng 141,0 giây) từ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261211-010347/video.mp4) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261211-010347/audio.mp3). Đã xem toàn bộ hình và nghe toàn bộ tiếng trực tiếp.

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:05–00:08 | nhẹ | Thẻ địa điểm „KENNEDY SPACE CENTER · FLORIDA / LC-39A“ trùng thông tin lời đọc ngay lúc đó („Kennedy Space Center, Florida. Startrampe 39A.“) và lặp lại „39A“ chỉ 2 giây sau tên chương „7:26 Uhr, Startrampe 39A“, không bổ sung thông tin mới (thẻ đặt sạch, không đè chủ thể hay thanh chương). | Bỏ thẻ này ở 00:05–00:08 hoặc đổi sang thông tin mới ngắn gọn hơn nếu cần. |
| 00:14–00:15 | nhẹ | Lời kể „Die Solarzellen werden gereinigt“ (làm sạch pin mặt trời), nhưng hình cho thấy kỹ thuật viên chiếu đèn UV kiểm tra bề mặt cấu trúc ô khung của tàu Roman chứ không phải thao tác lau trực tiếp bề mặt tấm pin mặt trời. | Nếu có đoạn tư liệu lau trực tiếp tấm pin mặt trời của Roman thì thay vào; không có thì có thể giữ vì vẫn là công đoạn kiểm tra độ sạch phòng sạch của đúng tàu Roman. |
| 01:58–02:09 | nhẹ | Cảnh sa bàn thứ hai (tổng 15 giây, 01:55–02:09) giữ nguyên bố cục tĩnh trong khoảng 11 giây cuối sau khi 3 tia vẽ xong, khiến nhịp hơi chùng khi lời chuyển sang nhắc „Webb-Teleskop“ (02:03) và 5 năm khảo sát bầu trời (02:06–02:09). | Thêm chuyển động đồ họa nhẹ (ví dụ chùm quét trường nhìn hướng ra không gian sâu ở 02:06–02:09) hoặc cắt sang một cảnh chuyển ngắn khi nhắc Webb/khảo sát bầu trời. |
| 02:14–02:15 | nhẹ | Điểm cắt nhảy hình nhẹ (jump cut) giữa hai cảnh kề nhau của cụm quang học Coronagraph (CGI) quay từ gần như cùng một góc máy cố định nhìn từ trên xuống, chỉ đổi vị trí kỹ thuật viên và độ phóng. | Đổi một trong hai đoạn sang góc máy khác (cận chi tiết hoặc góc ngang) của cụm CGI để cắt mượt hơn. |

### Đánh giá theo thang điểm (`docs/qc-checklist.md`)

1. **Hình khớp lời, đúng lúc (23/25)**: Toàn bộ chuỗi tiền phóng (gắn bảng tên Roman, đóng vào fairing, chở ra bệ phóng, Falcon Heavy, đếm ngược, bùng lửa cất cánh, tách hai booster bên, tách tầng giữa, Roman tách khỏi tầng trên), nhân vật (Julie McEnery, Jared Isaacman tại phòng điều khiển WFI), sa bàn L2 và cụm CGI cuối chương khớp lời sát và đúng nhịp. Trừ nhẹ 2 điểm cho 00:14–00:15 và nhịp tĩnh 02:03–02:09.
2. **Âm thanh (20/20)**: Nhạc nền êm dưới giọng Konrad, không lấn giọng. Nhạc tắt hẳn trong suốt tiếng gốc `o08` (00:45–00:56) và ngắt chuyển nhịp rõ trước cú rẽ `[RẼ]` (02:09–02:10). Tiếng gốc NASA đếm ngược rõ ràng, SFX tiết chế.
3. **Chữ trên hình (14/15)**:
   - Tên chương „7:26 Uhr, Startrampe 39A“ (00:00–00:03) đúng luật (không „KAPITEL“, không số chương).
   - Thanh dòng thời gian chương `30.08.2026 · 7:26` → `+31 min` chạy suốt từ 00:04 đến hết chương, mảnh gọn ở dải đáy 40 px, không đè chữ hay chủ thể.
   - Phụ đề tiếng gốc `o08` (00:45–00:56) đúng nội dung `oton.yaml`, 2 dòng, không ngoặc kép, có đủ vai trò + nguồn + năm („Sprecher, NASA-Livestream · 2026“), đọc rõ ở cỡ điện thoại và không chạm thanh chương.
   - Đồ họa v5.9 ở sa bàn L2 (01:42–02:09) đạt chuẩn: chú thích kỹ thuật `LAGRANGE-PUNKT L2 / System Sonne-Erde` có đường neo + đoạn chéo 45° đặt ở vùng trống, khung 4 góc quanh Trái Đất – Mặt Trăng sạch sẽ, không vòng tròn nét đứt, không chữ đè chủ thể, chủ thể cách đáy xa (> 180 px). Không có chữ nguồn, nhãn loại hình hay chữ báo AI.
   - Trừ 1 điểm cho thẻ địa điểm hơi lặp ở 00:05–00:08.
4. **Chuyển động, điểm cắt, không rác tư liệu (13/15)**: Chuyển động mượt, không khung đen, không nhiễu băng, không viền 4:3, không cảnh dưới 1 giây, tổng khối sa bàn liền 28 giây (≤ 30 giây). Logo R hiện đủ ở mọi khung từ 00:00 đến 02:20. Trừ 2 điểm cho jump cut nhẹ ở 02:14–02:15 và đoạn hơi tĩnh 01:58–02:09.
5. **Đúng thời đại, đúng vật (15/15)**: Đúng tàu Roman, đúng Falcon Heavy 3 tầng đầu, đúng Julie McEnery và Jared Isaacman, đúng phòng điều khiển sứ mệnh (có bảng `WFI`), đúng cụm Coronagraph (CGI). Sa bàn L2 đúng vị trí phía khuất Mặt Trời và đúng hướng ánh sáng từ trái sang phải.
6. **Giọng đọc đúng (10/10)**: Giọng Konrad rõ ràng, tự nhiên, không nuốt chữ, không lặp hay vỡ tiếng. Tất cả tên riêng, viết tắt, ngày giờ (`Kennedy Space Center`, `Startrampe 39A`, `Falcon Heavy`, `SpaceX`, `Roman`, `7:26 Uhr`, `13:26 Uhr`, `Booster`, `NRO`, `Julie McEnery`, `Jared Isaacman`, `NASA`, `Lagrange-Punkt L2`, `Webb-Teleskop`) đều phát âm chuẩn và nhất quán theo `qa/lexicon_ok.md`.

KẾT LUẬN: ĐẠT; ĐIỂM: 95; LỖI NẶNG: 0
