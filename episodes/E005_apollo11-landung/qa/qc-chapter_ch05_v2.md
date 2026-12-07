Báo cáo chấm lại có phạm vi (lượt 2) chương **ch05 – Same Type** (tập E005, độ dài `01:57,7`). Đã xem toàn bộ `video.mp4` và nghe toàn bộ `audio.mp3`.

### 1. Tình trạng các lỗi từ lượt 1
- **01:12–01:21 (s126, đã đổi) – phần 1 (che chữ nhãn tên & đường nối) và khung nền đen ở người 1 (`GARMAN`)**: **đã hết** (không đưa vào bảng lỗi phần này). Cả 4 nhãn `GARMAN`, `BALES`, `KRANZ`, `DUKE` cùng đường nối xanh đã được đặt xuống dưới khung ảnh, đọc rõ, không còn bị che; khung nền chữ nhật tối của người 1 đã được tách sạch.
- **9 lỗi còn lại và phần 2 của lỗi 01:12–01:21**: **vẫn còn** (các cảnh `00:00–01:11`, `01:22–01:31`, `01:42–01:57` chưa đổi; `s129` chỉ kế thừa phần sửa nhãn tên nhưng vẫn lặp nguyên 10 giây của `s126` và cả hai cảnh vẫn còn lỗi mép cắt ở Bales, Duke).
- **Lỗi nặng mới**: không có. **Lỗi nhẹ mới ở cảnh không đổi (`nhẹ-hoãn`)**: không có.

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:56 | nhẹ | (Lượt 1 – còn) 56 giây liền chỉ cắt qua lại cùng một góc quay cửa sổ 16mm DAC của Eagle, gây đơn điệu và khớp lời yếu ở đoạn giải thích chu kỳ máy tính (00:09–00:22) và đoạn Duke/Houston cho lệnh „Go für die Landung“ (00:37–00:47). | Chèn thêm tư liệu phòng điều khiển Houston (MOCR) hoặc đồ họa ngắn cho đoạn chu kỳ 1 s → 1,5 s (00:09–00:22) và đoạn Duke ra lệnh Go (00:37–00:47), giữ tỉ lệ tư liệu thật ≥ 50% theo sàn tập E005. |
| 00:09–00:11 | nhẹ | (Lượt 1 – còn) Lặp chính xác đoạn tư liệu hố thiên thạch dạng rãnh dài vừa chiếu ở 00:03–00:04. | Đổi đoạn 00:09–00:18 sang trích đoạn khác của cuộn phim hạ cánh hoặc tư liệu MOCR/máy tính để không lặp hình. |
| 00:53–00:56 | nhẹ | (Lượt 1 – còn) Nhảy độ cao ngược chiều: 00:48–00:52 đang ở độ cao thấp thấy rõ hố lớn, sang 00:53–00:56 nhảy ngược lên khung mờ ở độ cao lớn hơn (lặp lại ở 01:42–01:46 [s130] → 01:47–01:51). | Sắp xếp lại các đoạn phim DAC theo trình tự hạ dần độ cao (xa → gần), tránh cắt ngược độ cao. |
| 00:57–01:06 | nhẹ | (Lượt 1 – còn) Cảnh tờ giấy danh sách mã (`1201 GO`, `1202 GO`) đứng yên hoàn toàn suốt ~7 giây (00:59–01:06) trên tờ giấy trống chỉ có 2 dòng chữ đánh máy (kịch bản mô tả danh sách viết tay của Garman). | Thêm chuyển động máy nhẹ (pan/zoom chậm), bổ sung bố cục danh sách nhiều dòng mờ/nét viết tay cho tự nhiên hơn hoặc rút ngắn thời lượng tĩnh. |
| 01:07–01:11 | nhẹ | (Lượt 1 – còn, cảnh kề s125) Lời đang giải thích tràn vùng nhớ máy tính („Ein anderer Bereich im Speicher ist voll…“), hình lại cắt về Mặt Trăng qua cửa sổ Eagle, khớp lời yếu. | Giữ mạch minh họa/tư liệu liên quan bộ nhớ hoặc MOCR thay vì cắt về cửa sổ Mặt Trăng. |
| 01:12–01:21 | nhẹ | (Lượt 1 – còn một phần, cảnh đã đổi s126) Nhãn tên và đường nối đã rõ, khung tối ở Garman đã sạch, nhưng mép cắt vẫn lỗi: người 2 (`BALES`) vẫn bị bệt đen toàn bộ vùng mắt/kính và viền trắng thô quanh vai/tay cầm giấy; người 4 (`DUKE`) vẫn bị cắt cụt phẳng ngang ngực và cụt thẳng đứng ở cẳng tay phải, nằm lệch độ cao với `KRANZ`. Ngoài ra, sau 2 giây hiện nhãn (01:12–01:14), cả khung đứng yên hoàn toàn ~7,5 giây (01:14–01:21). | Thay ảnh gốc rõ hơn cho Bales (tránh bệt đen mắt/kính), chạy lại tách nền và làm mềm mép (`check_cutout.py --soften`), căn chân ảnh đồng bộ hoặc làm mờ dần đáy thân cho 4 nhân vật; thêm chuyển động máy nhẹ hoặc xung tín hiệu chạy dọc đường nối sau 01:14. |
| 01:22–01:31 | nhẹ | (Lượt 1 – còn, cảnh kề s127–s128) Phụ đề tiếng gốc `o04` vẫn sót dấu ngoặc kép gãy đôi ở dòng 1: `1201.“ – „Roger. 1201-Alarm. Wir sind Go.` (vi phạm luật phụ đề không ngoặc kép). | Xóa toàn bộ dấu ngoặc kép trong chuỗi phụ đề `o04` (`1201. – Roger. 1201-Alarm. Wir sind Go.`). |
| 01:22–01:23,8 | nhẹ | (Lượt 1 – còn, cảnh kề s127) Đoạn tiếng gốc `o04` vẫn cắt vào sớm ~1,8 giây, dính câu vô tuyến không liên quan (`"ten at 19"`) trước khi vào `"1201"` lúc 01:24 và không có trong phụ đề. | Dời mốc `in` của `o04` muộn hơn ~1,6–1,8 giây (khoảng `747.2` thay vì `745.6`) để vào thẳng `"1201"`. |
| 01:32–01:41 | nhẹ | (Lượt 1 – còn, cảnh đã đổi s129) Vẫn lặp y nguyên toàn bộ 10 giây hoạt họa sa bàn chuỗi 4 người của 01:12–01:21 ngay sau `o04` (lặp cả lỗi mép cắt ở Bales/Duke và đứng yên ~8 giây từ 01:33–01:41), đồng thời câu „Von Houston zum Mond“ vẫn không có điểm kết về phía Mặt Trăng. | Thay bằng tư liệu MOCR/Houston thật hoặc biến thể sa bàn mới nối tiếp tín hiệu từ chuỗi 4 người (Houston) ra Mặt Trăng, không phát lại nguyên bản `s126`. |
| 01:52–01:56 | nhẹ | (Lượt 1 – còn) Nhạc nền chạy đều qua câu chuyển ngoặt cuối chương („Aber jetzt hat Neil Armstrong ein ganz anderes Problem.“), không hạ hoặc ngắt nhẹ để tạo khoảng lặng trước cú rẽ sang chương 6. | Hạ nhẹ hoặc ngắt ngắn nhạc 0,5–1 giây trước câu chuyển ngoặt cuối chương. |

