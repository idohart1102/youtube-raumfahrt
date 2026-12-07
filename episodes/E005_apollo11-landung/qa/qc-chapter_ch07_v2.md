Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch07_20261207-071907/video.mp4) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch07_20261207-071907/audio.mp3) của chương **ch07 (Sechzig Sekunden)** (tổng thời lượng ~02:32).

### 1. Tình trạng các lỗi từ lượt 1
**Đã hết (5 lỗi — gồm toàn bộ 4 lỗi nặng của lượt 1):**
- `00:26–00:28` (nặng, `o05`): **Đã hết** — nghe rõ Charlie Duke nói „Sixty seconds“, khớp phụ đề, nhạc tắt gọn.
- `01:06–01:09` (nặng, `o07`): **Đã hết** — nghe rõ Buzz Aldrin nói „Contact light“, khớp phụ đề, nhạc tắt gọn.
- `01:24` (nhẹ, `o08`): **Đã hết** — nghe trọn từ „Houston, uh… Tranquility Base here. The Eagle has landed.“, không còn bị cắt cụt còn „…ton“.
- `01:35–01:42` (nặng, hình bay trên cao sau hạ cánh): **Đã hết** — đã bỏ phim 16 mm tàu đang bay qua miệng hố, thay bằng chân dung Charlie Duke (`s177`) và phim màu phòng điều khiển Houston (`s179`).
- `01:53–02:02` (nặng, tiếp tục dùng phim bay trên cao sau hạ cánh): **Đã hết** — đã bỏ phim 16 mm đang bay, thay bằng sa bàn mô hình tàu LM (`s279`).

