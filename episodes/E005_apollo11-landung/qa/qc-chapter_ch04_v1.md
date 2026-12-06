### Báo cáo kiểm nháp chương `ch04` ("Zwölfhundertzwei") — Tập E005

Đã xem trực tiếp toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch04_20261207-050144/video.mp4) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch04_20261207-050144/audio.mp3) (thời lượng: 128,8 giây / 02:08).

---

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:03 | Nhẹ | Tờ giấy minh họa danh sách của Garman dùng chữ đánh máy đều tăm tắp (`1201 GO`, `1202 GO`) trên nền chữ nhật phẳng, hơi lệch với chi tiết "viết tay" (*mit der Hand*) đã kể ở cuối chương trước. | Thay chữ kiểu viết tay tự nhiên hơn (hoặc thêm kết cấu ghi chú tay/bìa nhựa mỏng) để khớp lời kể. |
| 00:09–00:19 | Nhẹ | Hình khớp lời yếu: lời đang giải thích dung lượng bộ nhớ máy tính trên tàu (2.000 từ, ~4 KB, so với ảnh điện thoại) nhưng hình lại chiếu phim cửa sổ LM nhìn bề mặt Mặt Trăng. | Chèn cảnh phần cứng máy tính AGC, bảng điều khiển/bộ nhớ lõi từ hoặc minh họa trực quan dung lượng 4 KB thay cho một phần đoạn cửa sổ Mặt Trăng. |
| 00:13–00:14, 00:19–00:20, 00:24–00:25 | Nhẹ | 3 lần nhảy hình (jump cut) liên tiếp giữa các cảnh kề nhau dùng cùng một góc quay phim 16mm cửa sổ LM nhìn xuống Mặt Trăng (kéo dài 27 giây liền từ 00:09 đến 00:35 chỉ 1 góc máy), gây khó chịu mắt. | Xen kẽ cảnh khác (DSKY, phòng điều khiển Houston, phần cứng AGC) giữa các đoạn phim 16mm cửa sổ LM để phá jump cut. |
| 00:40–00:45 | Nhẹ | Sa bàn bộ nhớ lõi từ: đường viền khung xanh mảnh vẽ đè lên nền chi tiết đồng/nâu dày đặc có độ tương phản thấp, khó nhìn rõ phép ẩn dụ "các ngăn trên bàn làm việc" ở cỡ điện thoại. | Tăng độ tương phản/tô nền mờ nhẹ cho các ô ngăn đang đầy dần để dễ đọc trên màn hình nhỏ. |
| 00:46–00:53 | Nhẹ | (1) Ngắt mạch hình-lời: đúng câu cao trào phép ẩn dụ *"ist der Tisch voll. Dann meldet der Computer Zwölfhundertzwei: kein Fach mehr frei"* lại cắt khỏi sa bàn bộ nhớ về phim cửa sổ Mặt Trăng. (2) Đoạn 00:46–00:47 lặp lại ~1–2 giây cuối của đoạn 00:34–00:35 (cùng hố đen nhỏ trôi ở góc trên trái). | Giữ sa bàn bộ nhớ (đánh dấu đầy/báo `1202`) đến hết 00:53; nếu dùng lại phim cửa sổ thì cắt bỏ đoạn đầu trùng 00:34–00:35. |
| 01:09–01:13 | Nhẹ | Thẻ chữ `WICHTIGES ZUERST` đặt trên nền lưới đen tĩnh 5 giây ngay lúc lời giới thiệu nhóm phần mềm MIT và Margaret Hamilton: vừa lệch ý sang câu trước (*"legt nur die wichtigen Aufgaben wieder hin"*), vừa thiếu hình nhân vật/địa điểm lịch sử tương ứng, gây chùng nhịp. | Thay bằng ảnh tư liệu NASA phạm vi công cộng của Margaret Hamilton / nhóm phần mềm MIT (có chuyển động camera chậm); nếu giữ chữ `WICHTIGES ZUERST`, dời lên giai đoạn 01:02–01:08 đúng lúc nói ý ưu tiên. |
| 01:14–01:25 | Nhẹ | Sa bàn 4 người chuỗi chỉ huy có nhiều lỗi trình bày: (1) Ảnh tách nền thiếu đồng bộ, mép cắt thô — người thứ 2 từ trái sang bị cháy tương phản nặng khiến mặt trắng bệch và hai mắt thành hai hốc đen kịt gần như không nhận diện được, sót mảng trắng ở mép áo; người thứ 1 sót mảnh sáng dưới tay trái; người thứ 3 (Kranz) và 4 (Duke) bị cắt cụt ngang thân lơ lửng trên nền đen. (2) Không có nhãn tên/vai trò dưới từng người nên người xem khó phân biệt ai là Garman, ai là Bales. (3) Đường nối xanh chạy hết cả 4 người ngay từ 01:14–01:17 (trong khi lời chỉ nói Garman → Bales), sau đó **đứng yên hoàn toàn ~8 giây** (01:18–01:25). | Làm lại ảnh cutout người thứ 2 từ nguồn rõ nét, làm mềm mép (`check_cutout.py --soften`), thêm lớp phủ đồng bộ màu/sáng (`unify`), đóng khung hoặc xử lý phần chân/thân dưới gọn hơn; thêm tên ngắn gọn cho từng người; chỉ cho đường nối chạy đúng bước Garman → Bales và giữ chuyển động camera nhẹ để không đứng hình. |
| 01:30–01:31 | Nhẹ | Jump cut giữa 2 đoạn phim cùng góc cửa sổ LM (chuyển đột ngột từ bề mặt tối sang bề mặt lóa trắng). | Chọn 1 đoạn phim liên tục hoặc xen 1 cảnh phòng điều khiển/bảng dữ liệu Houston khớp câu *"Die übrigen Daten sehen gut aus"*. |
| 01:34–01:39 | Nhẹ | Lặp lại y hệt clip sa bàn 4 người (cùng lỗi cutout/cháy mắt người thứ 2, thiếu tên và đường nối chạy lại từ đầu qua cả 4 người dù lời lúc này chỉ nói 3 bước Bales → Kranz → Duke). | Đồng bộ lại theo bản sa bàn đã sửa ở trên; chỉ chạy hiệu ứng nối từ Bales → Kranz → Duke khớp từng câu đọc. |
| 01:48–01:49, 01:54–01:55, 01:58–01:59, 02:03–02:04 | Nhẹ | 4 lần jump cut liên tiếp giữa các cảnh kề nhau đều dùng cùng một góc quay phim 16mm cửa sổ LM. Riêng 02:04–02:08 lời nhắc đến việc Aldrin gọi một hiển thị trên màn hình (*Display*), nhưng hình vẫn nhảy sang phim cửa sổ Mặt Trăng. | Xen cảnh DSKY/màn hình hiển thị vào đoạn 02:04–02:08 để khớp lời và ngắt chuỗi jump cut; gộp hoặc dùng đoạn liền mạch hơn quanh O-TON o03 (01:44–02:03). |

