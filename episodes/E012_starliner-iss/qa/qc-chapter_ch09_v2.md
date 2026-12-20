# Báo cáo chấm nháp chương `ch09` ("Die Verantwortung") — Tập E012 (Lượt 2, có phạm vi)

- **Tệp đã kiểm tra trực tiếp:** [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch09_20261219-020031/video.mp4) (`854×480` H.264 — lưu ý bản giao là 480p thay vì 720p, 30 fps, `151,3 s`, kèm âm thanh AAC) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch09_20261219-020031/audio.mp3) (`151,3 s`, MP3 128 kbps).
- **Trạng thái xem/nghe:** Đã xem toàn bộ hình ảnh và nghe toàn bộ âm thanh.
- **Đối chiếu nhanh luật cứng:** Không có cảnh SVG/minh họa vẽ phẳng; không có nhãn `Symbolbild`, `KI-Illustration` hay chữ báo AI; tên chương `Die Verantwortung` (`00:00–00:02`) đúng luật (không có "KAPITEL"/số chương); thanh dòng thời gian `März 2025 → Feb. 2026` đúng mốc; giọng đọc Konrad và tiếng gốc `o09`, `o10` sạch, khớp kịch bản và `lexicon_ok.md`.

## 1. Đối chiếu lỗi lượt trước (Lượt 1)
1. **`00:00–02:31` (nặng) — Không xem được `video.mp4`:** **ĐÃ HẾT** (lượt 2 đã xem trực tiếp đầy đủ; không đưa lại vào bảng lỗi).
2. **`01:11` (nhẹ) — Nhạc nền không ngắt/hạ rõ trước bước ngoặt báo cáo 19.02.2026:** **CÒN LỖI** (giữ trong bảng bên dưới).

## 2. Nhận xét nhanh 11 cảnh chuyển từ ảnh ghép v5.3
Toàn bộ 11 cảnh chuyển từ ảnh ghép (`s003_ch09`, `s013_ch09`, `s015_ch09`, `s015_ch09_z1`, `s029_z1`, `s029_z2`, `s030`, `s030_z1`, `s125_x1`, `s126`, `s140`) **đều chưa được sửa** — lỗi sai sự kiện/người/tàu và lỗi đè chữ v5.9 vẫn còn nguyên trên bản dựng.

