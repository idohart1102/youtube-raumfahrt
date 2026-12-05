Đã xem toàn bộ hình [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8. niche Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch06_20261205-152627/video.mp4) (720p, 30 fps, 02:21.20) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8. niche Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch06_20261205-152627/audio.mp3) (02:21.20) của chương `ch06` (*Heiligabend im Mondorbit* — Đêm Giáng sinh trên quỹ đạo Mặt Trăng), đối chiếu với kịch bản và `oton.yaml`.

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 0:02–0:05 | Nhẹ | Thẻ `10 Mondumläufe / 20 Std. 11 Min. im Mondorbit` hiện lên lúc `0:02` khi tên chương `KAPITEL 6 / Heiligabend im Mondorbit` chưa tắt hẳn (hai cụm chữ cùng hiện gây rối); dòng chính lặp lại ý lời đọc (*„Zehn Runden um den Mond“*); thẻ còn kéo dài qua điểm cắt cảnh ở `0:05`, đè lên cảnh khoang tàu khi lời đã chuyển sang câu chụp bề mặt. | Dời thẻ hiện sau khi tên chương tắt hẳn và kết thúc trước điểm cắt `0:05` (tầm `0:02.5–0:04.5`), hoặc rút gọn chỉ giữ thông tin bổ sung `20 Std. 11 Min. im Mondorbit` để không chép lại lời. |
| 0:35–0:38 | Nhẹ | Trong `o03`, Trái Đất mọc ngay sát mép trên hộp phụ đề nên khung hình hơi chật (vẫn nhìn thấy rõ Trái Đất nhưng khoảng thở ít). | Hạ hộp phụ đề thấp thêm vài pixel hoặc dịch nhẹ khung hình mô phỏng lên trên một chút ở đoạn `0:29–0:38`. |
| 1:01–1:03 | Nhẹ | Giọng đọc nói *„Am Abend Ortszeit Houston“* (giờ địa phương Houston), lệch 2 chữ so với kịch bản gốc *„Am Abend Houstoner Zeit“* (không sai nghĩa hay phát âm, tiếng Đức nghe tự nhiên). | Cập nhật `script.de.md` theo bản tiếng (`Ortszeit Houston`) để đồng bộ kịch bản/phụ đề; không cần tạo lại giọng. |
| 1:17–1:22 | Nhẹ | Từ `1:17` lời đã chuyển sang câu chuyện trên Trái Đất (*„Die Idee dazu kommt von der Erde… Joe Laitin“*), nhưng hình vẫn giữ bề mặt Mặt Trăng thêm ~5 giây tới `1:23` mới cắt sang phòng điều khiển Houston. | Đẩy điểm cắt sang cảnh phòng điều khiển Houston (`Symbolbild`) sớm hơn về mốc `1:17`. |
| 1:32–1:48 | Nhẹ | Đoạn nhạc nền dâng dải cao rõ hơn các phần trước (giọng vẫn rõ, chưa bị lấn). | Hạ nhạc nền khoảng `1,5–2 dB` từ `1:32` đến `1:48` để nền âm êm đều trước khi cắt vào `o04`. |
| 1:39–1:48 | Nhẹ | Nhãn góc dưới trái ghi `An Bord von Apollo 8, Dezember 1968` (trên khoang Apollo 8), nhưng hình thực tế là bề mặt Mặt Trăng qua ống kính tròn TV (giống đoạn `1:09–1:15`), không nhất quán với các cảnh Mặt Trăng khác ghi `Mondoberfläche, Apollo 8, Dezember 1968`. | Đổi nhãn thành `Mondoberfläche, Apollo 8, Dezember 1968` hoặc `TV-Übertragung, Apollo 8, Dezember 1968`. |
| 2:00–2:02 | Nhẹ | Ngay sau khi tắt phụ đề `o04` ở `2:00`, có một đoạn lóe ngắn (~1 giây tại `2:01`, dưới ngưỡng 1,5 giây) sang cảnh hố Mặt Trăng khác, đồng thời nhãn `Mondoberfläche, Apollo 8, Dezember 1968` giật nhảy từ góc trên trái xuống góc dưới trái rồi biến mất ngay ở `2:02`. | Bỏ đoạn lóe tại `2:01`; kéo dài cảnh nền của `o04` thêm ~1 giây tới thẳng điểm cắt `2:02` và tắt nhãn gọn cùng điểm cắt. |
| 2:05–2:09 | Nhẹ | Khi lời nhắc *„1968 war ein Jahr der Attentate, der Proteste und des Krieges“* (năm 1968 đầy ám sát, biểu tình và chiến tranh), hình vẫn giữ cảnh TV Mặt Trăng mờ xám (đã xuất hiện ở `0:00`, `1:02` và lặp lại ngay ở `2:14–2:20`), làm nhịp cuối chương hơi chùng. | Tùy chọn: chèn 1 đoạn tư liệu Trái Đất năm 1968 (có nhãn thời điểm/`Symbolbild`) trong `2:05–2:09`, rồi cắt về cảnh khoang tàu ở `2:10` (*„Doch hinter diesem ruhigen Bild“*). |

### Nhận xét nhanh các điểm làm tốt
- **Chuỗi *Earthrise* (`0:21–1:01`) rất khớp và mạch lạc**: mô phỏng tàu xoay của NASA SVS (đúng cấu hình CSM không có tàu đổ bộ, đủ nhãn `Simulation`/`Rekonstruktion: NASA SVS, 2013`), nhịp Trái Đất mọc khớp `o03`, ảnh gốc `AS08-14-2383` rõ và đúng thời điểm.
- **Âm thanh và tiếng gốc (`o03`, `o04`) sạch**: nhạc tắt hoàn toàn dưới cả hai đoạn tiếng gốc, phụ đề và tên người nói khớp `oton.yaml`, không có SFX kiểu trailer, không có rác tư liệu (VHS, logo đài, viền 4:3, khung đen).
- **Giọng đọc Konrad chuẩn và nhất quán**: tên riêng (*Lovell, Mount Marilyn, Borman, Anders, Joe Laitin, Christine*), số và năm (*1968*) đọc đúng, không nuốt chữ hay lạc giọng.

### Bảng chấm điểm (Chương — 100 điểm)

| Mục | Điểm tối đa | Điểm đạt |
|---|---:|---:|
| Hình khớp lời, đúng lúc | 25 | 22 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 19 |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 15 | 11 |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 13 |
| Đúng thời đại, đúng vật | 15 | 15 |
| Giọng đọc đúng | 10 | 9 |
| **Tổng** | **100** | **89** |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
