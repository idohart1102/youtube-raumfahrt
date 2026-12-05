### Báo cáo kiểm nháp chương `ch04` (*„Das unsichtbare Echo“* – Tiếng vọng vô hình) – Tập E002 (lượt chấm lại có phạm vi)

Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-232512/video.mp4) (1280×720, 126,9 giây) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/pollock/episodes/E002_starfish-prime-1962/qa/runs/qc-chapter_ch04_20261205-232512/audio.mp3) (126,9 giây).

---

### 1. Rà soát lỗi lượt trước (đã hết vs. còn lỗi)

- **Đã hết (không đưa vào bảng lỗi):**
  - **`00:10–00:15` (nặng, `s119c`)**: Đã loại bỏ hoàn toàn cảnh phòng điều khiển Mỹ có 6 nam giới đeo tai nghe, sĩ quan quân phục Mỹ và chữ `DOUGLAS`.
  - **`01:18–01:22` (nặng, `s133`)**: Đã bỏ hẳn đồ họa `DEPOSITION REGION / 25 KM / 30 KM` (vùng lắng hạt ở tầng thấp) và hoạt họa hạt rơi xuống mặt đất; bản mới là hoạt họa vụ nổ trên cao và cận cảnh các electron mang dấu `(-)` dọc theo đường sức từ, khớp đúng lời *„Aber ein anderer Teil kommt nie herunter. Unzählige Elektronen bleiben im Magnetfeld gefangen.“* (Nhưng một phần khác không bao giờ rơi xuống. Vô số electron bị giam trong từ trường.) và nối mượt sang `s135` (`01:23–01:27`).
  - **Viền đen ở `00:00–00:04` (`s117`)**: Cảnh mới đã cắt sạch viền đen mép phải (nhưng viền tối/đen vẫn còn ở các cảnh chưa đổi khác).
- **Còn lỗi:**
  - **1 lỗi nặng còn nguyên ở `00:09` (`s118m`)**: Dù `s118m` thuộc danh sách cảnh đã đổi, đúng giây `00:09` vẫn còn nguyên đoạn cắt rác ~1 giây cảnh tháp bệ phóng tên lửa khói đen trắng mù mịt ngay sau máy ghi giấy, ngay lúc lời giới thiệu vợ chồng Samuel và Ruth Neff tại trạm đo nhỏ ở Christchurch.
  - **10 lỗi nhẹ lượt trước vẫn còn** (trong đó dòng viền đen đã sạch phần `00:00–00:04`, chỉ còn ở các cảnh chưa đổi).
- **Lỗi mới:**
  - **1 lỗi nhẹ mới ở cảnh đã đổi `s119c` (`00:13–00:15`)**: Phần nửa sau tối đen gần như toàn khung hình.
  - **0 lỗi nặng mới** ở bất kỳ đâu trong chương; **0 lỗi `nhẹ-hoãn`** mới ở các cảnh không đổi.

