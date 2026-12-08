Đã xem và nghe trực tiếp toàn bộ đoạn 1/3 ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_1/video.mp4), 854×480, 30 fps, thời lượng 07:21,86; [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_1/audio.mp3)) và đối chiếu với [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md), kịch bản tiếng Đức, phiếu lời hứa và metadata.

### Kiểm tra nhanh các luật bắt buộc đoạn 1/3
- **Mở đầu & nhịp cắt**: Câu mở đặt ngay giữa sự cố (*„Kaltes Wasser kriecht über den Hinterkopf von Luca Parmitano…“* – nước lạnh bò sau gáy Luca Parmitano), hình mở camera mũ ngoài trạm ISS ấn tượng; lần chuyển cảnh đầu ở ~00:06,5 (đúng khung 5–8 s). Không có cảnh dưới 1 s, không có chuỗi quá 3 cảnh dưới 2 s liền nhau.
- **Sa bàn trước 2:00 & sàn tư liệu thật**: Có sa bàn sức căng bề mặt + mặt cắt mũ ở 01:14–01:39 (25 s, ≤ 30 s). Tỷ lệ tư liệu thật trong 6 phút đầu ước ~81% (≥ 75%).
- **Nhãn AI, chữ nguồn, logo R**: Không có câu/nhãn báo AI, không chữ nguồn/credit/giấy phép. Logo R góc phải trên hiện liên tục từ 00:00 tới 07:21,86 (hơi mờ trên nền trang tài liệu trắng nhưng vẫn thấy rõ quầng tối, hợp lệ). Mốc chương (`0:59`, `2:09`, `4:35`, `7:16`) khớp metadata.
- **Đối chiếu chú thích, thẻ thông tin, thanh chương trong đoạn 1/3**:
  - Chú thích: `03:18.9 s409` (`Rollout · 26. Mai 2013` – kéo tên lửa ra bệ) và `04:59.0 s289` (`Modul Nauka · ISS, 2021`) đúng sự thật, cần thiết để giữ đúng thời đại, đọc rõ; riêng `02:42.4 s402_b` (`Alexander Gerst · 2013`) bị chìm chữ trắng trên bộ đồ trắng (xem bảng).
  - Thẻ thông tin (`00:06.5 s00_02`, `01:53.2 ch01_s08`, `03:44.3 c02_16`, `04:05.2 s075`, `04:41.0 ch06_s18`, `05:03.0 s376`, `07:07.7 ch03_s35`): mọi tên, ngày, giờ UTC, tuổi đều khớp `facts.md`; thẻ ở 00:06,5 nằm gọn ở lần cắt đầu, không che cảnh mở; không thẻ nào đè phụ đề tiếng gốc hay logo R. Riêng `c02_16` lặp lời và mờ số `43` (xem bảng).
  - Thanh dòng thời gian chương (`ch01`–đầu `ch04`): gọn, mảnh, đúng mốc, không giống slide (chỉ hơi chìm trên 3 trang PDF nền trắng).

---

