Thưa Sếp, đây là báo cáo qc-chapter cho E012 ch01 „Der Haltepunkt“ (video dài 95 s). Chương có 2 lỗi nặng nên **không đạt**, cả hai đều do thanh dòng thời gian chạm vào tàu hoặc phần cứng.

**Phạm vi đã kiểm:** em đọc hết 8 tờ khung hình (mỗi ô 1 giây) và toàn bộ bản chép lời của Whisper, rồi đối chiếu với đoạn ch01 của kịch bản. Em không phát được video hay tiếng, nên có mấy phần **không kiểm được bằng tờ khung hoặc bản chép**:
- Nhạc có lấn giọng không, nhạc có tắt dưới o01 không, mức SFX.
- Âm sắc của giọng đọc.
- Cảnh hay lóe ngắn hơn 1 s.

**Phần đạt:**
- **Lời đọc:** khớp kịch bản từng câu, không nghe thấy chỗ đọc sai tên, số hay năm.
- **Tên chương:** chỉ ghi tên, không có „KAPITEL“ hay số chương.
- **Thanh chương:** hai mốc đúng danh sách („6. Juni 2024 → 200 m vor ISS“), thanh mảnh, không giống slide.
- **Phụ đề o01:** đúng người nói, có tên và ngày ở khối đầu, không ngoặc kép.
- **Logo R:** thấy ở mọi khung.
- **Nhãn cấm:** không có nhãn Symbolbild, chữ báo AI hay chữ nguồn.
- **Tư liệu thật:** em ước khoảng 85–90%, trên sàn riêng 75%.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0:12–0:22 (s013) | **nặng** | LỖI NẶNG v5.9: mốc «200 m vor ISS» của thanh chương vẫn đè lên vòng phần cứng ISS ở góc dưới phải; chữ „200“ bị cắt vào cấu trúc. Khung 0:17–0:22 là cảnh camera ghép nối nhìn vào cửa ghép, chưa cho thấy rõ lúc ghép nối mà câu „dockt … an“ đang kể. Lỗi chuyển từ ảnh ghép sang vẫn còn nguyên. | Phóng hoặc dời khung (`anchor` lên trên, sang trái) để góc dưới phải là nền tối trống. Hoặc thay bằng đoạn NASA quay lúc ghép nối thật ngày 6/6/2024, góc nhìn để chừa khoảng trống dưới cả hai mốc của thanh. |
| 0:56–0:59 | **nặng** | LỖI NẶNG v5.9: Starliner nhỏ, nằm sát đáy khung (khoảng góc dưới trái). Đường kẻ của thanh chương chạy ngang phần dưới con tàu, nghĩa là đồ họa chạm vào chủ thể. | Đẩy khung lên trên (`anchor` y hoặc phóng 115–120% lấy tâm cao hơn) để tàu cách đáy ít nhất 180 px. Hoặc chọn lát khác của cùng đoạn tiếp cận, lúc tàu nằm giữa khung. |
| 0:06–0:16 | nhẹ | Tư liệu còn logo „NASA · LIVE“ của bản phát sóng ở góc phải trên, logo R nằm chồng lên nó; ở 0:06–0:11 còn dải đồ họa „Mission Control Center“ của bản phát sóng ở mép trên. Đây là logo của bên khác nằm dưới logo kênh. | Phóng cắt khoảng 110–115% hoặc `anchor` xuống dưới để bỏ logo phát sóng và dải trên. Không cắt được thì đổi sang bản không có logo. |
| 0:00–0:05 | nhẹ | Câu „In Houston suchen die Flugleiter…“ chạy trên nền sa bàn Starliner có tên chương; hình phòng điều khiển 5:6 s mới vào, trong khi câu sau bắt đầu ở 5,4 s. | Cắt sớm sang phòng điều khiển khoảng 0:03,5, ngay sau khi tên chương mờ đi, hoặc chấp nhận vì đây là nền tên chương. |
| 0:00–0:05 | nhẹ (cần kiểm) | Mô hình 3D Starliner trong sa bàn: phần dưới khoang là khối trắng tròn, ở cỡ tờ khung em **không thấy 4 hộp „doghouse“** của mô-đun dịch vụ. Đó là chi tiết then chốt của tập („vier Kästen“). Em chưa đủ độ phân giải để khẳng định là sai, nên chưa tính là lỗi nặng. | Người soi ảnh ghép so lại asset với ảnh tham chiếu của NASA. Nếu thiếu doghouse thì làm lại PNG 3D có đủ mô-đun dịch vụ và 4 doghouse. |
| 0:45–0:47 và 0:78–0:82 | nhẹ | Cùng một đoạn Starliner tiếp cận nhìn thẳng mặt (tàu nhỏ trên nền đen, cùng hướng tàu) dùng hai lần trong chương. 0:83–0:87 cũng gần như cùng cú máy, chỉ to hơn. | Ở 0:45–0:47 thay bằng hình khác, ví dụ một đoạn trong báo cáo hoặc ISS nhìn Starliner từ xa, để lời „Was in diesen Minuten…“ dẫn sang tờ báo cáo. |
| 0:65–0:66 | nhẹ | Câu „Schlagzeilen weltweit … gestrandete Astronauten“ chạy trên cảnh một phòng có đèn chùm, một người mặc vest ngồi bàn, màn hình chiếu hai phi hành gia. Em không nhận ra người và sự kiện, nên không chắc hình hợp với ý „tin báo khắp thế giới“. | Thay bằng tư liệu về tin tức hoặc truyền thông năm 2024, hoặc ghi rõ nguồn cảnh này trong kế hoạch. |
| 0:67–0:68 | nhẹ | Ảnh Wilmore đội đèn đầu cười tươi ngay dưới chữ „im All zurückgelassen“, sắc thái ngược nhau. Có thể là chủ ý gỡ huyền thoại, nhưng chương này chưa gỡ. | Giữ nếu chủ ý, hoặc đổi ảnh có sắc thái trung tính. |
| 0:71–0:77 | nhẹ | Câu „Aus einem Lautsprecher an Bord dringt … ein Geräusch“ chạy trên cảnh rộng phòng điều khiển, hình chung chung. | Thay bằng cảnh trong Starliner hoặc ISS (khu loa, bảng liên lạc), hoặc cắt ngắn còn khoảng 3 s rồi chuyển sớm sang cảnh tiếp cận. |
| 0:23–0:26 | nhẹ | Cảnh Starliner bị lóe tím và cháy sáng nặng, gần nhòe. Khoảng 3–4 s, chạm trần 4 s cho cảnh nhòe. | Rút còn khoảng 2 s hoặc thay bằng lát rõ hơn của cùng đoạn. |
| 0:35–0:38 | nhẹ | Starliner cháy sáng, viền màu xanh/tím quanh tàu. | Hạ phơi sáng hoặc chỉnh màu, hoặc đổi lát. |
| 0:48–0:51 | nhẹ | Trang chữ ký báo cáo bị cắt mất phần đầu tiêu đề, hai bên còn dải đen dọc. | Phóng hoặc `anchor` để thấy trọn dòng tiêu đề và bỏ dải đen, thêm chuyển động máy nhẹ. |
| 0:27 | nhẹ (cần kiểm) | Hộp phụ đề o01 nằm sát mép dưới con tàu; ở cỡ tờ khung không rõ có chạm hay không. | Soi khung 720p. Nếu chạm thì đẩy ảnh lên khoảng 20 px hoặc thu nhỏ ảnh nền. |
| 0:26–0:31 (o01) | không kiểm được | Không biết nhạc có tắt dưới tiếng gốc không, cũng không biết tiếng gốc có rõ không. Whisper không chép đoạn tiếng Anh này. | Kiểm bằng tai hoặc đo dải tần ở 0:26–0:31. |

## Ghi chú
- **Âm thanh:** chỉ có số đo tổng. Độ to −14,5 LUFS, LRA 3,1 LU, đỉnh thật −1,8 dBFS là hợp lý. Đoạn im 1:33,6–1:34,8 là đuôi chương. Em không chấm được tỉ lệ nhạc so với giọng.
- **Hình khớp lời, ổn ở các câu then chốt:**
  - Tờ báo cáo (0:48) đúng lúc nói „offizieller Bericht“.
  - Buổi họp báo Crew-9 có Wilmore (0:52) đúng câu „Wilmore erzählt später“.
  - Suni Williams (0:32) đúng câu giới thiệu.
  - Mô-đun dịch vụ nhìn rõ (0:88–0:94) đúng câu „vier Kästen am Servicemodul“.
- **Chú thích, thẻ thông tin:** không có, đúng với danh sách.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 21/25 |
| Âm thanh (chỉ chấm được qua số đo) | 17/20 |
| Chữ trên hình (2 lỗi nặng v5.9) | 8/15 |
| Chuyển động, điểm cắt, rác tư liệu | 10/15 |
| Thời đại, vật | 13/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **78/100** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 2
