# QC chương ch01 „Der Haltepunkt“ (E012), bản nháp 01:35.0

**Giới hạn của lượt chấm này:** tôi chấm hình qua 48 ô khung hình (mỗi 2 s một ô) và chấm tiếng qua bản Whisper cùng số đo âm lượng.

- Tôi không nghe được âm sắc giọng, độ to tương đối nhạc/giọng/SFX, hay nhạc có tắt dưới tiếng gốc không. Các mục đó ghi "không nghe được" và không trừ điểm.
- Cảnh ngắn hơn 2 s có thể lọt giữa hai ô.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:34–00:38 (s157, Suni Williams áo xanh navy) | **nặng** | **LỖI NẶNG v5.9:** chữ „6. Juni 2024“ và đường kẻ thanh chương nằm đè lên áo của Suni Williams ở góc dưới trái (ô 00:35, 00:37). Chủ thể tràn xuống tận mép đáy. Lỗi đã chuyển từ ảnh ghép sang, vẫn còn nguyên. | Dời và phóng lại khung (anchor lên trên, scale khoảng 1,15) để phần thân nằm trên vạch thanh chương, chừa khoảng 60–80 px nền trống ở đáy. Nếu không được thì đổi sang ảnh Williams có nền trống phía dưới. |
| ~00:56–00:58 (Starliner tiếp cận, viền Trái Đất phía trên) | **nặng** | **LỖI NẶNG v5.9:** khoang tàu nằm sát đáy khung (khoảng 40 px), đường kẻ thanh chương cắt ngang phần dưới của tàu (ô 00:57). Cùng dạng lỗi với s157. | Đẩy khung xuống hoặc trượt máy lên để tàu cách đáy ít nhất 180 px. Có thể lấy đoạn khác của cùng clip, lúc tàu ở giữa khung. |
| 00:06–00:22 (MCC và camera ghép nối xanh lục) | **nặng** | Logo NASA TV „NASA · LIVE“ của phim nguồn nằm đúng góc phải trên, chồng lên logo R của kênh suốt khoảng 16 s (ô 00:07–00:21). Ở ô 00:07 và 00:09 chữ R gần như hòa vào logo NASA. Đây vừa là watermark của bên khác, vừa là chữ tư liệu nằm dưới logo. | Phóng cắt khoảng 110–115% với anchor dưới trái để đẩy logo NASA ra khỏi khung, hoặc dùng bản feed sạch không có bug (ví dụ bản NASA PD của cùng lúc ghép nối). |
| 00:49–00:52 (trang báo cáo điều tra) | nhẹ | Hai dải tối dọc mép trái và phải còn sót. Dòng tiêu đề „…Crewed Flight Test – Investigation Report“ bị cắt ở mép trên (ô 00:51). Trang đang dùng là trang chữ ký, ít nói hơn trang bìa. | Dùng trang bìa của báo cáo, phóng đầy khung, bỏ dải tối. Nếu giữ trang này thì để tiêu đề nằm trọn trong khung. |
| ~01:04–01:06 (phòng cổ điển, màn hình có hai phi hành gia) | nhẹ | Lời nói „Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten“ nhưng hình là một buổi nối sóng trong phòng nghi lễ. Tôi không nhận ra đây là sự kiện nào, và hình không gợi được "tin báo". | Đổi sang cảnh họp báo hoặc tư liệu truyền thông mùa hè 2024 (phòng họp báo JSC/KSC). Nếu giữ thì khai `stand_in`. |
| ~01:06–01:08 (người đeo đèn đầu, cười) | nhẹ | Tôi không nhận ra người này (tóc bạc, đeo kính, không chắc là Wilmore). Ảnh cười tươi nằm dưới câu „im All zurückgelassen“ nên sắc thái lệch. Lời không gọi tên ai, nên chưa thành lỗi nặng. | Thay bằng ảnh Wilmore hoặc Williams trên ISS với sắc thái trung tính. Nếu giữ thì xác minh danh tính trong ảnh ghép. |
| 01:10–01:16 (phòng điều khiển dưới đất) | nhẹ | Lời nói „Aus einem Lautsprecher **an Bord** dringt … ein Geräusch“ nhưng hình là phòng điều khiển dưới đất. | Đổi sang cảnh trong cabin Starliner hoặc ISS (loa, bảng âm thanh). Cũng có thể dời cảnh phòng điều khiển sớm hơn và chèn cảnh cabin đúng từ „Lautsprecher“. |
| 01:16–01:26 so với 00:44–00:48 | nhẹ | Cùng cảnh Starliner chụp thẳng mũi trên nền đen xuất hiện lại (có vẻ cùng clip nguồn). Đoạn 01:16–01:22 gần như chỉ là nền đen với một chấm tàu nhỏ, khoảng 6 s, nên chùng nhịp dưới hai câu hỏi lớn. | Ở 01:16–01:22 dùng đoạn khác (cận cảnh khoang dịch vụ với các „Doghouses“ cho câu „vier Kästen“, hoặc cận tàu tiếp cận). Nếu giữ clip thì cắt ngắn và phóng vào tàu. |