### Bảng lỗi chi tiết

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 01:05–01:13 | Nhẹ | Hình trang báo cáo MIB (`Figure 1-1` kèm đoạn chữ tiếng Anh dài về sự cố máy hút bụi sau EVA) kéo dài ~8 s trong khi lời đang giải thích trọng lực trên Trái Đất và không có chiều „xuống“ trong vi trọng lực → lệch ý lời đọc, nền trắng tinh cũng làm thanh dòng thời gian bị chìm. | Cắt ngắn hoặc thay bằng cảnh tư liệu nước lơ lửng/sinh hoạt vi trọng lực trên ISS (hoặc vào sớm hơn cảnh chuyển sang sa bàn giọt nước) cho lời „Auf der Erde wäre so ein Leck lästig…“. |
| 02:14–02:21 | Nhẹ | Chuỗi ảnh dọc thời thơ ấu và chân dung Parmitano có dải đen dọc (pillarbox) rất dày hai bên chiếm ~50% khung hình trong 8 giây liền. | Phóng cắt nhẹ (crop/fill) hoặc đặt nền mờ đồng bộ (blurred backdrop/dark canvas) cho đoạn ảnh dọc trong tư liệu hồ sơ Parmitano để bỏ dải đen trơ hai bên. |
| 02:29–02:41 & 02:46–02:58 | Nhẹ | Hai cảnh tĩnh dài liên tiếp (~12–13 s ảnh tập thể 6 người ESA và ~13 s minh họa bể tập `ESA-Trainingsbecken · Köln` không có diễn biến đồ họa), tạo cảm giác chùng nhịp giữa chương 2. | Chia đôi bằng 1 cảnh chuyển (ví dụ cận mặt Parmitano/Gerst trên ảnh tập thể hoặc cảnh tập bể NBL/huấn luyện ESA) hoặc thêm hoạt họa đơn giản (đường quỹ đạo tập/chú thích ngắn) trong cảnh bể tập. |
| 02:42–02:45 | Nhẹ | Chú thích `s402_b` (`„Alexander Gerst · 2013“`) chữ trắng đặt thẳng lên bộ đồ vũ trụ trắng ở góc dưới trái khiến phần `„Gerst · 2013“` gần như mất hẳn, rất khó đọc ở 480p; đồng thời lời đang đọc thẳng *„Einer von ihnen ist Alexander Gerst“* nên chân dung không phải hình khó hiểu. | Thêm nền dải bóng tối (gradient scrim) góc dưới trái để chữ đọc rõ ở 480p (nếu giữ làm nhãn năm 2013), hoặc bỏ hẳn chú thích vì ảnh tự rõ theo lời. |
| 03:44–03:48 | Nhẹ | Thẻ thông tin `c02_16` (`„Chris Cassidy · NASA-Astronaut, 43“`) lặp nguyên vẹn thông tin lời đang đọc cùng lúc (*„Chris Cassidy von der NASA, 43 Jahre alt“*), không mang thông tin mới; phần `„, 43“` rơi vào sọc trắng cờ Mỹ bị mờ ở 480p. | Đổi nội dung mang thông tin mới từ `facts.md` (ví dụ `„Chris Cassidy · EV1, roter Streifen“` – EV1, sọc đỏ, hoặc `„Chris Cassidy · 2. Raumflug, STS-127“`) và thêm bóng tối nhẹ góc dưới trái. |
| 05:11–05:15, 05:21–05:27, 05:34–05:37, 07:08–07:10 | Nhẹ | Lặp lại nguyên xi 4 đoạn tư liệu đã dùng ở phần mở đầu Hook (05:11 lặp 00:37; 05:21 lặp 00:41; 05:34 lặp 00:24; 07:08 lặp 00:49). | Thay bằng các đoạn cắt khác từ băng EVA-23 (`F01`), ảnh EVA-23 và các góc máy khác của phòng điều khiển Houston để tránh cảm giác lặp cảnh. |
| 05:38–05:50 | Nhẹ | Ở cảnh đồ họa mũ `05:49–05:50`, chữ `„Beutel geleert“` (đã hút cạn túi) màu xanh nhạt đặt đè lên viền mũ trắng rất khó đọc; hai dòng tiêu đề căn giữa phía trên `„Cassidy prüft das Visier“` (05:38) và `„Verdacht: Trinkbeutel“` (05:47) mang hơi hướng slide và lặp ý lời đọc. | Dịch nhãn `„Beutel geleert“` ra vùng nền xanh tối bên phải hoặc tăng tương phản; bỏ/thu gọn hai dòng tiêu đề kiểu slide phía trên. |
| 07:01–07:03 | Nhẹ | Trong tiếng gốc `o05` của Luca Parmitano (*„Aber woher kommt es dann? Es ist zu viel.“* – Nhưng vậy thì nó từ đâu ra? Nhiều quá rồi.), phụ đề không ghi tên người nói (theo luật dưới 60 s) trong khi hình cắt thẳng sang ảnh 2 nhân viên mặt đất Houston đeo tai nghe → dễ khiến người xem hiểu nhầm người ở Houston đang nói câu này. | Đổi hình đoạn `07:01–07:03` sang băng camera mũ/cảnh EVA ngoài trạm của Parmitano (hoặc hiển thị lại tên `Luca Parmitano` trên phụ đề nếu giữ ảnh phòng điều khiển). |
| 07:07–07:10 | Nhẹ | Thẻ thông tin `ch03_s35` (`„13:05 UTC · Entscheidung in Houston“`) gần như lặp lại lời đọc cùng lúc (*„Um 13:05 Uhr fällt in Houston eine Entscheidung“*), chỉ bổ sung `UTC`. | Có thể rút gọn thành mốc mới hơn (ví dụ `„13:05 UTC · PET 01:08 · Houston“`) hoặc giữ nguyên nếu muốn nhấn mốc đồng hồ. |

*(Lưu ý: đoạn cắt ở 07:21,86 ngay chữ „Shane Kim…“ là điểm chia tự động giữa đoạn 1/3 và 2/3, không tính lỗi.)*

---

### 3 điểm mạnh
1. **Mở đầu cuốn hút và trả lời hứa sớm**: Câu mở đưa thẳng vào tình huống sinh tử, camera mũ EVA chân thực, cắt cảnh đầu đúng giây 6,5, có tiếng gốc `o01` từ 00:41 và nêu đủ tên `Luca Parmitano`, `Außenbordeinsatz` (đi bộ ngoài trạm), `anderthalb Liter` (một lít rưỡi) trong 30 giây đầu.
2. **Sa bàn sức căng bề mặt & bản đồ DACH xuất sắc**: Sa bàn trước mốc 2:00 (01:14–01:39) minh họa cực rõ lực `Oberflächenspannung` (sức căng bề mặt) và đường nước bò quanh đầu trong mũ; bản đồ đêm Oberpfaffenhofen–München–Columbus (03:36–03:43) và cảnh đối chiếu bộ đồ sọc đỏ Cassidy / trắng Parmitano (03:57–04:03) khớp lời hoàn hảo.
3. **Giọng đọc và trộn âm chuẩn mực**: Giọng Konrad tự nhiên, nhấn nhịp tốt, phát âm chuẩn xác mọi tên riêng, số và giờ (khớp hoàn toàn `lexicon_ok.md`); nhạc nền nâng cảm xúc mà không lấn giọng, tắt sạch trước cả 5 đoạn tiếng gốc; phân biệt đúng người nói Chris Cassidy ở `o02` (05:58).

