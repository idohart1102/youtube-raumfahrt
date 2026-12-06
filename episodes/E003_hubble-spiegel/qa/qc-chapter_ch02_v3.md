Đã xem toàn bộ hình (`video.mp4`, 96,6 giây) và nghe toàn bộ tiếng (`audio.mp3`, 96,6 giây) của chương **ch02 — „Ein Fleck schwarzer Farbe“** (*Một vết sơn đen*), tập E003.

### 1. Tình trạng bảng lỗi lượt trước (lượt 2)
- **Đã hết (không đưa lại vào bảng lỗi):**
  - `01:02` (cảnh cận kỹ thuật viên đeo kính bảo hộ chớp ~1 giây): đã thay bằng `p048`.
  - `01:13–01:15` (lặp liền 2 cảnh `00:22` và `00:23–00:28` kèm cú cắt chớp ~1 giây ở `01:15`): đã thay bằng `p052`.
  - Phần **lặp tư liệu** của `00:22` ở `01:13–01:14` đã hết (nhưng cú cắt chớp nhanh ~1 giây tại chính `00:22` vẫn còn).
  - Phần lặp thùng trụ kim loại bạc (`00:58–01:01`) tại `01:10–01:12` đã hết, nhưng cảnh thay thế `p051` lại rơi vào lỗi lặp mới (lặp lần thứ 3 cảnh thanh giằng tối).
- **Còn lỗi (giữ nguyên trong bảng dưới):** `00:00–00:03`, `00:07–00:10`, `00:11–00:17`, `00:22` (phần chớp nhanh ~1 giây), `00:28.8–00:30`, `00:29–00:53`, `00:53`, `01:32–01:36`.

### 2. Soi chú thích trên hình và các hạng mục đạt
- **Chú thích `00:28.8` (`p149`) — `Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981`** (*Thiết bị kiểm tra gương chính Hubble, Perkin-Elmer 1981*): đúng sự thật theo kịch bản và bối cảnh, trình bày một dòng Mono gọn góc dưới trái (không kiểu slide, không credit/nguồn, không ngụ ý sai sự kiện). Tuy nhiên lỗi cũ vẫn còn: hiện quá ngắn (~1,5–2 giây, biến mất trước `00:31`) và đặt nhãn thời điểm trên sơ đồ nét phẳng chưa có nhãn bộ phận.
- **Giọng đọc, logo và luật cứng:** Toàn bộ giọng Konrad khớp kịch bản, phát âm rõ, tên riêng đúng danh sách đã duyệt (`qa/lexicon_ok.md`). Nhạc nền ở mức hợp lý dưới giọng, không lấn giọng. Logo chữ **R** góc phải trên xuất hiện liên tục từ `00:00` đến `01:36`. Không có chữ nguồn/credit, không nhãn AI, không nhãn `Symbolbild`, không rác tư liệu hay sai thời đại. Không có lỗi nặng mới và không có lỗi `nhẹ-hoãn` mới ở các cảnh không đổi.