---

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:02 | nhẹ | *(Còn từ lượt trước, cảnh đã đổi `s117`)* Dòng tiêu đề phụ `KAPITEL 4` (Chương 4) nằm trên nền bản đồ xám sáng góc trái dưới nên vẫn hơi nhạt, tương phản thấp, khó đọc trên điện thoại. | Thêm/tăng lớp phủ tối (gradient) nhẹ ở góc trái dưới hoặc tăng độ đậm/sáng cho chữ `KAPITEL 4`. |
| 00:09 | **nặng** | *(Còn từ lượt trước, trong cảnh đã đổi `s118m`)* Vẫn còn nguyên đoạn cắt rác ~1 giây (< 1,5 giây) cảnh khói nổ và tháp bệ phóng tên lửa ngay sau cảnh máy ghi giấy (`00:05–00:08`), sai hoàn toàn bối cảnh ngay lúc lời giới thiệu vợ chồng Samuel và Ruth Neff tại trạm đo ở Christchurch. | Cắt bỏ hoàn toàn phần đuôi từ ~`00:08.5–00:09` của `s118m`; kéo chậm nhẹ/nối dài đoạn máy ghi giấy thêm ~1 giây hoặc dời sớm điểm vào của `s119c`. |
| 00:13–00:15 | nhẹ | *(Lỗi mới ở cảnh đã đổi `s119c`)* Sau khi vầng sáng chân trời mờ tắt ở `00:10–00:12`, khoảng 2,5–3 giây cuối khung hình tối đen gần như trống rỗng (chỉ còn một chấm trắng nhỏ), trong lúc lời mô tả *„ein Fotometer, ein Gerät, das das schwache Leuchten des Himmels misst“* (một quang kế, thiết bị đo ánh sáng yếu của bầu trời). | Cắt ngắn phần tối đen ở đuôi clip hoặc thay/bổ sung đoạn tư liệu bầu trời đêm còn ánh sáng yếu rõ hơn (hoặc thiết bị đo quang học cùng thời, khai `stand_in` nếu là hình đứng thay). |
| 00:16–00:22 | nhẹ | *(Còn từ lượt trước, cảnh kề `s120`)* Sơ đồ độ cao khí quyển (`50 km`, `100 km`, `200 km`) chưa minh họa đúng ý khoảng cách địa lý rất xa tới Christchurch (*„Christchurch liegt viel zu weit weg“* – Christchurch nằm quá xa). | Thay bằng bản đồ khoảng cách Thái Bình Dương – New Zealand hoặc tư liệu bầu trời đêm/trạm quan sát. |
| 00:23 | nhẹ | *(Còn từ lượt trước)* Vẫn lọt đoạn cắt ngắn ~1 giây (< 1,5 giây) hình đường sức từ đứt nét xen giữa sơ đồ độ cao (`00:22`) và nền trời mờ (`00:24`), gây giật mối nối. | Cắt bỏ 1 giây rác ở `00:23`; nối thẳng từ `s120` sang cảnh bầu trời sáng. |
| 00:24–00:26 | nhẹ | *(Còn từ lượt trước)* Hình trễ lời ~2–3 giây: lời mô tả *„steigen weiße Strahlen am Himmel auf“* (các tia sáng trắng dâng lên trên bầu trời) nhưng suốt 3 giây màn hình chỉ là nền xám mờ trống, tới `00:27` mới hiện ánh sáng. | Dời điểm vào (in-point) của đoạn tư liệu ánh sáng bầu trời sớm hơn ~2–3 giây để khớp lời. |
| 00:27 và 00:30–00:33 | nhẹ | *(Còn từ lượt trước)* Lặp gần như cùng một khung hình quả cầu sáng xanh (cùng đường chân trời và cụm mây nhỏ) chỉ cách nhau 2 giây. | Đổi một trong hai đoạn (`00:27` hoặc `00:30–00:33`) sang góc quay/đoạn tư liệu ánh sáng cực quang khác. |
| 00:37–00:42 | nhẹ | *(Còn từ lượt trước)* Khung hình phần lớn là nền xám mờ trống suốt ~5,8 giây (chỉ có vệt sáng nhỏ góc dưới phải), ít chuyển động, minh họa mờ nhạt cho ý *„Die neuseeländische Luftwaffe nutzt das Licht sogar für eine Übung zur U-Boot-Jagd“* (Không quân New Zealand thậm chí dùng ánh sáng này để diễn tập săn tàu ngầm). | Chọn đoạn tư liệu bầu trời đêm sáng rõ hơn hoặc cảnh biển đêm/máy bay tuần tra (không lộ phù hiệu Mỹ, khai `stand_in` nếu là hình đứng thay). |
| 00:37–00:42, 01:03–01:04, 01:44–01:46, 01:57–02:00 | nhẹ | *(Còn từ lượt trước ở các cảnh chưa đổi; đã hết ở `00:00–00:04`)* Vẫn còn viền tối/đen dọc mỏng ở mép khung hình (rõ nhất ở hai mép trái–phải của `01:44–01:46` và `01:57–02:00`). | Tăng zoom/crop thêm ~2–3% ở các đoạn tư liệu này để loại sạch viền đen mép khung. |
| 01:11–01:17 | nhẹ | *(Còn từ lượt trước, cảnh kề `s132`)* Đồ thị tư liệu bị cắt cụt dòng chữ trục ngang `HORIZONTAL DISTANCE FROM BURST ~ KM` sát mép dưới và chữ `TIME` ở góc trên phải. | Thu nhẹ tỷ lệ/chỉnh khung crop (hoặc đổi đoạn tư liệu đồ thị khác) để không cắt dở chữ ở mép hình. |
| 01:17–01:18 | nhẹ | *(Còn từ lượt trước)* Nhạc nền chạy đều xuyên qua điểm chuyển `[RẼ]` (*„Aber ein anderer Teil kommt nie herunter“* – Nhưng một phần khác không bao giờ rơi xuống), chưa hạ/tắt nhẹ trước cú lật (trong khi `[PAUSE 1.0s]` ở `01:43–01:44` ngắt nhạc rất gọn). | Hạ/tắt nhạc ~1–1,5 giây ngay trước `01:17–01:18` rồi vào lại cho mạch vành đai bức xạ. |
| 01:33–01:43 | nhẹ | *(Còn từ lượt trước)* Đoạn `01:33–01:39` gần như đứng yên suốt 7 giây và đưa hình vệ tinh vào sớm 7 giây trước câu *„Und genau dort fliegen Satelliten“* (Và chính tại đó các vệ tinh bay – ở `01:41`); đến mối nối `01:40` giữ nguyên bố cục vệ tinh nhưng dịch nhẹ vị trí và bật sáng đột ngột, tạo cảm giác nhảy hình (jump cut). | Dùng tư liệu/hoạt họa về vành đai bức xạ quanh Trái Đất cho `01:33–01:39`, chỉ cắt sang cảnh vệ tinh đúng lúc câu về vệ tinh ở `01:40`. |