### 3 điểm yếu
1. **Lặp tư liệu giữa Hook và Chương 3**: Bốn cảnh từ Hook (3 đoạn video và 1 ảnh) bị dùng lại y nguyên ở Chương 3 (05:11, 05:21, 05:34, 07:08).
2. **Tương phản chữ và dải đen ở vài cảnh**: Chữ trắng/xanh nhạt đè lên bộ đồ hoặc mũ trắng ở 02:42 (`Alexander Gerst · 2013`), 03:44 (`, 43`), 05:49 (`Beutel geleert`); chuỗi ảnh dọc 02:14–02:21 để dải đen dày hai bên.
3. **Vài điểm hụt nhịp / dễ hiểu nhầm người nói**: Hai cảnh tĩnh ~12–13 s liên tiếp ở 02:29–02:58 làm chùng nhẹ nhịp Chương 2, và cảnh 2 nhân viên đeo tai nghe ở Houston dưới tiếng gốc không gắn tên của Parmitano (`o05`, 07:01–07:03) dễ gây nhầm người nói.

---

### Chấm điểm (thang `docs/qc-checklist.md` mục Bản cuối – 100 điểm)
- **Giữ chân: mở đầu, nhịp, không chỗ muốn tua**: 17 / 20
- **Hình khớp lời, không lặp cảnh**: 15 / 20
- **Âm thanh tổng thể**: 15 / 15
- **Đúng thời đại, nhãn và chú thích đúng**: 13 / 15
- **Lời hứa của tiêu đề và thumbnail được trả**: 15 / 15
- **Giọng đọc đúng**: 10 / 10
- **15–20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình** *(đoạn 1/3 kiểm phần sạch credit/nguồn/AI)*: 5 / 5

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0

---

Báo cáo chấm **qc-final (lớp chặn 4)** cho tập **E007 (`parmitano-eva23`), đoạn 2/3**.
- **Media đã xem và nghe toàn bộ**: [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_2/video.mp4) (480p, 854×480, 30 fps, dài 07:21.85) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_2/audio.mp3), tương ứng khoảng **07:22 – 14:44** của cả tập (từ giữa phần giới thiệu Shane Kimbrough ở chương 4 *Terminate* đến giữa chương 8 *Acht verstopfte Löcher*).
- **Phạm vi không nằm trong đoạn 2/3**: câu mở đầu/hook (đoạn 1/3), 3 chú thích trên hình (02:42, 03:18, 04:59 — đều thuộc đoạn 1/3) và vùng end screen 15–20 giây cuối (đoạn 3/3).

---

### Kiểm tra nhanh các hạng mục bắt buộc trong đoạn 2/3
- **Logo R góc phải trên**: có mặt liên tục từ 00:00 đến 07:21 (có quầng tối nhẹ nên vẫn thấy trên trang PDF trắng). Không có nhãn AI, không có „Symbolbild“, không có chữ nguồn/credit/giấy phép, không có chữ „KAPITEL“ trên tên chương.
- **Giọng đọc (Konrad) & O-Ton**: sạch lỗi phát âm; toàn bộ tên riêng và thuật ngữ (`Capcom`, `ISS`, `Houston`, `Z1`, `Quest`, `Pawel Winogradow`, `Fjodor Jurtschichin`, `Karen Nyberg`, `3011`, `EVA-22`, `Fan-Pump-Separator`, `FPS`, `innere Luke`, `Rettungsmanöver, sondern das Ende`) khớp `qa/lexicon_ok.md`, ngữ điệu tự nhiên. Tiếng gốc `o06` (00:04–00:14, Shane Kimbrough) rõ, nhạc tắt sạch dưới tiếng gốc, phụ đề 2 dòng không ngoặc kép, tên + ngày chỉ ở khối đầu và đọc rõ ở 480p.
- **Thẻ thông tin trên hình** (2 thẻ rơi vào đoạn 2/3):
  - `04:37–04:40` (11:59 cả tập) **`Pawel Winogradow · Kommandant, 59`**: ĐẠT — đúng người, đúng `facts.md`, mang thông tin mới (vai trò + tuổi), một dòng gọn góc dưới trái, không đè phụ đề/logo.
  - `05:20–05:23` (12:42 cả tập) **`EMU 3011 · 0,5 bis 1 Liter`**: đúng dữ kiện, đọc rõ, nhưng đặt trên trang chữ PDF (không phải hình bộ đồ EMU 3011) và lặp lại đúng con số lời đọc đang nói cùng giây (xem bảng).
- **Thanh dòng thời gian chương**: đủ mốc cho 5 chương (`ch04`–`ch08`), mảnh, gọn trên nền tối, nhưng mờ/gần như mất hút và đè chữ đen khi nền là trang PDF trắng.
- **Sàn tư liệu thật (ước tính trong đoạn 2/3)**: tư liệu thật (video + ảnh NASA + trang tài liệu MIB có chuyển động máy) chiếm khoảng ~69–70% (đạt ngưỡng quanh 70% cho đoạn giữa), khối minh họa FPS liền dài nhất ~30 giây (`06:44–07:13`).

---

