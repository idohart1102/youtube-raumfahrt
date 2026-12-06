Báo cáo kiểm tra nháp chương **ch05 – Same Type** (tập E005, thời lượng 117,7 giây) dựa trên xem trực tiếp [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch05_20261207-050144/video.mp4) và nghe trực tiếp [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch05_20261207-050144/audio.mp3).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:56 | nhẹ | 56 giây liền chỉ cắt qua lại cùng một góc quay cửa sổ 16mm DAC của Eagle, gây đơn điệu và khớp lời yếu ở đoạn giải thích chu kỳ máy tính (00:09–00:22) và đoạn Duke/Houston cho lệnh „Go für die Landung“ (00:37–00:47). | Chèn thêm tư liệu phòng điều khiển Houston (MOCR) hoặc đồ họa ngắn cho đoạn chu kỳ 1 s → 1,5 s (00:09–00:22) và đoạn Duke ra lệnh Go (00:37–00:47); giữ tỉ lệ tư liệu thật ≥ 50% theo sàn tập E005. |
| 00:09–00:11 | nhẹ | Lặp chính xác đoạn tư liệu hố thiên thạch dạng rãnh dài vừa chiếu 5 giây trước ở 00:03–00:04. | Đổi đoạn 00:09–00:18 sang trích đoạn khác của cuộn phim hạ cánh hoặc tư liệu MOCR/máy tính để không lặp hình. |
| 00:53–00:56 | nhẹ | Nhảy độ cao ngược chiều: 00:48–00:52 đang ở độ cao thấp thấy rõ hố lớn, sang 00:53–00:56 nhảy ngược lên khung mờ ở độ cao lớn hơn (lặp lại lỗi tương tự ở 01:42–01:46 → 01:47–01:51). | Sắp xếp lại các đoạn phim DAC theo trình tự hạ dần độ cao (xa → gần), tránh cắt ngược độ cao. |
| 00:57–01:06 | nhẹ | Cảnh tờ giấy danh sách mã (`1201 GO`, `1202 GO`) đứng yên gần như hoàn toàn suốt ~7 giây (00:59–01:06) trên tờ giấy trống chỉ có 2 dòng chữ đánh máy (lời kịch bản mô tả danh sách viết tay của Garman). | Thêm chuyển động máy nhẹ (pan/zoom chậm), bổ sung bố cục danh sách nhiều dòng mờ hơn/nét viết tay cho tự nhiên hơn, hoặc rút ngắn bớt thời lượng tĩnh. |
| 01:07–01:11 | nhẹ | Lời đang giải thích tràn vùng nhớ máy tính („Ein anderer Bereich im Speicher ist voll…“), hình lại cắt về mặt trăng qua cửa sổ Eagle, khớp lời yếu. | Giữ mạch minh họa/tư liệu liên quan bộ nhớ/MOCR thay vì cắt về cửa sổ mặt trăng. |
| 01:12–01:21 | nhẹ | Sa bàn chuỗi 4 người (Garman → Bales → Kranz → Duke) có **hai lỗi nặng về hiển thị**: (1) toàn bộ 4 nhãn tên bị lớp ảnh cắt nền đè che gần như không đọc được (chỉ ló mảnh chữ `J...` sau người 1, `KRAN` bị cắt ngang bụng người 3, người 2 và 4 bị che kín), đường nối xanh cũng chạy phía sau ảnh; (2) mép cắt lỗi nặng: người 1 còn nguyên khung nền chữ nhật tối chưa tách sạch, người 2 bị bệt đen toàn bộ vùng mắt/kính và viền trắng răng cưa, người 4 (Duke) bị cắt ngang bụng lơ lửng giữa khung. *(Ghi chú thêm: nên kiểm tra lại đúng thứ tự ảnh Garman ở vị trí 1 và Bales ở vị trí 2 khi sửa nhãn).* | Đưa ảnh cắt nền xuống lớp dưới (`role: "bg"`) và đặt tên 4 người cùng đường nối nằm rõ bên dưới/phía trên hẳn khung ảnh (không đè lên người); tách nền lại sạch sẽ cho cả 4 ảnh (`check_cutout.py --soften`), thay ảnh gốc rõ hơn cho người 2 (tránh bệt mắt), bo/đặt chân ảnh đồng bộ để không cụt lơ lửng giữa màn hình. |
| 01:22–01:31 | nhẹ | Phụ đề tiếng gốc `o04` bị sót dấu ngoặc kép gãy đôi ở dòng 1: `1201.“ – „Roger. 1201-Alarm. Wir sind Go.` (vi phạm luật phụ đề không ngoặc kép do máy chỉ cắt ngoặc đầu/cuối chuỗi). | Xóa toàn bộ dấu ngoặc kép trong chuỗi phụ đề `o04` (sửa thành `1201. – Roger. 1201-Alarm. Wir sind Go.`). |
| 01:22–01:23,8 | nhẹ | Đoạn tiếng gốc `o04` cắt vào sớm ~1,8 giây, dính câu thoại vô tuyến không liên quan (`"down at 19"` / `"ten and 19"`) trước khi vào `"1201"` lúc 01:24 và không có trong phụ đề. | Dời mốc `in` của `o04` muộn hơn ~1,6 giây (khoảng `747.2` thay vì `745.6`) để vào thẳng `"1201"`. |
| 01:32–01:41 | nhẹ | Lặp y nguyên toàn bộ 10 giây hoạt họa sa bàn chuỗi 4 người của 01:12–01:21 ngay sau `o04` (lặp cả toàn bộ lỗi che chữ và lỗi mép cắt), đồng thời câu kết „Von Houston zum Mond“ không có điểm kết về phía Mặt Trăng. | Thay bằng tư liệu MOCR/Houston thật hoặc biến thể sa bàn mới nối tiếp tín hiệu từ chuỗi 4 người sang Mặt Trăng (không phát lại nguyên xi cảnh 01:12–01:21). |
| 01:52–01:56 | nhẹ | Nhạc nền chạy đều qua câu chuyển ngoặt cuối chương („Aber jetzt hat Neil Armstrong ein ganz anderes Problem.“), không hạ/ngắt nhẹ để tạo khoảng lặng trước cú rẽ sang chương 6 (tương tự ở 00:51 khi báo mã 1201). | Hạ nhẹ hoặc ngắt ngắn nhạc 0,5–1 giây trước câu chuyển ngoặt để tăng nhịp căng thẳng. |