### 3. Chấm điểm theo thang 100 (`docs/qc-checklist.md`)
- **Hình khớp lời, đúng lúc**: **17/25** (tư liệu thật ~74%, đạt sàn E005; còn đơn điệu 56 s đầu, khớp yếu ở đoạn bộ nhớ 01:07–01:11 và lặp sa bàn thiếu điểm kết Mặt Trăng ở 01:32–01:41).
- **Âm thanh**: **17/20** (giọng rõ, nhạc không lấn giọng và tắt sạch khi vào `o04`; trừ điểm do `o04` dính `"ten at 19"` ở đầu và nhạc không hạ nhẹ ở câu ngoặt cuối chương).
- **Chữ trên hình**: **13/15** (tên chương `Same Type` đúng luật, logo R hiện liên tục rõ nét từ 00:00 đến 01:57, không nhãn AI/credit/Symbolbild; nhãn 4 người ở `s126`/`s129` đã đọc rõ hoàn toàn; còn lỗi sót ngoặc kép trong phụ đề `o04`).
- **Chuyển động, điểm cắt, không rác tư liệu**: **7/15** (không rác tư liệu hay cảnh dưới 1 s; trừ điểm do lặp nguyên 10 s sa bàn `s129 = s126`, lặp đoạn 00:09–00:11, nhảy độ cao ngược chiều, 3 cảnh đồ họa đứng yên 7–8 s và mép cắt Bales/Duke chưa sạch).
- **Đúng thời đại, đúng vật**: **15/15** (tư liệu 16mm Apollo 11 và ảnh nhân sự đúng năm 1969, không sai vật hay sai thời đại).
- **Giọng đọc đúng**: **10/10** (đọc chuẩn, trôi chảy, đúng mọi con số và toàn bộ tên riêng đã duyệt trong `lexicon_ok.md`, không nuốt hay lặp chữ).

**Tổng điểm: 79/100** (tăng 6 điểm so với lượt 1 nhờ khắc phục triệt để lỗi che nhãn tên ở `s126`–`s129` và gỡ khung đen quanh Garman).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 79; LỖI NẶNG: 0