### Bảng lỗi phát hiện (đoạn 2/3)

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 00:08–00:14, 00:39–00:43, 07:21 | Nhẹ | **Lặp cảnh mạnh và lệch nội dung**: cùng một góc quay tổ bay bên trong ISS trước cửa chốt gió Quest (áo xanh dương lưng lưới đen, ống thông gió đỏ) bị dùng lại tới **6 lần** trong đoạn 2/3 (đúng chỗ ở 04:34, 04:41, 04:55, nhưng lạc cảnh ở 00:08 khi Kimbrough mới ra lệnh quay về, 00:39 khi hỏi vì sao Parmitano về một mình, và đặc biệt ở **07:21** giữa chương 8 đang giải thích nước tràn trong cụm FPS ở phòng thí nghiệm). | Thay cảnh 00:08–00:14 bằng hình phòng điều khiển Houston/EVA ngoài trạm; thay 00:39–00:43 bằng hình Parmitano/Cassidy ngoài ISS; thay cảnh bắt đầu từ 07:21 (vắt sang đoạn 3/3) bằng đồ họa dòng nước tràn vào luồng khí trong FPS thay vì cắt về tổ bay ở chốt gió. |
| 00:47–00:51 | Nhẹ | **Sa bàn lộ đồ họa máy**: khung `Unity` và `Z1-Segment · Cassidy` vẽ bằng 2 hình chữ nhật nét trắng đơn sơ trên nền Trái Đất, trong khi ngay giây 00:52 đã có sẵn mô hình 3D/PNG ISS hoàn chỉnh (vi phạm luật dựng sa bàn mục 7). | Dùng chung asset mô hình ISS của cảnh 00:52 cho cảnh 00:47–00:51, đánh dấu vị trí `Unity` và giàn `Z1` trực tiếp trên mô hình đó. |
| 01:34–01:35 | Nhẹ | **Chữ thừa khó đọc cạnh tên chương**: dòng chữ xám tối `ISS im Erdschatten · 2013` hiện cạnh tên chương `Blindflug` ngay trên mô hình 3D tối màu — gần như không đọc được ở 480p, không nằm trong danh sách chú thích/thẻ thông tin của kế hoạch cảnh, và gắn năm lên mô hình đồ họa. | Bỏ dòng chữ `ISS im Erdschatten · 2013` ở cảnh mở đầu chương `Blindflug` (chỉ giữ tên chương `Blindflug`). |
| 02:05–02:10, 02:33–02:38, 04:23–04:27, 04:51–04:54, 05:13–05:35, 05:55–06:16, 06:33–06:43, 07:14–07:20 | Nhẹ | **Thanh dòng thời gian chương mờ và đè chữ trên trang PDF trắng**: khi chiếu các trang báo cáo MIB nền trắng, chữ trắng/xám nhạt của thanh dòng thời gian sát mép dưới gần như tàng hình và chồng trực tiếp lên dòng chữ đen của tài liệu. | Thêm dải mờ tối mỏng (gradient chân khung) ở mép dưới màn hình cho mọi cảnh chiếu trang tài liệu trắng để thanh dòng thời gian luôn rõ và tách khỏi chữ tài liệu. |
| 02:15–02:22 & 02:27–02:29 | Nhẹ | **Lặp ảnh và lệch ánh sáng bối cảnh**: dùng lại gần như cùng một ảnh chân dung Parmitano trong bộ EMU dưới ánh nắng gắt cách nhau 5 giây (chỉ đổi khung cắt cao hơn) ngay lúc lời kể đang tả bóng tối mịt mùng trong bóng Trái Đất (`Blindflug`). | Giữ tối đa 1 lần dùng hoặc thay 02:15–02:22 / 02:27–02:29 bằng cảnh EVA quay trong bóng tối hoặc cận cảnh mũ/giọt nước tối hơn để hợp không khí mất tầm nhìn. |
| 02:39–02:42 & 05:06–05:12 | Nhẹ | **Lặp cùng một clip EVA cho 2 ngày khác nhau**: đoạn video EVA ám tím (tay phi hành gia cầm hộp dụng cụ ngoài trạm) dùng ở 02:39–02:42 cho sự kiện **16/07 (EVA-23)** rồi bị lặp y nguyên làm nền tên chương `Eine Woche vorher` ở 05:06–05:12 cho sự kiện **09/07 (EVA-22)**. | Thay clip nền tên chương `Eine Woche vorher` (05:06–05:12) bằng tư liệu thật của chính **EVA-22 ngày 09/07** (ví dụ băng F03 hoặc ảnh I05–I07). |
| 04:05–04:08 & 04:12–04:16 | Nhẹ | **Đồ họa kiểu slide đơn điệu**: 04:05–04:08 chỉ có nền xanh tối với chữ `Quest-Schleuse · Funkstille`; 04:12–04:16 dùng 2 vòng tròn trắng nối bằng 1 đoạn thẳng (`Handschuhdruck als Signal`, lộ đồ họa máy mục 7). Xen giữa là 04:09–04:11 cắt sang phòng điều khiển sáng trưng khi lời đang tả Parmitano thở nông trong chốt gió chật hẹp. | Thay 04:05–04:08 bằng ảnh chốt gió Quest/mũ kín; thay 04:12–04:16 bằng asset găng tay EMU hoặc ảnh thật 2 phi hành gia trong chốt gió thay cho 2 vòng tròn máy vẽ. |
| 05:13–05:35 & 05:55–06:16 | Nhẹ | **Chùng nhịp rõ rệt ở chương 7 (`Eine Woche vorher`)**: trong 87 giây của chương 7 có tới **45 giây chiếu liên tiếp các trang PDF tiếng Anh chữ đặc** (23 giây liền ở 05:13–05:35, 22 giây liền ở 05:55–06:16), dễ gây chán/muốn tua với khán giả tiếng Đức. | Xen kẽ băng/ảnh thật của EVA-22 (F03, F06 phỏng vấn sau EVA-22, ảnh EMU 3011 trong Quest) và phóng cận (zoom highlight) đúng 1–2 câu then chốt trên trang PDF thay vì để nguyên trang chữ dày quá 5–6 giây. |
| 05:20–05:23 | Nhẹ | **Thẻ thông tin đặt chưa đúng vật và ít thông tin mới**: thẻ `EMU 3011 · 0,5 bis 1 Liter` đặt lên trang PDF toàn chữ (không phải hình bộ đồ EMU 3011, luật soi hình mục 14) và lặp lại đúng con số `"Einen halben bis einen ganzen Liter"` mà lời đọc vừa đọc ngay giây đó. | Chuyển thẻ sang một cảnh có hình bộ đồ EMU 3011 (ví dụ ảnh chốt gió/bộ đồ thật) hoặc đổi nội dung thẻ bổ sung thông tin mới hơn. |
| 05:31–05:35 & 07:14–07:20 | Nhẹ | **Lặp y nguyên một trang PDF và lộ sớm kết luận**: trang Executive Summary của báo cáo MIB (`In summary, the causes for this mishap evolved from (1) inorganic materials causing blockage of the drum holes...`) bị dùng 2 lần; ở 05:31–05:35 lời đang kể giả thuyết sai về van cắn túi nước nhưng hình lại chiếu đoạn lộ nguyên nhân tắc lỗ trống của chương 8. | Ở 05:31–05:35 thay bằng phóng cận hình `Figure 3-16` (phần `Bite-valve`) hoặc ảnh thật Parmitano trong chốt gió, giữ trang Executive Summary cho đúng chỗ 07:14–07:20 ở chương 8. |
| 05:36–05:41 | Nhẹ | **Lệch sắc thái hình với lời**: ảnh hai nhân viên điều khiển Houston cười tươi rói trong khi lời đang nhắc lại cuộc gọi radio đầy lo lắng của Parmitano (`„Ich glaube nicht, dass es aus dem Trinkbeutel kommt.“`). | Đổi sang khung hình phòng điều khiển nghiêm túc hoặc cảnh Parmitano đang làm việc ngoài trạm ở EVA-23. |
| 05:44–05:46 | Nhẹ | **Chữ trong minh họa khó đọc ở 480p**: dòng `Wasser kommt weiter` màu xanh lam nhạt đặt chồng trực tiếp lên phần mũ/cổ màu trắng sáng, độ tương phản rất thấp. | Đổi vị trí dòng chữ ra vùng nền tối bên phải/dưới hoặc thêm nền tối mờ phía sau chữ. |
| 06:33–06:35 | Nhẹ | **Tên chương đè chữ trên nền sáng**: tên chương màu trắng `Acht verstopfte Löcher` đặt trực tiếp lên trang PDF nền trắng có chữ đen dày đặc (`Figure 3-2`), làm chữ tên chương chồng lên chữ tài liệu (lỗi vặt mục 18). | Đặt tên chương `Acht verstopfte Löcher` lên nền tối (ví dụ phần mở đầu của sa bàn FPS hoặc ảnh bộ đồ EMU nền tối) thay vì đặt lên trang PDF trắng. |
| 07:05–07:06 | Nhẹ | **Nhảy hình nhẹ (jump cut) ở sa bàn trống tách nước**: cắt từ đồ họa trống tách nước ghi `8 Löcher · 0,7 mm` góc phải sang đúng hình trống đó nhưng đổi chữ thành `8 Bohrungen · Ø 0,7 mm` ở chính giữa, gây cảm giác giật thừa. | Gộp thành một cảnh sa bàn liên tục mượt mà (chỉ hiện nhãn một lần, tiếp nối bằng hiệu ứng 8 lỗ bị bít dần bởi silicat). |

