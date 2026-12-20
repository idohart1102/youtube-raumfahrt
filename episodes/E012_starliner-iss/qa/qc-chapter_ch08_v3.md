# QC chương ch08 „Neun Monate“ (E012), vai qc-chapter

**Phạm vi và giới hạn:** Tôi chấm hình trên 7 trang khung hình, mỗi 2 s một ô, 00:01 → 02:01. Phần tiếng chấm trên bản Whisper và số đo âm lượng.

Những gì tôi **không nghe được** nên không đoán và không trừ điểm:
- chất giọng, âm sắc;
- mức nhạc so với giọng;
- nhạc có tắt dưới o08 không;
- SFX.

Cảnh ngắn hơn 2 s có thể lọt giữa hai ô.

## Bảng lỗi

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:03 → hết chương (thanh dòng thời gian) | nhẹ (cần đối chiếu `facts.md`) | Mốc trái ghi „Okt. 2024“, nhưng câu đầu chương kể sự kiện tháng 9/2024: Williams nhận quyền chỉ huy và Crew-9 phóng (28.9.2024). Mốc đầu thanh sớm hơn cái chương kể. Nếu `facts.md` ghi ngày nhận chỉ huy là tháng 9 thì nâng lên **nặng**. | Đổi mốc trái thành „Sept. 2024“ (hoặc đúng ngày nhận chỉ huy trong `facts.md`). |
| 00:24–00:28 | nhẹ | Cảnh mặc đồ EVA trong airlock nằm dưới câu „…rund 900 Stunden Forschung“, sớm hơn câu EVA. Wilmore (áo đen) **không mặc đồ**, chỉ giúp hai người khác. Đây là chuyến EVA khác, nên mâu thuẫn với câu kế tiếp „Williams und Wilmore steigen gemeinsam aus“. | Thay bằng cảnh chuẩn bị US-EVA 92 (Williams + Wilmore) đặt đúng ở 00:28.8. Nếu không có thì bỏ cảnh này, kéo dài cảnh cây trồng 00:20–00:24 thêm 4 s. |
| 00:34–00:44 | nhẹ | Ảnh EVA (cần trục Canadarm2) đứng gần như y hệt qua 5 ô: không thấy chuyển động camera trong ~10 s. Không nhận ra người trong bộ đồ, không chắc là Williams dưới câu kỷ lục 62 giờ. | Thêm đẩy/trượt máy chậm (nếu không, cảnh này không tính tư liệu thật). Xác nhận ảnh là US-EVA 92 có Williams. Nếu không phải thì cắt còn ≤ 6 s và nối cảnh helmet cam. |
| 00:44–00:52 | nhẹ | Câu then chốt góc DACH „im europäischen Labor Columbus … DLR-Kontrollzentrum in Oberpfaffenhofen“ nằm trên cận cảnh tay làm việc trong một rack ống. Không nhận ra đây là Columbus. Không có hình Col-CC Oberpfaffenhofen. | Đổi sang tư liệu thật có dấu hiệu Columbus (logo ESA, rack Columbus) có Williams/Wilmore. Hoặc chèn 3–4 s cảnh phòng điều khiển Col-CC (DLR/ESA) ngay ở chữ „Oberpfaffenhofen“ (~00:50). |
| 00:52–01:02 | nhẹ | Hai người trong module (nam áo xám, nữ tóc xoăn): không nhận ra người. Họ nằm dưới câu „Europas Astronauten erreichen die Station…“ và „Solange Boeing keine Menschen fliegt…“. Người nữ có vẻ không phải Williams. | Xác minh danh tính. Dưới câu „Europas Astronauten“, ưu tiên tư liệu phi hành gia ESA trên Crew Dragon (Gerst/Maurer, đã có trong lexicon). |
| 01:02–01:08 | nhẹ | Hình Starliner trên bệ phóng xuất hiện **trễ ~3 s**. Nó nằm dưới „…laufen alle diese Plätze über Crew Dragon. Für Alexander Gerst, Matthias Maurer…“: lời nói Crew Dragon mà hình là Starliner. Câu „Solange Boeing keine Menschen fliegt“ (00:57.9–01:00.5) lại nằm trên cảnh trong trạm. | Dời cảnh Starliner lên đầu mốc 00:57.9. Từ ~01:01 chuyển sang Crew Dragon hoặc phi hành gia ESA (Maurer Crew-3, Gerst). |
| 01:09–01:33 | nhẹ | Đoạn RẼ: câu cài-trước → trả-sau (Wilmore trả lời CNN về „gestrandet“) nằm trên ~24 s B-roll làm thí nghiệm chung chung (cận găng tay, lọ mẫu, đĩa kim loại). Có Wilmore ở 01:09, nhưng không có gì gợi buổi phỏng vấn. Đoạn này chùng. | Đặt ở 01:09–01:16 một cảnh Wilmore/Williams nói qua đường truyền xuống mặt đất (downlink tháng 2/2025, tư liệu NASA). Cắt bớt cảnh lọ mẫu/đĩa 01:15–01:28 còn ~6 s. Giữ cảnh Williams bay qua cửa (01:28–01:33) cho câu „…was an Bord passiert“, sắc thái đúng. |
| 01:38–01:44 | nhẹ | Cảnh tháo neo của Freedom là hình Crew Dragon (render/ảnh tách nền, **không phải SVG**, mũi mở đúng trạng thái tháo neo). Nhưng nó kẹt ở góc trên trái, chiếm < 15% khung, còn ~85% là nền đen trơn (không phải lưới `#05080f`). Trông như lớp bị đặt sai vị trí, sai tỉ lệ. Đây là ~6 s không tính tư liệu thật. | Thay bằng tư liệu thật NASA: Freedom tháo neo ngày 18.3.2025 (có trên NASA TV). Nếu giữ minh họa thì đặt Dragon giữa khung, cỡ ≥ 40% bề ngang, trên nền lưới `#05080f`, có trượt máy. |
| 01:51–01:55 | nhẹ | Câu kết chương „…und Delfine ziehen ihre Kreise um sie“ là hình ảnh cụ thể, nổi tiếng, có tư liệu NASA thật. Nhưng hình đã chuyển sang phòng theo dõi, màn hình còn dù đang rơi. Không có cá heo. | Chèn 3–4 s tư liệu NASA cá heo quanh khoang Freedom (18.3.2025) ở 01:51–01:55. Đẩy cảnh phòng theo dõi + o08 ra sau. |
| 01:52.5 (Whisper „…2025 und? Delfine“) | nhẹ | Whisper đánh „?“ ở „und“: có thể ngắt hoặc ngữ điệu lên lạ giữa câu (kịch bản: „…2025, und Delfine…“). Tôi không nghe được để xác nhận. | Nghe lại đoạn giọng 01:50–01:54. Nếu ngữ điệu lên/ngắt sai thì tạo lại đoạn giọng câu cuối. |
| 01:55–02:00.5 (o08) | cần kiểm, không trừ điểm | Whisper không ghi được câu tiếng gốc „And splashdown, Crew-9 back on Earth!“. Không có khoảng lặng ≥ 1,2 s, nên có tiếng, nhưng tôi không xác nhận được tiếng gốc rõ và nhạc đã tắt (`mute_music: true`). | Nghe kiểm khối o08 trên audio.mp3: tiếng gốc rõ, nhạc tắt. |

