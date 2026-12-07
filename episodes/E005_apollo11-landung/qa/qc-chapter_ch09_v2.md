### 1. Rà soát lỗi lượt trước (lượt 1) và các cảnh đã đổi / cảnh kề

- **Lỗi lượt trước đã hết** (không đưa vào bảng lỗi):
  - `01:02–01:11`: Thẻ chữ toàn màn hình `TONBAND IM NEBENRAUM` chép lại lời đọc và đứng yên 10 giây — **đã hết** (đã gỡ thẻ chữ lặp lời khi đổi cảnh `s277`).
- **Lỗi lượt trước vẫn còn** (giữ mức `nhẹ`, đưa vào bảng lỗi bên dưới):
  - `00:12–00:16`: Bố cục ảnh chân dung Jack Garman đặt lệch góc dưới phải, trống >60% nền lưới tối và cắt cụt cánh tay.
  - `00:17–00:21`: Cắt quay lại cú máy tàu Eagle bay trên quỹ đạo giữa câu trích của Bales về Garman.
  - `00:36–00:41`: Đổi sang tư liệu phòng máy tính mặt đất trễ ~5 giây so với lời („Am Boden wusste man…“).
  - `00:37–00:41`: Thiếu hoàn toàn Logo R ở góc phải trên suốt 5 giây dù nền góc phải trên đen tuyền (00:36 vẫn hiện rõ, 00:42 hiện lại).
  - `00:45–00:54`: Hai cảnh quỹ đạo Mặt Trăng và tàu CSM Columbia hơi chung chung so với lời về trách nhiệm của Bales và chuỗi truyền lệnh ở Houston; 00:46 còn 1 khung dính hạt bụi phim đen nhỏ phía trên bên trái.
- **Cảnh đã đổi và cảnh kề**:
  - `s232` (`00:55.0–01:00.0`, cảnh kề): Chân trời Mặt Trăng, chuyển động mượt, khớp đoạn giả định hủy hạ cánh, có Logo R — **Đạt**.
  - `s277` (`01:00.0–01:12.2`, đã đổi): Đã bỏ thẻ chép lời `TONBAND IM NEBENRAUM`, nhưng phát sinh 2 lỗi nhẹ mới (đồ họa nét viền lọc cạnh/máy vẽ khó nhận diện chủ thể kéo dài 12,2 giây + cắt sớm 2 giây; nét đồ họa trắng lấn sát vùng Logo R ở `01:00–01:02`).
  - `s255` (`01:12.2–01:15.6`, cảnh kề): 3 kỹ sư NASA đeo tai nghe trong phòng điều khiển Houston, đúng thời đại, khớp lời, có Logo R — **Đạt**.
- **Lỗi nặng mới toàn chương**: Không có (0 lỗi nặng).
- **Lỗi nhẹ-hoãn mới ở cảnh không đổi**: Không có.
- **Âm thanh và giọng đọc**: Nhạc nền êm, nằm gọn dưới giọng đọc Konrad, không lấn giọng, không SFX quá tay (chương không có tiếng gốc). Mọi tên riêng (Steve Bales, Jack Garman, Richard Koos, Lynn Dunseith) đọc chuẩn và nhất quán theo `qa/lexicon_ok.md`, không vấp hay nuốt chữ.

