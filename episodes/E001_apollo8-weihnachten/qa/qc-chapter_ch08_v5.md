Đã xem toàn bộ hình [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch08_20261205-161818/video.mp4) (1280×720, 30 fps, 02:14.10) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch08_20261205-161818/audio.mp3) (48 kHz, stereo, 02:14.10) của chương **ch08** (*Ein falscher Tastendruck* – Một phím bấm nhầm).

### Nhận xét nhanh theo 6 mục
- **Điểm mạnh**: Tư liệu thật đúng thời đại (khoang Apollo 8, phòng điều khiển Houston 1968, DSKY thật, ảnh tái nhập khí quyển 27/12/1968, tàu sân bay USS Yorktown lớp Essex), không rác VHS/logo đài/viền 4:3; tiếng gốc `o06` (`00:41–00:49`) rõ, nhạc tắt hẳn đúng chỗ, phụ đề khớp `oton.yaml`; tên chương, thẻ `P01`, nhãn `Symbolbild` và `KI-Illustration` đặt đúng chỗ, dễ đọc, không đè nhau; giọng đọc chuẩn các tên khó như *Deke Slayton*, *Lauren* ("Lo-ren"), *Margaret Hamilton*, *USS Yorktown* và các mốc số/năm.
- **Điểm cần sửa**: Lỗi nặng duy nhất là giọng đọc Đức hóa tên viết tắt tiếng Anh **MIT** thành *"Em-I-Te"* (2 lần). Ngoài ra có một số lỗi nhẹ về khớp hình ở giai thoại Margaret Hamilton/Lauren, chi tiết nút bấm trong ảnh AI DSKY, cảnh hạ cánh không rõ khoang tàu và nhãn khoang tàu bật/tắt chưa đều.

### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:54, 01:36 | nặng | Đọc tên viết tắt tiếng Anh **MIT** bị Đức hóa thành *"Em-I-Te"* ở cả 2 lần (chuẩn phim tài liệu tiếng Đức DACH đọc tiếng Anh *"Em-Ai-Ti"*). | Thêm `MIT` vào `core/lexicon.yaml` theo cách phát âm tiếng Anh (*Em-Ei-Ti*) và tạo lại 2 đoạn giọng chứa từ này. |
| 00:00–01:53 | nhẹ | Nhãn địa điểm/thời điểm `An Bord von Apollo 8, Dezember 1968` bật/tắt thiếu nhất quán giữa các cảnh khoang tàu nối tiếp (`00:00–00:08` bật, `00:09–00:17` tắt, `00:18–00:28` bật, `00:29–00:31` rút gọn thành `Apollo 8, Dezember 1968`, `00:32–00:34` tắt; tương tự ở `01:18–01:53`). | Chuẩn hóa một cụm chữ duy nhất và chỉ hiển thị ở cảnh đầu của mỗi đợt cắt về khoang tàu (giữ cố định thời lượng hiển thị). |
| 00:09–00:17 | nhẹ | Cảnh khoang tàu quá tối, khó nhìn chi tiết; bố cục góc máy trong khoang lặp gần giống nhau giữa `00:05–00:08` với `00:24–00:26`, và giữa `00:09–00:17` với `01:45–01:51`. | Nâng sáng nhẹ hoặc đổi `00:09–00:17` sang đoạn khoang tàu rõ hơn; chọn đoạn cắt khác góc để tránh cảm giác lặp hình. |
| 00:50–01:20 | nhẹ | Nhạc nền nhịp điện tử hơi nổi so với đoạn mở đầu `00:00–00:17` (chưa lấn giọng nhưng hơi dày); đồng thời `00:50–01:17` có 3 ảnh tĩnh liên tiếp kéo dài 28 giây gây hơi chùng nhịp. | Hạ nhạc nền khoảng 2–3 dB ở `00:50–01:20`; nếu có video tư liệu phòng lab/phòng điều khiển thì xen vào để ngắt chuỗi 3 ảnh tĩnh. |
| 00:59–01:08 | nhẹ | Hình lệch nội dung lời: lời kể Margaret Hamilton đưa con gái nhỏ Lauren vào phòng thí nghiệm MIT chơi bộ mô phỏng, nhưng hình là 3 nam phi hành gia mặc đồ vũ trụ nằm trong buồng mô phỏng khoang chỉ huy (`Simulator, 1968`); cả chương không có ảnh Margaret Hamilton. | Đổi sang ảnh tư liệu phạm vi công cộng của Margaret Hamilton tại MIT (ví dụ ảnh cạnh chồng mã nguồn Apollo) hoặc bổ sung nhãn `Symbolbild` rõ ràng hơn nếu buộc phải giữ ảnh buồng mô phỏng. |
| 01:09–01:17 | nhẹ | Ảnh AI (`KI-Illustration`) sai chi tiết so với lời: lời kể gọi **Programm 01**, nhưng ngón tay trẻ em bấm phím **`3`**, phím **`0`** dưới dấu `-` bị mất ký tự (ô đen trống), ô `PROG` trên màn hình bỏ trống (`VERB 16 / NOUN 34`); góc nghiêng và bố cục gần như chép lại ảnh DSKY thật ở `00:50–00:59`. | Tạo lại ảnh AI ở góc nhìn khác (tránh trùng góc `00:50`), để ngón tay bấm đúng phím `0`/`1`, đủ ký tự phím `0` và hiện `01` ở ô `PROG` (kèm đèn `NO ATT` hoặc `PROG`). |
| 01:18–01:22, 01:35–01:53 | nhẹ | Cắt về cảnh khoang Apollo 8 tại `01:18` sớm ~4 giây khi lời vẫn đang kể về Margaret Hamilton; đoạn `01:35–01:53` nhắc Houston, đội MIT và Margaret Hamilton nhưng hình vẫn giữ toàn bộ cảnh trong khoang tàu. | Dời mốc cắt về khoang tàu sang `01:23` (*"Jetzt passiert es wirklich"*); chèn 1 cảnh phòng điều khiển Houston ở `01:35–01:38` và ảnh Margaret Hamilton ở `01:44–01:51`. |
| 02:02–02:06 | nhẹ | Lời nói khoang tàu hạ cánh xuống Thái Bình Dương (*"wassert die Kapsel im Pazifik"*), nhưng hình (`Bergung, 27. Dezember 1968`) chỉ thấy sóng biển với mảng lóa trắng phản chiếu kính trực thăng, không nhìn rõ khoang tàu hay dù. | Đổi sang đoạn tư liệu trục vớt Apollo 8 thấy rõ khoang tàu trên mặt biển hoặc đang thả dù. |
| 02:04 | nhẹ | Lời đọc *"Um 9 Uhr 51 Ortszeit Houston"* (9 giờ 51 giờ địa phương Houston) lệch chữ nhẹ so với `script.de.md` (*"Um 9 Uhr 51 Houstoner Zeit"*), không sai nghĩa và tiếng Đức vẫn tự nhiên. | Giữ nguyên audio nếu muốn, cập nhật lại `script.de.md` cho khớp bản đọc (hoặc đọc lại theo kịch bản khi sửa đoạn giọng `MIT`). |
| 02:12 | nhẹ | Một đoạn khung/dây đen của trực thăng lọt vào góc trên bên trái khung hình tàu sân bay USS Yorktown. | Cắt sớm clip đi ~1 giây hoặc zoom nhẹ 5% để loại vật thể ở góc trên trái. |

### Bảng điểm (100 điểm)

| Mục | Điểm tối đa | Điểm chấm |
|---|---|---|
| Hình khớp lời, đúng lúc | 25 | 18 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 19 |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 15 | 13 |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 12 |
| Đúng thời đại, đúng vật | 15 | 13 |
| Giọng đọc đúng | 10 | 6 |
| **Tổng** | **100** | **81** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 1
