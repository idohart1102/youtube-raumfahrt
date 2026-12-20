Em đã đọc hết 8 tờ khung (0–95 s) và bản chép lời. Em chỉ có tờ khung, bản chép và số đo nên không nghe được trực tiếp chất giọng, mức nhạc so với giọng, nhạc có tắt dưới o01 không, và SFX. Các phần đó em ghi rõ là không kiểm được, không đoán.

**Lượt chấm lại có phạm vi: E012 ch01 „Der Haltepunkt“, sau lượt 5**

## 1. Các lỗi của lượt trước

| Lỗi cũ | Tình trạng |
|---|---|
| 0:12–0:22 (s013), nặng: mốc „200 m vor ISS“ đè phần cứng ISS, hình không cho thấy lúc ghép nối | **Đã hết.** Cảnh s251 và s013 mới là camera ghép nối nhìn vào vòng cửa ghép, tiến dần lại. Góc dưới phải giờ là nền tối, mốc „200 m vor ISS“ không còn đè vật. Lời „dockt … an“ (17,0 s) khớp lần đổi cảnh s013 (17,3 s). |
| 0:56–0:59, nặng: Starliner nhỏ sát đáy, thanh chương chạy ngang tàu | **Đã hết.** Cảnh s257 mới là Wilmore trong buồng lái Starliner, trước bảng điều khiển. Hình hợp với câu „nur noch ein einziger weiterer Fehler vom Verlust der Steuerung“. Ở cỡ tờ khung, thanh chương không chạm chủ thể. |
| 0:06–0:16, nhẹ: logo phát sóng „NASA LIVE“ và dải „Mission Control Center“ | **Còn ở 0:06–0:11** (s249). Đoạn 0:12–0:16 đã hết. |
| 0:00–0:05, nhẹ: phòng điều khiển vào muộn | **Còn.** Câu thứ hai bắt đầu ở 5,4 s, cảnh phòng điều khiển mới vào ở 6,2 s. |
| 0:00–0:05, nhẹ (cần kiểm): sa bàn có thể thiếu 4 doghouse | **Còn, vẫn cần kiểm.** Ở cỡ tờ khung em vẫn không thấy rõ 4 hộp nhô ra ở mô-đun dịch vụ. |
| 0:45–0:47 và 0:78–0:82, nhẹ: dùng lại cùng đoạn Starliner tiếp cận | **Còn.** Gần như cùng cú máy ở 45–47 s và 78–82 s; 83–87 s là cùng hướng nhìn nhưng tàu to hơn. |
| 0:65–0:66, nhẹ: phòng có đèn chùm cho câu „Schlagzeilen weltweit“ | **Còn.** |
| 0:67–0:68, nhẹ: Wilmore cười tươi dưới chữ „zurückgelassen“ | **Còn.** |
| 0:71–0:77, nhẹ: cảnh phòng điều khiển chung chung cho câu „Lautsprecher an Bord“ | **Còn.** |
| 0:23–0:26, nhẹ: Starliner lóe tím, cháy sáng (s253, cảnh kề) | **Còn.** |
| 0:35–0:38, nhẹ: Starliner cháy sáng | **Còn.** |
| 0:48–0:51, nhẹ: trang báo cáo bị cắt mất đầu tiêu đề, còn dải đen dọc | **Còn.** |
| 0:27, nhẹ (cần kiểm): hộp phụ đề o01 sát mép dưới tàu | **Còn, vẫn cần kiểm.** Ở tờ khung, khoảng hở chừng 20 px theo cỡ 720p. Mép trái hộp nằm sát khối cơ cấu ghép nối. |

