Đã mở xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch00_20261219-014211/video.mp4) (1280×720, 30 fps, 62,2 s) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch00_20261219-014211/audio.mp3) (48 kHz, stereo, 62,2 s). Không gặp lỗi đọc/phát media nào.

---

### 1. Đối soát bảng lỗi lượt 1 (10 lỗi)
- **Đã hết (3 lỗi — không đưa vào bảng dưới):**
  1. `00:43–00:48` (`s102` → `s142`, *nặng*): Sai nhân vật/sứ mệnh (Nick Hague & Alexander Gorbunov) → **đã hết** (đã đổi sang ảnh Butch Wilmore mặc đồ xanh Boeing chuẩn bị phóng Starliner tháng 6/2024; phát sinh 1 lỗi nhẹ riêng ở bảng dưới).
  2. `00:30–00:36` (`s006_ch00`, *nhẹ*): Lặp tư liệu Starliner ban đêm → **đã hết** (đã đổi clip khác, tuy nhiên clip mới phát sinh lỗi nặng sai nội dung).
  3. `00:30–00:36` (`s006_ch00`, *nhẹ*): Watermark `NASA LIVE` va logo R → **đã hết** (clip mới sạch watermark).
- **Còn lỗi (7 lỗi — giữ trong bảng dưới):**
  1. `00:07–00:11` (`s002_ch00`, *nặng*): Thẻ hook v5.9 vẫn đè vùng đèn lóa của Starliner (chỉ dời từ trên-trái xuống dưới-trái).
  2. `00:17–00:24` (`s004_ch00`, *nặng*): Vẫn sai sự kiện/thời điểm và thêm sai người (thay bãi phóng bằng clip họp báo Suni Williams năm 2025).
  3. `00:37–00:43` (`s007_ch00` → `s141`, *nặng*): Vẫn sai thời điểm/sự kiện/sắc thái ở câu then chốt (thay ảnh cười trên ISS bằng clip họp báo Suni Williams năm 2025).
  4. `00:06–00:12` (`s002_ch00`, *nhẹ*): Watermark `NASA LIVE` góc phải trên va chạm logo R.
  5. `00:24–00:27` (`s005_ch00`, *nhẹ*): Chú thích `Mission Control, Houston` kém nổi trên màn hình sáng.
  6. `00:24–00:29` (`s005_ch00`, *nhẹ*): Watermark `NASA LIVE` góc phải trên va chạm logo R.
  7. `00:49–00:52` (`s009_ch00`, *nhẹ*): Watermark `NASA` góc phải trên va chạm logo R.

---

### 2. Bảng lỗi hiện tại (lượt 2)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:07–00:11 (`s002_ch00`) | **nặng** | **LỖI NẶNG v5.9 (còn lỗi lượt 1):** Khối thẻ hook Cấp 1 (`6. JUNI 2024 · 200 M VOR DER ISS` / `5 TRIEBWERKE AUS`) đã dời từ trên-trái xuống dưới-trái nhưng dòng ngày màu đỏ `VOR DER ISS` vẫn **đè trực tiếp lên cụm đèn định vị xanh-trắng đang lóa ở đáy tàu Starliner** (chữ bị chói, khó đọc) và hàng `5 TRIEBWERKE AUS` chạm quầng sáng của chủ thể. | Dời toàn bộ khối thẻ hook sang **nửa phải khung hình** (vùng không gian đen trống trải), căn lề gọn, tránh thân tàu, đèn định vị và logo R. |
| 00:17–00:24 (`s004_ch00`) | **nặng** | **Sai người, sai sự kiện/thời điểm/địa điểm (còn lỗi lượt 1):** Lời giới thiệu *„Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt“* (ngày 6/6/2024 gần ISS), nhưng hình lại chiếu **Suni Williams** (bảng tên ghi rõ `SUNI WILLIAMS`) đang trả lời họp báo sau chuyến bay năm 2025 trước rèm xanh trên Trái Đất. | Thay bằng tư liệu thật của **Butch Wilmore** trong sứ mệnh Starliner CFT 2024 (tại vị trí điều khiển/huấn luyện lái Starliner) hoặc cảnh Starliner giữ vị trí/tiếp cận gần ISS ngày 6/6/2024. |
| 00:31–00:36 (`s006_ch00`) | **nặng** | **Hình nói một đằng lời một nẻo ở chỗ then chốt (lỗi mới ở cảnh đã đổi):** Lời kể *„Fünf von achtundzwanzig sind inzwischen weg, und mit jedem Ausfall schrumpft der Spielraum für den Piloten“* (sự cố tắt 5/28 động cơ đẩy RCS), nhưng clip thay thế là cảnh phi hành gia đeo găng tay xanh dùng **pipet thao tác thí nghiệm khoa học** trong tủ kín trên ISS, hoàn toàn không liên quan. | Thay bằng tư liệu Starliner tiếp cận ISS ngày 6/6/2024 (góc máy khác `s002_ch00`), góc máy phòng điều khiển xử lý sự cố, hoặc cảnh minh họa PNG 3D 9router cụm động cơ RCS. |
| 00:37–00:43 (`s141`) | **nặng** | **Sai sự kiện/thời điểm/sắc thái ở câu then chốt (còn lỗi lượt 1):** Lời kể tình huống nguy kịch (*„Gehorcht die Kapsel nicht mehr, verlangen die Flugregeln den Rückzug von der Station, ohne anzudocken“*), nhưng hình vẫn là clip **Suni Williams** trả lời họp báo sau chuyến bay năm 2025 trên Trái Đất (lặp lại chính buổi họp báo vừa chiếu ở `s004_ch00` cách đó 13 giây). | Thay bằng tư liệu tàu Starliner bên ngoài trạm trong pha tiếp cận đêm 6/6/2024 hoặc góc máy căng thẳng trong phòng điều khiển/bảng điều khiển phù hợp nhịp nguy kịch (không lặp cảnh `s004_ch00`). |
| 00:06–00:12 (`s002_ch00`) | nhẹ | **Rác tư liệu (còn lỗi lượt 1):** Còn logo `NASA LIVE` ở góc phải trên, nằm đè/va chạm trực tiếp với logo R của kênh (logo R vẫn có mặt nhưng bị trộn lẫn vào logo NASA). | Phóng nhẹ/dịch khung cắt mép trên-phải hoặc che sạch logo `NASA LIVE` để logo R hiện độc lập, rõ ràng. |
| 00:24–00:27 (`s005_ch00`) | nhẹ | **Chú thích hình kém nổi (còn lỗi lượt 1):** Chú thích `Mission Control, Houston` đúng sự thật, 1 dòng Mono gọn, không kiểu slide, nhưng chữ trắng đặt trực tiếp lên nền màn hình máy tính xanh/trắng phát sáng góc dưới-trái, chưa có lớp nền tối mờ nên khó đọc trên điện thoại. | Thêm scrim/gradient tối mờ ở góc dưới-trái hoặc hạ nhẹ độ sáng vùng đáy trái phía sau chữ. |
| 00:24–00:29 (`s005_ch00`) | nhẹ | **Rác tư liệu (còn lỗi lượt 1):** Còn logo `NASA LIVE` ở góc phải trên, va chạm trực tiếp với logo R của kênh. | Phóng nhẹ/dịch khung cắt mép trên-phải hoặc che sạch logo `NASA LIVE`. |
| 00:37–00:43 (`s141`) | nhẹ | **Lặp/trùng tư liệu (lỗi mới ở cảnh đã đổi):** Dùng lại cùng một đoạn/bối cảnh clip họp báo của Suni Williams vừa chiếu ở `s004_ch00` (00:17–00:24), chỉ cách 13 giây. | Tự động hết khi thay `s004_ch00` và `s141` bằng hai cảnh tư liệu đúng nội dung như trên. |
| 00:43–00:48 (`s142`) | nhẹ | **Thiếu nhân vật được nhắc (lỗi mới ở cảnh đã đổi):** Lời nhắc *„Wilmore und seine Pilotin“* (cả 2 phi hành gia), nhưng ảnh chỉ có một mình Butch Wilmore đứng vẫy tay bên xe Astrovan, không thấy Suni Williams. | Ưu tiên đổi sang ảnh/video có **cả Butch Wilmore và Suni Williams** mặc đồ xanh Boeing chuẩn bị phóng Starliner tháng 6/2024. |
| 00:49–00:52 (`s009_ch00`) | nhẹ | **Rác tư liệu (còn lỗi lượt 1):** Còn logo `NASA` ở góc phải trên của clip thu hồi tàu Crew-9 trên biển, va chạm trực tiếp với logo R của kênh. | Phóng nhẹ/dịch khung cắt mép trên-phải hoặc che sạch logo `NASA`. |

