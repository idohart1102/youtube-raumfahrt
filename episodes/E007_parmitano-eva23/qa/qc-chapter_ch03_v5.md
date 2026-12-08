### Báo cáo kiểm nháp chương `ch03` ("Minute 44") — tập E007 (`parmitano-eva23`)

Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch03_20261209-020219/video.mp4) (720p, 160,47 s / 02:40) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch03_20261209-020219/audio.mp3) (160,45 s).

#### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:47 | nhẹ | Trong video gốc `o03` xuất hiện một vệt kẻ ngang trắng cắt ngang khung hình (nhiễu đường truyền downlink Ku-band của phim nguồn NASA TV) trong khoảnh khắc ngắn. | Cắt bỏ vài khung bị vệt hoặc đổi sang đoạn tư liệu kề trước/sau trong cùng clip F01 nếu muốn khung hình sạch tuyệt đối. |
| 01:12–01:15 | nhẹ | Trong minh họa `Verdacht: Trinkbeutel`, chữ `Beutel` (trong `Beutel geleert`) nằm hơi trùng lên viền sáng của kính mũ nên giảm nhẹ độ tương phản; hình mặt cắt chưa thể hiện trực quan túi uống nước/ống hút. | Đẩy nhãn `Beutel geleert` dịch nhẹ sang vùng nền tối bên phải (hoặc thêm đổ bóng nhẹ sau chữ) để dễ đọc hơn trên điện thoại. |
| 01:52–01:55 | nhẹ | Trang báo cáo NASA (`Figure 3-17. LCVG Tubing and Connector`) để nguyên trang PDF nền trắng có 3 đoạn văn bản tiếng Anh dài phía dưới + nhiều chú thích nhỏ, chữ nước ngoài chiếm > 15% khung (~30–35%) kéo dài 4 giây (vượt ngưỡng 2 s theo chính sách hình), nội dung chữ còn nhắc trước nguyên nhân rò rỉ khác (water separator circuit). Đồng thời nền trắng sát mép dưới làm thanh dòng thời gian chương (`11:57 UTC` – `13:05 UTC`) chìm, rất khó đọc. | Phóng to/cắt (crop) cận vào riêng sơ đồ hình người LCVG (bỏ 3 đoạn chữ tiếng Anh bên dưới và lề trắng thừa), hoặc đặt sơ đồ lên nền tối/thêm dải gradient tối ở mép dưới để thanh dòng thời gian nổi rõ. |
| 02:25–02:27 | nhẹ | Dưới tiếng gốc `o05` của Luca Parmitano (`"Aber woher kommt es dann? Es ist zu viel."`), phụ đề không hiện tên người nói (đúng luật vì mới cách `o04` 9 giây), nhưng hình lại là cận cảnh 2 người trong phòng điều khiển Houston (David Korth và một kỹ sư đang nhìn nhau, miệng hơi cử động), dễ gây thoáng nhầm tưởng người trong phòng điều khiển đang nói câu đó. | Đổi sang cảnh ngoài ISS (camera mũ hoặc toàn cảnh phi hành gia bám vỏ trạm) hoặc toàn cảnh xa phòng điều khiển thay vì cận mặt 2 người đang quay sang nhau. |
| 02:32.1–02:35.5 | nhẹ | Thẻ thông tin `13:05 UTC · Entscheidung in Houston` đúng sự thật nhưng hầu như chép lại nguyên lời đang đọc đúng giây đó (`"Um 13:05 Uhr fällt in Houston eine Entscheidung."`) và mốc `13:05 UTC` đã hiển thị sẵn ở đầu phải thanh dòng thời gian, ít mang thông tin mới. | Bổ sung thông tin mới trong thẻ (ví dụ `13:05 UTC · Flugdirektor David Korth` hoặc mốc sự kiện cụ thể hơn) hoặc rút gọn để tránh lặp nguyên văn lời đọc. |
| 02:36–02:39 | nhẹ | Ở câu kết cliffhanger của chương về quyết định tại Houston (`"Aber es ist nicht das Wort, das man erwarten würde."`), hình lại cắt từ phòng điều khiển sang cảnh phi hành đoàn (Karen Nyberg và đồng đội) đang xoay trở bộ đồ vũ trụ bên trong khoang ISS (lệch bối cảnh lúc 13:05 UTC khi hai người vẫn đang ở ngoài vũ trụ, lặp bối cảnh với 01:56–01:59), và ngay giây cuối 02:39 có một người đi ngang sát ống kính giơ tay chắn gần nửa trái khung hình. | Thay bằng cảnh tiếp diễn tại phòng điều khiển Houston (toàn cảnh/cận cảnh bảng điều khiển căng thẳng) hoặc cảnh Parmitano đang bám ngoài ISS trong ánh sáng gắt để giữ trọn mạch kịch tính nối sang chương `Terminate`. |

---

#### 2. Soi chi tiết chú thích, thẻ thông tin, thanh dòng thời gian và 6 mục kiểm tra

