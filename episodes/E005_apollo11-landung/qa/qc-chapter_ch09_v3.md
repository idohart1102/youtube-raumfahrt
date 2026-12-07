Đã xem trực tiếp toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch09_20261207-142111/video.mp4) (1280×720, 30 fps, 78,9 giây) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch09_20261207-142111/audio.mp3) (48 kHz, 78,9 giây) của chương **ch09 – Der Nebenraum** (tập E005).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:12–00:21 | Nhẹ | Thứ tự hai chân dung cắt nền lệch nhịp chủ ngữ câu trích: 00:12–00:16 lời nhắc đích danh `Jack` („Ehrlich gesagt hat Jack… schon ‚Das ist okay‘ gesagt“) nhưng hình hiện **Steve Bales**; đến 00:17–00:21 lời chuyển sang ngôi thứ nhất `ich` (Bales tự nói về mình không kịp nhớ nhóm báo động) thì hình lại đổi sang **Jack Garman**. | Đổi thứ tự hoặc dời mốc cắt: đưa chân dung Steve Bales lên sớm hơn ở câu dẫn 00:09–00:11 (hoặc giữ Bales cho vế `bevor ich mich…` ở 00:17–00:21) và hiện Jack Garman đúng vế nhắc `Jack` ở 00:12–00:16. |
| 00:17–00:21 | Nhẹ | Chân dung cắt nền của Jack Garman bị phóng to quá mức từ ảnh nguồn độ phân giải rất thấp: khuôn mặt bệt sáng mất chi tiết mũi–miệng, vùng kính mắt đen đặc bất thường, lệch độ nét rõ rệt so với ảnh Steve Bales rất sắc nét ở 00:12–00:16. | Thay ảnh chân dung Jack Garman độ phân giải cao hơn (ảnh gốc NASA/tài liệu nét hơn), hoặc thu nhỏ kích thước trong khung, làm mềm mép (`check_cutout.py --soften`) và cân chỉnh độ tương phản/sáng cho đồng bộ với cảnh 00:12–00:16. |
| 00:55–00:59 | Nhẹ | Clip tư liệu bề mặt Mặt Trăng bị lỗi sọc ngang răng lược do chưa khử xen kẽ (interlacing/combing), thấy rất rõ khi hình chuyển động ở 00:56 và 00:59. | Khử xen kẽ (deinterlace bằng `bwdif`/`yadif`) cho đoạn tư liệu nguồn rồi render lại cảnh, hoặc thay bằng đoạn phim Mặt Trăng nguồn progressive sạch. |
| 01:02–01:11 | Nhẹ | Cảnh đồ họa `KONTROLLRAUM` / `NEBENRAUM` đứng yên hoàn toàn suốt 6–7 giây sau khi chữ `TONBAND` hiện ra (01:05–01:11), trong khi lời chuyển sang phản ứng của Lynn Dunseith („Oh mein Gott.“), đồng thời ô `KONTROLLRAUM` bên trái để trống suốt 10 giây làm nhịp hơi chùng. | Cắt sơ đồ sớm hơn quanh 01:06–01:07 sang cảnh phòng điều khiển/nhân viên khi lời nhắc tới Lynn Dunseith, hoặc thêm chuyển động nhẹ (zoom chậm/cuộn băng quay nhẹ) trong nửa sau cảnh. |

### Chấm điểm chi tiết (`docs/qc-checklist.md` – Chương)

| Mục | Điểm | Nhận xét |
|---|---|---|
| Hình khớp lời, đúng lúc | 22/25 | Phần lớn cảnh khớp mạch kể tốt (MOCR, phim cửa sổ Eagle ở 00:32–00:37, phòng máy tính UNIVAC 494 ở 00:38–00:41, dãy bàn điều khiển cho „Kette“ ở 00:50–00:54, toàn cảnh MOCR cho „Teamleistung“ ở 01:16–01:18). Trừ điểm nhẹ do lệch nhịp chủ ngữ Bales/Garman (00:12–00:21) và giữ sơ đồ tĩnh hơi lâu ở 01:06–01:11. |
| Âm thanh | 20/20 | Nhạc nền trầm ấm, nằm gọn dưới giọng Konrad, không lấn giọng; SFX tiết chế; chương không có tiếng gốc (`[O-TON]`); kết âm thanh gọn ở 01:18, không tạp âm hay cắt cụt. |
| Chữ trên hình | 15/15 | Tên chương `Der Nebenraum` (00:00–00:02) đúng luật (không „KAPITEL“, không số chương), dễ đọc; chữ đồ họa `ÜBUNG · 5.7.1969`, `LANDUNG · 20.7.1969`, `KONTROLLRAUM`, `NEBENRAUM`, `TONBAND` ngắn gọn, chính xác, không chép lời; không nhãn AI/Symbolbild/credit; không cần thêm chú thích hình khó hiểu; logo R hiện liên tục góc phải trên không bị chữ đè. |
| Chuyển động, điểm cắt, không rác tư liệu | 11/15 | Không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền nhau, không lặp cảnh, không viền đen 4:3 hay logo đài khác. Trừ điểm ảnh Jack Garman vỡ nát/bệt sáng (00:17–00:21), lỗi sọc interlace clip Mặt Trăng (00:56, 00:59), và đoạn sơ đồ tĩnh hơi chùng (01:05–01:11). |
| Đúng thời đại, đúng vật | 15/15 | Toàn bộ tư liệu đúng bối cảnh Apollo 11 / thập niên 1960 (MOCR, tàu LM Eagle, phim 16mm cửa sổ Eagle, tủ máy tính UNIVAC 494, trang phục/tai nghe thời 1969, máy ghi âm băng từ cuộn). Tỉ lệ tư liệu thật ước khoảng ~68% (53,9/78,9 s), đạt sàn riêng 50–55% của tập E005; khối đồ họa liên tiếp dài nhất ~15 s (≤ 30 s). |
| Giọng đọc đúng | 10/10 | Giọng Konrad rõ, đều, ngữ điệu câu hỏi và trích dẫn tự nhiên; không nuốt chữ, không lặp chữ; các tên riêng (`Steve Bales`, `Garman`, `Richard Koos`, `Lynn Dunseith`) đọc khớp hoàn toàn `qa/lexicon_ok.md`. |
| **Tổng** | **93/100** | 0 lỗi nặng, 4 lỗi nhẹ. |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
