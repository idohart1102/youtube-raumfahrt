# Báo cáo QC chương `ch09` („Der Nebenraum“ – Phòng phụ) – Tập E005

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch09_20261207-050143/video.mp4) (720p, 78,9 giây) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch09_20261207-050143/audio.mp3) (78,9 giây).

## 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:12–00:16 | nhẹ | Bố cục ảnh chân dung đen trắng của Jack Garman bị lệch: ảnh hộp đứng nhỏ đặt lơ lửng ở góc dưới bên phải, để trống hơn 60% khung nền lưới tối (trống toàn bộ nửa trái, phần trên và mép phải); mép dọc bên trái của ảnh cắt cụt ngang cánh tay chủ thể giữa không trung, trông như thẻ trích dẫn bị thiếu chữ bên trái. | Phóng ảnh phủ kín khung với chuyển động Ken Burns nhẹ, hoặc nếu giữ nền lưới thì cắt nền sạch / đặt ảnh cân đối kèm nội dung đồ họa phù hợp, không để trống quá nửa khung và không cắt cụt tay bằng mép hộp cứng. |
| 00:17–00:21 | nhẹ | Cắt quay ngược lại đúng cú máy tàu Eagle bay trên quỹ đạo (vừa dùng ở 00:00–00:11) ngay sau 5 giây xen ảnh Garman, trong khi lời vẫn đang ở giữa câu trích của Bales về Garman trong phòng điều khiển („bevor ich mich überhaupt erinnern konnte, zu welcher Gruppe der Alarm gehört“ – trước khi tôi kịp nhớ báo động thuộc nhóm nào). | Thay đoạn 00:17–00:21 bằng tư liệu phòng điều khiển Houston hoặc giữ mạch hình về nhân sự/bảng điều khiển cho hết câu trích của Bales trước khi chuyển sang dòng thời gian ở 00:22. |
| 00:36–00:41 | nhẹ | Đổi hình hơi trễ so với lời: từ 00:36 lời chuyển sang chuyện ở mặt đất („Am Boden wusste man, was der Alarm bedeutet“ – Ở mặt đất người ta biết báo động nghĩa là gì), nhưng hình vẫn giữ góc nhìn từ cửa sổ tàu Eagle tới hết 00:41 mới cắt sang phòng máy tính UNIVAC (00:42). | Dời điểm cắt sang tư liệu phòng máy tính / phòng điều khiển mặt đất sớm hơn về khoảng 00:36–00:37. |
| 00:37–00:41 | nhẹ | **Thiếu hoàn toàn Logo R** ở góc phải trên suốt 5 giây liên tiếp dù góc phải trên là nền trời đen tuyền (độ tương phản tối đa; ở 00:32–00:36 ngay trước đó trên cùng nền đen logo hiện rất rõ, tới 00:42 lại bật lại). Vi phạm luật hiện logo R liên tục ở mọi khung. | Xóa cache cũ và render lại cảnh 00:37–00:41 với `LogoBug` bật đầy đủ (hoặc thay cảnh này theo gợi ý ở mốc 00:36–00:41 và bảo đảm có `LogoBug`). |
| 00:45–00:54 | nhẹ | Hai cảnh quỹ đạo Mặt Trăng và tàu CSM Columbia (00:45–00:54) hơi chung chung so với lời đang nói về trách nhiệm của Bales và chuỗi truyền lệnh ở Houston; ngoài ra ở 00:46 có 1 khung dính hạt bụi phim đen nhỏ phía trên bên trái (nhẹ, đặc trưng phim 16mm). | Nếu còn tư liệu Houston chưa dùng, thay ít nhất một cảnh trong đoạn 00:45–00:54 bằng hình phòng điều khiển / console; giữ cảnh quỹ đạo cho đoạn giả định hủy hạ cánh (00:55–00:59). |
| 01:02–01:11 | nhẹ | Thẻ chữ toàn màn hình `TONBAND IM NEBENRAUM` („Băng ghi âm trong phòng phụ“) trên nền lưới tối **chép lại trực tiếp lời đọc** („Im Nebenraum lief an diesem Tag ein eigenes Tonband mit“) và **đứng yên suốt 10 giây**, kéo qua cả câu cao trào tiếp theo về Lynn Dunseith nghe lại băng rồi thốt lên „Oh mein Gott“ (01:06–01:11), gây chùng nhịp và chết hình rõ rệt. | Bỏ thẻ lặp lời hoặc rút xuống tối đa 3–4 giây với thông tin bổ sung (không chép lời); từ khoảng 01:05–01:06 cắt sang tư liệu máy băng từ / phòng điều khiển Houston (hoặc minh họa có chuyển động rõ) cho đoạn nhắc Lynn Dunseith. |