## Soi thẻ, thanh, chữ trên hình

- **Tên chương** (00:01): chỉ ghi „Neun Monate“, không có KAPITEL hay số chương. Chữ trắng trên nền sương xám, vùng góc dưới trái tối hơn nên đọc được. Chủ thể (tên lửa) nhận ra được. ĐẠT.
- **Thẻ 00:29.2** „30. Januar 2025 · Außeneinsatz US-EVA 92“ (4,67 s): đúng ngày US-EVA 92 (Williams + Wilmore) và hiện đúng lúc câu „Im Winter…“. Thẻ mang thông tin mới (lời chỉ nói „im Winter“), một dòng Mono góc dưới trái, không che vật chính trong cảnh helmet cam, không chạm thanh chương. ĐẠT (tôi không có `facts.md` để đối chiếu, dựa theo sự kiện thực).
- **Thẻ 01:34.6** „16. März 2025 · Ankunft Crew-10“ (3,5 s): khớp lời „Mitte März trifft mit Crew-10 die Ablösung ein“ (01:34.0) và mang ngày chính xác. Thẻ nằm ở dải tối dưới hai khung hình, không che chủ thể. Ô trái có chấm Dragon đang tiếp cận, đúng vật. ĐẠT.
- **Thanh dòng thời gian:** mảnh, Mono, chạy từ sau tên chương, không giống slide. Chỉ còn vấn đề mốc trái (xem bảng lỗi).
- **Phụ đề o08:** „Splashdown – Crew-9 ist zurück auf der Erde!“ / „Sprecherin, NASA · 2025“. Có vai trò + nguồn + năm, 2 dòng, không ngoặc kép, đọc được, không đè thanh chương. ĐẠT.
- **Vật hình bầu dục viền vàng trên bàn** (01:53, 02:01): vật này dịch chuyển cùng hình nền khi máy đẩy, nên nhiều khả năng là vật thật trong tư liệu (miếng lót hay huy hiệu), không phải vòng khoanh đồ họa. Tôi không tính lỗi. Nếu đó là lớp đồ họa thì là lỗi nặng v5.9.
- **Những thứ không thấy:** nhãn Symbolbild, chữ báo AI, chữ nguồn/credit, logo đài, SVG, vòng nét đứt, hộp chữ chạm nhau.
- **Logo R:** có mặt ở mọi ô. Trên nền sáng (00:19–00:27, 00:53–01:01) logo mờ nhưng vẫn thấy, không tính lỗi.

