### Báo cáo chấm nháp chương `ch00` — Tập `E012` (Raumzeugen)

- **Media đã kiểm tra:** [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch00_20261219-001310/video.mp4) (1280×720, 30 fps, 62,2 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch00_20261219-001310/audio.mp3) (48 kHz, 62,2 s). Đã xem toàn bộ hình (nhịp lấy mẫu 1 khung/giây) và nghe toàn bộ tiếng.
- **Lưu ý phạm vi:** Do hình được xem ở nhịp 1 khung/giây, mốc chuyển cảnh đầu (giữa `00:05` và `00:06`) và mốc bật thẻ hook (giữa `00:06` và `00:07`) được xác nhận nằm trong ngưỡng `5,0–6,0 s` và `≤ 7,0 s` (đạt v5.9), không đọc chính xác tới mili-giây.

---

### Bảng lỗi chi tiết

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:07–00:11 (`s002_ch00`) | **nặng** | **LỖI NẶNG v5.9:** Thẻ hook Cấp 1 `5 TRIEBWERKE AUS` và dòng phụ `6. JUNI 2024 · 200 M VOR DER ISS` đặt ở góc trên trái, **đè trực tiếp lên vùng đèn lóa và thân tàu Starliner**, làm giảm độ rõ và chạm chủ thể. | Dời toàn bộ khối thẻ hook sang vùng không gian tối, trống bên phải khung hình (tránh thân tàu, đèn định vị và logo R). |
| 00:17–00:23 (`s004_ch00`) | **nặng** | **Sai sự kiện, thời điểm và địa điểm:** Hình chiếu bãi phóng ở Cape Canaveral ban ngày (tên lửa khai hỏa cất cánh ngày 5/6/2024), trong khi lời kể *„Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt“* (đang lái tay giữ tàu trên quỹ đạo gần ISS ngày 6/6/2024). | Thay bằng tư liệu thật Starliner tiếp cận/giữ vị trí gần ISS ngày 6/6/2024 hoặc góc máy khác trong phòng điều khiển theo dõi sự cố ghép nối. |
| 00:37–00:42 (`s007_ch00`) | **nặng** | **Sai thời điểm và sai sắc thái ở câu then chốt (F4 v5.2):** Lời kể tình huống nguy kịch (*„Gehorcht die Kapsel nicht mehr, verlangen die Flugregeln den Rückzug von der Station, ohne anzudocken“*), nhưng hình là ảnh tĩnh Suni Williams mặc đồ thường, đeo kính trên đầu, **mỉm cười thư thái** bên trong ISS cạnh túi hàng (sau khi đã ghép nối). | Thay bằng tư liệu tàu Starliner bên ngoài trạm trong pha tiếp cận đêm 6/6/2024, hoặc góc máy phòng điều khiển/bảng điều khiển căng thẳng phù hợp nhịp kịch tính. |
| 00:43–00:48 (`s102`) | **nặng** | **Sai nhân vật và sai sứ mệnh:** Hình là **Nick Hague và Alexander Gorbunov** mặc bộ đồ SpaceX trắng chuẩn bị phóng Crew-9, trong khi lời đang nhắc *„Wilmore und seine Pilotin“* (Butch Wilmore và Suni Williams) với kế hoạch 8 ngày ban đầu. | Thay bằng tư liệu đúng Butch Wilmore và Suni Williams (mặc đồ xanh Boeing chuẩn bị phóng Starliner CFT tháng 6/2024, hoặc cảnh hai người trở về bằng Crew Dragon tháng 3/2025). |
| 00:06–00:12 (`s002_ch00`) | nhẹ | **Rác tư liệu (watermark):** Còn logo `NASA LIVE` ở góc phải trên, nằm đè/va chạm trực tiếp với logo R của kênh. | Phóng nhẹ/dịch khung hoặc che sạch vùng watermark góc phải trên để logo R hiện độc lập, rõ ràng. |
| 00:24–00:27 (`s005_ch00`) | nhẹ | **Chú thích hình hơi kém nổi:** Chú thích `Mission Control, Houston` đúng sự thật, 1 dòng Mono gọn, không kiểu slide, nhưng chữ sáng đặt trên nền màn hình máy tính xanh/trắng phát sáng ở góc dưới trái nên độ tương phản hơi thấp. | Thêm nền tối mờ nhẹ (scrim/gradient đáy góc trái) hoặc hạ nhẹ độ sáng vùng đáy trái để chữ đọc rõ hơn trên điện thoại. |
| 00:24–00:29 (`s005_ch00`) | nhẹ | **Rác tư liệu (watermark):** Còn logo `NASA LIVE` ở góc phải trên, va chạm với logo R của kênh. | Phóng nhẹ/cắt mép hoặc che sạch logo `NASA LIVE` ở góc phải trên. |
| 00:30–00:36 (`s006_ch00`) | nhẹ | **Lặp/trùng tư liệu:** Dùng lại gần như y nguyên góc máy Starliner tiếp cận ban đêm với đèn xanh-đỏ-trắng vừa chiếu ở `00:06–00:12` (chỉ cách 18 giây). | Đổi sang góc máy tiếp cận khác của Starliner hoặc cắt sang lát khác biệt rõ rệt (hoặc cảnh minh họa 3D PNG động cơ đẩy nếu thiếu video). |
| 00:30–00:36 (`s006_ch00`) | nhẹ | **Rác tư liệu (watermark):** Còn logo `NASA LIVE` ở góc phải trên, va chạm với logo R của kênh. | Phóng nhẹ/cắt mép hoặc che sạch logo `NASA LIVE` (hoặc xử lý chung khi đổi sang tư liệu mới). |
| 00:49–00:52 | nhẹ | **Rác tư liệu (watermark):** Còn logo `NASA` ở góc phải trên của clip thu hồi tàu Crew-9 trên biển, va chạm trực tiếp với logo R của kênh. | Phóng nhẹ/dịch khung cắt mép trên-phải hoặc che sạch logo `NASA` góc phải trên. |

