Báo cáo kiểm nháp chương **ch06 („7:26 Uhr, Startrampe 39A“)** tập **E008** (đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261210-231748/video.mp4) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch06_20261210-231748/audio.mp3), thời lượng 02:21 / 141,0 giây).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:58–01:36, 01:42–02:09 | nhẹ | Nhạc nền tiết tấu phóng tên lửa hơi nổi cao dưới lời kể (đặc biệt sau khi tách tàu và đoạn giải thích L2); giọng Konrad vẫn nghe rõ từng chữ nhưng nền hơi ồn. | Hạ nhạc nền khoảng 3 dB dưới các đoạn thoại kể bình tĩnh; có thể chuyển sang nền êm hơn từ 01:42 khi sang đoạn hành trình tới L2. |
| 01:42–02:09 (rõ nhất 01:55–02:09) | nhẹ | Trong sa bàn L2, asset tàu Roman đang quay ngược hướng chắn nắng: mặt pin mặt trời / tấm chắn nắng màu nâu hình lục giác quay sang phải (hướng ra không gian sâu), trong khi mặt bọc bạc/cửa tản nhiệt lại quay sang trái đón trực tiếp Mặt Trời, Trái Đất và Mặt Trăng (trái với nguyên lý giữ lạnh đang giải thích ở 01:55–02:02); ngoài ra phần đuôi dưới tàu ở 01:55–02:09 hơi thấp (cách đáy ~10%, dưới mức thoáng 180 px dù chưa chạm thanh chương). | Lật ngang hoặc xoay asset tàu Roman sao cho mặt tấm chắn nắng/pin mặt trời màu nâu quay sang trái về phía Mặt Trời, Trái Đất, Mặt Trăng; đồng thời đẩy nhẹ tàu lên cao thêm ~60–80 px để cách đáy ≥ 180 px. |
| 02:06–02:09 | nhẹ | Hiện 6 khung chữ nhật viền trắng rỗng lần lượt xếp hàng ngang phía trên Trái Đất–Mặt Trăng đúng lúc lời nói „Fünf Jahre lang soll Roman von dort aus den Himmel durchmustern“: dễ gây hiểu nhầm về số lượng (6 ô so với „5 năm“), không có nhãn hay ngữ cảnh nên trông như khối vẽ máy rỗng/lỗi đồ họa, lại đặt phía Mặt Trời–Trái Đất thay vì phía bầu trời sâu mà Roman quan sát. | Bỏ 6 khung rỗng này hoặc đổi thành minh họa rõ nghĩa hơn (ví dụ lưới vùng quét bầu trời mảnh ở vùng không gian tối bên phải phía sau tàu, hoặc đúng 5 mốc „5 Jahre“ có nhãn gọn). |
| 02:09–02:20 | nhẹ | Nhạc nền không tắt/hạ trước cú rẽ `[RẼ]` („Aber ein Teleskop im All beweist noch nichts… Einen Stern auszublenden“); nhịp nhạc hưng phấn của cảnh phóng vẫn chạy liên tục xuyên qua đoạn chuyển sang thách thức cuối chương. | Cắt hoặc hạ hẳn nhạc (mute/fade out) ngay trước 02:09 để tạo khoảng lặng trước `[RẼ]`, chỉ vào lại âm nền căng nhẹ (hoặc để trống) ở câu kết 02:10–02:20. |
| 02:14–02:15 | nhẹ | Cắt nhảy (jump cut) giữa hai cú máy cùng góc quay từ trên xuống vào cùng khung thiết bị CGI trong phòng sạch, làm người và khung giật nhẹ ngay giữa câu („Zuerst muss es zeigen, dass es auch die schwierigste Aufgabe…“). | Dùng một cú máy liên tục mượt hơn (hoặc đổi cú thứ hai sang góc cận/ngang khác rõ ràng của CGI). |

---