## 3 câu hỏi cho ảnh tĩnh và minh họa

| Cảnh | Đúng vật? | Đúng thời điểm? | Đúng sắc thái? |
|---|---|---|---|
| 00:06–00:12, chân dung Kononenko (đồ Sokol, cờ Nga) | Có, đúng người lời đang nhắc | Ảnh chân dung chính thức, lời không khẳng định đúng lúc bàn giao | Có |
| 00:34–00:44, ảnh EVA | Không nhận ra người | Không xác minh được là US-EVA 92 | Có |
| 01:38–01:44, Dragon trên nền đen | Có (Crew Dragon, mũi mở) | Có (trước khi tách thân sau) | Có, nhưng bố cục lỗi (xem bảng) |

## Tỉ lệ tư liệu thật

Tôi ước **~85–88%**. Gần như toàn bộ là tư liệu NASA quay thật. Phần không tính: chân dung Kononenko (~6 s, nếu đứng yên), ảnh EVA có thể đứng yên (~10 s), Dragon trên nền đen (~6 s). Mức này vượt sàn riêng 65% cho đoạn 6 phút sau.

## Âm thanh

- Âm lượng tích hợp -14,3 LUFS, đỉnh thật -1,8 dBTP, LRA 2,5 LU: trong mức an toàn.
- Lời đọc khớp kịch bản **đủ câu**: không thiếu, không thừa, không lặp chữ.
- Whisper viết „Haig“, „Gorbunov“: đây là cách Whisper ghi chính tả. Hai tên này đã duyệt trong lexicon_ok (Nick Hague, Alexander Gorbunow), tôi không chê.
- Các tên khác nghe ra đúng chữ: Kononenko, Peggy Whitson, Oberpfaffenhofen, München, Gerst, Maurer, Marco Sieber, Tallahassee, Golf von Mexiko.
- Các số khớp kịch bản: 150, 900, 62, „fünfeinhalb“, „18. März 2025“.
- Nhạc/SFX và việc nhạc có tắt dưới o08 không: **không nghe được**.

## Nhịp

Chỗ chùng là 01:09–01:33: 24 s B-roll phòng thí nghiệm dưới đoạn RẼ. Chỗ yếu thứ hai là 01:38–01:44: khung gần như đen trơn.

## Điểm (docs/qc-checklist.md, mục Chương)

| Mục | Điểm |
|---|---|
| Hình khớp lời, đúng lúc | 17/25 |
| Âm thanh | 19/20 |
| Chữ trên hình | 14/15 |
| Chuyển động, điểm cắt | 11/15 |
| Đúng thời đại, đúng vật | 14/15 |
| Giọng đọc | 9/10 |
| **Tổng** | **84/100** |

Không có lỗi nặng có bằng chứng thấy được. Nên sửa trước bản cuối, theo thứ tự ưu tiên:
1. Chèn cảnh cá heo ở 01:51.
2. Thay cảnh Dragon nền đen bằng tư liệu Freedom tháo neo thật.
3. Dời cảnh Starliner lên 00:57.9.
4. Thêm hình Columbus/Col-CC.
5. Đối chiếu mốc „Okt. 2024“ với `facts.md`.

KẾT LUẬN: ĐẠT; ĐIỂM: 84; LỖI NẶNG: 0