---

### Kiểm tra các mục đạt chuẩn & lưu ý khác
- **Nhịp mở đầu & v5.9:** Cảnh mở `00:00–00:05` (Starliner lơ lửng trước đường chân trời Trái Đất) ấn tượng, nhận ra chủ thể ngay. Lần chuyển cảnh đầu nằm trong `5,0–6,0 s` (đạt chuẩn `5,0–6,5 s`). Thẻ hook Cấp 1 bật `≤ 7,0 s` (đạt mốc thời gian, chỉ lỗi vị trí đè chủ thể). Không có cảnh `< 1 s`, không có quá 3 cảnh `< 2 s` liền nhau.
- **Luật cấm SVG (E011+):** Toàn bộ chương dùng tư liệu thật (video/ảnh NASA), không phát hiện cảnh minh họa vẽ bằng SVG hay hình tròn nét đứt.
- **Chữ & nhãn:** Không có nhãn AI (`KI-Illustration`), không có `Symbolbild`, không có credit/nguồn trên hình. Không có chữ trong dải 40 px sát đáy. Chương `ch00` là hook nên không yêu cầu tên chương và thanh dòng thời gian chương.
- **Chú thích `Mission Control, Houston` (`00:24–00:27`):** Đúng sự thật (2024), hợp lý khi xuất hiện lần đầu, không kiểu slide, chỉ cần tăng nhẹ tương phản như đã ghi.
- **Logo R:** Hiện liên tục ở góc phải trên suốt chương (chỉ bị va chạm bởi watermark `NASA` / `NASA LIVE` ở 4 đoạn đã nêu).
- **Âm thanh:** Nhạc nền atmospheric giữ mức vừa phải dưới giọng đọc, tăng nhẹ kịch tính ở `00:30–00:42` và dịu xuống mượt ở `00:52` trước CTA. Không có SFX lố kiểu trailer. Không có tiếng gốc (O-Ton) trong `ch00`.
- **Giọng đọc (Konrad):** Tròn vành, tự nhiên, không nuốt chữ/lặp chữ/vỡ tiếng. Mọi tên riêng, số và ngày (`Boeings`, `Starliner`, `6. Juni 2024`, `NASA`, `ISS`, `Butch Wilmore`, `286`) đều khớp `lexicon_ok.md` và kịch bản. CTA Nhịp 1 ở `00:53–01:01` đúng vị trí, dùng ngôi `du`, không nhắc tên kênh cụ thể.
- **Xác nhận 3 cảnh chuyển từ ảnh ghép v5.3:** Cả 3 lỗi ở `s002_ch00`, `s004_ch00`, và `s102` đều **tồn tại rõ ràng** trong bản dựng và đã được đưa vào bảng lỗi trên.

---

### Bảng điểm (100 điểm)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 10 / 25 | 3 lỗi nặng (`s004_ch00`, `s007_ch00`, `s102`) rơi đúng câu then chốt của hook. |
| Âm thanh: nhạc, SFX, tiếng gốc | 20 / 20 | Trộn sạch, nhạc dưới giọng, chuyển nhịp mượt. |
| Chữ trên hình | 7 / 15 | Đạt mốc HeroCard & định dạng chú thích, nhưng trừ nặng lỗi thẻ hook đè tàu Starliner (`v5.9`) và trừ nhẹ độ tương phản chú thích. |
| Chuyển động, điểm cắt, không rác tư liệu | 7 / 15 | Mượt, không khung đen; trừ lỗi lặp clip (`s002`/`s006`) và 4 đoạn dính watermark `NASA`/`NASA LIVE` va logo R. |
| Đúng thời đại, đúng vật | 6 / 15 | Trừ nặng `s004_ch00` (sai ngày/sự kiện) và `s102` (sai người/sứ mệnh/đồ bay). |
| Giọng đọc đúng | 10 / 10 | Đọc chuẩn, khớp kịch bản và `lexicon_ok.md`. |
| **Tổng cộng** | **60 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 60; LỖI NẶNG: 4
