### Kiểm nháp chương `ch04` (*Übelkeit an Bord* – Buồn nôn trên tàu), tập E001
- Media đã xem và nghe trực tiếp: [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch04_20261205-144720/video.mp4) (1280×720, 30 fps, 53,8 giây) và [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch04_20261205-144720/audio.mp3) (48 kHz stereo, 53,8 giây). Chương không có tiếng gốc (`[O-TON]`), không dùng ảnh AI.

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:05 | nhẹ | Lời kể Frank Borman bị ốm và uống thuốc ngủ, nhưng hình mở đầu là cảnh phi hành gia (dáng mặt giống Jim Lovell) khá tỉnh táo, đang cầm cuộn băng/bút thao tác trong ánh sáng rõ; khớp tâm trạng chưa thật sát bằng cảnh khoang tối ở 00:06–00:11. | Nếu có thể trau chuốt thêm ở vòng dựng sau: đổi cảnh khoang tối (00:06–00:11) lên mở đầu, hoặc đưa cảnh thao tác vật trôi (00:00–00:05) xuống đoạn 00:14–00:18 ("Alles, was nicht festgehalten wird, schwebt durch die Kabine"). |
| 00:20–00:24 | nhẹ | Cảnh phòng điều khiển Houston bắt đầu từ 00:20, nhưng nhãn `Kontrollraum Houston, Dezember 1968` tới tận 00:25 (cảnh phòng điều khiển thứ hai) mới hiện. | Dời mốc hiện nhãn `Kontrollraum Houston, Dezember 1968` sớm lên 00:20 để đồng bộ ngay khi chuyển sang bối cảnh phòng điều khiển. |
| 00:43–00:45 | nhẹ | **Nhảy hình (jump cut)** rõ trong đoạn `Mond, Apollo 8, Dezember 1968`: ở 00:43 Mặt Trăng trôi lên bị cắt mất đỉnh ở mép trên khung hình, sang 00:44 đột ngột nhảy xuống sát mép dưới với cùng cỡ hình/màu phim (kéo dài ~2 giây) kèm một chấm sáng nhỏ (bụi phim/phản xạ) bên trái Mặt Trăng ở 00:44. | Cắt bỏ đoạn từ ~00:43 (trước khi Mặt Trăng bị xén mép trên) đến 00:45: kéo dài đoạn trước (00:39–00:42, làm chậm nhẹ hoặc cắt sớm sang cảnh bề mặt Mặt Trăng ở 00:43–00:44), hoặc chọn đoạn clip Mặt Trăng khác không bị dính mối nối nhảy khung. |
| 00:47–00:48 | nhẹ | Giọng đọc `"Ortszeit Houston"` (giờ địa phương Houston) trong khi `script.de.md` ghi `"Houstoner Zeit"`. Nghe tự nhiên, phát âm chuẩn và đúng nghĩa (nhiều khả năng do thay thế chủ đích qua từ điển phát âm để tránh TTS đọc lỗi từ "Houstoner"). | Không cần tạo lại giọng; chỉ ghi chú đồng bộ lại chữ trong `script.de.md` nếu muốn khớp 100% văn bản. |
| 00:49–00:52 | nhẹ | Ở câu chốt dẫn sang chương 5 (*"Apollo 8 verschwindet hinter dem Mond."* – Apollo 8 biến mất sau lưng Mặt Trăng), nhạc nền vẫn giữ đều tới hết câu mới nhỏ dần, và hình đang bay trên phần bề mặt sáng của Mặt Trăng. | Có thể hạ nhạc sớm hơn ~1–1,5 giây (hạ thêm 3–4 dB từ mốc 00:49) để tăng cảm giác rơi vào khoảng lặng trước chương *Funkstille* (Mất liên lạc). |

### Chấm điểm theo thang `docs/qc-checklist.md` (mục Chương)

| Mục | Điểm | Nhận xét ngắn |
|---|---:|---|
| Hình khớp lời, đúng lúc | 22/25 | Nhịp chuyển cảnh khớp tốt các móc đổi ý (00:20 phòng điều khiển, 00:32 quay lại khoang tàu, 00:39 Mặt Trăng); trừ nhẹ đoạn mở đầu 00:00–00:05 chưa thật khớp tâm trạng ốm/ngủ. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19/20 | Giọng Konrad nổi rõ, nhạc nền êm dưới giọng, SFX rất tiết chế, khoảng nghỉ `[RẼ]` tại 00:38–00:39 gọn; trừ rất nhẹ phần kết 00:49–00:52 có thể hạ nhạc sớm hơn chút. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 14/15 | Tên chương `KAPITEL 4 / Übelkeit an Bord` (00:00–00:02) rõ, nổi trên nền tối, không đè nhãn; trừ nhẹ mốc hiện nhãn phòng điều khiển trễ 5 giây (00:25 thay vì 00:20). |
| Chuyển động, điểm cắt, không rác tư liệu | 12/15 | Khung 16:9 sạch, không viền đen 4:3, không logo đài, không lặp clip, thời lượng từng cảnh hợp lý (3–8 giây); trừ lỗi jump cut + chấm bụi ở 00:43–00:45. |
| Đúng thời đại, đúng vật | 15/15 | Toàn bộ là phim 16mm NASA đúng thời Apollo 8 tháng 12/1968 (phù hiệu hình khiên Apollo 8 trong khoang, phòng điều khiển Houston màn hình CRT, pha sáng bên phải Mặt Trăng đúng thiên văn cuối tháng 12/1968). |
| Giọng đọc đúng | 9/10 | Tên riêng (*Frank Borman*, *Houston*, *Apollo 8*), số và ngày tháng (*19*, *24. Dezember*, *vier Uhr morgens*) đọc chuẩn, ngữ điệu câu hỏi tự nhiên, không lặp hay nuốt chữ; chỉ lệch 1 cụm đồng nghĩa (`Ortszeit Houston` / `Houstoner Zeit`) ở 00:47. |
| **Tổng** | **91/100** | Không có lỗi nặng; chỉ có vài lỗi nhẹ, nổi bật nhất là jump cut Mặt Trăng ở 00:43–00:45 (khuyến nghị tỉa lại nếu tiện). |

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0