**Còn lỗi từ lượt 1:** 6 lỗi nhẹ (`00:39–00:42 & 00:51–00:55`, `00:48–00:50`, `01:00`, `01:32–01:39` [kéo dài từ 01:32–01:34], `01:44–01:45`, `02:17–02:22`) — giữ nguyên mức `nhẹ` trong bảng dưới.

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:39–00:42 & 00:51–00:55 | nhẹ | *(Còn từ lượt 1)* Khung hình cửa sổ tàu LM quá tối (~80–90% màn hình đen, chỉ còn mảng sáng góc dưới khó nhận diện chủ thể); riêng 00:51–00:55 kéo dài 5 giây trong lúc lời kể về Jack Garman ở Houston. | Cắt bỏ hai đoạn cửa sổ quá tối; đoạn 00:51–00:55 thay bằng tư liệu phòng điều khiển Houston hoặc cảnh bề mặt Mặt Trăng sáng rõ hơn. |
| 00:48–00:50 | nhẹ | *(Còn từ lượt 1)* Lời đọc „Das Triebwerk wirbelt Mondstaub auf“ nhưng hình là ảnh bề mặt Mặt Trăng pan nhẹ hoàn toàn không có bụi bay (đoạn có vệt bụi bay thật chỉ xuất hiện ở 01:01–01:05). | Đẩy đoạn phim 16 mm sát mặt đất có vệt bụi bay lên sớm hơn từ 00:48 hoặc thay bằng tư liệu hạ cánh cận mặt đất có bụi. |
| 01:00 | nhẹ | *(Còn từ lượt 1)* Giọng Konrad vẫn có tiếng hít thở gắt nghe rõ ở cuối khoảng lặng 1 giây, sát trước câu „Neun Sekunden danach…“. | Cắt gọn ~0,2 giây đầu file giọng câu „Neun Sekunden danach…“ hoặc lọc tiếng thở rồi trộn lại tiếng. |
| 01:32–01:39 (`s177`, đã đổi) | nhẹ | *(Còn từ lượt 1 và bị kéo dài từ 3 s lên 7,5 s)* Cảnh đồ họa lưới tối đặt ảnh cắt nền đen trắng của Charlie Duke sát góc phải dưới (đầu/tai bị cụt sát mép phải, thân cụt ở cạnh đáy), bỏ trống ~70–75% khung bên trái; cắt từ phim màu Charlie Duke ở bàn Capcom (`01:28–01:31`) sang ảnh cắt đen trắng lệch góc rồi lại cắt về phim màu phòng điều khiển (`01:40–01:43`) gây gãy mạch. | Thay bằng tư liệu thật của phòng điều khiển Houston/Capcom, hoặc căn lại bố cục cân đối, không để chủ thể bị cụt mép và có lớp thông tin/đồ họa cân khung. |
| 01:44–01:45 (`s180`, cảnh kề) | nhẹ | *(Còn từ lượt 1)* ~2 giây đầu cảnh chỉ hiện nền lưới tối trống trơn khi lời đã vào câu „Armstrongs Puls liegt bei der Landung…“, đến 01:46 thẻ `PULS · 150 / MIN` mới hiện. | Cho thẻ `PULS · 150 / MIN` hiện sớm hơn ngay đầu cảnh hoặc phủ thẻ lên nền tư liệu/ảnh thật để tránh khung trống. |
| 01:54–02:02 (`s279`, đã đổi) | nhẹ | *(Lỗi mới ở cảnh đã đổi)* Trong sa bàn tàu LM chuẩn bị phóng khẩn cấp: (1) vệt dọc màu xanh nhạt mọc lên từ đỉnh tàu không có đầu mũi tên và không có nhãn ngắn (như `NOTSTART ↑`), khiến ý đồ „phóng khẩn cấp trở lại quỹ đạo“ chưa rõ ngay; (2) từ 01:55–02:02 xuất hiện một đường kẻ trắng mảnh 1 px chạy dọc cắt ngang bên phải thân và chân tàu LM (rác đường viền/hướng dẫn đồ họa). | Thêm đầu mũi tên hướng lên và nhãn ngắn (ví dụ `NOTSTART ↑`) cho đường bay phóng khẩn cấp; xóa bỏ đường kẻ trắng dọc 1 px bị sót ở lớp đồ họa LM. |
| 02:17–02:22 | nhẹ | *(Còn từ lượt 1)* Trong sa bàn LM cuối chương, nhãn đỏ `DRUCK ↑` vẫn hiện sớm ở 02:17 đúng lúc lời đang nói xả áp („lassen die beiden Druck aus den Tanks ab“), sớm ~5 giây so với câu „In der Leitung steigt der Druck“ (02:22) và hiện trước cả nhãn nguyên nhân `GEFRORENER TREIBSTOFF` (02:19). | Đảo thứ tự và dời mốc: cho `GEFRORENER TREIBSTOFF` và đường chỉ hiện ở ~02:18–02:19, sau đó mới bật `DRUCK ↑` ở ~02:22 khớp lời đọc. |
| 02:18–02:32 | nhẹ-hoãn | *(Lỗi nhẹ mới ở cảnh không đổi)* Đường kẻ trắng mảnh 1 px tương tự cảnh `s279` cũng xuất hiện chạy dọc phía phải thân/chân tàu LM ngay khi đường chỉ xanh ngang hiện ra lúc 02:18. | Ghi sổ sửa ở mẫu sa bàn LM cho tập sau (kiểm tra mép SVG/khung asset LM tránh lọt đường kẻ 1 px). |

### 3. Ghi nhận đạt chuẩn & Chấm điểm (thang 100)
- **Tỉ lệ tư liệu thật**: ~59% thời lượng chương (đạt sàn riêng 55% / 50% của tập E005).
- **Logo R, thẻ chữ, phụ đề, tên riêng**: Logo R hiện liên tục từ 00:00 đến 02:32; tiêu đề chương `Sechzig Sekunden` đúng luật (không có "KAPITEL"/số); không có nhãn AI, "Symbolbild" hay chữ nguồn/credit; cả 5 đoạn tiếng gốc (`o05`–`o09`) nghe rõ, phụ đề 1–2 dòng sạch, tên người nói hiện đúng luật; cách đọc tên riêng khớp `qa/lexicon_ok.md`.

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 19 / 25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 / 20 |
| Chữ trên hình | 14 / 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 11 / 15 |
| Đúng thời đại, đúng vật | 15 / 15 |
| Giọng đọc đúng | 9 / 10 |
| **Tổng** | **87 / 100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
