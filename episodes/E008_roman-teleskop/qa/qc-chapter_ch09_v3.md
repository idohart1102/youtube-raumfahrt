Đã xem trực tiếp toàn bộ hình (`video.mp4`, 1280×720, 141,7 giây) và nghe toàn bộ tiếng (`audio.mp3`, 141,7 giây) của chương **ch09 – „Der zweite Spiegel“** (tập E008).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:07–00:20 | nhẹ | Dải đen cắt vát dọc mép trái khung hình (rộng khoảng 5–7% ở góc dưới trái, thu hẹp dần lên đường chân trời) do lớp nền sao Hỏa trong cảnh sa bàn bị xoay/lệch chưa phủ kín khung (cùng nền ở 00:24–00:31 phủ kín bình thường). | Phóng nhẹ lớp nền sao Hỏa (khoảng 108–112%) hoặc dịch sang trái trong cảnh sa bàn 00:07–00:20 để che kín mép trái. |
| 01:23 | nhẹ | Cảnh cận lòng ống kính tối mịt chỉ xuất hiện thoáng ở mốc 01:23 giữa hai cảnh sáng (01:22 phòng sạch NASA và 01:24 bảo tàng), tạo cảm giác chớp đen đột ngột và khó nhận diện chủ thể *(lưu ý: quan sát theo khung từng giây nên không xác định được chính xác dưới hay trên 1,0 giây — cần đối chiếu `edl.json` để bảo đảm không vi phạm ngưỡng < 1 giây)*. | Kiểm tra độ dài thực trong `edl.json`; nên bỏ cảnh chớp tối này hoặc thay/kéo dài lên ≥ 2 giây với khung hình rõ chủ thể hơn. |
| 01:24–01:28 | nhẹ | Hình đứng thay (`stand_in`) là vệ tinh do thám KH-9 Hexagon (thập niên 1970–1980) trưng bày công khai trong bảo tàng Không quân Mỹ, lộ biển chú thích bảo tàng và máy bay ở nền sau; dù hợp lệ theo luật vì lời không khẳng định đây là chính chiếc kính thứ hai, bối cảnh bảo tàng công khai hơi yếu và lệch sắc thái với câu „nie öffentlich wurde“ (chưa từng công khai). | Có thể giữ nếu thiếu tư liệu, hoặc phóng cắt gọn bớt máy bay/biển bảo tàng (`anchor`/crop), hay đổi sang cảnh phòng sạch/kho lưu trữ trung tính hơn. |
| 01:43 | nhẹ | Cảnh thân tàu trên giá đỡ trong phòng sạch chỉ thoáng qua ở mốc 01:43 trước khi cắt sang cú máy quét dọc tấm pin mặt trời (01:44–01:47), nhịp chuyển hơi gấp *(cần kiểm tra độ dài thực ≥ 1,0 giây)*. | Kéo dài cảnh 01:43 lên khoảng 2–2,5 giây (rút nhẹ từ cảnh kề) hoặc bỏ để vào thẳng cảnh 01:44. |
| 02:03–02:21 | nhẹ | Vùng màn hình kết (~18 giây cuối): đúng thiết kế là để trống không chữ/nhãn và còn logo R, nhưng thay vì chuyển sang **nền tối chỉ có logo R**, hình lại **đứng yên hoàn toàn** trên khung cuối ảnh cận tàu Hubble (chỉ hạ sáng nhẹ ~15–20%, nền giấy bạc nhăn vẫn sáng và rối nếu đặt thẻ YouTube), đồng thời nhạc nền tắt hẳn ngay sau 02:03 khiến ~18 giây cuối im lặng hoàn toàn. | Làm tối hẳn (fade xuống nền tối của kênh, giữ logo R) ngay từ 02:03 để vùng end screen sạch; có thể cho đuôi nhạc nền mờ dần (fade out) trong vài giây đầu end screen thay vì cắt im ngay sau lời kết. |