## 2. Nhận xét nhanh theo từng hạng mục
- **Hình khớp lời & tỉ lệ tư liệu thật**: Tư liệu video thật đạt khoảng 75% (59 s / 78,9 s), vượt sàn riêng của E005 (≥ 50% theo đoạn / ≥ 60% cả tập). Mở đầu (00:00–00:11), dòng thời gian (00:22–00:26), cảnh cửa sổ tàu Eagle (00:31–00:35), cận cảnh tay bấm nút console (01:00–01:01) và hai cảnh phòng điều khiển Houston kết chương („Teamleistung“ – nỗ lực tập thể, 01:12–01:18) khớp tốt. Tuy nhiên 3 lỗi hình rõ (ảnh Garman lệch 5 s, mất logo R 5 s, thẻ chữ chết hình lặp lời 10 s) chiếm tới ~25% thời lượng chương nên cần sửa trước khi gộp bản cuối.
- **Âm thanh**: Nhạc nền trầm ấm, nằm gọn dưới giọng đọc, không lấn giọng, không SFX quá đà, không có tiếng gốc (O-TON) trong chương này. Trộn sạch.
- **Chữ trên hình**: Tên chương `Der Nebenraum` đúng luật (chỉ tên, không có „KAPITEL“ hay số chương, dễ đọc trên nền tối). Dòng thời gian `ÜBUNG · 5.7.1969 — LANDUNG · 20.7.1969` („Buổi diễn tập · 5.7.1969 — Hạ cánh · 20.7.1969“) gọn, bổ sung ngày không lặp lời. Không có chữ báo AI, không nhãn „Symbolbild“, không chữ nguồn/credit, không có chú thích thừa. Chỉ vướng thẻ `TONBAND IM NEBENRAUM` lặp lời kéo dài 10 giây.
- **Đúng thời đại, đúng vật**: Toàn bộ tư liệu (tàu Eagle, CSM Columbia, bề mặt Mặt Trăng, máy tính UNIVAC 494, phòng điều khiển Houston, ảnh Jack Garman) đều đúng năm 1969 và đúng sứ mệnh Apollo 11. Dải tối nghiêng bên trái ở 00:50–00:54 chuyển động theo máy quay là khung cửa sổ tàu Eagle, không phải viền đen 4:3.
- **Giọng đọc**: Rõ ràng, tự nhiên, ngữ điệu câu hỏi tốt, không nuốt hay lặp chữ. Toàn bộ tên riêng (`Steve Bales`, `Garman`, `Richard Koos`, `Armstrong`, `Lynn Dunseith`) khớp đúng cách đọc đã duyệt trong `qa/lexicon_ok.md`.

## 3. Chấm điểm (Thang 100 – mục „Chương“)

| Mục | Điểm đạt | Điểm tối đa |
|---|---|---|
| Hình khớp lời, đúng lúc | 17 | 25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 20 |
| Chữ trên hình | 10 | 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 6 | 15 |
| Đúng thời đại, đúng vật | 15 | 15 |
| Giọng đọc đúng | 10 | 10 |
| **Tổng** | **78** | **100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 0
