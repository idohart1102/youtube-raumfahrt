Đã xem toàn bộ hình ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch02_20261209-014445/video.mp4), 1280×720, 30 fps, 146,1 s) và nghe toàn bộ tiếng ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch02_20261209-014445/audio.mp3), 48 kHz, 146,1 s) của chương **ch02 („Volare“)**, đối chiếu với `script.de.md`, [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md) và `qa/lexicon_ok.md`.

### 1. Bảng lỗi theo mốc giây trong chương

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:05 – 00:12 | nhẹ | Chuỗi 4 ảnh dọc liên tiếp (từ clip tiểu sử) có **viền đen dọc (pillarbox) rất dày** chiếm ~55–65% khung hình 16:9; riêng 00:08–00:09 còn có khung viền trắng bao quanh ảnh. Đồng thời ở 00:08–00:09, lời nói „Testpilot der italienischen Luftwaffe“ (phi công thử nghiệm Không quân Ý) nhưng hình là ảnh Parmitano nhảy dù trên bãi cỏ, khớp yếu. | Cắt phóng (crop/fill 16:9) hoặc ghép nền mờ/ảnh ngang tư liệu thật của Parmitano/Không quân Ý (tránh để hai dải đen lớn và viền trắng khung ảnh). |
| 00:15 – 00:19 | nhẹ | Nhạc nền giữ đều, chưa hạ/tắt nhẹ trước câu đánh dấu `[RẼ]` („Seine Grundausbildung beginnt nicht in Houston, sondern in Köln.“). | Hạ hoặc ngắt nhạc 1–1,5 s ngay trước vế „nicht in Houston, sondern in Köln“ để tạo điểm nhấn chuyển ý sang Đức. |
| 00:20 – 00:32 | nhẹ | Ảnh tập thể khóa ESA 2009 giữ khoảng 13 giây trên một khung zoom chậm (vượt nhẹ mốc 12 s), hơi chùng nhịp; người ngoài cùng bên phải (Tim Peake) hơi bị cắt mép. | Tách thêm 1 cảnh chèn (cận cảnh/tư liệu EAC Köln) hoặc rút thời lượng ảnh xuống ≤ 10–11 s. |
| 00:33 – 00:35 | nhẹ | Chú thích `Alexander Gerst · 2013` đặt đúng vị trí nhưng phần `· 2013` đè lên tay áo bộ đồ vũ trụ màu trắng sáng, độ tương phản hơi thấp khi xem trên điện thoại. | Tăng nhẹ độ tối nền mờ (scrim) sau dòng chữ chú thích ở cảnh sáng. |
| 00:36 – 00:48 | nhẹ | Đồ họa sa bàn `ESA-Trainingsbecken · Köln` kéo dài ~13 giây gần như đứng yên (không có thợ lặn/chuyển động thao tác), kể cả đoạn 00:42–00:48 giới thiệu nhân vật Hervé Stevenin vẫn không đổi cảnh hay có điểm nhấn mới. | Thêm chuyển động nhẹ hoặc chèn ảnh/tư liệu thật bể NBF Köln / huấn luyện EVA ở nửa sau (00:42–00:48). |
| 01:32 – 01:33 | nhẹ | Sa bàn bản đồ đêm vùng Bayern đặt lệch nhẹ vị trí địa lý: nhãn `München` nằm lệch sang vùng tối phía đông nam thay vì ngay quầng sáng đô thị, còn chấm `Oberpfaffenhofen` nằm phía nam thành phố (đông hồ Starnberger See) thay vì phía tây/tây nam München (giữa Ammersee và Starnberger See). | Dời nhãn `München` lên đúng tâm quầng sáng đô thị và dịch chấm `Oberpfaffenhofen` sang phía tây nam München, giữa hai hồ. |
| 02:08 – 02:15 | nhẹ | Trang tài liệu gốc báo cáo MIB nền trắng tinh khiến thanh dòng thời gian chương (`Mai 2009 → 9. Juli 2013`) ở mép dưới rất mờ, khó đọc; phần chữ chân trang của tài liệu hơi chạm vùng thanh. | Thêm dải mờ tối rất mảnh (gradient nhẹ) dưới thanh dòng thời gian hoặc phóng nhẹ trang tài liệu để tránh chân trang và dễ đọc hơn trên điện thoại. |

---

### 2. Soi chi tiết chữ trên hình, chú thích, thẻ thông tin và thanh dòng thời gian

- **Tên chương (00:00 – 00:03)**: `Volare` — đúng luật (chỉ tên chương, không có „KAPITEL“ hay số chương), gọn, đọc rõ.
- **Chú thích hình khó hiểu**:
  - `00:32.9` (`s402_b`) **`Alexander Gerst · 2013`**: Đúng sự thật (chân dung Alexander Gerst năm 2013 trong bộ EMU), **cần thiết** (vừa giới thiệu người lần đầu sau ảnh nhóm 6 người, vừa làm rõ ảnh chụp năm 2013 trong mạch chuyện đang kể khóa 2009), một dòng kiểu phim tài liệu, không kiểu slide. Chỉ lưu ý tương phản phần `· 2013` trên nền áo trắng (lỗi nhẹ đã ghi).
  - `01:09.4` (`s409`) **`Rollout · 26. Mai 2013`**: Đúng sự thật (Sojus TMA-09M kéo ra bệ phóng ngày 26/05/2013, trước ngày phóng 28/05/2013), **cần thiết** (tránh hiểu nhầm cảnh rollout ngày 26 là cảnh phóng ngày 28), rõ, một dòng gọn, không kiểu slide, không đè thanh dòng thời gian.