## Theo từng mục

**1. Hình khớp lời**

Các mốc chính khớp lời:

| Mốc | Lời | Hình |
|---|---|---|
| 00:07 | „Testimpulse“ | phòng điều khiển MCC |
| 00:17–00:22 | „dockt … an“ | camera ghép nối |
| 00:31 | „Pilotin Suni Williams“ | Williams, đúng nhịp |
| 00:41 | „Kapsel von SpaceX“ | Wilmore mặc đồ SpaceX sau khi đáp biển |
| 00:47–00:49 | „offizieller Bericht“ | trang báo cáo |
| 00:53 | „Wilmore erzählt später“ | họp báo Crew-9 |
| 00:59 | „Flugregel ausgesetzt“ | phòng bay Starliner |

Lệch nhẹ ở 01:05–01:16 (xem bảng).

3 câu hỏi bắt buộc cho ảnh tĩnh:

- **Williams (00:31, 00:35):** đúng người theo nhận diện của tôi. Thời điểm ổn, vì lời là câu giới thiệu chung. Sắc thái ổn.
- **Ảnh 00:27 và 01:27 (Starliner đã ghép):** đúng vật, đúng trạng thái đã ghép nối.

**2. Âm thanh**

- -14,5 LUFS, đỉnh thật -1,8 dBTP, LRA 3,1 LU. Số đo nằm trong ngưỡng.
- Whisper chép rõ toàn bộ lời đọc, không có dấu hiệu bị nhạc che. Tuy vậy tôi không nghe được mức nhạc so với giọng, không nghe được nhạc có tắt dưới o01 không, cũng không nghe được SFX.
- o01 (khoảng 00:26–00:31) không có dòng Whisper, có lẽ vì tiếng gốc là tiếng Anh mà Whisper bị ép tiếng Đức. Khoảng này không có đoạn lặng nên có tiếng, nhưng tôi không xác nhận được độ rõ.
- Phụ đề khớp `oton.yaml`: 2 dòng, không ngoặc kép, dòng tên „Butch Wilmore · 6. Juni 2024“ ở lần trích đầu tiên, đúng luật.

**3. Chữ trên hình**

- Tên chương „Der Haltepunkt“: không có chữ KAPITEL hay số chương, nền tối nên đọc rõ.
- Thanh chương „6. Juni 2024 ——— 200 m vor ISS“ đúng hai mốc, mảnh, hiện từ 00:03.
- Không có chú thích hay thẻ thông tin nào, đúng với kế hoạch.
- Không có nhãn Symbolbild, không có chữ báo AI.
- Hai lỗi nặng thanh chương đè chủ thể ở 00:35 và 00:57.
- Đây không phải chương mở tập, nên luật HeroCard và lần chuyển cảnh đầu 5,0–6,5 s không áp dụng.

**4. Chuyển động và điểm cắt**

- Không thấy khung đen, nhiễu băng hay cảnh dưới 1 s trong các ô.
- Cảnh camera ghép nối 00:10–00:22 dài khoảng 12 s, ở sát ngưỡng chùng, nhưng có zoom nên chấp nhận được.
- Cảnh lóa tím 00:23–00:25 nhòe trong khoảng 4 s nhưng vẫn nhận ra tàu.
- Logo R có mặt ở mọi ô, nhưng bị bug NASA đè ở 00:06–00:22.
- Không thấy SVG hay đồ họa phẳng. Nền tên chương là ảnh hoặc mô hình Starliner.

**5. Thời đại và vật**

- Không thấy vật sai thời đại.
- Các ảnh chụp sau sự kiện (về nhà, họp báo) đều nằm dưới câu kể về sau, nên hợp lệ.

**6. Giọng**

- Đối chiếu Whisper với kịch bản: đủ mọi câu, không thiếu, không thừa, không lặp.
- Các tên Houston, Wilmore, Suni Williams, Starliner, SpaceX, NASA, Boeing không bị lệch chữ.
- Có một quãng nghỉ khoảng 0,6 s ở „wegmusste, | wurde“ (01:02.2–01:02.8). Quãng này nằm đúng dấu phẩy, nên chấp nhận.
- Âm sắc giọng: không nghe được.

**Tỉ lệ tư liệu thật** (ước theo ô khung hình): hơn 90% là video hoặc ảnh thật đúng sự kiện. Mức này vượt sàn riêng của tập.

## Điểm

| Mục | Điểm |
|---|---|
| Hình khớp lời | 20/25 |
| Âm thanh | 20/20 (không trừ phần không nghe được) |
| Chữ trên hình | 7/15 |
| Chuyển động, điểm cắt, rác tư liệu | 9/15 |
| Thời đại, vật | 14/15 |
| Giọng đọc | 10/10 |
| **Tổng** | **80** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 80; LỖI NẶNG: 3
