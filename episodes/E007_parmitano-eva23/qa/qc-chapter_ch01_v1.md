Đã xem toàn bộ hình ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch01_20261208-213505/video.mp4), 69,7 giây) và nghe toàn bộ tiếng ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch01_20261208-213505/audio.mp3), 69,7 giây) của chương **ch01 – „Wasser hat kein Unten“** (Nước không có chiều xuống).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:05–00:13 | nhẹ | Trang báo cáo NASA (Figure 1-1) để nguyên khổ dọc có khối chữ tiếng Anh không liên quan (vụ máy hút bụi O2, thành lập ủy ban MIB) chiếm > 40% khung trong ~9 giây (vượt ngưỡng 15% chữ nước ngoài khi lời không đọc tới) và khớp lời yếu với đoạn nói về trọng lực Trái Đất / rẽ sang không trọng lực. | Cắt phóng cận vào ảnh Figure 1-1 (nước trong mũ) hoặc đổi sang cảnh tư liệu nước/phi hành gia trong không trọng lực; giữ trang báo cáo cho đoạn 00:58–01:03. |
| 00:05–00:13 & 00:59–01:03 | nhẹ | Thanh dòng thời gian chương màu trắng (`16. Juli 2013` → `Schwerelosigkeit`) thiếu dải phủ tối mép dưới nên bị chìm trên nền trang tài liệu trắng và cắt đè trực tiếp lên dòng chữ in ở cuối trang (00:05–00:13). | Thêm dải gradient tối mảnh phía sau thanh dòng thời gian ở mép dưới để chữ luôn nổi rõ và tách khỏi nền tài liệu sáng. |
| 00:10 | nhẹ | Nhạc nền không tắt/hạ trước điểm rẽ `[RẼ]` (*„In der Schwerelosigkeit gibt es dieses Unten nicht.“*), tiếp tục chạy đều qua câu rẽ. | Cắt hoặc hạ nhanh nhạc nền (khoảng -12 đến -18 dB / tắt hẳn ~1–1,5 s) ngay trước câu rẽ ở 00:10 rồi vào lại ở 00:14. |
| 00:19–00:24 | nhẹ | Nhãn minh họa `Oberflächenspannung` (sức căng bề mặt) đặt chồng lên vùng sáng trắng/xanh của giọt nước và mép kính, làm giảm độ tương phản nửa đầu chữ. | Dịch nhãn `Oberflächenspannung` sang phải (lên nền xanh tối bên dưới vòng tròn nét đứt) hoặc thêm bóng đổ tối rõ hơn. |
| 00:24 | nhẹ | Xuất hiện một vạch chéo trắng lạ bên trái tấm kính (gần góc 10 giờ của vòng tròn nét đứt) ngay trước điểm cắt sang 00:25. | Kiểm tra keyframe/đối tượng mũi tên trái ở cuối cảnh sa bàn 00:14–00:24 và xóa vạch thừa này. |
| 00:32–00:34 | nhẹ | Đường nước xanh động trong sa bàn mũ bị vẽ vồng ra ngoài viền mũ vải/lọt lên vỏ mũ thay vì bám sát bề mặt da trán xuống tới mũi và miệng như lời đọc (*„legt sich das Wasser als Film auf die Haut … bis vor Nase und Mund“*). | Chỉnh đường path xanh bám sát đường viền đầu/mặt bên trong mũ xuống đúng vùng mũi và miệng. |
| 00:40–00:44 | nhẹ | Cảnh phi hành gia EVA đứng hình hoàn toàn suốt ~5 giây (không chuyển động chủ thể lẫn chuyển động máy) và góc quay từ bên/lưng không thấy rõ kính mũ khi lời nhắc *„Zwischen Gesicht und Hand liegt ein Visier.“* | Thêm chuyển động phóng/trượt nhẹ nếu dùng ảnh tĩnh, tốt nhất là đổi sang đoạn video thật có chuyển động, góc thấy rõ kính mũ (Visier) và găng tay. |
| 00:58–00:59 | nhẹ | Nhảy hình (jump-cut) giữa hai cảnh kề dùng đúng cùng một trang bìa báo cáo NASA: 00:58 hiện toàn trang dọc rất ngắn (~1 giây), sang 00:59 cắt cứng sang bản phóng to nửa trên cùng trang đó. | Gộp thành một cảnh duy nhất dùng chuyển động phóng mượt (zoom liên tục) từ toàn trang vào tiêu đề, hoặc giữ một khung cắt phóng ngay từ 00:58. |

---

### 2. Rà soát các hạng mục bắt buộc

