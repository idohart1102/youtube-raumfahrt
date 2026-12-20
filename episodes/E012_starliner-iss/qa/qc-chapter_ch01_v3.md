# QC chương ch01 „Der Haltepunkt“ (E012), bản nháp 01:35.0

**Phạm vi xem/nghe:** Tôi chấm hình theo 6 trang khung hình, mỗi 2 giây một ô. Cảnh ngắn hơn 2 giây có thể lọt giữa hai ô, nên độ dài từng cảnh không đo được chính xác. Tiếng chấm theo bản Whisper và số đo âm lượng.

**Không nghe được:**
- Chất giọng và âm sắc.
- Mức nhạc so với giọng, nhạc có tắt dưới tiếng gốc không.
- SFX.

Các mục trên tôi không đoán và không trừ điểm.

## Tóm tắt
- **Lời:** Whisper khớp kịch bản ch01 từng câu, không thiếu, không thừa, không sai chữ. Các tên Houston, Wilmore, Suni Williams, Starliner, SpaceX, NASA, Boeing đều ra đúng chữ.
- **Âm lượng:** -14,5 LUFS, đỉnh thật -1,8 dBTP, LRA 3,1 LU, đều trong chuẩn.
- **Chữ cố định:**
  - Tên chương chỉ ghi „Der Haltepunkt“, đặt trên nền thấy rõ chủ thể. Đạt.
  - Thanh chương „6. Juni 2024 ——— 200 m vor ISS“ đúng kế hoạch, mảnh, không kiểu slide. Đạt.
  - Logo R thấy ở mọi ô.
- **Vấn đề chính:**
  - Nhiều cảnh dùng ảnh trước phóng (Atlas V trên bệ) hoặc ảnh sai sự kiện, đặt dưới lời kể về pha tiếp cận ISS.
  - Hai mốc chữ của thanh chương đè lên người hoặc vỏ tàu ở 6 cảnh.
  - Gần như toàn bộ cảnh đã chuyển từ vòng ảnh ghép vẫn còn lỗi y như GPT đã ghi.