---

### 3. Ghi nhận tích cực & điểm không lỗi
- **Giọng đọc & âm thanh**: Giọng Konrad rõ, tự nhiên, không lặp hay nuốt chữ; toàn bộ tên riêng (`Christchurch`, `Samuel und Ruth Neff`, `Samoa`, `Tonga`, `Van-Allen-Gürtel`) và số liệu (`1.500`, `5–10`, `12`) đọc chuẩn, nhất quán và khớp `qa/lexicon_ok.md`. Nhạc nền nằm dưới giọng êm, không lấn; điểm `[PAUSE 1.0s]` ở `01:43–01:44` xử lý sạch. Chương không có tiếng gốc (`[O-TON]`).
- **Luật chữ & AI**: Không có nhãn `Symbolbild` (ảnh minh họa) hay nhãn/chữ báo AI trên hình; không có thẻ chữ thừa hay đè nhau.
- **Đoạn giữa và kết chương (`00:43–01:10`, `01:18–01:32`, `01:44–02:06`)**: Hoạt họa từ trường Trái Đất, đoạn `s133` mới (electron `(-)` dọc đường sức từ) nối sang `s135` (xoắn ốc dọc đường sức từ) và `BETA TRAPPING` (`01:28–01:32`) rất mạch lạc, khớp lời.

---

### 4. Bảng chấm điểm (thang 100 – `docs/qc-checklist.md` mục Chương)

| Mục | Điểm | Nhận xét |
|---|---:|---|
| Hình khớp lời, đúng lúc (25) | 18 | Đã sửa sạch 2 lỗi nặng ở `s119c` và `s133`; vẫn còn lỗi nặng `00:09` và một số lỗi nhẹ khớp nhịp/tối đen (`00:13–00:15`, `00:16–00:22`, `00:24–00:26`, `00:37–00:42`, `01:33–01:39`). |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ (20) | 18 | Nhạc dưới giọng êm, `[PAUSE 1.0s]` ở `01:43` gọn; chỉ còn nhạc chạy đều qua `[RẼ]` ở `01:17–01:18`. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được (15) | 12 | Đúng luật E002; còn chữ `KAPITEL 4` hơi nhạt trên nền sáng và chữ đồ thị ở `01:11–01:17` bị cắt cụt mép. |
| Chuyển động, điểm cắt, không rác tư liệu (15) | 8 | Còn rác tư liệu ~1 giây ở `00:09` (nặng), cắt rác 1 giây ở `00:23`, lặp hình `00:27`/`00:30–00:33`, jump cut `01:40`, viền đen ở vài cảnh chưa đổi. |
| Đúng thời đại, đúng vật (15) | 12 | Hết lỗi sĩ quan Mỹ/DOUGLAS và `DEPOSITION REGION`; còn lọt 1 giây bệ phóng tên lửa sai bối cảnh ở `00:09`. |
| Giọng đọc đúng (10) | 10 | Rõ ràng, đúng và nhất quán theo `qa/lexicon_ok.md`. |
| **Tổng** | **78** | Còn 1 lỗi nặng ở `00:09` (`s118m`). |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 1