---

### 3 điểm mạnh
1. **Giọng đọc Konrad và phối âm rất tốt**: phát âm tiếng Đức và toàn bộ tên riêng (Anh, Nga, Ý), con số, mốc giờ chuẩn xác và tự nhiên 100%; nhạc nền nâng đúng nhịp kịch tính, tắt sạch trước tiếng gốc `o06`, chuyển chương mượt, không bị „màu trailer“.
2. **Chất lượng sa bàn giải thích cơ chế cao**: các cảnh sa bàn mô hình ISS (đường dây an toàn 26 m `Zugkraft zu Quest`, găng tay bám tay vịn vàng `Handlauf im Erdschatten`), mặt cắt mũ nước tràn qua tai/mũi và đặc biệt cụm **Fan-Pump-Separator (FPS) 19.000 U/min** ở chương 8 (06:44–07:05) rất trực quan, khớp từng câu lời đọc.
3. **Trả lời hứa tiêu đề và giữ mạch cao trào chắc tay**: phần quay về trong bóng tối (chương 5), 6 phút nghẹt thở trong chốt gió kèm tư liệu thật tổ bay tháo mũ (04:34–04:50), cú lật cảnh báo từ EVA-22 (chương 7) và lời giải 8 lỗ tắc (chương 8) trả trọn vẹn lời hứa của cả tiêu đề lẫn 2 phương án thumbnail.

