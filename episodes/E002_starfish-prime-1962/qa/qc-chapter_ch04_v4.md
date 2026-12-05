Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-234745/video.mp4) (`00:00–02:06`) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-234745/audio.mp3) của chương `ch04` (*Das unsichtbare Echo* – Tiếng vọng vô hình) theo luật lượt chấm lại có phạm vi.

### 1. Kiểm tra các cảnh đã đổi, cảnh kề và đối chiếu lỗi lượt trước
- **Lỗi nặng lượt trước ở `00:09` (`s118m`) — ĐÃ HẾT (không đưa vào bảng):** Đoạn cắt rác ~1 giây cảnh tháp bệ phóng và khói nổ đã được bỏ hoàn toàn.
- **Cảnh đã đổi `s118m` (`00:05.1–00:07.7`) và `s118s` (`00:07.7–00:10.4`):** Sạch lỗi. `s118m` quay cận máy ghi đồ thị giấy thời 1960 (có tay cầm bút chì đánh dấu đường ghi), nối gọn sang `s118s` là máy ghi dữ liệu băng từ cuộn quay thời 1960; đúng thời đại, hợp bối cảnh *Messstation* (trạm đo), thời lượng mỗi cảnh đều trên 1,5 giây, không có viền đen hay rác tư liệu.
- **Cảnh kề `s117` (`00:00.0–00:05.1`) và `s119c` (`00:10.4–00:16.0`):** Giữ nguyên như lượt 3; còn 2 lỗi nhẹ cũ, không phát sinh lỗi mới.
- **Toàn chương (`00:00–02:06`):**
  - Không có lỗi nặng mới (đúng thời đại, đúng vật, không có nhãn *Symbolbild* – hình minh họa thay thế – hay nhãn/câu báo AI).
  - Không có lỗi nhẹ mới ở cảnh không đổi (`nhẹ-hoãn`: 0).
  - Giọng đọc *Konrad* rõ, khớp kịch bản từng câu, ngữ điệu tự nhiên; các tên riêng (*Christchurch*, *Samuel und Ruth Neff*, *Samoa*, *Tonga*, *Van-Allen-Gürtel* – vành đai Van Allen) khớp danh sách đã duyệt trong `qa/lexicon_ok.md`.