---

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:12–00:16 | nhẹ | *(Còn từ lượt 1)* Bố cục ảnh chân dung đen trắng của Jack Garman bị lệch: ảnh hộp đứng nhỏ đặt lơ lửng ở góc dưới bên phải, để trống hơn 60% khung nền lưới tối; mép trái của khung ảnh cắt cụt ngang cánh tay chủ thể giữa không trung. | Phóng ảnh phủ kín khung với chuyển động Ken Burns nhẹ, hoặc cắt nền sạch / đặt cân đối trong khung hình. |
| 00:17–00:21 | nhẹ | *(Còn từ lượt 1)* Cắt quay lại đúng cú máy tàu Eagle bay trên quỹ đạo (vừa dùng ở 00:00–00:11) ngay sau 5 giây xen ảnh Garman, trong khi lời vẫn đang ở giữa câu trích của Bales về Garman trong phòng điều khiển. | Thay đoạn 00:17–00:21 bằng tư liệu phòng điều khiển Houston hoặc giữ mạch hình về nhân sự/console cho hết câu trích trước khi sang dòng thời gian ở 00:22. |
| 00:36–00:41 | nhẹ | *(Còn từ lượt 1)* Đổi hình trễ so với lời: từ 00:36 lời chuyển sang chuyện ở mặt đất („Am Boden wusste man, was der Alarm bedeutet“), nhưng hình giữ góc nhìn cửa sổ tàu Eagle tới hết 00:41 mới cắt sang phòng máy tính UNIVAC (00:42). | Dời điểm cắt sang tư liệu phòng máy tính / phòng điều khiển mặt đất sớm hơn về khoảng 00:36–00:37. |
| 00:37–00:41 | nhẹ | *(Còn từ lượt 1)* Thiếu hoàn toàn Logo R ở góc phải trên suốt 5 giây liên tiếp trên nền trời đen tuyền (độ tương phản tối đa; 00:36 ngay trước đó và 00:42 ngay sau đó logo đều hiện rất rõ). | Xóa cache cũ và render lại đoạn 00:37–00:41 với `LogoBug` bật đầy đủ (hoặc thay cảnh theo mục 00:36–00:41 và bảo đảm có `LogoBug`). |
| 00:45–00:54 | nhẹ | *(Còn từ lượt 1)* Hai cảnh quỹ đạo Mặt Trăng và tàu CSM Columbia hơi chung chung so với lời về trách nhiệm của Bales và chuỗi truyền lệnh ở Houston; ở 00:46 có 1 khung dính hạt bụi phim đen nhỏ phía trên bên trái. | Thay ít nhất một cảnh trong đoạn 00:45–00:54 bằng tư liệu phòng điều khiển / console (nếu còn nguồn chưa dùng) và cắt tránh khung bụi phim ở 00:46. |
| 01:00–01:11 | nhẹ | *(Cảnh đổi `s277`)* Hình thay thế là đồ họa nét viền lọc cạnh (edge-trace) màu trắng trên nền lưới tối rất khó nhận diện chủ thể (lộ nét đồ họa máy theo `review-brief.md` mục 7, không ra rõ máy băng từ hay phòng phụ), kéo dài 12,2 giây với chuyển động rất chậm (chỉ thêm dòng chữ `LYNN DUNSEITH` trôi giữa phía trên ở 01:07–01:11 khi trên hình không có chân dung nhân vật) nên nhịp vẫn hơi chùng; điểm cắt sang cảnh này lúc 01:00 sớm 2 giây, rơi vào giữa câu trước („Niemand weiß es.“) trong khi câu về phòng phụ („Im Nebenraum…“) bắt đầu ở 01:02. | Dời điểm cắt về 01:02 cho khớp câu „Im Nebenraum…“; thay đồ họa lọc viền bằng ảnh/tư liệu thật máy băng từ hoặc phòng phụ Houston (hoặc sa bàn dùng asset PNG rõ ràng theo luật B.5) và tách nhịp ở khoảng 01:06 khi nhắc Lynn Dunseith. |
| 01:00–01:02 | nhẹ | *(Cảnh đổi `s277`)* Đường nét đồ họa trắng ở góc phải trên lấn sát ngay cạnh chữ R của Logo R (tạo cảm giác như chữ `R0` ở khung 01:00–01:01 trước khi trôi ra mép phải), vi phạm quy định không để đồ họa/chữ nằm dưới hoặc chạm vùng Logo R. | Thu nhỏ/dịch vùng đồ họa tránh góc phải trên (vùng an toàn của `LogoBug`) hoặc thay cảnh theo gợi ý trên. |

---

### 3. Bảng điểm (thang 100 — `docs/qc-checklist.md` mục Chương)

| Mục | Điểm đạt | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 17 / 25 | Khớp tốt ở đầu và cuối chương; trừ điểm các đoạn 00:17–00:21, 00:36–00:41, 00:45–00:54 và `s277` đổi sớm 2 giây / hình khó nhận diện |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 / 20 | Nhạc nền cân bằng tốt, không lấn giọng, chuyển mượt (không có tiếng gốc) |
| Chữ trên hình | 12 / 15 | Tên chương `Der Nebenraum` và dòng thời gian 00:22–00:26 chuẩn luật, đã gỡ thẻ chép lời; trừ điểm nét đồ họa chạm vùng Logo R (01:00–01:02) và nhãn `LYNN DUNSEITH` đặt trên nền đồ họa không có người |
| Chuyển động, điểm cắt, không rác tư liệu | 8 / 15 | Mượt, không cảnh <1 giây, không khung đen; trừ điểm thiếu Logo R 5 giây (00:37–00:41), ảnh Garman lệch/cắt tay (00:12–00:16), bụi phim (00:46) và `s277` 12,2 giây hơi chùng |
| Đúng thời đại, đúng vật | 13 / 15 | Toàn bộ tư liệu đúng Apollo 1969, không sai vật; trừ nhẹ do hình lọc viền `s277` khó nhận ra chủ thể |
| Giọng đọc đúng | 10 / 10 | Rõ, tự nhiên, phát âm tên riêng đúng theo `qa/lexicon_ok.md` |
| **Tổng** | **80 / 100** | |

KẾT LUẬN: ĐẠT; ĐIỂM: 80; LỖI NẶNG: 0