- **Tên chương (00:00–00:02.5)**: `Wasser hat kein Unten` — đúng kịch bản, không có chữ „KAPITEL“ hay số chương, dễ đọc, không đè logo R.
- **Chú thích trên hình**: Không có; các hình trong chương tự rõ ý (riêng 00:05–00:13 cần xử lý cắt/đổi hình như bảng lỗi chứ không cần thêm chú thích).
- **Thẻ thông tin (`00:53.4 ch01_s08 [time] "9. Juli 2013 · EVA-22"`, 3,5 s)**: Hiện đúng từ 00:54 đến 00:56, khớp sự kiện trong kịch bản (EVA-22 ngày 9/7/2013, 1 tuần trước EVA-23), mang thông tin mới (lời chỉ nói *„eine Woche vorher“* – một tuần trước), đúng kiểu một dòng mảnh góc dưới trái, không đè phụ đề hay logo R. (Lưu ý nhỏ: chữ `9. Juli` hơi chồng lên thanh trắng của trạm ISS nhưng vẫn đọc được).
- **Thanh dòng thời gian chương (`16. Juli 2013` → `Schwerelosigkeit`)**: Hiện gọn, mảnh sau khi tên chương tắt (00:04–01:09), đúng mốc hai đầu; chỉ cần thêm nền phủ tối nhẹ ở mép dưới khi đi qua các trang tài liệu trắng (đã ghi bảng lỗi).
- **Logo R**: Có mặt liên tục ở góc phải trên xuyên suốt 00:00–01:09 (00:00–00:04 hơi tiệp tường sáng nhưng vẫn nhìn rõ, đúng thiết kế). Không có nhãn AI, nhãn `Symbolbild`, credit hay logo đài ngoài.
- **Khối sa bàn/minh họa (00:14–00:39)**: Tổng thời lượng ~25 giây (≤ 30 giây tối đa), rõ phong cách minh họa có chiều sâu, xuất hiện sớm trước mốc 2:00 của tập, đảm bảo đúng luật.
- **Đúng thời đại, đúng vật**: Toàn bộ tư liệu ISS (khoang cửa gió đoàn Expedition 36, họp báo NASA TV sau EVA-23 ngày 16/7/2013, ảnh EVA-22 bộ đồ trắng không sọc đỏ của Parmitano, báo cáo NASA MIB 2013, ảnh Parmitano trong mái vòm Cupola) đều đúng người, đúng bộ đồ, đúng năm 2013.
- **Giọng đọc (Konrad)**: Đọc tiếng Đức tự nhiên, rõ ràng, không nuốt chữ, không lặp chữ, không lỗi thở gắt; ngữ điệu câu hỏi tốt (*„Und wegwischen?“*, *„…beinahe ertrinken?“*, *„…angekündigt?“*); số `222` đọc chuẩn (*„zweihundertzweiundzwanzig“*), từ `NASA` đúng chuẩn trong `lexicon_ok.md`. Không có tiếng gốc (O-Ton) trong chương này.

---

### 3. Chấm điểm theo `docs/qc-checklist.md` (Chương – 100 điểm)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 21 / 25 | Sa bàn, họp báo, EVA-22, báo cáo NASA, Cupola khớp tốt; trừ điểm đoạn trang báo cáo 00:05–00:13, góc kính mũ 00:40–00:44 và đường nước 00:32–00:34. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 / 20 | Nhạc dưới giọng dễ nghe, SFX tiết chế; trừ 1 điểm vì nhạc chưa tắt/hạ trước `[RẼ]` ở 00:10. |
| Chữ trên hình | 11 / 15 | Tên chương và thẻ `9. Juli 2013 · EVA-22` đạt chuẩn; trừ điểm thanh dòng thời gian chìm/đè chữ trên nền giấy trắng, khối chữ tiếng Anh > 15% ở 00:05–00:13 và tương phản nhãn `Oberflächenspannung`. |
| Chuyển động, điểm cắt, không rác tư liệu | 10 / 15 | Logo R đầy đủ, không rác băng/logo ngoài; trừ điểm cảnh đứng hình 00:40–00:44, nhảy hình trang bìa 00:58–00:59 và vạch thừa ở 00:24. |
| Đúng thời đại, đúng vật | 15 / 15 | Đúng hoàn toàn người, bộ đồ trắng không sọc đỏ, sứ mệnh Expedition 36 năm 2013. |
| Giọng đọc đúng | 10 / 10 | Phát âm, nhịp, ngữ điệu câu hỏi và số chuẩn xác. |
| **Tổng** | **86 / 100** | Không có lỗi nặng. |

KẾT LUẬN: ĐẠT; ĐIỂM: 86; LỖI NẶNG: 0