## 2. Bảng lỗi hiện tại

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0:06–0:11 (s249) | nhẹ | Tư liệu còn logo „NASA LIVE“ của bản phát sóng ở góc phải trên, logo R nằm chồng lên nó. Mép trên còn dải „Mission Control Center“. | Phóng cắt khoảng 112–115% với `anchor` xuống dưới để bỏ logo phát sóng và dải trên. Không cắt được thì đổi sang bản không logo. |
| 0:12–0:22 (s251 + s013, mới) | nhẹ | Hai cảnh kề nhau gần trùng hình: cùng vòng cửa ghép, cùng góc, chỉ to hơn. Cả 11 s ám xanh lá, lóe nắng nặng. Ở 0:12–0:16 khó nhận ra vật. | Ở s251 thay bằng góc ngoài (ISS nhìn Starliner đang giữ vị trí) để có hai cú máy khác nhau. Hoặc gộp thành một cảnh có máy đẩy liên tục. Hạ phơi sáng và chỉnh bớt ám xanh. |
| 0:17–0:22 (s013, mới) | nhẹ (cần kiểm) | Cung dưới trái của vòng cửa ghép nằm gần nhãn „6. Juni 2024“ và đường kẻ của thanh chương. Ở cỡ tờ khung không chắc là có chạm hay không. | Soi khung 720p. Nếu chạm thì `anchor` lên khoảng 30 px hoặc phóng lấy tâm cao hơn. |
| 0:00–0:05 | nhẹ | Câu „Sie schicken kurze Testimpulse…“ bắt đầu ở 5,4 s, cảnh phòng điều khiển vào ở 6,2 s. | Cắt sang phòng điều khiển khoảng 0:04,5–0:05,3, hoặc chấp nhận vì đây là nền tên chương. |
| 0:00–0:05 | nhẹ (cần kiểm) | Sa bàn Starliner: chưa thấy rõ 4 doghouse ở mô-đun dịch vụ, mà đây là chi tiết „vier Kästen“ của tập. | Người soi ảnh ghép so asset với ảnh tham chiếu NASA. Nếu thiếu thì làm lại PNG 3D có đủ 4 doghouse. |
| 0:23–0:26 (s253) | nhẹ | Starliner lóe tím, cháy sáng gần nhòe, kéo khoảng 4 s. | Rút còn khoảng 2 s hoặc đổi sang lát rõ hơn. |
| 0:27–0:30 | nhẹ (cần kiểm) | Hộp phụ đề o01 rất sát đáy vỏ tàu và cơ cấu ghép nối. | Soi khung 720p. Nếu chạm thì đẩy ảnh lên khoảng 20 px hoặc thu ảnh nền về 95%. |
| 0:35–0:38 | nhẹ | Starliner cháy sáng, viền màu. | Hạ phơi sáng hoặc đổi lát. |
| 0:45–0:47 và 0:78–0:82 | nhẹ | Dùng lại cùng đoạn Starliner tiếp cận nhìn thẳng mặt. | Thay 0:45–0:47 bằng hình khác, ví dụ ISS nhìn Starliner từ xa hoặc trang báo cáo có máy đẩy. |
| 0:48–0:51 | nhẹ | Trang chữ ký báo cáo bị cắt mất đầu tiêu đề, hai bên còn dải đen dọc. | `anchor` xuống để thấy trọn dòng tiêu đề, phóng bỏ dải đen, thêm máy đẩy nhẹ. |
| 0:65–0:66 | nhẹ | Câu „Schlagzeilen weltweit … gestrandete Astronauten“ chạy trên cảnh phòng có đèn chùm. Em không nhận ra người và sự kiện. | Thay bằng tư liệu tin tức năm 2024, hoặc ghi rõ nguồn cảnh này trong kế hoạch. |
| 0:67–0:68 | nhẹ | Wilmore đội đèn đầu cười tươi dưới chữ „im All zurückgelassen“, sắc thái ngược nhau. | Giữ nếu là chủ ý gỡ huyền thoại, hoặc đổi ảnh có sắc thái trung tính. |
| 0:71–0:77 | nhẹ | Câu „Aus einem Lautsprecher an Bord…“ chạy trên cảnh rộng phòng điều khiển, hình chung chung. | Thay bằng cảnh bên trong Starliner hoặc ISS (khu loa, bảng liên lạc), hoặc rút còn khoảng 3 s. |

Ngoài các cảnh đã đổi, em không thấy lỗi mới nào, nên không có dòng nhẹ-hoãn.

## 3. Các phần khác

- **Lỗi nặng mới:** không có.
  - Không thấy sai thời đại, sai vật hay sai người.
  - Không có cảnh vẽ bằng SVG: sa bàn là PNG 3D.
  - Không có chữ đè chủ thể rõ ràng, không có nhãn Symbolbild hay nhãn báo AI.
  - Logo R thấy ở mọi khung. Riêng 0:06–0:11 nó chồng lên logo phát sóng (đã ghi ở bảng trên).
- **Thanh dòng thời gian:** „6. Juni 2024 ——— 200 m vor ISS“ khớp với danh sách. Thanh mảnh, chạy suốt chương. Ở cảnh mới không còn đè vật.
- **Giọng:** bản chép khớp từng chữ với kịch bản đoạn ch01. Không thấy lặp chữ hay nuốt chữ. Các tên Houston, Wilmore, Suni Williams, Starliner, NASA, Boeing, SpaceX đều nằm trong danh sách đã duyệt.
- **Âm thanh:**
  - Số đo: −14,5 LUFS, LRA 3,1 LU, đỉnh thật −1,8 dBFS, đều ổn. Đoạn im 1:33,6–1:34,8 là cuối chương, hợp lý.
  - Đoạn o01 (khoảng 0:26–0:31) Whisper không chép ra chữ, nên em không xác nhận được tiếng gốc có rõ không và nhạc đã tắt chưa. Phụ đề o01 đúng chữ, đúng người nói, đúng ngày.
- **Điểm theo thang 100:**

| Mục | Điểm |
|---|---|
| Hình khớp lời | 20/25 |
| Âm thanh (phần kiểm được) | 17/20 |
| Chữ trên hình | 13/15 |
| Chuyển động, điểm cắt | 11/15 |
| Đúng thời đại, đúng vật | 14/15 |
| Giọng đọc | 10/10 |
| **Tổng** | **85** |

KẾT LUẬN: ĐẠT; ĐIỂM: 85; LỖI NẶNG: 0
