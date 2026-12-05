### Đánh giá nháp chương `ch00` — Tập `E001` (Apollo 8)

Đã xem toàn bộ hình ảnh và nghe toàn bộ âm thanh của [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch00_20261205-141705/video.mp4) (1280×720, 30 fps, 86,4 giây) và [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch00_20261205-141705/audio.mp3) (48 kHz, 86,4 giây).

#### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:10 | nhẹ | Cảnh phòng điều khiển Houston ở 00:00–00:05 có màn hình bàn điều khiển (console) hiển thị tín hiệu sáng rõ, và ở 00:06–00:10 có kỹ sư đứng cúi trao đổi với đồng nghiệp trong khi lời đọc *„Im Kontrollraum ist es still. Auf den Bildschirmen ist kein Signal zu sehen.“* ("Trong phòng điều khiển im lặng. Trên màn hình không thấy tín hiệu nào."). Ngoài ra hai cảnh này không có nhãn thời điểm (cần kiểm lại `footage.yaml` xem có quay đúng ngày 25/12/1968 hay không). | Nếu có cảnh phòng điều khiển tĩnh hơn hoặc màn hình trống/đứng yên thì thay cho đoạn 00:06–00:10; nếu clip gốc quay ngày khác trong sứ mệnh Apollo 8 thì bổ sung nhãn thời điểm (ví dụ *„Kontrollraum Houston, Dezember 1968“*). |
| 00:16–00:30 | nhẹ | Bốn cảnh liên tiếp từ 00:11 đến 00:30 (20 giây liền) đều chỉ quay bề mặt Mặt Trăng; đặc biệt ở 00:16–00:26 khi lời nhấn mạnh móc cài đặt *„ein einziges Triebwerk“* ("một động cơ duy nhất"), hình không có cảnh tàu Apollo hoặc động cơ chính (SPS) để khớp lời. | Thay cảnh 00:19–00:24 hoặc 00:25–00:30 bằng tư liệu thật của tàu Apollo (CSM / cụm động cơ chính SPS) hoặc cảnh phòng điều khiển căng thẳng để phá nhịp 20 giây toàn hố Mặt Trăng. |
| 00:38–01:00 | nhẹ | Nhạc nền (dàn dây và âm trầm) dâng khá dày ở dải trung, đặc biệt đoạn 00:48–00:59 nghe hơi sát giọng Konrad (dù vẫn nghe rõ toàn bộ lời, chưa bị lấn át). | Hạ âm lượng nhạc nền khoảng 2–3 dB (hoặc cắt nhẹ dải trung 500 Hz–2 kHz) trong đoạn 00:38–01:00. |
| 00:45–00:54 | nhẹ | Sa bàn hiển thị đúng tàu Apollo 8 (*„APOLLO 8: KOMMANDO- UND SERVICEMODUL“* — "Apollo 8: Khoang chỉ huy và khoang dịch vụ"), nhưng phần bên phải chỉ vẽ khung nét đứt rỗng (00:47) rồi đánh dấu `X` đỏ (00:51). Khi lời nói *„An ihrer Stelle fliegt ein schwerer Testkörper aus Metall mit. Rund 9 Tonnen schwer.“* ("Thay vào chỗ đó là một khối thử nghiệm nặng bằng kim loại bay theo. Nặng khoảng 9 tấn."), khung rỗng + dấu `X` dễ làm người xem hiểu nhầm là chỗ đó trống không. | Thêm hình khối đất sét đơn giản tượng trưng cho khối dằn kim loại (LTA-B) vào trong ô nét đứt ở 00:47 kèm chú thích ngắn (ví dụ *„Testkörper: ~9 t“* — "Khối thử nghiệm: ~9 tấn"), rồi mới gạch chéo hoặc làm mờ ở 00:51 lúc nhắc *„Ohne Sauerstoff, ohne Batterien, ohne Antrieb“* ("Không oxy, không pin, không động cơ"). |
| 01:00 | nhẹ | Nhạc đoạn mở đầu ngắt/tắt khá gấp ngay sau câu *„Und warum zu Weihnachten?“* ("Và tại sao vào dịp Giáng sinh?") để chuyển sang nhạc mới ở 01:01. | Kéo dài đoạn giảm âm (fade out) thêm khoảng 0,5 giây hoặc để đuôi vang (reverb tail) tự nhiên trước khi vào nền nhạc phần lưu ý ở 01:01. |
| 01:06–01:26 | nhẹ | Nhãn *„Mondoberfläche, Apollo 8, Dezember 1968“* ("Bề mặt Mặt Trăng, Apollo 8, tháng 12/1968") bật/tắt thiếu nhất quán giữa các cảnh bề mặt Mặt Trăng kế tiếp nhau: có ở 00:11–00:18, mất ở 00:19–00:30, bật lại ở 01:06–01:13, mất ở 01:14–01:18 rồi lại bật ở 01:19–01:26. Đồng thời 26 giây cuối (01:01–01:26) lại tiếp tục 5 cảnh Mặt Trăng khiến tổng thời lượng bề mặt Mặt Trăng chiếm ~46/86 giây của chương, hơi lặp kiểu thị giác. | Giữ nhất quán quy tắc gắn nhãn (bổ sung nhãn cho 01:14–01:18 hoặc chỉ gắn ở cảnh mở đầu mỗi cụm cảnh Mặt Trăng); có thể xen 1–2 cảnh tư liệu NASA khác (ví dụ phòng lưu trữ, tàu trên quỹ đạo hoặc cảnh bên trong khoang tàu) ở 01:14–01:23 khi lời nhắc tới *„historischen Archiven“* ("kho lưu trữ lịch sử"). |

