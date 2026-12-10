Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch09_20261210-204714/video.mp4) (2:21,70; 1280×720) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch09_20261210-204714/audio.mp3) của chương **ch09 – „Der zweite Spiegel“** (*Chiếc gương thứ hai*).

### Bảng lỗi ghi nhận

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:06 | nhẹ | Sa bàn phòng sạch Rochester đặt hai khối gương cắt nền lơ lửng giữa không trung không có giá đỡ, và cả hai vẫn mang logo NASA từ ảnh thật cụm kính Roman sau chuyển giao. | Nếu chỉnh sa bàn, đặt thêm bệ/giá đỡ hoặc thay bằng tư liệu phần cứng trên xe đẩy cho tự nhiên hơn. |
| 00:21–00:23 | nhẹ | Ảnh ghép bề mặt sao Hỏa (Valles Marineris) còn sót hai góc/dải đen chéo ở mép trên trái và mép trên phải do chưa phóng đủ lấp khung 16:9 (`review-brief.md` mục 4, 10d). | Phóng to (`scale` thêm ~15–20%) để cắt sạch phần viền đen hai mép. |
| 01:23 | nhẹ | Cảnh nhìn vào lòng ống kính rất tối và chớp quá ngắn (~1 giây) chen giữa hai cảnh sáng (phòng sạch 01:22 và bảo tàng 01:24), gây cảm giác nháy hình, khó nhận diện chủ thể (cần rà lại trong `edl.json` bảo đảm không dưới 1,0 giây). | Bỏ cảnh chớp tối này (kéo dài cảnh phòng sạch 01:15–01:22 sang 01:23) hoặc thay bằng cảnh rõ chủ thể dài ≥ 1,5 giây. |
| 01:24–01:28 | nhẹ | Hình đứng thay là vệ tinh do thám KH-9 Hexagon (thập niên 1970–1980, chụp phim) trưng bày lộ rõ trong bảo tàng (có bảng thuyết minh, rào chắn, máy bay phía sau); lời không khẳng định đây là chiếc gương thứ hai nên không sai nặng, nhưng hơi lệch thế hệ so với phần cứng quang học cuối thập niên 1990 / đầu 2000. | Đổi sang cảnh phần cứng phủ bạt trong phòng sạch / kho tối hoặc sa bàn ẩn danh nếu muốn đồng bộ thời đại và không khí điều tra hơn. |
| 02:04–02:21 | nhẹ | Vùng màn hình kết (end screen ~18,7 giây, để trống không chữ là đúng thiết kế) bị tắt hẳn nhạc từ mốc ~02:04, để lại ~17,5 giây hoàn toàn im lặng; nền ảnh Hubble chỉ hạ sáng nhẹ nên vùng giấy bạc vẫn hơi sáng/rối dưới thẻ kết YouTube. | Kéo dài đuôi nhạc nền nhẹ dịu tới khoảng 02:19–02:21 rồi mới mờ tắt hẳn, đồng thời hạ sáng nền ảnh Hubble thêm ~20–30%. |

### Nhận xét chi tiết theo từng hạng mục

1. **Hình khớp lời, đúng lúc (24/25)**: Nhịp hình bám sát lời đọc — sa bàn sao Hỏa bật chú thích `≈ 4× SCHÄRFER` đúng câu so sánh HiRISE (00:13), khung 4 góc bắt vào Trái Đất đúng câu *„Nur eben nicht auf die Erde“* (*Chỉ là không nhìn về Trái Đất*, 00:30), cắt đúng Shawn Domagal-Goldman trước và trong O-TON `o04` (00:37–00:47), sa bàn kho tối khớp câu bỏ phần cứng thừa và lỗi gương (00:52–01:14), bộ 7 ảnh đầu khớp câu kết gương nhìn mọi hướng (01:48–01:52), ảnh Hubble khớp cầu nối sang tập trước (01:53–02:02). Chỉ có cú chớp tối ở 01:23 hơi hẫng.
2. **Âm thanh (19/20)**: Nhạc nền giữ mức êm dưới giọng Konrad; nhạc tắt hoàn toàn đúng lúc cho O-TON `o04` (00:43–00:47) rồi vào lại mượt ở 00:48; tiếng gốc Shawn Domagal-Goldman rõ ràng; SFX tiết chế. Điểm trừ duy nhất là phần màn hình kết (02:04–02:21) im lặng hoàn toàn sau khi nhạc tắt sớm.
3. **Chữ trên hình (15/15)**:
   - Tên chương `Der zweite Spiegel` (00:00–00:02) đúng luật (không „KAPITEL“, không số chương).
   - Thanh dòng thời gian `2011 ——— heute` (00:03–02:02, mờ tắt ở 02:03) gọn, mảnh, khớp mốc yêu cầu, không đè phụ đề.
   - Phụ đề O-TON `o04` (00:43–00:47): tối đa 2 dòng, không ngoặc kép, dịch chuẩn so với lời tiếng Anh, có tên người nói + năm `Shawn Domagal-Goldman · 2026` khớp `oton.yaml`, đọc rõ ở cỡ điện thoại.
   - Đồ họa v5.9 trên sa bàn (`ROMAN / heute am Punkt L2`, `≈ 4× SCHÄRFER / als HiRISE (MRO)`, `SPIEGELFEHLER / eines der übrigen`, `TELESKOP 2 / Verbleib unbekannt` và các khung 4 góc): toàn bộ đặt ở vùng trống bằng đường gập 45° hoặc khung 4 góc, không chữ nào đè chủ thể hay chạm nhau, không vòng tròn nét đứt.
   - Không có nhãn `Symbolbild`, không chữ báo AI, không chữ nguồn/credit. Logo **R** hiện liên tục suốt 00:00–02:21.
4. **Chuyển động, điểm cắt, không rác tư liệu (13/15)**: Chuyển động camera mượt, không nhiễu băng VHS, không watermark đài ngoài, không lặp clip. Trừ lỗi viền đen mép trên ảnh sao Hỏa (00:21–00:23) và cú cắt chớp tối 01:23.
5. **Đúng thời đại, đúng vật (13/15)**: Tư liệu phòng sạch Roman, họp báo tháng 7/2026, bộ 7 ảnh đầu và Hubble đều chuẩn xác. Trừ hai điểm nhẹ ở sa bàn gương lơ lửng (00:00–00:06) và ảnh đứng thay KH-9 Hexagon trong bảo tàng (01:24–01:28).
6. **Giọng đọc đúng (10/10)**: Phát âm chuẩn và nhất quán toàn bộ tên riêng/thuật ngữ (`Rochester`, `Roman` đọc *„Rohmen“*, `L2`, `HiRISE`, `Mars Reconnaissance Orbiter`, `Shawn Domagal-Goldman`, `Scientific American`, `NRO` đọc *„En-Er-O“*, `Hubble`), ngữ điệu câu hỏi tranh luận (01:32–01:40) và câu cầu nối cuối (01:53–02:02) tự nhiên, không nuốt chữ, không lặp chữ.

### Tổng hợp điểm

| Mục | Điểm |
|---|---:|
| Hình khớp lời, đúng lúc | 24 / 25 |
| Âm thanh | 19 / 20 |
| Chữ trên hình | 15 / 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 13 / 15 |
| Đúng thời đại, đúng vật | 13 / 15 |
| Giọng đọc đúng | 10 / 10 |
| **Tổng** | **94 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