### Điểm đạt tốt
- **Giọng đọc (10/10)**: Đọc rõ, tự nhiên, không nuốt/lặp chữ, không vỡ tiếng. Toàn bộ tên riêng (`Garmans`, `Aldrin`, `Duke`, `Eagle`, `Zwölfhunderteins`, `Same type`, `Bales`, `Houston`, `Zwölfhundertzwei`, `Neil Armstrong`) đúng cách đọc đã duyệt trong `qa/lexicon_ok.md`; số và mốc thời gian tiếng Đức chuẩn.
- **Âm thanh nền & O-TON**: Nhạc dưới giọng, không lấn lời; nhạc tắt sạch hoàn toàn trong suốt `o04` (01:22–01:31) rồi vào lại mượt; SFX tiết chế; tiếng gốc `o04` nghe rõ; tên người nói `Aldrin, Armstrong, Duke · 1969` đọc được trên cỡ điện thoại.
- **Tuân thủ luật cứng hình**: Tên chương `Same Type` (00:00–00:03) không có chữ „KAPITEL“ hay số chương, dễ đọc; logo chữ R có mặt liên tục từ 00:00 đến 01:57; không nhãn AI, không „Symbolbild“, không chữ nguồn/credit, không viền đen 4:3, không rác VHS, không cảnh dưới 1 giây; tỉ lệ tư liệu thật ~75% (vượt sàn 50%–60% của E005).

### Chấm điểm (theo `docs/qc-checklist.md` – Chương)
| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 16 / 25 | 56 giây đầu chỉ dùng góc cửa sổ DAC, khớp lời yếu ở đoạn máy tính/Houston; lặp nguyên cảnh sa bàn ở 01:32–01:41 |
| Âm thanh | 18 / 20 | Tốt, nhạc tắt đúng lúc `o04`; trừ nhẹ do `o04` vào sớm 1,8 s và nhạc chưa ngắt nhẹ trước cú rẽ |
| Chữ trên hình | 7 / 15 | 4 nhãn tên trên sa bàn bị ảnh che gần như không đọc được (xuất hiện 2 lần, tổng 20 s); phụ đề `o04` lỗi ngoặc kép gãy `1201.“ – „Roger.` |
| Chuyển động, điểm cắt, không rác tư liệu | 8 / 15 | Mép cắt 4 người sa bàn lỗi rõ (bệt mắt, còn khung nền tối, cụt ngang bụng); lặp clip 00:03–00:04 ở 00:09–00:11; lặp nguyên cảnh sa bàn; nhảy ngược độ cao |
| Đúng thời đại, đúng vật | 14 / 15 | Tư liệu Apollo 11 đúng thời đại; cần rà chắc thứ tự ảnh Garman/Bales khi sửa nhãn sa bàn |
| Giọng đọc đúng | 10 / 10 | Đạt chuẩn hoàn toàn |
| **Tổng** | **73 / 100** | Cần 1 vòng sửa các lỗi hiển thị rõ trên sa bàn, phụ đề `o04` và lặp hình |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 73; LỖI NẶNG: 0
