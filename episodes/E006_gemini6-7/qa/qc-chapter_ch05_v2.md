Đã xem toàn bộ hình (`video.mp4`, 00:00–03:18) và nghe toàn bộ tiếng (`audio.mp3`) của chương **ch05 – „Dreißig Zentimeter“** (E006, lượt chấm lại có phạm vi – lượt 2).

### 1. Đối chiếu bảng lỗi lượt trước
- **00:12–00:21 (nặng)** — **Đã hết**: cảnh phóng Titan II cắt gọn ở ~00:12, chuyển đúng nhịp sang sa bàn quỹ đạo `Gemini 6A` (`s077`) và minh họa quỹ đạo thấp (`s084`).
- **00:30–00:36 (nặng)** — **Đã hết**: đã thay bằng cảnh phi hành gia Gemini trong buồng lái (`s_ch05_05`), không còn lộ cận cảnh tàu Gemini 7 ở mốc radar 400 km.
- **00:41–00:51 (nặng)** — **Đã hết**: đã thay bằng minh họa chấm sáng trên nền sao tối (`s079`), không còn mâu thuẫn với lời kể cự ly 100 km / sao Sirius (tuy cảnh mới này có lỗi nhẹ về nhịp đứng yên và lộ chữ sớm, ghi trong bảng dưới).
- **00:04–03:18 (nhẹ)** — **Còn một phần**: đầu trái thanh dòng thời gian đã ghi rõ `8:37 EST` (hết hiểu nhầm múi giờ với `19:33 UTC`), nhưng chữ đầu trái vẫn bị chìm, rất khó đọc khi đè lên nền vỏ tàu trắng chói (`02:19–02:23`) và vùng sáng (`00:52–00:54`, `01:18–01:22`).
- **01:12–01:17 (nhẹ)** — **Còn**: cảnh ngược sáng cam tối khó nhận diện chủ thể (`s_ch05_11`) vẫn dài ~5,3 s.
- **01:23–01:44 (nhẹ)** — **Còn**: sa bàn Wostok 3/4 và Gemini (`s_ch05_13`) vẫn dùng quả địa cầu vector phẳng và đứng yên 7 s đầu (`01:23–01:29`).
- **02:03–02:07 (nhẹ)** — **Còn**: nền O-TON `o02` (`s_ch05_17`) vẫn trùng đoạn tư liệu `01:45–01:49`.
- **02:08–02:10 (nhẹ)** — **Đã hết**: không còn trùng với `00:48–00:51` do đoạn trước đã thay.
- **02:19–02:23 (nhẹ)** — **Còn**: cảnh `s033` vẫn lặp gần trùng góc máy với `01:54–02:02`.
- **02:20.4–02:23.9 (nhẹ)** — **Đã hết**: thẻ thông tin trên `s033` đã được bỏ.
- **02:48–02:57 (nhẹ)** — **Còn**: tư liệu thu hồi ngày 18/12/1965 (`s034`, trực thăng `RESCUE`) vẫn chưa có nhãn thời điểm hay đổi tư liệu.
- **03:00–03:08 (nhẹ)** — **Còn**: sơ đồ ghế phóng (`s059`) vẫn đứng yên hoàn toàn suốt ~9 s.

### 2. Soi chữ trên hình, âm thanh & giọng đọc
- **Tên chương** (`00:00–00:02`): `Dreißig Zentimeter` — đúng luật (chỉ tên chương, đọc rõ).
- **Thẻ thông tin**:
  - `00:03.5` (`s_ch05_01`): `15. Dezember 1965 · 8:37 Uhr · Rampe 19` — đúng dữ kiện, có thông tin mới (`Rampe 19`), gọn gàng, không che hình mở, không va logo.
  - `00:55.6` (`s_ch05_09`): `19:33 UTC · erstes bemanntes Rendezvous` — đúng dữ kiện, có thông tin mới, đọc rõ, không che tàu.
- **Phụ đề O-TON `o02`** (`02:03–02:07`): 2 dòng, không ngoặc kép, tên + ngày (`Jim Lovell · 15. Dezember 1965`) rõ ràng trên cỡ điện thoại, đúng lời gốc, nhạc nền tắt hoàn toàn dưới tiếng gốc.
- **Logo R**: hiện liên tục suốt chương, không có chữ cấm (`Symbolbild`, nhãn AI, nguồn/credit).
- **Âm thanh & giọng đọc**: nhạc nằm gọn dưới giọng, SFX tiết chế; giọng Konrad đọc đúng, tự nhiên, khớp các tên đã duyệt trong `qa/lexicon_ok.md`.