- **Thẻ thông tin trên hình**:
  - `01:34.8` (`c02_16` [person]) **`Chris Cassidy · NASA-Astronaut, 43`** (3,5 s): Khớp [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md) (F04, F05 — Chris Cassidy, NASA, 43 tuổi tháng 7/2013), đặt đúng chân dung Chris Cassidy, một dòng góc dưới trái kiểu phim tài liệu, đọc tốt, không va logo hay thanh thời gian. (Ghi chú: tên/NASA/43 tuổi cũng xuất hiện trong câu đọc cùng lúc, nhưng hợp lệ cho thẻ nhân vật giới thiệu lần đầu gắn với chân dung.)
  - `01:55.7` (`s075` [time]) **`9. Juli 2013 · 12:02 UTC · EVA-22`** (3,5 s): Khớp [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md) (F10), mang thông tin mới so với lời đọc (`12:02 UTC`, `EVA-22`), đặt trên ảnh EVA-22 hợp lệ, một dòng gọn, đọc rõ.
- **Thanh dòng thời gian chương**: `Mai 2009 → 9. Juli 2013` — khớp mốc nội dung ch02 và [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/facts.md), mảnh, gọn, không kiểu slide; chỉ mờ trên nền giấy trắng ở 02:08–02:15 (lỗi nhẹ đã ghi).
- **Kiểm tra nhãn cấm & logo R**: Không có nhãn `Symbolbild`, không chữ/nhãn báo AI, không chữ nguồn/credit/logo đài khác. **Logo R** góc phải trên hiện liên tục mọi khung từ 00:00 đến 02:25.

---

### 3. Nhận xét giọng đọc, âm thanh và độ khớp thời đại/vật

- **Giọng đọc (Konrad)**: Sạch, rõ, tự nhiên, không nuốt chữ, không lặp chữ, không vỡ tiếng. Toàn bộ tên riêng, số, năm, viết tắt (`Paternò`, `ESA`, `Houston`, `Köln-Porz`, `DLR`, `The Shenanigans`, `Alexander Gerst`, `Hervé Stevenin`, `ESA-Ausbildung`, `Sojus TMA-09M`, `Baikonur`, `ISS`, `Volare`, `Columbus`, `Oberpfaffenhofen`, `Chris Cassidy`, `Navy SEAL`, `3011` đọc „dreißig elf“) đúng kịch bản và khớp `qa/lexicon_ok.md`.
- **Âm thanh**: Nhạc nền cân bằng tốt, không lấn giọng, đổi sắc thái hợp lý sang căng thẳng ở 02:08 („Nur ganz am Ende…“), SFX tiết chế; chương này không có tiếng gốc (O-Ton).
- **Hình – lời & đúng vật/thời đại**: Các đoạn then chốt khớp rất tốt (đặc biệt 00:51–01:08 bể NBL + sa bàn tay vịn/chốt gió ăn khớp lời; 01:47–01:54 ảnh hai bộ đồ sọc đỏ của Cassidy và trắng trơn của Parmitano khớp chính xác câu miêu tả; 01:55–02:07 ảnh/phim EVA-22 thật; 02:08–02:25 trang báo cáo MIB mục 2.3 + ảnh Parmitano cờ Ý trong chốt gió và EMU trắng trơn 3011).

---

### 4. Bảng chấm điểm (thang 100 điểm — mục „Chương“)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 23 | 25 | Trừ 2 điểm: ảnh nhảy dù yếu khớp ở 00:08–00:09 và không đổi cảnh khi nhắc Hervé Stevenin ở 00:42–00:48 |
| Âm thanh (nhạc, tắt đúng chỗ, SFX, tiếng gốc) | 19 | 20 | Trừ 1 điểm: nhạc chưa ngắt/hạ nhẹ trước `[RẼ]` ở 00:15 |
| Chữ trên hình (tên chương, chú thích, thẻ thông tin, thanh thời gian) | 14 | 15 | Đúng luật và khớp `facts.md`; trừ 1 điểm tương phản thấp trên nền trắng ở 00:33–00:35 và 02:08–02:15 |
| Chuyển động, điểm cắt, không rác tư liệu | 9 | 15 | Trừ 6 điểm: 8 s viền đen dọc dày + khung trắng ở 00:05–00:12 và 2 cảnh tĩnh ~13 s (00:20–00:32, 00:36–00:48) |
| Đúng thời đại, đúng vật | 14 | 15 | Tư liệu thật chuẩn xác; trừ 1 điểm lệch vị trí nhãn/chấm `München`–`Oberpfaffenhofen` trên sa bàn 01:32–01:33 |
| Giọng đọc đúng | 10 | 10 | Đọc đúng toàn bộ tên, số, năm theo kịch bản và `lexicon_ok.md` |
| **Tổng** | **89** | **100** | **0 lỗi nặng, 7 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 89; LỖI NẶNG: 0