#### 2. Ghi nhận điểm tốt
- **Giọng đọc tiếng Đức (10/10)**: Sạch, rõ, không lặp/nuốt chữ, không tiếng thở gắt, không đổi âm sắc. Các mốc số, năm và tên riêng (*1968*, *Houston*, *Apollo 8*, *Crew*, *Apollo 13*, *9 Tonnen*, *NASA*, *KI-Illustrationen*, *US-Nationalarchiv*) đọc chuẩn và nhất quán; ngữ điệu hai câu hỏi *„Warum…?“* ("Tại sao…?") ở 00:55–01:00 tự nhiên.
- **Đúng thời đại, đúng vật & nhãn sứ mệnh khác**: Ảnh mô-đun Mặt Trăng LM-3 (00:31–00:37, *„Mondfähre LM-3 (Apollo 9), März 1969“*) và ảnh Jim Lovell trong khoang Apollo 13 (00:38–00:44, *„Jim Lovell in der Mondfähre, Apollo 13, April 1970“*) gắn nhãn đúng luật, chữ sắc nét, đọc tốt trên điện thoại, đổi cảnh khớp đúng từ khóa.
- **Tư liệu sạch**: Không có khung đen, không viền 4:3 chưa cắt, không nhiễu VHS, không logo đài truyền hình, không trùng đoạn clip kề nhau, không cảnh quá ngắn (<1,5 giây) hay quá dài (>12 giây). Cảnh *„APOLLO 8 HOME MOVIES“* (00:55–01:00) rất duyên và khớp lời.
- **Tiếng gốc (O-TON) & SFX**: Chương `ch00` không có tiếng gốc (khớp kịch bản); hiệu ứng trầm ở 00:18–00:19 tiết chế, không màu trailer.

#### 3. Bảng điểm (thang 100 — mục "Chương")

| Mục | Điểm tối đa | Điểm chấm | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 19 | Trừ ở phòng điều khiển có tín hiệu/người trao đổi (00:00–00:10), thiếu hình động cơ lúc nhắc *Triebwerk* (00:16–00:26), sa bàn chưa vẽ khối kim loại 9 tấn (00:45–00:54). |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 17 | Nhạc 00:38–01:00 hơi dày sát giọng (-2); cắt nhạc 01:00 hơi gấp (-1). |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 15 | 13 | Nhãn *Mondoberfläche* bật/tắt không đều ở 01:14–01:18 (-1); sa bàn thiếu chú thích cho vùng khung nét đứt (-1). |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 14 | Mượt, sạch rác tư liệu; trừ nhẹ do lặp kiểu cảnh bề mặt Mặt Trăng nhiều (~46/86 giây). |
| Đúng thời đại, đúng vật | 15 | 15 | Đúng thời kỳ Apollo 1968–1970; ảnh từ Apollo 9 và Apollo 13 có nhãn đầy đủ. |
| Giọng đọc đúng | 10 | 10 | Không có lỗi đọc tên, số, năm hay nuốt/lặp chữ. |
| **Tổng** | **100** | **88** | **0 lỗi nặng** |

KẾT LUẬN: ĐẠT; ĐIỂM: 88; LỖI NẶNG: 0
