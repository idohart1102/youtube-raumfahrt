Đã xem toàn bộ hình ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch00_20261206-192103/video.mp4), 1280×720, 30 fps, 65,10 s) và nghe toàn bộ tiếng ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch00_20261206-192103/audio.mp3), 65,10 s) của chương `ch00` (tập E003).

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:04 | nhẹ | Còn nguyên 2 dải đen dọc 4:3 rất lớn hai bên trái/phải ngay ở cảnh mở đầu. Ngoài ra điểm cắt đầu nằm trong khoảng 00:04–00:05 (qua khung lấy mẫu 1 fps), cần kiểm tra đảm bảo không sớm hơn mốc 5,0 s theo luật mở đầu 5–8 s. | Phóng/cắt (crop/scale) đầy khung 16:9 cho cảnh mở; giữ điểm chuyển cảnh đầu trong khoảng 5,0–8,0 s. |
| 00:05–00:12 | nhẹ | Ngược nhịp hình–lời và lặp góc máy: đúng lúc lời tả *„Eine Astronautin steht auf einem Roboterarm und hält einen Solarflügel fest“* (Một nữ phi hành gia đứng trên cánh tay robot và giữ cánh pin) ở 00:05–00:08 thì hình cắt sang cảnh toàn thân kính Hubble (không thấy cảnh cầm cánh pin rời), rồi sang 00:09–00:12 lại cắt quay về đúng góc máy của 00:00–00:04 (và 00:09–00:12 vẫn còn viền đen 4:3 hai bên). | Giữ cảnh nữ phi hành gia cầm cánh pin khớp trực tiếp với câu tả (hoặc dùng 2 góc máy khác nhau thật sự), tránh cắt đi rồi cắt lại cùng một cú máy; cắt sạch viền đen 4:3. |
| 00:20 | nhẹ | Nghe khá rõ một tiếng hít hơi của giọng đọc ở cuối khoảng nghỉ 1 s ngay trước câu *„Er gehört…“*. | Cắt ngắn hoặc hạ âm lượng đoạn lấy hơi (fade-in/de-breath) trước chữ *„Er“*. |
| 00:30–00:44 | nhẹ | Cả 3 cảnh (00:30–00:32, 00:33–00:39, 00:40–00:44) đều còn viền đen dọc 4:3 chưa cắt (rõ nhất ở 00:30–00:39; ở 00:40–00:44 mép trái cắt cụt đầu cánh tay robot). Đồng thời, nối từ 00:20 tạo thành 5 cảnh liên tiếp chỉ chiếu vỏ ngoài Hubble, trong khi đoạn 00:30–00:44 lời nói cụ thể về sao bị nhòe (*„verwaschenen Fleck“*) và lỗi gương chính *„2,2 Mikrometer“* / *„ein Fünfzigstel der Dicke eines menschlichen Haares“* (1/50 độ dày sợi tóc). | Phóng/cắt đầy khung 16:9 cho các đoạn tư liệu 4:3; thay 1–2 cảnh vỏ ngoài ở 00:30–00:44 bằng ảnh sao mờ thật của Hubble (trước sửa) hoặc tư liệu gương chính trong xưởng để khớp lời tốt hơn. |
| 00:45–00:48 | nhẹ | Khung hình rất mờ và bị đứng hình (freeze-frame chỉ zoom nhẹ suốt 4 s) chụp một người đàn ông mặc áo sơ mi caro miệng há dở trước khung giàn tối khó nhận diện chủ thể; không rõ bối cảnh nhà máy/phòng sạch mài gương trên Trái Đất theo lời *„Jahre vorher auf der Erde“*. | Thay bằng tư liệu động/ảnh nét rõ chủ thể về xưởng mài gương Hubble trên Trái Đất (gương chính trong phòng sạch Perkin-Elmer) hoặc nối thẳng sang minh họa sớm hơn. |
| 00:57–01:01 | nhẹ | Còn viền đen dọc 4:3 hai bên; đặc biệt tại **01:01** lọt một vệt nhiễu băng VHS xám-nâu nằm ngang cắt qua mặt và tay phi hành gia đứng giữa. | Phóng/cắt đầy khung 16:9 và cắt ngắn đoạn phim trước mốc nhiễu 01:01 (dời điểm chuyển sang cảnh sau sớm ~1 s hoặc chọn đoạn sạch khác). |
| 01:02–01:04 | nhẹ | Còn viền đen dọc 4:3 hai bên; hình 2 phi hành gia đi trong hành lang cùng người mặc vest cầm cặp hơi loãng so với câu chốt chương *„Sie wollen ihm eine Brille aufsetzen“* (Họ muốn đeo cho nó một cặp kính). | Phóng/cắt đầy khung 16:9; cân nhắc đổi sang cảnh phi hành đoàn tập luyện/chuẩn bị EVA hoặc cảnh kính Hubble + thiết bị sửa để câu chốt mạnh hơn. |

