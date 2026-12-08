Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch04_20261209-003236/video.mp4) (99,2 giây, 1280×720, 30 fps) và nghe trực tiếp toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/runs/qc-chapter_ch04_20261209-003236/audio.mp3) (99,2 giây, 48 kHz stereo) của chương **ch04 – „Terminate“** (tập E007).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:03–00:09 | nhẹ | Câu giới thiệu Capcom Shane Kimbrough dùng thẻ chữ toàn màn hình trên nền xanh trống (`Houston · Capcom` / `Shane Kimbrough`), chép lại đúng hai từ khóa lời đang đọc mà không có thông tin mới; giây `00:03` bị trống nền gần 1 giây trước khi chữ hiện. | Thay bằng ảnh/video thật của Shane Kimbrough hoặc phòng điều khiển Mission Control Houston (có thể giữ dòng thẻ thông tin gọn góc dưới trái theo luật mục 7 nếu có thêm thông tin mới, hoặc bỏ thẻ chữ toàn màn hình). |
| 00:23–00:27 | nhẹ | Lời đang nhấn mạnh thuật ngữ nghiêm trọng („Terminate, nicht Abort“), nhưng ảnh tĩnh Luca Parmitano trong khoang lại đang mỉm cười khá tươi, hơi lệch sắc thái đoạn kể. | Đổi sang đoạn tư liệu EVA ngoài trạm hoặc ảnh Luca trong khoang có biểu cảm tập trung/nghiêm túc hơn. |
| 00:28–00:32 | nhẹ | Hình không khớp lời: lời giải thích „Abort heißt: alles liegen lassen, beide sofort zurück in die Schleuse“, nhưng hình lại là ảnh chụp cánh đồng và mây trên Trái Đất nhìn từ quỹ đạo, không liên quan tới thao tác bỏ dụng cụ hay quay về chốt gió. | Thay bằng tư liệu ngoài trạm ISS (dụng cụ EVA / cửa chốt gió Quest) hoặc khung minh họa đối chiếu ngắn gọn giữa Abort và Terminate. |
| 00:39–00:44 | nhẹ | Hình chưa khớp lời và hơi lệch mốc sứ mệnh: lời đang ví von cất dụng cụ („räumt man vorher noch das Werkzeug weg“), nhưng hình là ảnh Luca đeo tai nghe trong ISS mặc áo thêu **`MKC 37`** (Expedition 37, tháng 9–11/2013, sau sự kiện EVA-23 thuộc Expedition 36 hai tháng). | Thay bằng tư liệu EVA ngoài ISS (Cassidy thao tác/thu dọn dụng cụ hoặc thiết bị ngoài trạm của đúng EVA-23 / Expedition 36). |
| 00:53–00:57 | nhẹ | Minh họa `Unity` và `Z1-Segment · Cassidy` vẽ chủ thể bằng hai hình chữ nhật nét trắng đơn giản (lộ đồ họa máy, trái luật dựng sa bàn ưu tiên asset PNG/3D), trông lạc tông rõ so với mô hình 3D chi tiết của chính cụm này ở cảnh ngay sau (`00:58–01:00`). | Dùng luôn mô hình 3D cụm Unity–Z1 giống cảnh `00:58–01:00` rồi đánh dấu/nhấn sáng vị trí giàn Z1 nơi Cassidy ở lại dọn đồ. |
| 01:05 | nhẹ | Cảnh cận sợi dây an toàn (`Sicherungsleine`) lướt qua rất nhanh (~1 giây giữa `01:04` và `01:06`), tạo cảm giác cắt gấp và khó kịp nhận ra vật thể; cần rà lại thời lượng cắt chính xác trong `edl.json` để bảo đảm không rơi xuống dưới ngưỡng 1,0 giây. | Kéo dài cảnh dây an toàn lên khoảng 2–2,5 giây (lấy bớt thời lượng từ cảnh `01:06–01:10`) để người xem kịp nhìn rõ sợi dây. |
| 01:12–01:15 | nhẹ | Minh họa `13:08 UTC · Wasser am Mikrofon` sạch và rõ, nhưng đường mũi tên và vòng tròn nét đứt xanh lại tập trung trên đỉnh đầu thay vì chỉ tới cụm tai nghe và cần micro trước miệng như lời và tiêu đề cảnh nhắc. | Chỉnh đường dẫn nước/vòng nhấn trong minh họa lan tới đúng tai nghe và hướng ra cần micro phía trước. |
| 01:20–01:22 | nhẹ | Đang ở mạch ngoài không gian bị đứt liên lạc (`01:16–01:19`) chuyển sang hoàng hôn quỹ đạo (`01:23`), hình đột ngột cắt về ảnh Luca mặc áo thun xanh cốm đứng kiểm tra đồ EVA trong khoang dưới câu „Dazu kommt etwas, das sich nicht verschieben lässt“, gây đứt mạch hình ảnh và không khớp ý. | Thay bằng cảnh ngoài ISS / đường chân trời Trái Đất đang tối dần để nối mượt sang đoạn tốc độ quỹ đạo và bóng tối Trái Đất. |
| 01:29–01:34 | nhẹ | Ngược sắc thái sáng/tối với lời: khi đọc „…und ein großer Teil davon liegt im Erdschatten“, hình lại là cảnh Trái Đất ban ngày nắng chói (vùng Biển Đỏ/sa mạc), trong khi cảnh Trái Đất ban đêm/chạng vạng lại đặt ở câu trước (`01:23–01:28`). | Đảo vị trí hai cảnh `01:23–01:28` (ban đêm) và `01:29–01:34` (ban ngày) để đúng lúc đọc „liegt im Erdschatten“ hình chuyển sang vùng tối Trái Đất. |
| 01:23–01:38 | nhẹ | Nhạc nền tăng nhịp ở cuối chương dày hơn phần đầu; giọng đọc vẫn nghe rõ và không bị lấn, nhưng hạ nhẹ nền nhạc khoảng 2 dB sẽ thoáng giọng hơn. | Hạ nhạc nền khoảng 2 dB ở đoạn `01:23–01:38`. |

