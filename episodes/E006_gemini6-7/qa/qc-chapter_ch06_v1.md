### Báo cáo chấm nháp chương `ch06` („Ein Objekt auf Polarbahn“) — Tập E006

Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch06_20261208-230553/video.mp4) (02:33, 1280×720, 30 fps) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/runs/qc-chapter_ch06_20261208-230553/audio.mp3) (02:33). Logo R hiện liên tục ở góc trên phải từ đầu đến cuối; không thấy nhãn cấm (`Symbolbild`, `KI-Illustration`, `KAPITEL`, nguồn/credit); giọng đọc Konrad và tiếng gốc `o03` đều rõ ràng.

#### 1. Bảng lỗi theo mốc giây

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:59–01:06 | nặng | Góc trên bên phải, sát cạnh và chạm vùng logo R của kênh, có biểu tượng vòng tròn chấm trắng xoay cố định (rác đồ họa/watermark hoặc biểu tượng tải của nguồn video) suốt 8 giây; đồng thời cảnh buồng lái Gemini trống nghiêng mờ không khớp lời về bảo tàng Smithsonian, kèn harmonica và lục lạc. | Thay toàn bộ clip 00:59–01:06 bằng tư liệu sạch (không có biểu tượng/watermark) phù hợp nội dung kèn harmonica/lục lạc hoặc tổ bay Schirra–Stafford. |
| 01:22–01:25 | nặng | Clip cần cẩu nhấc khoang Gemini 6A lên tàu sân bay USS Wasp bị lật ngược ngang (mirror): tấm biển ở góc trái trên hiện chữ ngược rõ rệt (`22U / PSAW` thay vì `USS WASP`) ngay khi lời đọc gọi tên *„Flugzeugträgers USS Wasp“*. | Bỏ lật ngang (chạy `hflip` trả về chiều gốc) cho đoạn clip 01:22–01:25 để chữ `USS WASP` đúng chiều. |
| 00:00–00:16 | nhẹ | Một ảnh tĩnh chụp Trái Đất từ quỹ đạo kéo dài liên tục ~16,5 giây (vượt ngưỡng 12 giây gây chùng nhịp). | Cắt chuyển ở khoảng 00:08–00:10 sang một ảnh/clip quỹ đạo hoặc góc nhìn buồng lái Gemini khác. |
| 00:19–00:21 | nhẹ | Nhạc nền vẫn chạy đều qua nhịp rẽ `[RẼ]` (*„Dann, statt einer Positionsmeldung: Musik.“*), chưa ngắt nghỉ trước cú rẽ. | Ngắt/hạ nhạc nền về im lặng ~1 giây ở 00:19–00:20 trước chữ *„Musik“* rồi vào lại nhạc nhẹ. |
| 00:48–00:49 | nhẹ | Chữ `Baden-Württemberg` trong sa bàn bản đồ có màu xám xanh quá tối trên nền xanh đậm, độ tương phản thấp, khó đọc ở cỡ điện thoại (480p). | Đổi màu chữ `Baden-Württemberg` sáng hơn (trắng hoặc xanh băng sáng đồng bộ với `Trossingen`). |
| 00:50–00:58 | nhẹ | Hình khớp lời yếu: lời dẫn trích Stafford kể hai phi hành gia tập thổi kèn và giấu *„den Leuten am Boden“* (đội mặt đất), nhưng hình lại là khán giả mặc đồ bơi trên bãi biển cạnh ô tô giơ ống nhòm nhìn trời. | Đổi sang cảnh phòng điều khiển mặt đất hoặc tư liệu Schirra–Stafford luyện tập/chuẩn bị trước chuyến bay. |
| 01:11–01:14, 02:09–02:12 | nhẹ | Hai thẻ thông tin mốc (`10:28 Uhr · Westatlantik` và `18. Dezember 1965 · 9:05 Uhr`) lặp lại đúng giờ/ngày/nơi lời đọc đang nêu cùng lúc, gần như không thêm thông tin mới (năm `1965` đã nằm ngay trên thanh dòng thời gian bên dưới). | Giữ thẻ ngắn nhưng bổ sung một chi tiết mới từ `facts.md` (vd. tàu vớt `USS Wasp` hoặc tổng thời gian bay), hoặc lược bớt nếu không có thông tin mới. |
| 02:00–02:02 | nhẹ | Đầu đoạn tiếng gốc `o03` có gần 3 giây tiếng rè/nhiễu nền khá rõ trước khi giọng Houston bắt đầu nói *„Mark...“* (từ 02:03). | Cắt gọn ~1,5–2 giây đoạn nhiễu dẫn đầu của `o03` (giữ trọn câu *„Mark... endurance record“*) và căn lại khớp hình. |
| 02:27–02:33 | nhẹ | Lặp tư liệu gần như trùng hệt khoảnh khắc vừa chiếu 10 giây trước ở 02:16–02:20 (Lovell vuốt râu bằng tay phải, Borman giơ tay trái vẫy chào trên boong USS Wasp cùng đúng các nhân vật xung quanh, chỉ khác khung cắt/màu). | Thay 02:27–02:33 bằng một cảnh khác chưa dùng của Gemini 7 trên boong tàu hoặc tư liệu Skylab (1973) khớp câu kết. |