### 3 điểm yếu
1. **Lạm dụng trang PDF trắng chữ tiếng Anh ở chương 7**: 45/87 giây của chương *Eine Woche vorher* là trang văn bản PDF nền trắng, khiến nhịp bị chùng, tên chương *Acht verstopfte Löcher* bị đè lên nền sáng/chữ đen, và thanh dòng thời gian ở mép dưới gần như tàng hình trên mọi trang PDF.
2. **Lặp tư liệu quá dày**: riêng góc quay chốt gió Quest (áo xanh lưng lưới đen) bị dùng lại 6 lần (có cả 1 lần cắt lạc sang chương 8 ở giây 07:21); ngoài ra còn lặp clip EVA tím giữa 16/07 và 09/07, lặp trang Executive Summary PDF và lặp ảnh Parmitano ngoài nắng.
3. **Vài cảnh minh họa vẫn còn kiểu slide/hình học sơ sài**: hai khung chữ nhật nét trắng ở `00:47`, thẻ chữ trần ở `04:05`, hai vòng tròn nối đường thẳng ở `04:12`, cùng vài chi tiết tương phản chữ kém (`01:34`, `05:44`).

---

### Bảng chấm điểm (`docs/qc-checklist.md` – mục Bản cuối)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 15 | Nhịp ch04–06, ch08 rất tốt; trừ điểm chỗ chùng nặng 45 s PDF ở ch07 và 2 cảnh slide đơn điệu ở ch06. |
| Hình khớp lời, không lặp cảnh | 20 | 13 | Sa bàn và cảnh tháo mũ thật xuất sắc; trừ điểm lặp clip chốt gió 6 lần (lạc cảnh ở 07:21), lặp clip EVA 02:39/05:06, lặp PDF 05:31/07:14 và vài khung đứng thay yếu. |
| Âm thanh tổng thể | 15 | 15 | Nhạc nền cân bằng, tắt sạch khi có O-Ton, phụ đề `o06` đúng luật, chuyển cảnh mượt. |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 11 | Dữ kiện, thời đại, thẻ Winogradow và logo R đều đạt; trừ điểm tên chương 06:33 đè nền PDF trắng, thanh thời gian mờ trên trang trắng, chữ thừa 01:34, chữ mờ 05:44 và vị trí thẻ 05:20. |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 | Trả đủ và rõ trước mốc 75% (bóng tối, 1,5 lít, EVA-22, 8 lỗ tắc FPS). |
| Giọng đọc đúng | 10 | 10 | Không có lỗi phát âm, khớp `lexicon_ok.md`, ngữ điệu tự nhiên. |
| 15–20 giây cuối trống; không chữ nguồn/credit/giấy phép | 5 | 5 | Không có chữ nguồn/credit/AI trên hình (end screen thuộc đoạn 3/3). |
| **Tổng** | **100** | **84** | **0 lỗi nặng**, toàn bộ là lỗi nhẹ có thể gom chỉnh gọn (ưu tiên sửa 07:21, 06:33, 05:06 và nền mờ dưới thanh thời gian trên PDF). |

KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0

---

Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_3/video.mp4) (7 phút 21,9 giây; từ cuối chương 8 tới hết màn hình kết) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-final_20261209-024730/part_3/audio.mp3).

### Bảng lỗi phát hiện (đoạn 3/3)