---

### 2. Nhận xét nhanh các mục đã làm tốt
- **Tiếng gốc (`00:10–00:20`, `o06`)**: Nghe rõ radio của Shane Kimbrough; nhạc nền tắt hoàn toàn suốt đoạn tiếng gốc và vào lại êm sau `00:20`. Phụ đề tiếng Đức 2 dòng, không ngoặc kép, dòng tên `Shane Kimbrough · 16. Juli 2013` chỉ hiện ở khối đầu, cỡ chữ rõ trên điện thoại và không đè lên thanh dòng thời gian.
- **Chữ trên hình & thương hiệu**: Tên chương `Terminate` (`00:00–00:02`) sạch, không „KAPITEL“/số chương; thanh dòng thời gian `13:05 UTC → 13:09 UTC` gọn mảnh sát mép dưới, khớp danh sách giao; không có nhãn cấm („Symbolbild“, nhãn AI, chữ nguồn/credit); logo R hiện liên tục ở góc phải trên mọi khung.
- **Đúng nhân vật & vật**: Đúng Flight Director David Korth (`00:00–00:02`), đúng phi hành gia Luca Parmitano (bộ đồ EVA trắng không sọc đỏ, có cờ Ý trên tay áo ở `01:06–01:10`), đúng mô hình cụm Quest–Unity–Z1 (`00:58–01:00`, `01:35–01:38`).
- **Giọng đọc**: Rõ ràng, tự nhiên, đúng ngữ điệu câu hỏi, không nuốt chữ/lặp chữ/vỡ tiếng; mọi tên riêng, số và giờ (`David Korth`, `Shane Kimbrough`, `Capcom`, `Z1`, `Houston`, `ISS`, `28.000`, `13:06/13:08/13:09`) đều đúng chuẩn tiếng Đức và khớp `qa/lexicon_ok.md`.

---

### 3. Bảng điểm (thang 100 – `docs/qc-checklist.md`, mục Chương)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 19 | Một số cảnh lấp chỗ trống chưa sát lời (`00:28–00:32`, `00:39–00:44`, `01:20–01:22`), đảo sáng/tối ở `01:29–01:34`, thẻ nền trống `00:03–00:09`. |
| Âm thanh (nhạc, SFX, tiếng gốc) | 20 | 19 | Nhạc tắt sạch dưới O-Ton, tiếng gốc rõ; chỉ hơi dày nhẹ ở đoạn cuối `01:23–01:38`. |
| Chữ trên hình | 15 | 13 | Tên chương, phụ đề O-Ton và thanh thời gian đúng luật; trừ thẻ `00:04–00:09` chép lại lời đọc và chữ mốc thanh hơi nhạt trên nền trắng sáng. |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 12 | Không rác tư liệu, đủ logo R; trừ minh họa đồ họa máy 2 ô chữ nhật `00:53–00:57`, cảnh cắt nhanh `01:05` và 1 s nền trống `00:03`. |
| Đúng thời đại, đúng vật | 15 | 14 | Cơ bản chuẩn xác; chỉ lọt áo `MKC 37` (chênh 2 tháng sang Expedition 37) ở `00:39–00:44`. |
| Giọng đọc đúng | 10 | 10 | Không có lỗi đọc, khớp hoàn toàn kịch bản và `qa/lexicon_ok.md`. |
| **Tổng** | **100** | **87** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
