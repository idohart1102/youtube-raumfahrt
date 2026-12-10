### Báo cáo kiểm nháp chương ch06 — „7:26 Uhr, Startrampe 39A“ (Tập E008)

Đã xem toàn bộ hình ảnh [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261211-003211/video.mp4) (720p, 02:21) và nghe toàn bộ âm thanh [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261211-003211/audio.mp3).

#### Bảng lỗi phát hiện

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 01:55–02:09 | **nặng** | **LỖI NẶNG v5.9**: Trong cảnh sa bàn điểm Lagrange L2, chủ thể chính là kính thiên văn Roman kéo sát xuống mép đáy khung hình (dưới ngưỡng an toàn ≥ 180 px ở 1080p), khiến thanh dòng thời gian chương (`30.08.2026 · 7:26 — +31 min`) cắt ngang trực tiếp qua phần thân dưới của tàu. | Thu nhỏ nhẹ và nâng vị trí tàu Roman lên trên trong cảnh sa bàn `01:55–02:09` sao cho mép dưới cùng của tàu cách đáy khung hình ≥ 180 px (ở bản 1080p), hoàn toàn tách khỏi thanh dòng thời gian chương. |
| 00:05–00:08 | nhẹ | Thẻ Cấp 1 (`30.08.2026 · 7:26 UHR · LC-39A / FALCON HEAVY / 13:26 Uhr MESZ`) hiện từ khóa `FALCON HEAVY` và `13:26 Uhr MESZ` sớm 19–33 giây trước khi lời đọc nhắc tới (tại 00:24 và 00:38); đồng thời dòng trên `30.08.2026 · 7:26 UHR` lặp lại nguyên văn mốc trên thanh chương ngay bên dưới và tên chương vừa biến mất 1 giây trước. | Dời thẻ `FALCON HEAVY / 13:26 Uhr MESZ` sang đoạn `00:24–00:28` (khi lời nhắc „Falcon Heavy“) hoặc gọn hóa nội dung thẻ lúc `00:05–00:08` để không lặp lại `30.08.2026 · 7:26` của thanh chương ngay sát dưới. |
| 01:42–02:09 (rõ nhất 01:55–02:09) | nhẹ | Sai hướng kỹ thuật trong sa bàn L2: Mặt Trời, Trái Đất và Mặt Trăng ở bên trái (có 3 tia nối tới cạnh trái kính), nhưng mặt tấm pin mặt trời kiêm tấm chắn nắng màu nâu của Roman lại quay sang phải (hướng ra ngoài không gian tối), ngược với lời giải thích giữ thiết bị lạnh và ổn định (`Dort bleiben Sonne, Erde und Mond immer auf derselben Seite des Teleskops. Das hält die Instrumente kalt und ruhig.`). | Lật ngang (mirror) asset PNG của kính Roman trong sa bàn `01:42–02:09` để mặt tấm chắn nắng/pin mặt trời màu nâu quay về phía Mặt Trời – Trái Đất – Mặt Trăng ở bên trái. |
| 02:06–02:09 | nhẹ | Sáu ô chữ nhật viền trắng rỗng (`□ □ □ □ □ □`) hiện dần ở khoảng trống trên giữa khung hình, không nhãn, không nối với hướng nhìn của kính, trông giống đồ họa lỗi/chưa hoàn thiện; xuất hiện ngay lúc lời đọc „**Fünf** Jahre lang soll Roman von dort aus den Himmel durchmustern“ nên dễ gây hiểu nhầm đếm sai 5 năm thành 6. | Bỏ 6 ô viền trắng rỗng hoặc thay bằng đúng 5 mốc năm có nhãn ngắn gọn (`5 JAHRE`) / quạt quét bầu trời xuất phát từ đầu kính thiên văn (phía đối diện Mặt Trời), đảm bảo không chạm chữ hay chủ thể. |
| 02:09–02:10 | nhẹ | Nhạc nền tiết tấu mạnh chạy xuyên qua điểm rẽ `[RẼ]` („Aber ein Teleskop im All beweist noch nichts.“) mà không tắt/ngắt trước cú lật theo quy định. | Ngắt hoặc hạ nhanh nhạc nền khoảng 0,5–1 giây ngay trước 02:10 (trước câu „Aber ein Teleskop im All beweist noch nichts.“) để tách rõ nhịp rẽ sang bài toán khó của coronagraph. |

#### Nhận xét các mục đạt tốt
- **Tư liệu thật khớp lời xuất sắc (`00:00–01:41`, `02:10–02:20`)**: Chuẩn bị kính trong phòng sạch, lau pin mặt trời (`00:14`), siết ốc cạnh bảng tên `ROMAN` (`00:16`), lắp chóp tải (`00:18`), đưa ra bệ phóng ban đêm (`00:21`), Falcon Heavy 3 thân (`00:23`), tách tầng đẩy phụ/chính (`01:00–01:07`), Roman tách khỏi tầng trên (`01:08–01:18`), Julie McEnery (`01:19`), Jared Isaacman tại phòng điều khiển Roman (`01:25`), và khung quang học CGI (`02:10–02:20`) đều đúng người, đúng tàu, đúng thời điểm.
- **Tiếng gốc & phụ đề (`o08`, `00:45–00:56`)**: Nhạc tắt sạch trước tiếng gốc, âm đếm ngược và đánh lửa rõ ràng; phụ đề 2 dòng không ngoặc kép, có đủ vai trò + nguồn + năm (`Sprecher, NASA-Livestream · 2026`), dễ đọc trên màn hình điện thoại, không đè thanh dòng thời gian chương.
- **Chuyển động, nhịp dựng & logo R**: Không có cảnh dưới 1 giây, không khung đen hay rác tư liệu, khối minh họa liền 28 giây (≤ 30 giây), câu mời đăng ký (`01:37–01:41`) đặt đúng sau điểm giải tỏa, logo R hiện liên tục ở mọi khung hình. Tên chương (`7:26 Uhr, Startrampe 39A`) đúng luật (không „KAPITEL“, không số chương).
- **Giọng đọc**: Konrad đọc chuẩn xác toàn bộ tên riêng, thuật ngữ và số liệu theo `lexicon_ok.md` (`Rohmen`, `En-Er-O`, `Dschuli McEnery`, `Jared Isaacman`, `Falcon Heavy`, `7:26 Uhr`, `13:26 Uhr`, `1,6 Millionen`), không nuốt chữ, không lặp chữ.

#### Bảng chấm điểm (100 điểm)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 21 | 25 | Trừ lỗi 6 ô rỗng khó hiểu/lệch số `02:06–02:09` và hướng kính trong sa bàn |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 18 | 20 | Trừ lỗi nhạc không tắt trước `[RẼ]` lúc `02:09–02:10` |
| Chữ trên hình, thẻ, thanh dòng thời gian chương | 8 | 15 | Trừ lỗi nặng v5.9 (`01:55–02:09` tàu chạm thanh chương) và lỗi nhẹ thẻ Cấp 1 (`00:05–00:08`) |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 15 | Đạt trọn vẹn |
| Đúng thời đại, đúng vật | 13 | 15 | Trừ lỗi hướng mặt chắn nắng của Roman trong sa bàn `01:42–02:09` |
| Giọng đọc đúng | 10 | 10 | Đạt trọn vẹn |
| **Tổng** | **85** | **100** | Còn 1 lỗi nặng v5.9 cần sửa |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 85; LỖI NẶNG: 1