### 3. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:04–03:18 (rõ nhất 02:19–02:23, 00:52–00:54) | nhẹ | *(Lỗi cũ còn)* Chữ đầu trái thanh dòng thời gian (`15. Dez. 1965 · 8:37 EST`) bị chìm, rất khó đọc khi nằm trên nền vỏ tàu trắng chói (`02:19–02:23`) hoặc vùng sáng (`00:52–00:54`, `01:18–01:22`). | Tăng độ tối dải gradient sát mép dưới thanh dòng thời gian để chữ đầu trái luôn nổi trên nền sáng. |
| 00:41–00:51 (`s079`) | nhẹ | *(Lỗi mới ở cảnh đã đổi)* Khung hình minh họa chấm sáng đứng yên hoàn toàn suốt 10,4 s; chữ `GEMINI 7 · 100 KM` xuất hiện ngay từ 00:41 trong lúc lời đang đặt câu hỏi (*„Ein Stern oder Gemini 7? Stafford tippt auf Sirius.“*), lộ đáp án sớm ~5 s trước câu xác nhận ở 00:46. | Thêm chuyển động máy phóng chậm (push-in) và chỉ cho hiện vòng tâm ngắm + chữ `GEMINI 7 · 100 KM` đúng mốc lời xác nhận (~00:46). |
| 01:12–01:17 (`s_ch05_11`) | nhẹ | *(Lỗi cũ còn)* Cảnh ngược sáng cam tối, khó nhận diện chủ thể tàu vũ trụ vẫn kéo dài ~5,3 s (vượt ngưỡng 4 s). | Rút ngắn xuống ≤ 3 s hoặc thay bằng một cảnh quay tàu Gemini 7 rõ nét hơn trong quỹ đạo. |
| 01:23–01:44 (`s_ch05_13`) | nhẹ | *(Lỗi cũ còn)* Sa bàn so sánh Wostok 3/4 và Gemini vẫn dùng quả địa cầu vector phẳng kiểu hoạt hình (lệch phong cách với Trái Đất ở `00:12`) và đứng yên hoàn toàn suốt 7 s đầu (`01:23–01:29`) trước khi quỹ đạo vẽ ra ở `01:30`. | Thay quả địa cầu bằng asset ảnh/3D NASA có mây đồng bộ với `00:12`; cho chuyển động/vẽ quỹ đạo bắt đầu sớm hơn từ ~01:25. |
| 02:03–02:07 (`s_ch05_17`) | nhẹ | *(Lỗi cũ còn)* Lặp đoạn tư liệu trong cùng chương: nền O-TON `o02` trùng với cảnh `01:45–01:49` chỉ cách 14 s trước đó. | Đổi một trong hai cảnh (`01:45–01:49` hoặc `02:03–02:07`) sang góc quay khác chưa dùng của Gemini 7 từ cửa sổ Gemini 6A. |
| 02:19–02:23 (`s033`) | nhẹ | *(Lỗi cũ còn)* Góc quay cận thân Gemini 7 (khoang trắng trái, cửa sổ phải) gần như trùng cú máy với `01:54–02:02` cách đó 17 s. | Chọn một đoạn quay khác góc của Gemini 7 trong chuỗi bay vòng để tránh cảm giác lặp hình. |
| 02:48–02:57 (`s034`) | nhẹ | *(Lỗi cũ còn)* Tư liệu thu hồi ngày 18/12/1965 (Borman và Lovell bước khỏi trực thăng `RESCUE`) chen vào mạch bay quỹ đạo ngày 15/12/1965 mà không có nhãn thời điểm, dễ gây hiểu nhầm đã hạ cánh. | Đổi sang tư liệu chân dung/huấn luyện năm 1965 của Borman trước chuyến bay, hoặc nếu giữ thì gắn nhãn thời điểm `18. Dezember 1965`. |
| 03:00–03:08 (`s059`) | nhẹ | *(Lỗi cũ còn)* Sơ đồ hồi tưởng ghế phóng (`12. DEZEMBER 1965 · SCHLEUDERSITZ`) đứng yên hoàn toàn suốt ~9 s. | Thêm chuyển động push-in chậm hoặc làm nổi bật vị trí vòng D/ghế phóng khi lời nhắc *„an einem Ring im Cockpit“*. |

### 4. Chấm điểm (thang 100)
- Hình khớp lời, đúng lúc: **22/25**
- Âm thanh: **20/20**
- Chữ trên hình: **12/15**
- Chuyển động, điểm cắt, không rác tư liệu: **9/15**
- Đúng thời đại, đúng vật: **13/15**
- Giọng đọc đúng: **10/10**
- **Tổng**: **86/100** (0 lỗi nặng).

KẾT LUẬN: ĐẠT; ĐIỂM: 86; LỖI NẶNG: 0
