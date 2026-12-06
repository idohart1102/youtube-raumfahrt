Báo cáo kiểm nháp chương **ch02 („Ein Fleck schwarzer Farbe“ — Một vết sơn đen)** của tập **E003**, tổng thời lượng `video.mp4` và `audio.mp3` là **96,6 giây (01:36.6)** (kiểm tra bằng `ffprobe`).

> **Ghi chú phạm vi quan sát:** Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch02_20261206-210250/video.mp4) (lấy mẫu hình theo từng giây) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch02_20261206-210250/audio.mp3). Chương này không có tiếng gốc (`O-Ton`). Riêng 3 cảnh chỉ xuất hiện ở 1 mốc giây (`00:22`, `01:02`, `01:15`), không đo được chính xác dưới/trên 1,00 giây bằng mắt qua khung 1 fps nên ghi cảnh báo để kiểm tra trực tiếp trong `edl.json`.

---

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:03` | nhẹ | Nền tên chương quá tối, thanh giằng thép đen che chéo phần lớn khung hình, không nhận rõ chủ thể (vi phạm yêu cầu nền tên chương phải nhận ra chủ thể). | Đổi cảnh nền tên chương sang đoạn tư liệu phòng sạch thấy rõ mặt gương chính Hubble (sáng vừa, đủ tương phản cho chữ trắng). |
| `00:07–00:10` | nhẹ | Đoạn 3D Hubble nền xám trắng quá chói so với hai cảnh tối kẹp hai bên (`00:04–00:06` và `00:11–00:17`), lệch tông hình ảnh chung của kênh; lời nhắc kích thước `2,4 Meter` (2,4 mét) nhưng hình không có mốc kích thước đi kèm. | Thay bằng tư liệu thật của mặt gương chính hoặc dựng sa bàn nền tối cùng bảng màu với `01:22`, thêm đường đo `2,4 m`. |
| `00:11–00:17` | nhẹ | Lặp lại cùng cú quay tối qua khe thanh giằng của `00:00–00:03` (cách nhau 7 giây); lời đang giới thiệu thiết bị đo `Null-Korrektor` (bộ hiệu chuẩn không) nhưng hình tối mịt chỉ thấy thanh sắt và bóng người xa, không ăn khớp lời. | Thay bằng tư liệu kỹ thuật viên kiểm tra quang học / thiết bị đo trong phòng sạch hoặc ảnh thật cụm đo/gương đang kiểm tra. |
| `00:22` | nhẹ | Cảnh gương dựng đứng có 3 kỹ thuật viên quay lưng lướt qua rất nhanh (chỉ thấy ở 1 mốc giây ~1 giây, gây giật nhịp cắt; cần kiểm tra trong `edl.json` xem có dưới 1,0 giây không) và bị **dùng lặp lại** y hệt ở `01:13–01:14`. | Bỏ hẳn cú cắt ngắn ở `00:22` (kéo dài cảnh `00:18–00:21` thêm ~1 giây tới điểm cắt `00:23`), giữ cảnh gương dựng đứng cho một vị trí duy nhất. |
| `00:28.8–00:30` | nhẹ | Chú thích `Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981` (Thiết bị kiểm tra gương chính Hubble, Perkin-Elmer 1981) biến mất quá nhanh (từ `00:31` đã không còn, tổng hiện khoảng 1,5–2 giây, ngắn hơn mức chuẩn ~3,5 giây nên khó đọc hết 7 từ). Đồng thời đặt nhãn kiểu mốc ảnh lưu trữ lên một sơ đồ vẽ tay tối giản hơi thừa tính chất thời điểm trong khi các bộ phận trong sơ đồ lại không có nhãn. | Nếu giữ chú thích, kéo dài thời gian hiện lên ~3,5 giây và rút gọn đúng bản chất sơ đồ (ví dụ `Schema: Null-Korrektor, Perkin-Elmer`); ưu tiên gắn nhãn trực tiếp cho các bộ phận trong sơ đồ. |
| `00:29–00:53` | nhẹ | Sơ đồ giải thích cơ chế lỗi (24 giây) quá tối giản kiểu đường nét máy vẽ phẳng (hình chữ nhật rỗng, vòng tròn, ô vuông, 3 ô chữ nhật nhỏ lơ lửng trên lưới đen), thiếu hoàn toàn nhãn bộ phận (`Laser`, `Linse` – thấu kính, `Messstange` – thanh đo, `Kappe` – nắp, `Unterlegscheiben` – vòng đệm). Tại `00:45–00:48`, vòng tròn thấu kính không thể hiện rõ sự dịch chuyển `1,3 mm` so với vị trí đúng; nhịp nửa sau hơi chùng. | Nâng cấp thành sa bàn/sơ đồ rõ chi tiết hơn (dùng asset PNG nền trong hoặc hình vẽ kỹ thuật có chiều sâu và gắn nhãn ngắn tiếng Đức cho từng bộ phận), diễn hoạt rõ vị trí đúng so với vị trí lệch `1,3 mm` và chỗ chêm vòng đệm. |
| `00:53` | nhẹ | Tại điểm đánh dấu cú rẽ `[RẼ]` trước câu *„Und dann wurde perfekt geschliffen…“* („Và rồi người ta mài hoàn hảo…“), nhạc nền chỉ lắng nhẹ rồi chảy nối tiếp, chưa tắt/ngắt hẳn tạo khoảng lặng trước cú rẽ. | Hạ/cắt nhạc nền 0,8–1,2 giây ngay trước `00:53`, rồi mới vào lại nhạc sau vế *„…auf die falsche Form.“* |
| `01:02` | nhẹ | Cảnh cận mặt kỹ thuật viên đeo kính bảo hộ và găng tay chỉ hiện ở 1 mốc giây (~1 giây), gây giật cắt đột ngột giữa `01:01` và `01:03` (cần kiểm tra `edl.json` để đảm bảo không dưới 1,0 giây). | Kéo dài cảnh này lên tối thiểu 2,5–3 giây (cắt bớt từ `00:58–01:01`) hoặc bỏ đi nếu nguồn không đủ dài. |
| `01:10–01:12` | nhẹ | **Lặp tư liệu**: dùng lại chính góc quay từ trên cao nhìn xuống thùng trụ kim loại lớn màu bạc vừa xuất hiện ở `00:58–01:01` (cách nhau 9 giây), và hình thùng kín không khớp lời *„vertraute dem besten Messgerät… und legte die Ergebnisse zur Seite“* („tin thiết bị đo tốt nhất… và gạt kết quả sang một bên“). | Thay bằng cảnh kỹ thuật viên đọc dữ liệu/tài liệu kiểm tra hoặc cận cảnh thao tác đo đạc khác chưa dùng. |
| `01:13–01:15` | nhẹ | **Lặp tư liệu liền hai cảnh**: `01:13–01:14` lặp lại chính xác cú máy `00:22` (gương dựng đứng + 3 kỹ thuật viên quay lưng); `01:15` lặp lại chính xác cú máy `00:23–00:28` (3 kỹ thuật viên mặc đồ bảo hộ nâu dưới cột chống) và chỉ chớp ~1 giây gây giật cắt (kiểm tra `edl.json` ngưỡng < 1,0 giây). | Thay cả hai cảnh bằng tư liệu khác chưa sử dụng trong tập (hoặc gộp kéo dài 1 cảnh phòng sạch duy nhất khác hẳn `00:22–00:28` để nối mượt sang `01:16`). |
| `01:32–01:36` | nhẹ | Lời đã chuyển sang *„Er liegt bis heute auf der Erde, in einem Museum in Washington.“* („Nó vẫn nằm trên Trái Đất tới hôm nay, trong một bảo tàng ở Washington.“) nhưng hình vẫn giữ nguyên đồ họa 2 đường cong `Perkin-Elmer` / `Kodak` đứng yên thêm ~5 giây cuối, làm chùng nhịp và bỏ lỡ điểm khớp lời. | Cắt sang ảnh/video tư liệu thật gương dự phòng Kodak trưng bày tại bảo tàng Smithsonian (Washington) từ mốc `01:31.5` tới hết chương. |

---

### 2. Soi riêng chú thích trên hình (`p149` lúc `00:28.8`)
- **Nội dung:** `Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981`
- **Đúng sự thật với hình và kịch bản:** Khớp tên thiết bị kiểm tra gương chính tại Perkin-Elmer và mốc năm `1981` đã nêu ở đầu chương (dù giai đoạn lắp đặt thực tế diễn ra sớm hơn khi bắt đầu mài gương, không gây sai lệch sự kiện).
- **Có cần thiết không:** Sơ đồ ở `00:29` tự thân rất trừu tượng (chỉ có 1 khung chữ nhật trắng), nên cần dẫn ngữ cảnh; tuy nhiên chú thích lại biến mất quá nhanh (~1,5–2 giây, đã mất ở `00:31`) và thứ người xem cần hơn là nhãn tên các bộ phận bên trong sơ đồ.
- **Có giống slide không:** Không — 1 dòng chữ Mono gọn góc dưới trái, không khung hộp, không gạch đầu dòng, không tiêu đề.
- **Hình đứng thay:** Không áp dụng (đây là đồ họa minh họa, không phải ảnh đứng thay).

---

### 3. Những điểm đạt tốt
- **Giọng đọc tiếng Đức (`audio.mp3`):** Sạch, rõ, tự nhiên, đúng ngữ điệu câu hỏi ở `00:00–00:02`. Toàn bộ tên riêng (`Perkin-Elmer`, `Danbury`, `Connecticut`, `Lew Allen`, `Kodak`, `Washington`) khớp cách đọc đã duyệt trong `qa/lexicon_ok.md`; số thập phân (`2,4`, `1,3`) và năm (`1981`, `1990`) đọc chuẩn tiếng Đức; không nuốt chữ, lặp chữ hay vỡ tiếng.
- **Nhạc nền & độ rõ tiếng:** Nhạc nằm gọn dưới giọng đọc toàn chương, không lấn giọng, SFX tiết chế.
- **Chữ cấm & logo:** Tên chương `Ein Fleck schwarzer Farbe` đúng luật (không có `KAPITEL` hay số chương); không có nhãn AI, không `Symbolbild`, không chữ nguồn/credit. Logo R góc phải trên hiện liên tục đầy đủ ở mọi khung hình (kể cả trên nền sáng `00:07–00:10`), không bị chữ đè.
- **Đúng thời đại & rác tư liệu:** Tư liệu phòng sạch và logo NASA worm đỏ (`01:16–01:21`) khớp giai đoạn 1980s; không thấy viền đen 4:3, nhiễu băng VHS hay logo đài truyền hình. Đồ họa so sánh `Perkin-Elmer` vs `Kodak` (`01:22–01:31`) rõ ràng, dễ hiểu.

---

### 4. Bảng chấm điểm (thang `docs/qc-checklist.md` — Chương)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú ngắn |
|---|---|---|---|
| Hình khớp lời, đúng lúc | 25 | 18 | Mất điểm ở cảnh tối `00:11–00:17`, sơ đồ `00:29–00:53` thiếu trực quan/nhãn bộ phận, cảnh lặp `01:10–01:12` và đoạn bảo tàng `01:32–01:36`. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 18 | Cân bằng tốt, giọng rõ; chỉ trừ nhẹ vì nhạc chưa ngắt hẳn tại `[RẼ]` (`00:53`). |
| Chữ trên hình | 15 | 12 | Tên chương, nhãn đồ họa sạch, không chữ cấm; trừ do chú thích `00:28.8` lóe quá nhanh (< 2 s) và sơ đồ thiếu nhãn bộ phận. |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 7 | Không rác tư liệu, đủ logo R; trừ nhiều do lặp 4 cặp tư liệu trong 96 giây, 3 cú cắt chớp ~1 s (`00:22`, `01:02`, `01:15`), nền tên chương tối mịt và nhảy sáng đột ngột `00:07–00:10`. |
| Đúng thời đại, đúng vật | 15 | 14 | Đúng bối cảnh Hubble 1980s; trừ nhẹ vì đoạn 3D nền trắng `00:07–00:10` lệch chất tư liệu. |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn 100%, không lỗi tên/số/năm. |
| **Tổng** | **100** | **79** | Cần sửa 1 vòng (bỏ lặp cảnh, xử lý 3 nhát cắt ngắn, đổi nền tên chương, bổ sung nhãn sơ đồ và ảnh gương Kodak). |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 0