---

### 3. Ghi nhận nhanh các mục đạt
- **Mở đầu & nhịp cắt:** Cảnh mở `s001_ch00` (Starliner trên nền Trái Đất) ấn tượng; lần chuyển cảnh đầu ở `00:06.3` (đạt chuẩn `5,0–6,5 s` v5.9); thẻ hook bật lúc `≤ 7,0 s`; không có cảnh dưới 1 s, không khung đen, không giật hình.
- **Logo R:** Hiện diện xuyên suốt từ giây đầu tới giây cuối (các cảnh `s002_ch00`, `s005_ch00`, `s009_ch00` bị watermark `NASA` che lấp/va chạm một phần như đã nêu).
- **Âm thanh & giọng đọc:** Nhạc nền êm, nằm gọn dưới giọng, không lấn, fade mượt cuối chương; không có O-Ton; không lỗi SFX. Giọng Konrad rõ, tự nhiên, đọc đúng tên riêng đã duyệt trong `lexicon_ok.md` (*Boeing*, *Starliner*, *NASA*, *ISS*, *Butch Wilmore*), không nuốt/lặp chữ.
- **Chữ/thẻ & luật cứng khác:** Không có chữ báo AI, không nhãn `Symbolbild`, không dùng SVG, không có chữ trong dải 40 px sát đáy.

---

### 4. Bảng chấm điểm (thang 100)
| Mục | Điểm | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 8 | 25 | 3 cảnh then chốt (`s004_ch00`, `s006_ch00`, `s141`) lệch hoàn toàn lời kể; `s142` thiếu Suni Williams. |
| Âm thanh (nhạc, SFX, O-Ton) | 19 | 20 | Nhạc dưới giọng, cân bằng tốt, tự nhiên. |
| Chữ trên hình | 8 | 15 | Đúng nhịp cắt đầu & giờ bật HeroCard, nhưng HeroCard vẫn đè đèn lóa chủ thể (`s002_ch00`, nặng v5.9); chú thích `s005_ch00` kém nổi. |
| Chuyển động, điểm cắt, không rác tư liệu | 8 | 15 | Còn 3 cảnh dính watermark `NASA`/`NASA LIVE` va logo R; lặp clip họp báo giữa `s004_ch00` và `s141`. |
| Đúng thời đại, đúng vật | 7 | 15 | `s004_ch00` sai người/thời điểm, `s006_ch00` sai vật/hoạt động, `s141` sai thời điểm; `s142` đã đúng Wilmore & đồ xanh Boeing 2024. |
| Giọng đọc đúng | 10 | 10 | Rõ, tự nhiên, khớp `lexicon_ok.md`, không lỗi phát âm. |
| **Tổng** | **60** | **100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 60; LỖI NẶNG: 4