### 3. Bảng lỗi hiện tại (lỗi cũ còn lại + lỗi ở các cảnh đã đổi `p048`, `p051`, `p052`)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:03` | nhẹ | **Còn lỗi cũ:** Nền tên chương quá tối, thanh giằng thép đen che chéo phần lớn khung hình, không nhận rõ chủ thể. | Đổi nền tên chương sang tư liệu phòng sạch thấy rõ mặt gương chính Hubble, sáng vừa, đủ tương phản cho chữ trắng. |
| `00:07–00:10` | nhẹ | **Còn lỗi cũ:** Đoạn 3D Hubble nền xám trắng quá chói so với hai cảnh tối kẹp hai bên (`00:04–00:06` và `00:11–00:17`), lệch tông kênh; lời nhắc `2,4 Meter` (*2,4 mét*) nhưng hình không có mốc kích thước đi kèm. | Thay bằng tư liệu thật mặt gương chính hoặc sa bàn nền tối đồng bộ bảng màu với `01:22`, bổ sung đường đo `2,4 m`. |
| `00:11–00:17` | nhẹ | **Còn lỗi cũ:** Lặp lại chính cú quay tối qua khe thanh giằng của `00:00–00:03`; lời giới thiệu thiết bị đo `Null-Korrektor` (*bộ hiệu chuẩn không*) nhưng hình tối mịt chỉ thấy thanh sắt và bóng người xa, không khớp lời. | Thay bằng tư liệu kỹ thuật viên kiểm tra quang học / cụm đo trong phòng sạch hoặc ảnh thật cụm kiểm tra gương. |
| `00:22` | nhẹ | **Còn lỗi cũ (một phần):** Dù phần lặp ở `01:13–01:14` đã hết, cảnh gương dựng đứng + 3 kỹ thuật viên quay lưng tại `00:22` vẫn lướt quá nhanh (~1 giây), gây giật nhịp cắt (cần kiểm `edl.json` bảo đảm không dưới 1,0 giây). | Bỏ cú cắt ngắn ở `00:22`, kéo dài cảnh `00:18–00:21` thêm ~1 giây sang thẳng điểm cắt `00:23`. |
| `00:28.8–00:30` | nhẹ | **Còn lỗi cũ:** Chú thích `Prüfgerät für Hubbles Hauptspiegel, Perkin-Elmer 1981` biến mất quá nhanh (từ `00:31` đã tắt, chỉ hiện ~1,5–2 giây, ngắn hơn mức ~3,5 giây nên khó đọc hết); đặt nhãn kiểu mốc ảnh lưu trữ lên sơ đồ vẽ nét phẳng trong khi các bộ phận trong sơ đồ lại chưa có nhãn. | Kéo dài thời gian hiện lên ~3,5 giây và rút gọn sát bản chất sơ đồ (hoặc ưu tiên gắn nhãn trực tiếp cho các bộ phận trong sơ đồ). |
| `00:29–00:53` | nhẹ | **Còn lỗi cũ:** Sơ đồ giải thích cơ chế lỗi (24 giây) quá tối giản kiểu đường nét máy vẽ phẳng, thiếu hoàn toàn nhãn bộ phận (`Laser`, `Linse` – *thấu kính*, `Messstange` – *thanh đo*, `Kappe` – *nắp*, `Unterlegscheiben` – *vòng đệm*); mốc `00:45–00:48` chưa diễn hoạt rõ vị trí đúng so với vị trí lệch `1,3 mm`, nhịp nửa sau chùng. | Nâng cấp thành sa bàn/sơ đồ rõ chi tiết hơn (asset PNG nền trong hoặc hình vẽ kỹ thuật có chiều sâu, gắn nhãn tiếng Đức ngắn), diễn hoạt rõ độ dịch chuyển `1,3 mm` và phần chêm vòng đệm. |
| `00:53` | nhẹ | **Còn lỗi cũ:** Ngay trước điểm cú rẽ `[RẼ]` (*„Und dann wurde perfekt geschliffen…“* – *„Và rồi người ta mài hoàn hảo…“*), nhạc nền chảy nối tiếp chứ chưa tắt/ngắt hẳn để tạo khoảng lặng. | Cắt/hạ hẳn nhạc nền xuống im lặng 0,8–1,2 giây ngay trước `00:53`, rồi mới vào lại sau vế *„…auf die falsche Form.“* |
| `01:04–01:05` | nhẹ | **Lỗi mới ở cảnh đã đổi (`p048`):** Cuối đoạn `p048` (`01:01.5–01:05.1`) chứa điểm cắt nội tại của phim nguồn, nhảy chớp ~1 giây sang cận cảnh lỗ tròn giữa mặt gương (viền băng vàng bên trong) rồi bị **lặp lại chính góc máy đó** chỉ sau 3 giây ở cảnh kề `p050` (`01:07.8–01:09.6`). | Cắt `p048` dừng trước điểm chuyển cảnh nội tại của nguồn (chỉ giữ cảnh kỹ thuật viên cúi kiểm tra gương ở `01:01.5–01:03.8`) rồi nối thẳng sang `p049` hoặc kéo dài nhẹ bằng tốc độ/chuyển cảnh sạch, tránh chớp và lặp với `p050`. |
| `01:09.6–01:13.1` | nhẹ | **Lỗi ở cảnh đã đổi (`p051`):** Thay vì hết lặp, cảnh thay thế lại **lặp tư liệu lần thứ 3** trong cùng chương (dùng lại chính cú máy tối qua thanh giằng thép đen có bóng người đứng ở lan can của `00:00–00:03` và `00:11–00:17`) và vẫn không khớp lời *„vertraute dem besten Messgerät… und legte die Ergebnisse zur Seite“* (*„tin thiết bị đo tốt nhất… và gạt các kết quả sang một bên“*). | Đổi `p051` sang cảnh hoàn toàn chưa dùng trong tập: kỹ thuật viên xem bảng dữ liệu/tài liệu kiểm tra hoặc thao tác đo quang học trong phòng sạch. |
| `01:13.1–01:15.6` | nhẹ | **Lỗi mới ở cảnh đã đổi (`p052`):** Cảnh thay thế là một người đàn ông mặc áo caro không rõ danh tính nhìn thẳng ống kính và mấp máy miệng nói chuyện (kiểu phỏng vấn tắt tiếng) trong 2,5 giây đúng lúc lời kể chuyển sang ủy ban điều tra (*„Die Kommission…“*), gây hẫng và dễ hiểu nhầm là lời chứng bị tắt tiếng. | Đổi `p052` sang tư liệu B-roll phòng sạch/cụm quang học không có người mấp máy nói thẳng vào máy quay (hoặc dùng cảnh tài liệu/báo cáo kiểm định chưa xuất hiện). |
| `01:32–01:36` | nhẹ | **Còn lỗi cũ:** Lời đã chuyển sang *„Er liegt bis heute auf der Erde, in einem Museum in Washington.“* (*„Nó vẫn nằm trên Trái Đất tới hôm nay, trong một bảo tàng ở Washington.“*) nhưng hình vẫn giữ nguyên đồ họa 2 đường cong `Perkin-Elmer` / `Kodak` đứng yên ~5 giây cuối, làm chùng nhịp và lỡ điểm khớp lời. | Cắt sang tư liệu thật gương dự phòng Kodak trưng bày tại bảo tàng Smithsonian (Washington) từ `01:31.5` đến hết chương. |

### 4. Chấm điểm theo thang 100 (`docs/qc-checklist.md` — mục Chương)
- **Hình khớp lời, đúng lúc:** 16 / 25
- **Âm thanh (nhạc, tắt đúng chỗ, SFX, tiếng gốc):** 18 / 20
- **Chữ trên hình (tên chương, chú thích, nhãn, logo R):** 12 / 15
- **Chuyển động, điểm cắt, không rác tư liệu:** 9 / 15
- **Đúng thời đại, đúng vật:** 14 / 15
- **Giọng đọc đúng:** 10 / 10
- **Tổng điểm:** **79 / 100** (chưa đạt sàn; việc bỏ lặp đôi ở `01:13–01:15` cải thiện nhịp nhưng bị triệt tiêu bởi cảnh thay `p051` lặp lần thứ 3 khung thanh giằng tối và `p048` phát sinh cú cắt chớp + lặp góc mặt gương với `p050`).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 0