- **Luật hook:** Luật lần chuyển cảnh đầu 5,0–6,5 s và HeroCard ≤ 7,0 s áp cho chương mở tập (ch00). Ch01 vào sau tên chương nên không áp. Chương này không có thẻ thông tin hay chú thích hình, đúng với kế hoạch.
- **Tỉ lệ tư liệu thật (ước):** khoảng 90%. Phần lớn là ảnh hoặc video NASA thật; chỉ cảnh mở 0:00–0:05 có thể là ảnh dựng. Vượt sàn riêng 75%.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 0:05–0:14 (s241–s243) | **nặng** | Lời nói Houston gửi xung thử tới các động cơ đã tắt, rồi „Vier der fünf springen wieder an“. Hình là Atlas V/Starliner đứng trên bệ phóng và tháp phục vụ (ô 0:09, 0:11, 0:13). Đây là pha trước phóng, sai giai đoạn, và người xem dễ hiểu „động cơ“ là động cơ tên lửa phóng. Lời ở đây là câu then chốt của chương. | Thay bằng video tiếp cận ISS ngày 6/6/2024 (camera ISS nhìn Starliner) hoặc ảnh phòng điều khiển JSC/Boeing đúng pha tiếp cận. Nếu dùng sa bàn: PNG 3D cụm doghouse, chú thích neo ở vùng trống, phân biệt 4 động cơ chạy lại và 1 động cơ tắt. |
| 0:07 | **nặng** | LỖI NẶNG v5.9: cận cảnh vỏ Starliner (ô cửa có cờ Mỹ) phủ kín khung, nên hai mốc chữ của thanh chương nằm thẳng trên vỏ tàu. Hình cũng không liên quan tới „Testimpulse“. | Bỏ cảnh này. Nếu muốn giữ thì phóng, cắt khung sao cho dải đáy khoảng 120 px là nền trống. |
| 0:15 (s158) | **nặng** | LỖI NẶNG v5.9: mốc chữ „200 m vor ISS“ đè lên áo vest đen của người phụ nữ bên phải. Đây là ảnh khách thăm phòng điều khiển, mọi người tươi cười, một người cầm điện thoại. Lời đang nói „das letzte bleibt bis zum Ende des Fluges aus“, nên sắc thái ngược. Tôi không nhận ra chắc chắn những người trong ảnh. | Thay bằng cảnh kỹ sư theo dõi màn hình thông số trong pha tiếp cận, bố cục để đáy khung trống. |
| 0:23–0:25 | **nặng** | LỖI NẶNG v5.9: mốc chữ „200 m vor ISS“ đè lên áo xanh đen của Suni Williams (ảnh hai người ở cửa nối). | Đẩy ảnh lên khoảng 80–100 px hoặc phóng, cắt để hai mốc chữ rơi vào nền trắng hay vách khoang trống. |
| 0:26–0:31 (o01) | nhẹ | Phụ đề và tên „Butch Wilmore · 6. Juni 2024“ đúng. Nhưng ô 0:27 là Suni Williams tóc bay trong một mô-đun ISS, có vẻ là ảnh khác ngày. Hình này không khớp khai báo `speaker_absent` „Außenkamera zeigt Andocken“, và người xem dễ tưởng người nói là Suni. Hộp phụ đề sát chân nhân vật. Riêng ô 0:29 (Starliner đã nối ISS) thì đúng. | Cho cả khối o01 nằm trên cảnh Starliner nối ISS như ô 0:29, bỏ ảnh Suni. |
| 0:31–0:33 (s017) | **nặng** | LỖI NẶNG v5.9: mốc chữ „200 m vor ISS“ đè lên quần xanh rêu của phi hành gia bên phải. Lời vừa giới thiệu „Pilotin Suni Williams“, nhưng trong ảnh nhóm làm thí nghiệm tôi không nhận ra chắc Suni. | Dùng ảnh Suni nhận diện rõ trong ngày nối trạm 6/6/2024, bố cục đáy trống. |
| 0:39 | nhẹ | Người đàn ông áo polo xanh ở bàn thí nghiệm ISS, không nhận ra người. Cảnh xen ngắn (chưa tới 4 s, giữa hai ô) dưới câu „mehr als neun Monate“. | Bỏ, hoặc thay bằng ảnh Wilmore nhận diện rõ trên ISS trong năm 2024–2025. |
| 0:41–0:43 (s162) | **nặng** | Lời: „heim fliegen sie in einer Kapsel von SpaceX“. Hình là Dragon mở mũi đang tiếp cận ISS (năm 2024), không phải chuyến về. Cảnh sai thời điểm và chưa khai `stand_in`. | Dùng Freedom rời trạm hoặc đáp biển ngày 18/3/2025. Nếu không có thì khai `stand_in` và giữ lời ở dạng chung. |
| 0:47–0:51 (s164) | **nặng** | Câu cài #1 „knapp zwei Jahre danach ein offizieller Bericht“ rơi vào ảnh Atlas V cạnh nhà lắp ráp (ô 0:47) và bàn họp báo Starliner năm 2024 (ô 0:49–0:51). Đây là sai sự kiện, ở câu then chốt. | Thay bằng trang bìa hoặc trang báo cáo PIT ngày 19/2/2026 (tài liệu thật, máy trượt chậm). Bàn họp báo năm 2024 thì bỏ. |
| 0:53–0:55 | — | Họp báo Crew-9 có Wilmore, đúng câu „Wilmore erzählt später“. Hình vào trễ khoảng 3 s so với lời (lời bắt đầu ở 0:49,3). | Dời điểm vào cảnh Crew-9 về khoảng 0:49,5. |
| 0:59–1:04 (s244) | **nặng** | Lời: „wurde eine Flugregel ausgesetzt“, tức quyết định khi tàu ở cạnh ISS. Hình là Atlas V trên bệ cùng dãy máy phát, cảnh trước phóng, sai giai đoạn. | Dùng ảnh phòng điều khiển trong pha tiếp cận, hoặc trích trang báo cáo gốc ghi việc miễn áp dụng quy tắc bay. |
| 1:05 | nhẹ | Lời: „Schlagzeilen weltweit … gestrandete Astronauten“. Hình là một căn phòng đang gọi video lên ISS, không thể hiện tin tức hay dư luận. | Thay bằng tư liệu không logo đài (ví dụ phòng họp báo NASA đông phóng viên trong năm 2024). |
| 1:07 (s212) | **nặng** | LỖI NẶNG v5.9: mốc chữ „200 m vor ISS“ đè lên tay áo bay của Suni Williams. Ảnh trước phóng, hai người tươi cười, nằm dưới câu „im All zurückgelassen“, nên sai thời điểm và sai sắc thái. | Dùng ảnh hai người trên ISS trong giai đoạn kéo dài nhiệm vụ năm 2024, đáy khung trống. |
| 1:11–1:16 (s022) | **nặng** | Lời: „Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch“. Hình là lễ đón tổ bay rung chuông ở cửa nối ngày 6/6/2024. Người xem dễ hiểu tiếng chuông là „tiếng lạ“, sai sự kiện và sai thời điểm (sự cố loa là 31/8/2024). | Dùng cảnh Starliner đang nối trạm (yên tĩnh) hoặc dạng sóng của bản thu Space-to-Ground ngày 31/8 (PNG hay tư liệu, không SVG). Có thể chỉ cần hình Starliner nối trạm nhìn từ ngoài. |
| 1:23–1:25 (s224/s159) | **nặng** | LỖI NẶNG v5.9: cả hai mốc chữ của thanh chương nằm trên vỏ Starliner (cận cảnh doghouse). | Phóng, cắt hoặc đẩy khung để mép vỏ cách đáy ≥ 120 px, nền mây hoặc vũ trụ ở dải đáy. |
| 1:27–1:33 (s025) | **nặng** | Câu kết chương „vier Kästen am Servicemodul“ (1:28,4–1:30) rơi vào ảnh khoang chở người ở nhà máy năm 2023. Cảnh doghouse ở 1:23–1:25, đúng thứ câu kết cần, lại đặt quá sớm (dưới câu hỏi „Warum versagen…“). Phần „Vertrag, der zehn Jahre älter ist“ cũng không có tài liệu hợp đồng. | Dời cảnh doghouse (đã sửa khung) sang khoảng 1:28,4–1:30,5. Dưới „Vertrag“ dùng trang hợp đồng hoặc thông cáo CCtCap 2014 (tài liệu thật). Dưới câu hỏi 1:17–1:23 giữ Starliner tiếp cận. |
| 0:35–0:37, 0:45, 0:57, 1:17–1:21 | nhẹ | Starliner nhìn chính diện trên nền đen xuất hiện 4–5 lần. Có vẻ là cùng một đoạn tiếp cận được dùng lại, gây cảm giác lặp. | Đổi bớt 2 lần sang góc khác của cùng ngày (camera ngoài ISS, cửa sổ Cupola, hình từ Starliner). |
| 0:09–0:13, 0:47, 0:59–1:03 | nhẹ | Ảnh Atlas trên bệ dùng 3 cụm trong một chương 95 s về pha tiếp cận. Cả 3 cụm lặp chủ đề và lệch giai đoạn (đã tính nặng ở từng hàng trên). | Sửa theo các hàng trên. |
| 0:00–0:05 | nhẹ | Lời nói „In Houston suchen die Flugleiter…“, hình là Starliner trên quỹ đạo, chưa có Houston. Trên nền tên chương thì chấp nhận được. | Tùy chọn: chuyển sang cảnh phòng điều khiển ở khoảng 0:03. |
| 0:17–0:21 | nhẹ | Ảnh downlink từ ISS có mảng vỡ nén ở mép phải (cấu trúc trạm bị răng cưa, nhòe khối). | Phóng nhẹ để cắt mép phải, hoặc lấy bản gốc chất lượng cao hơn. |
| Toàn chương | — | Tiếng gốc o01 (khoảng 0:26–0:31) không có trong Whisper, chuyện bình thường với tiếng Anh khi ép tiếng Đức. Phụ đề hiện đúng chỗ. Tôi không xác nhận được nhạc có tắt dưới o01 và trước câu hỏi lớn ở 1:17 không, vì không nghe được. Khoảng lặng 1:33,6–1:34,8 ở cuối chương hợp lý trước tên chương sau. Độ dài từng cảnh không đo được từ ô 2 s (cảnh ở 0:07, 0:15, 0:39 có thể dưới 2 s); đề nghị đối chiếu `frame_check`. | Kiểm lại cảnh dưới 1 s bằng `frame_check`. |

## Điểm theo thang „Chương“

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 8/25 |
| Âm thanh (chấm theo Whisper và số đo; phần không nghe được không trừ) | 18/20 |
| Chữ trên hình (6 cảnh chữ đè chủ thể theo v5.9) | 3/15 |
| Chuyển động, điểm cắt, rác tư liệu | 11/15 |
| Đúng thời đại, đúng vật | 8/15 |
| Giọng đọc đúng | 10/10 |
| **Tổng** | **58/100** |

Lỗi nặng: 12. Gồm 6 lỗi chữ đè chủ thể v5.9 (0:07, 0:15, 0:23, 0:31, 1:07, 1:23) và 6 lỗi hình sai sự kiện hoặc sai giai đoạn ở câu then chốt (0:05, 0:41, 0:47, 0:59, 1:11, 1:27).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 58; LỖI NẶNG: 12