---

### 2. Tổng hợp các điểm đã đạt tốt
- **Giọng đọc (Konrad)**: Rõ ràng, tự nhiên, không vấp/lặp/nuốt chữ; phát âm tất cả tên riêng (`Garman`, `Bales`, `Kranz`, `Duke`, `Aldrin`, `MIT`, `Margaret Hamilton`, `Houston`, `Zwölfhundertzwei`) và số liệu (`2000`, `4 Kilobyte`, `27 Sekunden`) chính xác, khớp hoàn toàn `qa/lexicon_ok.md`.
- **Âm thanh & tiếng gốc**: Nhạc nền nằm êm dưới giọng, không lấn giọng; nhạc **tắt hẳn** trước và trong cả hai đoạn tiếng gốc `o02` (01:40–01:43) và `o03` (01:55–01:58); tiếng gốc sạch, rõ, SFX tiết chế.
- **Phụ đề, tên chương & logo R**:
  - Tên chương `Zwölfhundertzwei` (00:00–00:02) đúng luật (không "KAPITEL"/số chương), rõ ràng.
  - Phụ đề `o02` (`Charlie Duke · 1969`) và `o03` (`Buzz Aldrin · 1969`) tối đa 2 dòng, không ngoặc kép, khớp lời gốc và `oton.yaml`, dòng tên + năm đọc rõ trên điện thoại (`o03` đã khai `speaker_absent` hợp lệ).
  - Không có nhãn AI, không nhãn `Symbolbild`, không chữ nguồn/credit.
  - Logo R có mặt liên tục suốt từ 00:00 đến 02:08, không bị chữ đè.
- **Đúng thời đại/vật & tỉ lệ tư liệu thật**: Tư liệu sử dụng đúng thời đại Apollo 11 và đúng thiết bị; tỉ lệ tư liệu thật ước khoảng ~64% (~82 s / 128,8 s), đạt sàn riêng Sếp duyệt cho tập E005 (≥ 60% cả tập, ≥ 50% mỗi đoạn). Không có cảnh dưới 1 giây hay rác băng VHS/viền 4:3.

---

### 3. Bảng chấm điểm (thang 100)

| Mục | Điểm đạt | Tối đa | Ghi chú ngắn |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 16 | 25 | Lệch/yếu ở 00:09–00:19 (4 KB), 00:46–00:53 (báo 1202), 01:09–01:13 (MIT/Hamilton), 01:14–01:25 (chuỗi chỉ huy), 02:04–02:08 (Display). |
| Âm thanh | 19 | 20 | Rất sạch; nhạc dưới giọng, tắt dứt khoát khi có tiếng gốc o02/o03; SFX tiết chế. |
| Chữ trên hình | 11 | 15 | Tên chương và phụ đề o02/o03 chuẩn; trừ do thẻ `WICHTIGES ZUERST` lệch câu, sa bàn 4 người thiếu tên/vai trò, tờ giấy 00:00 in máy. |
| Chuyển động, điểm cắt, không rác | 7 | 15 | 8 lần jump cut cùng góc cửa sổ LM (+ lặp ~1 s ở 00:46); đứng hình 8 s (01:18–01:25); cutout 4 người thô/cháy mắt đen/cụt thân. |
| Đúng thời đại, đúng vật | 14 | 15 | Tư liệu đúng Apollo 11, đạt sàn tư liệu riêng E005; trừ nhẹ do ảnh cutout người thứ 2 bị cháy biến dạng khuôn mặt. |
| Giọng đọc đúng | 10 | 10 | Chuẩn xác, mượt mà, khớp 100% `qa/lexicon_ok.md`. |
| **Tổng cộng** | **77** | **100** | **0 lỗi nặng**, nhiều lỗi nhẹ tập trung ở hình dựng (sa bàn 4 người & chuỗi jump cut) cần sửa trước khi chốt chương. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 77; LỖI NẶNG: 0
