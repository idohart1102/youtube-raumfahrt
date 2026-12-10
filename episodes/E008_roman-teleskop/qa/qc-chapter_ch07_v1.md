### Báo cáo kiểm nháp chương `ch07` — *"Ein Loch ins Sternenlicht"* (tập E008)

Đã xem toàn bộ hình ảnh [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch07_20261210-204714/video.mp4) (02:42, 720p) và nghe toàn bộ âm thanh [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch07_20261210-204714/audio.mp3) (02:42).

#### 1. Bảng lỗi theo mốc giây

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 02:23–02:34 | **Nặng** | **Rác đồ họa / hỏng nền trong suốt (fake PNG) ở cảnh minh họa Beta Carinae**: giữa nền trời sao đêm hiện nguyên một hình chữ nhật màu trắng có lưới ô vuông ca-rô trắng-xám bao quanh ngôi sao xanh suốt 12 giây; khung 4 góc và điểm neo nhãn `BETA CARINAE` (02:27–02:31) nằm đè/cắt trên mảng ca-rô lỗi này. | Thay ảnh ngôi sao Beta Carinae bằng asset PNG có kênh trong suốt (alpha) thật hoặc dựng trực tiếp hiệu ứng ánh sáng ngôi sao (radial gradient/glow) bằng Remotion trên nền trời sao, kiểm lại bằng `check_cutout.py` rồi render lại cảnh này. |
| 01:09–01:35 | Nhẹ | **Cảnh quá dài và nhảy hình (jump cut) trùng góc máy**: cảnh 01:09–01:23 kéo dài ~15 s (quá ngưỡng 12 s); các điểm cắt 01:23→01:24 và 01:29→01:30 giữ nguyên cùng góc máy từ trên xuống khung CGI (chỉ zoom ra nhẹ và thay đổi người đứng), tạo cảm giác nhảy hình và lặp bố cục suốt 27 giây liền. Tương tự ở 01:48→01:49 lại cắt về đúng góc khung CGI này (trùng dáng cảnh 01:09–01:18). | Thay đoạn 01:24–01:35 (nói về 6 mô hình bay, 6 mô hình thử mặt đất, Oliver Krause và von Hoerner & Sulger) bằng tư liệu cận cảnh khác hoặc đồ họa minh họa để ngắt chuỗi trùng góc; ở 01:41–01:55 nên thay bằng minh họa góc nghiêng 40 millibogensekunden (1 cm nhìn từ 50 km) thay vì lặp lại góc khung CGI. |
| 02:12–02:16 | Nhẹ | **Bố cục chữ sát mép phải và chủ thể sa bàn hơi thấp (v5.9)**: trong cảnh minh họa đóng góp của ESA, chữ `DETEKTOR CGI` (chữ `I`) nằm rất sát biên phải khung hình, dễ bị xén khi hiển thị; phần đáy mô hình tàu Roman ở 02:06–02:16 xuống thấp hơn ngưỡng cách đáy 180 px (chưa bị thanh chương đè nhưng khá sát). | Dịch con chip và cụm nhãn `DETEKTOR CGI / ESA` sang trái khoảng 50–70 px (hoặc bẻ nhánh nhãn hướng vào trong); nâng mô hình tàu Roman lên khoảng 60–80 px để cách đáy ≥ 180 px. |
| 02:35–02:41 | Nhẹ | **Hình người nói cận cảnh không có tiếng gốc (lip-flap)**: cảnh kết chiếu cận cảnh một diễn giả NASA đang nói chuyện và vung tay (tắt tiếng) dưới câu dẫn chung *"Ob es funktioniert hat, zeigt die NASA am 7. Dezember"*, dễ khiến người xem tưởng sắp vào tiếng gốc hoặc thắc mắc nhân vật là ai. | Đổi sang cảnh toàn sân khấu/màn hình hội trường AGU hoặc cảnh chuyển tiếp không gian để dẫn mượt sang chương 8. |

#### 2. Kiểm tra các mục đạt yêu cầu
- **Âm thanh & O-Ton**: Nhạc nền êm, giữ dưới giọng xuyên suốt; tắt sạch khi vào tiếng gốc `o06` của Shawn Domagal-Goldman (00:39–00:54); tiếng gốc rõ, âm lượng cân đối; SFX rất tiết chế.
- **Thẻ thông tin, phụ đề & thanh chương**:
  - Tên chương `Ein Loch ins Sternenlicht` (00:00–00:02) sạch, không có chữ "KAPITEL" hay số chương.
  - Thẻ thông tin `Shawn Domagal-Goldman · NASA` (00:31–00:34, ~3,87 s): khớp kịch bản, đúng lúc lời giới thiệu, một dòng gọn ở góc dưới trái, không đè chủ thể hay thanh chương.
  - Phụ đề tiếng gốc (00:39–00:54): khớp lời dịch, tối đa 2 dòng, không ngoặc kép, dòng tên `Shawn Domagal-Goldman · 2026` chỉ hiện ở khối đầu, đọc rõ.
  - Thanh dòng thời gian chương `30.08.2026 → 07.12.2026`: gọn, mảnh, chạy đều từ 00:04 tới hết chương, khớp lời chốt ngày 7/12.
- **Đúng vật, đúng thời đại & logo R**: Tư liệu phòng sạch CGI, khuôn viên MPIA Heidelberg (01:02–01:08), buổi công bố AGU, mô hình Roman (02:06–02:16), vị trí bản đồ New Norcia (02:17–02:22) đều đúng vật và đúng thời đại. Không có nhãn AI hay nhãn nguồn/credit. Logo R có mặt liên tục từ 00:00 tới 02:41.
- **Giọng đọc**: Konrad đọc tự nhiên, tròn chữ, không nuốt/lặp chữ; các tên riêng, viết tắt và số liệu (*Roman, CGI, Shawn Domagal-Goldman, JPL, PAM, von Hoerner und Sulger, Schwetzingen, Millibogensekunden, ESA, New Norcia, Beta Carinae, 7. Dezember*) đều khớp `qa/lexicon_ok.md`.

#### 3. Chấm điểm theo `docs/qc-checklist.md` (Chương — 100 điểm)
- Hình khớp lời, đúng lúc: **22/25**
- Âm thanh: **20/20**
- Chữ trên hình: **13/15**
- Chuyển động, điểm cắt, không rác tư liệu: **7/15**
- Đúng thời đại, đúng vật: **15/15**
- Giọng đọc đúng: **10/10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 87; LỖI NẶNG: 1