### 2. Điểm đạt tốt
- **Khớp lời nổi bật**: Cảnh 00:13–00:14 (châu Phi trôi bên dưới), 00:15–00:19 (cánh pin mặt trời trôi dần ra không gian) và 00:49–00:56 (đồ họa `2,2 µm` / `1,3 mm`) khớp lời chuẩn xác, sắc nét, đầy khung 16:9.
- **Âm thanh & giọng đọc**: Nhạc nền dịu, nằm đẹp dưới giọng Konrad, không lấn giọng, SFX tiết chế. Giọng đọc tiếng Đức rõ ràng, tự nhiên, đọc đúng toàn bộ tên, số và năm (`Dezember 1993`, `600 Kilometer`, `zwölf Meter`, `Afrika`, `dreieinhalb Jahren`, `2,2 Mikrometer`, `ein Fünfzigstel`, `1,3 Millimeter`, `sieben Menschen`), không lặp chữ hay nuốt chữ.
- **Chữ trên hình & logo**: Đồ họa minh họa `00:49–00:56` đúng phong cách nền lưới tối, số liệu rõ dễ đọc trên điện thoại; không nhãn cấm, không nhãn AI, không chữ nguồn/credit. Logo chữ R hiện liên tục góc phải trên ở mọi khung hình.

### 3. Bảng điểm (theo `docs/qc-checklist.md` – Chương)

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 17 / 25 | Trừ nhịp cắt ngược 00:05–00:12, thiếu hình minh họa sao mờ/gương ở 00:30–00:44, cảnh mờ khó hiểu 00:45–00:48 và cảnh kết 01:02–01:04 hơi loãng. |
| Âm thanh | 19 / 20 | Nhạc nền và cân bằng rất tốt; trừ nhẹ tiếng lấy hơi ở 00:20. |
| Chữ trên hình | 15 / 15 | Đúng luật, sạch, rõ, không nhãn thừa hay vi phạm. |
| Chuyển động, điểm cắt, không rác tư liệu | 5 / 15 | Trừ mạnh do viền đen 4:3 chưa cắt xuất hiện hệ thống ở 7/13 cảnh (>50% thời lượng chương mở đầu), nhiễu băng VHS tại 01:01, cảnh đứng hình mờ 00:45–00:48 và lặp cú máy 00:00–00:04 / 00:09–00:12. |
| Đúng thời đại, đúng vật | 13 / 15 | Đúng Hubble và phi hành đoàn STS-61 (1993); trừ nhẹ cảnh 00:45–00:48 mờ và khó nhận diện bối cảnh/thiết bị. |
| Giọng đọc đúng | 10 / 10 | Chuẩn xác, tự nhiên, khớp `lexicon_ok.md`. |
| **Tổng điểm** | **79 / 100** | Tuy chưa có lỗi nặng, nhưng chương mở đầu (65 s hook) còn lỗi kỹ thuật hình mang tính hệ thống (viền đen 4:3 ở 7 cảnh, nhiễu VHS ở 01:01, đứng hình mờ 00:45–00:48) nên cần 1 vòng sửa trước khi qua cổng. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 0