- **Chú thích hình khó hiểu**:
  - `00:23.4` (`s289`) — `"Modul Nauka · ISS, 2021"`: **Đạt.** Đúng sự thật với hình và kịch bản (lời đang kể sự kiện năm 2013 nhắc tới mô-đun Nauka sau này mới phóng năm 2021), hình thực sự cần chú thích để tránh hiểu nhầm mốc thời gian và giúp nhận diện mô-đun; định dạng một dòng nhỏ gọn góc dưới trái, không giống slide.
- **Thẻ thông tin**:
  - `00:05.4` (`ch06_s18`) — `"11:57 UTC · EVA-23"` (3,5 s): **Đạt.** Đúng sự thật, mang thông tin mới (mã `EVA-23`, chuẩn `UTC`), một dòng gọn góc dưới trái, hợp nhịp trong 8 giây đầu, không đè phụ đề, không va logo.
  - `00:27.4` (`s376`) — `"12:41 UTC · Wasser im Helm"` (3,5 s): **Đạt.** Đúng sự thật (11:57 + 44 phút = 12:41 UTC), mang thông tin mới (giờ UTC cụ thể bổ sung cho "Minute 44"), gọn, đọc được, không đè phụ đề hay logo.
  - `02:32.1` (`ch03_s35`) — `"13:05 UTC · Entscheidung in Houston"` (3,4 s): **Lỗi nhẹ** như bảng trên (đúng sự thật và định dạng gọn, nhưng gần như lặp nguyên câu lời đọc).
- **Thanh dòng thời gian chương**:
  - `ch03 "Minute 44"`: `11:57 UTC → 13:05 UTC` — gọn, mảnh, không giống slide, chạy đều từ 00:04 đến hết chương; chỉ bị giảm khả năng đọc ở đoạn nền trắng 01:52–01:55.
- **Tên chương & nhãn cấm**: Tên chương `Minute 44` (00:00–00:03) đúng luật (không có "KAPITEL"/số chương), đọc rõ. Không có nhãn `Symbolbild`, không nhãn loại hình, không chữ báo AI, không chữ nguồn/credit. Logo R góc phải trên hiện liên tục suốt chương (00:00–02:39).
- **Âm thanh & tiếng gốc**: Nhạc nằm êm dưới giọng Konrad, không lấn giọng; tắt hẳn trong toàn bộ 4 đoạn tiếng gốc (`o03`, `o02`, `o04`, `o05`). SFX tiết chế. Cả 4 tiếng gốc nghe rõ, đúng người nói (`o03` Parmitano, `o02` Cassidy giọng Mỹ, `o04` và `o05` Parmitano); phụ đề tối đa 2 dòng, không ngoặc kép, hiển thị tên + ngày đúng luật quay lại người nói (`o03`, `o02`, `o04` có tên; khối 2 và `o05` sau 9 s không lặp tên).
- **Đúng thời đại, đúng vật**: Tư liệu EVA-23, ảnh Parmitano/Cassidy, phòng điều khiển Houston Expedition 36 (huy hiệu Expedition 36, bảng ATV-4/ESA, David Korth) đúng 2013; ảnh phi hành gia mặc LCVG ở 01:43–01:46 là hình đứng thay hợp lệ dưới câu khái quát ("jeder Astronaut"), không nhãn; Nauka 2021 có chú thích rõ năm.
- **Giọng đọc**: Rõ ràng, tự nhiên, ngữ điệu câu hỏi (`Könnte es seine Kühlunterwäsche sein?`) tốt, đọc chuẩn số/giờ/ngày kiểu Đức (`16. Juli 2013`, `11 Uhr 57`, `9. Juli`, `13 Uhr 2`, `13 Uhr 5`, `24 Minuten`) và nhất quán với danh sách `qa/lexicon_ok.md` (`Nauka`, `Houston`, `Cassidy`, `Parmitano`).

---

#### 3. Chấm điểm theo `docs/qc-checklist.md` (Chương — 100 điểm)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 21 | 25 | Trừ cảnh kết 02:36–02:39 lệch bối cảnh + cảnh 02:25–02:27 dễ nhầm người nói + độ tương phản nhãn minh họa 01:12 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 20 | Tròn điểm; cả 4 tiếng gốc tắt nhạc sạch, phụ đề đúng người nói và đúng luật tên |
| Chữ trên hình | 12 | 15 | Trừ trang PDF tiếng Anh > 15% khung làm chìm thanh thời gian (01:52–01:55) và thẻ 02:32.1 lặp lời đọc |
| Chuyển động, điểm cắt, không rác tư liệu | 14 | 15 | Chuyển động mượt, logo R liên tục, không cảnh < 1 s; trừ nhẹ vệt glitch 00:47 và người chắn ống kính 02:39 |
| Đúng thời đại, đúng vật | 15 | 15 | Tròn điểm; phòng điều khiển, trang phục, tàu và chú thích thời điểm đều chính xác |
| Giọng đọc đúng | 10 | 10 | Tròn điểm; phát âm tên, giờ, số và ngữ điệu tự nhiên |
| **Tổng** | **92** | **100** | Không có lỗi nặng |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