### Ghi nhận phần đạt
- **Hình khớp lời & đúng tư liệu (00:00–01:41, 02:10–02:20)**: Toàn bộ chuỗi chuẩn bị tại Florida (kiểm tra, lau pin mặt trời, gắn biển kỷ niệm Roman, đóng vỏ mũi, kéo ra bệ), Falcon Heavy 3 thân trên LC-39A, đếm ngược, rời bệ, tách booster hai bên, tách tầng giữa, tách kính Roman khỏi tầng trên đúng giây 01:08, Julie McEnery, Jared Isaacman tại phòng điều hành Roman (WFI/MOA/MOC) và cụm CGI đều khớp sát lời và đúng thời đại/đúng vật.
- **Tiếng gốc `o08` (00:45–00:57)**: Nhạc tắt sạch trước và trong toàn bộ tiếng gốc; âm thanh gốc rõ; phụ đề 2 dòng không ngoặc kép, đúng `oton.yaml`, dòng người nói `Sprecher, NASA-Livestream · 2026` đủ vai trò + nguồn + năm, dễ đọc cỡ điện thoại, không đè thanh chương.
- **Chữ trên hình & Logo R**: Tên chương `7:26 Uhr, Startrampe 39A` sạch (không „KAPITEL“/số); thẻ Cấp 1 mốc phóng (00:05–00:08: `30.08.2026 · 7:26 Uhr · LC-39A / FALCON HEAVY / 13:26 Uhr MESZ`) đúng sự thật, đặt gọn vùng trống bên trái, không chạm tên lửa; chú thích kỹ thuật `LAGRANGE-PUNKT L2 / System Sonne-Erde` (01:47–01:54) đúng chuẩn v5.9, không đè vật; khung 4 góc quanh Trái Đất–Mặt Trăng đúng luật; thanh chương `30.08.2026 · 7:26 → +31 min` gọn; Logo R hiện liên tục đủ mọi khung từ 00:00 đến 02:20; không có chữ báo AI, nhãn loại hình hay chữ nguồn/credit.
- **Giọng đọc Konrad**: Đọc tự nhiên, rõ, chính xác 100% mọi tên riêng đã duyệt (`Rohmen`, `En-Er-O`, `Dschuli McEnery`, `Jared Isaacman`, `Falcon Heavy`, `SpaceX`, `Lagrange-Punkt L2`, `Webb-Teleskop`), giờ (`7:26 Uhr`, `13:26 Uhr`), ngày (`30. August 2026`) và con số (`27`, `31`, `1,6 Millionen`), không nuốt chữ, không lặp chữ. Câu mời đăng ký ở 01:37–01:40 đặt đúng điểm giải tỏa sau khi tách tàu thành công.

---

### Bảng điểm (thang 100)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 22 / 25 | Tư liệu phóng rất sát lời; trừ 6 ô rỗng khó hiểu ở 02:06–02:09 và hướng chắn nắng ở 01:55–02:09 |
| Âm thanh: nhạc, SFX, tiếng gốc | 15 / 20 | Tiếng gốc `o08` tắt nhạc chuẩn; trừ không tắt nhạc trước `[RẼ]` (02:09) và nhạc hơi lớn dưới thoại |
| Chữ trên hình | 15 / 15 | Tên chương, thẻ mốc Cấp 1, phụ đề `o08`, nhãn L2, thanh chương đúng luật v5.9, đọc rõ |
| Chuyển động, điểm cắt, không rác tư liệu | 12 / 15 | Logo R đủ khung, khối sa bàn 28 s (≤ 30 s), không rác; trừ jump cut 02:14–02:15 và vị trí tàu hơi thấp |
| Đúng thời đại, đúng vật | 13 / 15 | Tư liệu thật chuẩn 2026; trừ hướng mặt pin/tấm chắn nắng tàu Roman quay ngược phía Mặt Trời trong sa bàn L2 |
| Giọng đọc đúng | 10 / 10 | Phát âm chuẩn, khớp `lexicon_ok.md`, không lỗi |
| **Tổng** | **87 / 100** | 0 lỗi nặng, 5 lỗi nhẹ |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