## 3. Bảng lỗi

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00.0–00:07.7 & 00:43.4–00:48.5 | nhẹ-hoãn | *(Cảnh không đổi)* Logo NASA của tư liệu nguồn nằm chồng phía sau logo R góc phải trên. | Ghi sổ tập sau: phóng cắt nhẹ (crop/scale) để đẩy logo nguồn ra khỏi khung. |
| 00:07.7–00:18.6 (`s028`) & 01:23.1–01:28.6 (`s031`) | nhẹ | Logo NASA của tư liệu nguồn chồng phía sau logo R góc phải trên. | Phóng cắt nhẹ (~5–8%) hoặc chọn đoạn khung sạch không dính logo nguồn dưới logo R. |
| 00:18.6–00:24.0 (`s003_ch09`) | nặng | **Sai sự kiện / thời điểm / nơi chốn:** Lời kể Wilmore họp báo tại Johnson Space Center (Houston) ~2 tuần sau khi hạ cánh (31/3/2025), nhưng hình vẫn chiếu Starliner/Atlas V trên bệ phóng năm 2024. | Thay bằng tư liệu Wilmore tại buổi họp báo sau chuyến bay ở Houston ngày 31/3/2025. |
| 00:49.0–00:54.8 | nặng | *(Lỗi nặng mới ở cảnh không đổi)* **Rác tư liệu & sai ngày/sự kiện:** Hiện bảng chờ livestream `"STARTING SOON — NASA ASTRONAUTS BUTCH WILMORE and SUNI WILLIAMS NEWS CONFERENCE — Friday, Sept. 13, 2024"` chiếm toàn khung (sai ngày 13/09/2024 so với họp báo 31/03/2025), đè phụ đề tiếng gốc `o10` ở `00:52–00:54`, logo NASA chồng logo R. | Cắt bỏ hoàn toàn bảng chờ; thay bằng cảnh Wilmore phát biểu tại họp báo ngày 31/3/2025 khớp với `o10`. |
| 00:55.2–01:02.0 (`s005_ch09_p3`) | nặng | **Sai sự kiện & ngược sắc thái:** Dưới tiếng gốc `o10` rất nghiêm túc (*„Wir alle sind verantwortlich…“*), hình lại chiếu cảnh Wilmore và Williams cười đùa, ôm hôn đón chào đồng nghiệp trên ISS. | Thay bằng đoạn Wilmore đang nói câu `o10` tại họp báo ngày 31/3/2025 (hoặc cận cảnh nghiêm túc đúng buổi họp báo). |
| 01:04.4–01:06.8 (`s029_z1`) | nặng | **LỖI NẶNG v5.9:** Mốc `März 2025` trên thanh chương đè trực tiếp lên tay áo xanh của Suni Williams. | Đổi góc quay, thu nhỏ/dịch khung hình lên trên (pan/zoom) hoặc thay clip để chữ thanh chương nằm ngoài cơ thể nhân vật. |
| 01:06.8–01:09.2 (`s029_z2`) | nặng | **LỖI NẶNG v5.9:** Mốc `Feb. 2026` trên thanh chương đè trực tiếp lên nắp/cửa ghép nối đang mở của tàu Starliner. | Bố trí lại khung hình / dịch chủ thể lên trên hoặc đổi đoạn quay khác để chừa vùng trống phía dưới cho thanh chương. |
| 01:09.2–01:11.6 (`s137_x1`) | nhẹ | Sắc thái hơi lệch: hình hai phi hành gia cười tươi cầm hoa bước ra chuẩn bị phóng (2024) đặt dưới câu hỏi suy ngẫm nghiêm túc. | Đổi sang đoạn tư liệu huấn luyện/kiểm tra tàu có sắc thái nghiêm túc hơn (hoặc cảnh hộp điều khiển/họp báo). |
| 01:11 | nhẹ | *(Còn từ lượt 1)* Nhạc nền tiếp tục chạy đều, không có khoảng ngắt hoặc hạ rõ trước khi công bố bước ngoặt báo cáo ngày 19/02/2026 (*Type-A Mishap*). | Ngắt nhạc nhẹ hoặc hạ thêm `2–3 dB` khoảng `0,5–1 s` trước câu *„Mit dem Bericht vom 19. Februar 2026…“*. |
| 01:11.6–01:15.4 (`s030`) | nặng | **Sai sự kiện / thời điểm:** Lời giới thiệu báo cáo ngày 19/02/2026 nhưng hình vẫn là cảnh phi hành gia trèo ra khỏi mô hình Starliner lúc huấn luyện năm 2024. | Thay bằng trang bìa hoặc nội dung báo cáo điều tra chính thức của NASA (có chuyển động camera nhẹ). |
| 01:15.4–01:19.3 (`s030_z1`) | nặng | **Sai người / sự kiện & LỖI NẶNG v5.9:** Lời giới thiệu NASA-Chef Jared Isaacman và việc xếp loại *Type-A Mishap*, nhưng hình vẫn là Wilmore/Williams ngồi huấn luyện năm 2024. Đồng thời mốc `März 2025` đè lên vai/tay áo Wilmore. | Thay bằng tư liệu đúng Jared Isaacman hoặc trang tài liệu NASA nêu quyết định xếp loại *Type-A Mishap*, đảm bảo tách khỏi thanh chương. |
| 01:19.3–01:23.1 (`s030_z2`) | nặng | **Sai vật / bối cảnh ở câu then chốt:** Lời nói về mức phân loại tai nạn cao nhất của NASA dành cho Starliner, nhưng hình lại chiếu tên lửa SpaceX Falcon 9 phóng. | Thay bằng tư liệu Starliner hoặc trang báo cáo/đồ họa minh họa (PNG) khớp đúng nội dung xếp loại *Type-A Mishap*. |
| 01:28.6–01:36.6 | nhẹ-hoãn | *(Cảnh không đổi)* Trang chữ ký báo cáo (`02/05/2026`) còn hai dải đen dọc hai bên mép và gần như đứng yên (~8 s); lời đang nhắc nguyên nhân kỹ thuật (gioăng Teflon, chất oxy hóa) nhưng hình chỉ là trang chữ ký. | Ghi sổ tập sau: cắt/phóng nền bỏ dải đen dọc, thêm chuyển động camera nhẹ và dùng đúng trang nêu nguyên nhân kỹ thuật. |
| 01:36.6–01:49.9 (`s010_ch09`) | nhẹ | Logo `NASA LIVE` của nguồn chồng vùng logo R góc phải trên; cảnh dài `13,3 s` (> 12 s) tối, gần như giữ nguyên góc dễ gây chùng. | Phóng cắt nhẹ bỏ `NASA LIVE` và chèn thêm 1 cú cắt/cận cảnh khác giữa đoạn để giữ nhịp ≤ 12 s. |
| 01:49.9–01:52.3 (`s140`) | nặng | **Sai sự kiện / vật:** Lời dẫn sang báo cáo chính thức nhưng hình vẫn là cảnh bung dù phụ của Crew-9. Ngoài ra logo NASA nguồn chồng vùng logo R góc phải trên. | Thay bằng trang bìa/tiêu đề báo cáo chính thức của NASA (lia nhẹ). |
| 01:52.3–01:54.8 (`s125_x1`) | nặng | **LỖI NẶNG v5.9 & sai sự kiện:** Chữ telemetry ở góc dưới trái chồng lên mốc `März 2025` (và sát/chồng `Feb. 2026` ở góc dưới phải, `AUTO/DFLT` chồng logo R góc phải trên). Hình vẫn là Crew-9 hạ dù thay vì báo cáo chính thức. | Thay bằng trang báo cáo gốc có đoạn liên quan, đặt vùng chữ cần đọc ở giữa khung, tách khỏi thanh chương và logo R. |
| 01:54.8–02:03.2 (`s126`) | nặng | **Sai người:** Lời nhắc Jared Isaacman hướng phê bình vào NASA, nhưng hình chiếu một người đàn ông mặc vest xám cầm micro tím ngồi ở hàng ghế khán giả/phóng viên (không phải Isaacman). | Thay bằng tư liệu phát biểu đã xác minh của chính Jared Isaacman hoặc trang báo cáo có nội dung tương ứng. |
| 02:03.2–02:13.0 (`s013_ch09`) | nặng | **Sai sự kiện / khung tĩnh chưa khai `stand_in`:** Lời nói về các quyết định kỹ thuật/vận hành của NASA trong và ngay sau chuyến thử Starliner CFT, nhưng hình là khung tĩnh hai người ngồi xem màn hình Crew-9 đáp biển; mốc `März 2025` / `Feb. 2026` nằm đè lên lưng áo hai người tiền cảnh. | Thay bằng trang báo cáo NASA nêu nhận định này (có chuyển động camera) hoặc tư liệu phòng điều khiển Starliner CFT đúng giai đoạn. |
| 02:20.5–02:23.3 (`s015_ch09`) | nặng | **Sai tàu & sai người:** Lời nói Wilmore và Isaacman quy trách nhiệm, nhưng hình lại chiếu tàu **Orion** (Artemis II, 2023) trong phòng sạch. | Thay bằng đoạn Wilmore rồi cắt sang Isaacman khớp đúng nhịp câu lời. |
| 02:23.3–02:26.1 (`s015_ch09_z1`) | nặng | **LỖI NẶNG v5.9:** Mốc `März 2025` trên thanh chương đè trực tiếp lên phần chân/quần của Suni Williams. | Đổi góc quay, dịch khung hình lên trên hoặc thay bằng tư liệu liên quan tới Boeing/Starliner (khớp câu *„und beide nennen Boeing“*) không dính chữ thanh chương. |
| 02:26.1–02:31.3 (`s012_ch09`) | nhẹ | Phông chữ nước ngoài `"FARNBOROUGH INTERNATIONAL"` chiếm > 15% khung hình (sự kiện triển lãm hàng không); đường kẻ thanh chương cắt ngang ngực và `März 2025` sát mép vai Isaacman. | Phóng cắt cận hơn vào Isaacman hoặc thay bằng tư liệu Isaacman tại sự kiện NASA chính thức/nền sạch hơn, chừa khoảng trống dưới đáy cho thanh chương. |

## 4. Điểm số chi tiết (thang 100)
- **Hình khớp lời, đúng lúc:** `7 / 25`
- **Âm thanh (nhạc, SFX, tiếng gốc):** `18 / 20`
- **Chữ trên hình & v5.9 / Cấm SVG:** `5 / 15`
- **Chuyển động, điểm cắt, không rác tư liệu:** `6 / 15`
- **Đúng thời đại, đúng vật:** `4 / 15`
- **Giọng đọc đúng:** `10 / 10`

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 50; LỖI NẶNG: 14