### 2. Bảng lỗi còn lại (11 lỗi nhẹ từ lượt trước)

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:02 | nhẹ | *(Còn từ lượt trước, cảnh kề `s117`)* Dòng tiêu đề phụ `KAPITEL 4` (Chương 4) nằm trên nền bản đồ xám sáng góc trái dưới nên vẫn hơi nhạt, tương phản thấp, khó đọc trên điện thoại. | Thêm hoặc tăng lớp phủ tối (gradient) nhẹ ở góc trái dưới, hoặc tăng độ đậm/sáng cho chữ `KAPITEL 4`. |
| 00:13–00:15 | nhẹ | *(Còn từ lượt trước, cảnh kề `s119c`)* Sau khi vầng sáng chân trời mờ tắt ở `00:10–00:12`, khoảng 2,5–3 giây cuối khung hình tối đen gần như trống rỗng (chỉ còn một chấm trắng nhỏ) lúc lời mô tả *„ein Fotometer, ein Gerät, das das schwache Leuchten des Himmels misst“* (một quang kế, thiết bị đo ánh sáng yếu của bầu trời). | Cắt ngắn phần tối đen ở đuôi clip hoặc thay bằng đoạn bầu trời đêm có ánh sáng yếu rõ hơn (hoặc thiết bị đo quang học cùng thời, khai `stand_in` nếu là hình đứng thay). |
| 00:16–00:22 | nhẹ | *(Còn từ lượt trước)* Sơ đồ độ cao khí quyển (`50 km`, `100 km`, `200 km`) chưa minh họa đúng ý khoảng cách địa lý rất xa tới Christchurch (*„Christchurch liegt viel zu weit weg“* – Christchurch nằm quá xa). | Thay bằng bản đồ khoảng cách Thái Bình Dương – New Zealand hoặc tư liệu bầu trời đêm/trạm quan sát. |
| 00:23 | nhẹ | *(Còn từ lượt trước)* Còn đoạn cắt ngắn ~1 giây (< 1,5 giây) hình đường sức từ đứt nét xen giữa sơ đồ độ cao (`00:22`) và nền trời mờ (`00:24`), gây giật mối nối. | Cắt bỏ 1 giây rác ở `00:23`, nối thẳng từ sơ đồ sang cảnh bầu trời sáng. |
| 00:24–00:26 | nhẹ | *(Còn từ lượt trước)* Hình trễ lời ~2–3 giây: lời mô tả *„steigen weiße Strahlen am Himmel auf“* (các tia sáng trắng dâng lên trên bầu trời) nhưng suốt 3 giây màn hình chỉ là nền xám mờ trống, tới `00:27` mới hiện ánh sáng. | Dời điểm vào của đoạn tư liệu ánh sáng bầu trời sớm hơn ~2–3 giây để khớp lời. |
| 00:27 và 00:30–00:33 | nhẹ | *(Còn từ lượt trước)* Lặp gần như cùng một khung hình quả cầu sáng xanh (cùng đường chân trời và cụm mây nhỏ) chỉ cách nhau 2 giây. | Đổi một trong hai đoạn (`00:27` hoặc `00:30–00:33`) sang góc quay/đoạn tư liệu ánh sáng cực quang khác. |
| 00:37–00:42 | nhẹ | *(Còn từ lượt trước)* Khung hình phần lớn là nền xám mờ trống suốt ~5,8 giây (chỉ có vệt sáng nhỏ góc dưới phải), ít chuyển động, minh họa mờ nhạt cho ý *„Die neuseeländische Luftwaffe nutzt das Licht sogar für eine Übung zur U-Boot-Jagd“* (Không quân New Zealand thậm chí dùng ánh sáng này để diễn tập săn tàu ngầm). | Chọn đoạn tư liệu bầu trời đêm sáng rõ hơn hoặc cảnh biển đêm/máy bay tuần tra (không lộ phù hiệu Mỹ, khai `stand_in` nếu là hình đứng thay). |
| 00:37–00:42, 01:03–01:04, 01:44–01:46, 01:57–02:00 | nhẹ | *(Còn từ lượt trước)* Vẫn còn viền tối/đen dọc mỏng ở mép khung hình (rõ nhất ở hai mép trái–phải của `01:44–01:46` và `01:57–02:00`). | Tăng zoom/crop thêm ~2–3% ở các đoạn tư liệu này để loại sạch viền đen mép khung. |
| 01:11–01:17 | nhẹ | *(Còn từ lượt trước)* Đồ thị tư liệu bị cắt cụt dòng chữ trục ngang `HORIZONTAL DISTANCE FROM BURST ~ KM` (khoảng cách ngang từ tâm nổ tính bằng km) sát mép dưới và chữ `TIME` (thời gian) ở góc trên phải. | Thu nhẹ tỷ lệ/chỉnh khung crop (hoặc đổi đoạn tư liệu đồ thị khác) để không cắt dở chữ ở mép hình. |
| 01:17–01:18 | nhẹ | *(Còn từ lượt trước)* Nhạc nền chạy đều xuyên qua điểm chuyển `[RẼ]` (*„Aber ein anderer Teil kommt nie herunter“* – Nhưng một phần khác không bao giờ rơi xuống), chưa hạ/tắt nhẹ trước cú lật (trong khi `[PAUSE 1.0s]` ở `01:43–01:44` ngắt nhạc gọn). | Hạ/tắt nhạc ~1–1,5 giây ngay trước `01:17–01:18` rồi vào lại cho mạch vành đai bức xạ. |
| 01:33–01:43 | nhẹ | *(Còn từ lượt trước)* Đoạn `01:33–01:39` gần như đứng yên suốt 7 giây và đưa hình vệ tinh vào sớm 7 giây trước câu *„Und genau dort fliegen Satelliten“* (Và chính tại đó các vệ tinh bay – ở `01:41`); đến mối nối `01:40` giữ nguyên bố cục vệ tinh nhưng dịch nhẹ vị trí và bật sáng đột ngột, tạo cảm giác nhảy hình. | Dùng tư liệu/hoạt họa về vành đai bức xạ quanh Trái Đất cho `01:33–01:39`, chỉ cắt sang cảnh vệ tinh đúng lúc câu về vệ tinh ở `01:40`. |

### 3. Bảng điểm (thang 100, `docs/qc-checklist.md` mục "Chương")
- Hình khớp lời, đúng lúc: **19 / 25** (đã sửa tốt cụm `00:05–00:10`, còn các chỗ trễ/minh họa mờ ở cảnh cũ).
- Âm thanh (nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ): **18 / 20** (giọng rõ, nhạc không lấn, nghỉ `01:43–01:44` gọn; còn chỗ `[RẼ]` `01:17–01:18`).
- Chữ trên hình (tên chương, thẻ, nhãn đúng luật, đọc được): **13 / 15** (đúng luật không nhãn AI/minh họa; còn độ tương phản `KAPITEL 4` và đồ thị cắt mép chữ).
- Chuyển động, điểm cắt, không rác tư liệu: **10 / 15** (hết rác cắt nặng ở `00:09`; còn 1 giây chớp ở `00:23`, lặp hình `00:27/00:30`, viền mép mỏng và nhảy hình `01:40`).
- Đúng thời đại, đúng vật: **14 / 15** (toàn bộ là tư liệu thời 1962, đã loại cảnh bệ phóng lệch bối cảnh ở `00:09`).
- Giọng đọc đúng: **10 / 10** (phát âm tiếng Đức chuẩn, đúng tên riêng theo `qa/lexicon_ok.md`, không nuốt hay lặp chữ).

KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0
