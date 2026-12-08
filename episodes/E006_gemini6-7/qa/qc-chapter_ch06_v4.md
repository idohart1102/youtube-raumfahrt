### Báo cáo kiểm nháp chương `ch06` („Ein Objekt auf Polarbahn“ — „Một vật thể trên quỹ đạo cực“) — Tập E006

Đã xem trực tiếp toàn bộ hình `video.mp4` (1280×720, 30 fps, dài 02:33,87) và nghe trực tiếp toàn bộ tiếng `audio.mp3` (02:33,87), đối chiếu với kịch bản `script.de.md`, `facts.md`, `oton.yaml` và `qa/lexicon_ok.md`.

---

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:16 | nhẹ | Cảnh ảnh tĩnh Trái Đất từ quỹ đạo kéo dài ~16,5 giây liền không cắt (vượt ngưỡng 12 giây của luật nhịp cảnh), gây hơi chùng ở đoạn kể „vật thể trên quỹ đạo cực“. | Cắt đôi khoảng 00:08–00:10 sang một góc tư liệu quỹ đạo hoặc buồng lái/cửa sổ tàu Gemini 6A khác để giữ nhịp dưới 12 giây/cảnh. |
| 00:21–00:35 | nhẹ | Ảnh tách nền của chùm chuông nhỏ (bên phải khung sa bàn) còn sót mảng nền trắng đặc bên trong vòng quai chuông, lộ rõ trên nền tối buồng lái. | Đục trong suốt phần nền trắng bên trong quai chuông trong file PNG gốc rồi chạy `check_cutout.py` kiểm lại mép cắt. |
| 00:59–01:06 | nhẹ | (1) Lời nhắc cả „Mundharmonika und Glöckchen“ (kèn harmonica và chuông nhỏ) nhưng hình chỉ có chiếc kèn, thiếu chùm chuông, đồng thời lặp lại bố cục buồng lái + kèn của 00:21–00:35; (2) Chữ `GEMINI 6A · 1965` giữa trên bị lặp thừa thông tin sứ mệnh/năm (đã có thẻ đầu chương và thanh dòng thời gian). | Bỏ chữ `GEMINI 6A · 1965`; đưa lại cả chiếc kèn và chùm chuông (sau khi đã tách sạch nền trong quai chuông) hoặc thay bằng bố cục khác để tránh lặp 3 lần cùng chiếc kèn trong 45 giây. |
| 01:11–01:14 | nhẹ | Thẻ thông tin `10:28 Uhr · Westatlantik` lặp lại nguyên thông tin câu đang đọc („Um zehn Uhr achtundzwanzig landet die Kapsel im westlichen Atlantik“) mà không bổ sung dữ kiện mới. | Có thể giữ nếu chỉ muốn neo mốc giờ hạ cánh, hoặc bổ sung chi tiết mới từ `facts.md` (ví dụ `16. Dezember 1965 · 10:28 Uhr` hoặc `Gemini 6A · 25 Std. 51 Min.`). |
| 01:33–01:47 | nhẹ | Cảnh phim tư liệu tàu Gemini 7 trên quỹ đạo kéo dài ~15 giây liên tục không cắt (vượt nhẹ ngưỡng 12 giây). | Chèn một góc cắt phụ (hoặc đổi góc quay khác của Gemini 7 / buồng điều khiển) quanh mốc 01:40 khi chuyển sang ý pin nhiên liệu. |
| 02:00–02:03 | nhẹ | Đoạn đầu tiếng gốc `o03` có khoảng 2,5 giây tiếng nhiễu radio trước khi giọng Houston bắt đầu nói „Mark…“ (02:03), trong khi phụ đề đã hiện sẵn từ 02:00. | Cắt bớt khoảng 1,5 giây nhiễu đầu clip `o03` (dời điểm vào `in` tăng ~1,5 s) hoặc cho phụ đề hiện sát lúc tiếng nói bắt đầu ở 02:02,5. |

---

### Đối chiếu từng hạng mục bắt buộc