### Ghi nhận kiểm tra các mục đạt chuẩn
- **Hình khớp lời & đúng vật**: Mạch hình khớp sát từng ý lớn (sa bàn 2 gương → đánh dấu `ROMAN / heute am Punkt L2` đúng nhịp 00:04; sa bàn sao Hỏa + `≈ 4× SCHÄRFER als HiRISE (MRO)` ở 00:13; khung 4 góc quanh Trái Đất đúng câu „nicht auf die Erde“ ở 00:30; họp báo NASA tháng 7/2026 và đúng nhân vật Shawn Domagal-Goldman trước/trong tiếng gốc `o04` ở 00:37–00:47; sa bàn kho chứa + 2 chú thích kỹ thuật `SPIEGELFEHLER` ở 01:01 và `TELESKOP 2 / Verbleib unbekannt` ở 01:05; phòng sạch Goddard, ghép 7 ảnh đầu tiên của Roman ở 01:48–01:52, và ảnh Hubble trên quỹ đạo ở 01:53–02:02 cho cầu nối cuối).
- **Âm thanh & tiếng gốc `o04` (00:43–00:47)**: Giọng đọc rõ, nhạc nền nằm dưới giọng dễ nghe, SFX tiết chế; nhạc tắt sạch trước và trong suốt tiếng gốc `o04` (Shawn Domagal-Goldman nói rõ, khớp khẩu hình) rồi trở lại mượt ở 00:48.
- **Chữ trên hình & luật v5.9**:
  - Tên chương `Der zweite Spiegel` (00:00–00:02) sạch, không có chữ „KAPITEL“ hay số chương.
  - Thanh dòng thời gian `2011 → heute` mảnh, gọn ở dải đáy, chạy mượt 00:03–02:02 và ẩn sạch trước end screen.
  - Phụ đề `o04` đúng 2 dòng, không ngoặc kép, dòng `Shawn Domagal-Goldman · 2026` đọc rõ ở cỡ điện thoại, nằm trên thanh chương, khớp `oton.yaml`.
  - Các chú thích kỹ thuật và khung 4 góc trên sa bàn đúng chuẩn v5.9 (chấm neo + đoạn chéo 45° + hộp chữ ở vùng trống, không đè chủ thể, không vòng nét đứt, không hộp chữ chạm nhau).
  - Không có nhãn cấm (`Symbolbild`, nhãn báo AI, chữ nguồn/credit). Logo R hiện liên tục từ 00:00 đến 02:21.
- **Giọng đọc (Konrad)**: Toàn bộ tên riêng và số (`Rochester`, `Roman` đọc „Rohmen“, `L2`, `HiRISE`, `Mars Reconnaissance Orbiter`, `2026`, `Shawn Domagal-Goldman`, `Scientific American`, `NRO` đọc „En-Er-O“, `2,4 Metern`, `Hubble`) đọc chuẩn, nhất quán theo `qa/lexicon_ok.md`, ngữ điệu tự nhiên, không nuốt hay lặp chữ.

### Chấm điểm (theo `docs/qc-checklist.md` mục Chương)

| Mục | Điểm đạt / Tối đa | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 23 / 25 | Khớp nhịp tốt; trừ nhẹ ảnh đứng thay KH-9 hơi lệch sắc thái và nền end screen còn sáng rối |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 / 20 | Trộn âm tốt, tắt nhạc chuẩn ở `o04`; trừ nhẹ khoảng im lặng đột ngột 18 giây cuối |
| Chữ trên hình | 15 / 15 | Đạt đầy đủ luật tên chương, phụ đề `o04`, thanh dòng thời gian và đồ họa v5.9 |
| Chuyển động, điểm cắt, không rác tư liệu | 11 / 15 | Trừ dải đen mép trái 00:07–00:20, hai điểm cắt ngắn/chớp 01:23 & 01:43, đứng hình 02:03–02:21 |
| Đúng thời đại, đúng vật | 14 / 15 | Đúng tư liệu NASA/Roman/Hubble; trừ nhẹ ảnh đứng thay KH-9 bảo tàng 01:24–01:28 |
| Giọng đọc đúng | 10 / 10 | Chuẩn tên, số, năm, khớp `qa/lexicon_ok.md`, tự nhiên |
| **Tổng** | **92 / 100** | **0 lỗi nặng, 5 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