| Mốc (trong đoạn) | Mức | Lỗi | Cách sửa (cảnh/đoạn giọng cụ thể) |
|---|---|---|---|
| 00:40–00:42 | Nhẹ | Lặp ảnh tài liệu: trang thư ký báo cáo MIB (`1.2 Transmittal Letter`, ngày 20.12.2013, chữ ký Chris Hansen) bị dùng trước ở đây (cắt gần) khi lời nói về bộ lọc chuẩn bị dưới mặt đất, rồi dùng lại y hệt ở `01:08–01:16` (nơi khớp lời hơn). | Đổi cảnh `00:40–00:42` (câu *"Er kam aus einem Filter, vorbereitet auf der Erde"*) sang ảnh/tư liệu phòng thí nghiệm hoặc cơ sở mặt đất / trang báo cáo phần ALCLR thay vì trang thư ký ngày 20.12.2013. |
| 00:50–00:53 | Nhẹ | Chữ tên chương `"Ein Schnorchel im Helm"` màu trắng đặt vắt ngang nền giấy trắng và dòng chữ đen của trang PDF báo cáo MIB (`1.4 Executive Summary`), khiến nửa sau `"im Helm"` rất khó đọc (lỗi #18). | Thêm lớp phủ tối (gradient/scrim) sau tên chương ở góc dưới trái hoặc dùng cảnh nền tối hơn cho 3–4 giây mở đầu Ch09. |
| 02:21–02:25 | Nhẹ | Sắc thái hình hơi lệch lời: lời nói về *"früheren Katastrophen"* (các thảm họa trước đây của NASA) nhưng hình trong chốt gió cho thấy Karen Nyberg đang cười tươi khi xử lý bộ đồ (đồng thời cùng góc máy với cảnh `00:00–00:03`). | Thay bằng ảnh/tư liệu nghiêm túc hơn (ví dụ phòng điều khiển Houston, khung ISS tối hoặc trang báo cáo MIB). |
| 04:14–04:27 | Nhẹ | Hai vấn đề trên sa bàn mũ Tim Kopra 2016: (1) chữ `"Tim Kopra"` (`04:16–04:20`) và `"4 h 43 min · Abbruch"` (`04:22–04:27`) màu xanh nhạt đặt đè trực tiếp lên phần mũ/tai nghe màu xám sáng, tương phản rất kém và khó đọc ở cỡ điện thoại 480p; (2) dùng mẫu mũ cắt cũ năm 2013 (không có miếng thấm HAP và ống thở) đúng lúc lời đọc *"Das Polster ist feucht"* (`04:19–04:20`). | Dùng lại lớp mũ cắt đã có HAP + Schnorchel (như ở `02:38`/`03:50`) cho cảnh Kopra 2016; đưa chữ `"Tim Kopra"` và `"4 h 43 min · Abbruch"` ra vùng nền xanh đậm bên trái/trên bằng chữ trắng rõ nét. |
| 04:28–04:33 | Nhẹ | Lặp nguyên vẹn đoạn video EVA-23 của Parmitano đã phát ở `02:08–02:12` (cờ Ý trên tay áo, góc nhìn chấm tròn đen trên tấm trắng). Ngoài ra, cảnh mở đúng câu *"Kopras Anzug trägt die Nummer 3011"* dễ khiến người xem nhầm là EVA năm 2016 của Kopra (người Mỹ) trước khi nghe câu sau *"Es ist derselbe Anzug wie 2013"*. | Thay bằng một đoạn cắt khác của EMU 3011 (ưu tiên ảnh/clip trong chốt gió hoặc một đoạn khác chưa dùng của EVA-23/EVA-22), tránh lặp y hệt `02:08–02:12`. |
| 05:44–05:50 | Nhẹ | Thẻ chữ toàn màn hình `"Juli 2021 / Start des Moduls Nauka / Russisches ISS-Forschungsmodul"` trên nền xanh trơn kéo dài 7 giây, kiểu giống slide và lặp gần nguyên ý lời đọc (*"Nauka, das russische Modul, startete erst am 21. Juli 2021"*). | Thay bằng ảnh/clip tư liệu thật về Nauka (phóng Proton-M hoặc ghép nối 2021), nếu cần mốc ngày chỉ dùng thẻ thông tin 1 dòng góc dưới trái. |
| 06:00–06:04 | Nhẹ | Lặp nguyên cùng một bức ảnh Parmitano đi EVA năm 2019 (bên hộp thiết bị trắng) với cảnh `06:12–06:19` ngay sau đó (chỉ cách nhau 7 giây). | Giữ ảnh này cho `06:12–06:19` (đoạn nói đi EVA 4 lần sửa AMS-02); đổi `06:00–06:04` (câu *"2019 fliegt er ein zweites Mal, Mission Beyond"*) sang ảnh khác của Mission Beyond (ví dụ lễ phóng Sojus MS-13 hoặc ảnh chân dung Expedition 60/61). |
| 06:43–06:58 | Nhẹ | Một ảnh tĩnh (phi hành gia bên lớp bọc bạc ngoài ISS) giữ nguyên suốt 16 giây (vượt mức 12 giây trong tờ luật #17), gây hơi tĩnh ở đoạn đọc trích dẫn cuối. | Chia đoạn trích dẫn `06:43–06:58` thành 2 cảnh (mỗi cảnh ~7–8 giây, ví dụ nối sang 1 toàn cảnh ISS trên nền Trái Đất/bóng tối). |
| 07:04–07:21 | Nhẹ | Chữ `"Raumzeugen"` màu xanh nhạt hiện ở chính giữa màn hình suốt 18 giây cuối (vùng end screen). Luật đoạn 3/3 yêu cầu 15–20 giây cuối để trống hoàn toàn không có chữ (chỉ nền tối + logo R ở góc phải trên; lỗi #20) để tránh đè lên thẻ end screen của YouTube. | Bỏ dòng chữ `"Raumzeugen"` ở màn hình kết `07:04–07:21`, giữ nền tối trống và logo R góc phải trên. |

---

### Kiểm tra nhanh các hạng mục bắt buộc đoạn 3/3
- **Thẻ thông tin (4/4 thẻ đều ĐẠT)**:
  - `02:03–02:06` (`16:46.2`): `"12:35 UTC · ISS"` — đúng sự thật (`11:57 + 38 phút`, khớp bảng MIB ở `00:43`), bổ sung giờ UTC chưa có trong lời, kiểu phim tài liệu gọn rõ.
  - `03:30–03:33` (`18:14.0`): `"Alexander Gerst · ESA-Astronaut, 38"` — đúng người (Gerst), đúng tuổi 38 năm 2014, gọn rõ.
  - `04:34–04:37` (`19:18.0`): `"23. März 2022 · EVA-80"` — đúng sự thật, mang thông tin mới (`EVA-80`), đọc được (chữ `"2022 ·"` hơi sáng nền nhưng vẫn nhìn rõ).
  - `04:39–04:42` (`19:22.6`): `"Matthias Maurer · ESA-Astronaut, 52"` — đúng người (Maurer, EVA-80), đúng tuổi 52 năm 2022, tương phản tốt.
- **Thanh dòng thời gian chương**: Ch08 (`EMU 3011 · Labor` → `Ursache gefunden`), Ch09 (`Februar 2014 · Bericht` → `Oktober 2014 · Gerst`), Ch10 (`2016 – 2022` → `Bis heute`) đều mảnh, gọn, không đè chữ hay logo.
- **Logo R góc phải trên**: Hiện liên tục từ `00:00` tới `07:21`, không mất ở khung nào.
- **Nguồn / Credit / Nhãn AI**: Không có màn hình QUELLEN, không có chữ nguồn/credit/giấy phép, không có nhãn hay câu báo AI.
- **Giọng đọc & Âm thanh**: Toàn bộ tên riêng, số, ngày, từ viết tắt (`ALCLR`, `ISS-Programms`, `HAP`, `Mastracchio`, `Blue Dot`, `Reid Wiseman`, `Tim Peake`, `Cosmic Kiss`, `Raja Chari`, `3011`, `AMS-02`, `RWTH Aachen`, `KIT`, `Frank De Winne`) đều phát âm chuẩn, nhất quán và khớp `qa/lexicon_ok.md`. Nhạc nền sạch, luôn dưới giọng, dẫn cảm xúc tốt ở đoạn kết và tắt gọn lúc `07:05`.

---

### 3 điểm mạnh
1. **Giọng đọc và âm thanh đạt chuẩn rất cao**: Giọng Konrad tự nhiên ở cả thuật ngữ ghép dài (*Ionentauscher-Filter*, *Normalisierung von Abweichungen*, *Ammoniak-Kühlsystem*) lẫn đoạn trích blog lắng đọng cuối tập; trộn nhạc cân bằng, không lấn giọng.
2. **Sa bàn kỹ thuật trực quan, trả trọn vẹn lời hứa tiêu đề**: Các cảnh minh họa mặt cắt mũ (luồng nước sau gáy `00:04–00:13`, miếng thấm HAP và ống thở Schnorchel `02:38–03:03`, đường dây về Quest `06:28–06:37`) rõ ràng, đẹp, đúng quy tắc minh họa, giúp trả hết câu hỏi kỹ thuật và câu hỏi *"Reicht das?"* bằng chuỗi móc DACH sắc nét (Gerst 2014, Maurer 2022, AMS-02/RWTH Aachen/KIT).
3. **Thẻ thông tin và tư liệu hậu kỳ đúng người, đúng thời điểm**: Cả 4 thẻ thông tin đều khớp `facts.md` và đúng nhân vật trên hình; ảnh tư liệu NASA/ESA cho Gerst, Kopra, Maurer, Nauka và Parmitano (hạ cánh Sojus 2013, EVA AMS-02 2019) giàu tính xác thực.

### 3 điểm yếu
1. **Lặp tư liệu 3 lần trong cùng đoạn 3/3**: Trang thư MIB (`00:40` và `01:08`), clip EVA-23 cờ Ý (`02:08` và `04:28`), và ảnh EVA 2019 của Parmitano (`06:00` và `06:12`).
2. **Độ tương phản chữ yếu ở một vài vị trí**: Tên chương Ch09 `"Ein Schnorchel im Helm"` (`00:50–00:53`) đè lên trang PDF trắng, và chữ xanh nhạt `"Tim Kopra"` / `"4 h 43 min · Abbruch"` (`04:16–04:27`) đè lên phần mũ màu xám sáng rất khó đọc ở 480p.
3. **Màn hình kết chưa trống hoàn toàn và một vài chỗ hơi tĩnh**: Còn chữ `"Raumzeugen"` giữa màn hình suốt 18 giây cuối (`07:04–07:21`); cảnh ảnh tĩnh ở lời kết dài 16 giây (`06:43–06:58`) và đầu Ch09 dày 5 trang PDF tiếng Anh trong chưa đầy 1 phút.

---

### Bảng điểm (theo `docs/qc-checklist.md` mục "Bản cuối")

| Mục | Điểm tối đa | Điểm chấm |
|---|---:|---:|
| Giữ chân: mở đầu, nhịp, không chỗ muốn tua | 20 | 17 |
| Hình khớp lời, không lặp cảnh | 20 | 15 |
| Âm thanh tổng thể | 15 | 15 |
| Đúng thời đại, nhãn và chú thích đúng | 15 | 12 |
| Lời hứa của tiêu đề và thumbnail được trả | 15 | 15 |
| Giọng đọc đúng | 10 | 10 |
| 15-20 giây cuối trống; không chữ nguồn, credit, giấy phép trên hình | 5 | 3 |
| **Tổng** | **100** | **87** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