#### 2. Kiểm tra riêng các hạng mục bắt buộc
- **Thẻ thông tin trên hình (4 thẻ)**: Cả 4 thẻ đều đúng dữ kiện lịch sử và kịch bản, trình bày một dòng gọn góc dưới trái, đúng kiểu phim tài liệu, không kiểu slide, không che hình mở, không đè phụ đề hay logo R. Riêng `Little Lady · 8 Töne` (00:41.7) bổ sung thông tin mới rất tốt; `16. Dezember 1965 · Gemini 6A` (00:03.5) bổ sung năm và mã `6A`; hai thẻ mốc ở 01:10.9 và 02:08.7 trùng thông tin lời đọc (đã ghi lỗi nhẹ ở bảng trên).
- **Thanh dòng thời gian chương**: `16. Dezember 1965 → 18. Dezember 1965` gọn, mảnh, chạy mượt đúng mốc, không giống slide.
- **Chú thích hình khó hiểu**: Không có (hợp lệ, không phát sinh hình cần chú thích thêm).
- **Tiếng gốc `o03` (02:00–02:07)**: Nhạc nền tắt sạch trước tiếng gốc; giọng tiếng Anh rõ; phụ đề 2 dòng không ngoặc kép, dịch đúng (*„Mark – ihr habt soeben den Weltrekord für bemannte Raumflüge übertroffen.“*); dòng nguồn `Flugkontrolle Houston · 1965` đủ vai trò + năm và đọc rõ ở cỡ điện thoại.
- **Giọng đọc (Konrad)**: Mọi tên riêng, số, ngày, năm (`Gemini 6`, `Gemini 6A`, `Gemini 7`, `Jingle Bells`, `Little Lady`, `Hohner`, `Trossingen`, `Baden-Württemberg`, `Smithsonian-Museum`, `USS Wasp`, `Mark Twain`, `Roughing It`, `Drums along the Mohawk`, `Houston`, `Sojus 9`, `USA`, `Skylab`, `1857`, `10:28`, `25`, `16`, `18. Dezember`, `9:05`, `206`, `330 Stunden und 35 Minuten`, `1970`, `1973`) đều đọc chuẩn theo `qa/lexicon_ok.md`, không lặp chữ, không nuốt chữ, không vỡ tiếng.

#### 3. Chấm điểm theo thang chương (100 điểm)
- Hình khớp lời, đúng lúc: **20 / 25**
- Âm thanh: **18 / 20**
- Chữ trên hình: **12 / 15**
- Chuyển động, điểm cắt, không rác tư liệu: **8 / 15**
- Đúng thời đại, đúng vật: **14 / 15**
- Giọng đọc đúng: **10 / 10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 82; LỖI NẶNG: 2