1. **Thẻ thông tin & thanh dòng thời gian chương**:
   - `00:03.5` `[time]` `16. Dezember 1965 · Gemini 6A` (3,5 s): đúng `facts.md` (F53), bổ sung năm `1965` và tên `6A`, nằm trong 8 giây đầu hợp lệ, gọn, không đè chữ/logo.
   - `00:41.7` `[craft]` `Little Lady · 8 Töne` (3,5 s): đúng `facts.md` (F55: kèn 8 nốt), mang thông tin mới (kịch bản không đọc „8 Töne“), rõ, gọn.
   - `01:10.9` `[time]` `10:28 Uhr · Westatlantik` (3,5 s): đúng `facts.md` (F57), gọn, không đè chữ/logo (như ghi bảng trên, nội dung trùng lời đang đọc).
   - `02:08.7` `[time]` `18. Dezember 1965 · 9:05 Uhr` (3,5 s): đúng `facts.md` (F60), bổ sung năm `1965`, gọn, không đè chữ/logo.
   - **Thanh dòng thời gian**: `16. Dezember 1965 → 18. Dezember 1965` khớp mốc đầu-cuối, mảnh, gọn, không giống slide (lưu ý nhỏ: chữ hai đầu hơi giảm độ tương phản khi đi qua vùng mây trắng 00:04–00:16 hoặc nền sáng 00:50–00:58, vẫn đọc được).
   - **Chú thích hình khó hiểu**: không có (phù hợp vì các cảnh đều tự rõ).
   - **Tên chương (00:00–00:03)**: `Ein Objekt auf Polarbahn` sạch, không có „KAPITEL“ hay số chương. Không có nhãn „Symbolbild“, không nhãn báo AI, không chữ nguồn/credit.

2. **Tiếng gốc `o03` (02:00–02:07) và âm thanh**:
   - Nhạc nền luôn nằm dưới giọng Konrad, chuyển cảnh mượt, SFX tiết chế; nhạc **tắt hoàn toàn** suốt `o03` rồi vào lại êm ở 02:08.
   - Phụ đề `o03` đúng 2 dòng, không ngoặc kép, khớp nghĩa tiếng Anh nghe được („Mark – ihr habt soeben den Weltrekord für bemannte Raumflüge übertroffen.“), dòng người nói `Flugkontrolle Houston · 1965` (Đài điều khiển bay Houston · 1965) đủ vai trò + địa điểm + năm, đọc rõ ở cỡ điện thoại và nằm gọn phía trên thanh thời gian.

3. **Đúng thời đại, đúng vật & Logo R**:
   - Tư liệu lịch sử năm 1965 rất chuẩn: ảnh/phim thật Gemini 6A và 7, biểu ngữ chào đón trên tàu USS Wasp („Seasons Greetings from CVS-18 Wasp“, „Spirit of 76“, „Schirra Stafford“), cẩu khoang Gemini 6A lên tàu, vớt Gemini 7 bằng xuồng + trực thăng và Borman/Lovell râu rậm mặc bộ đồ áp suất nhẹ G5C, phòng điều khiển Houston thời Gemini.
   - Logo R có mặt liên tục ở góc phải trên từ 00:00 tới 02:33, không bị chữ đè. Không có cảnh dưới 1 s, không chuỗi >3 cảnh dưới 2 s, không viền đen 4:3 hay rác băng VHS.

4. **Giọng đọc**:
   - Đọc chuẩn 100% theo kịch bản và danh sách đã duyệt `qa/lexicon_ok.md` (tên riêng, số giờ/ngày/năm, thuật ngữ và từ tiếng Anh đều tự nhiên, không nuốt chữ, không lặp chữ, không vỡ tiếng).

---

### Bảng điểm (thang 100 điểm — mục „Chương“)

| Mục | Điểm | Tối đa |
|---|---|---|
| Hình khớp lời, đúng lúc | 23 | 25 |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 19 | 20 |
| Chữ trên hình (tên chương, thẻ thông tin, thanh thời gian, phụ đề) | 13 | 15 |
| Chuyển động, điểm cắt, không rác tư liệu | 12 | 15 |
| Đúng thời đại, đúng vật | 15 | 15 |
| Giọng đọc đúng | 10 | 10 |
| **Tổng** | **92** | **100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
