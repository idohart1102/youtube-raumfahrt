### Đánh giá nháp chương `ch00` — Tập E005 (`video.mp4` 88,5 s; `audio.mp3` 88,5 s)

Đã xem toàn bộ hình (`video.mp4`, 00:00–01:28,5) và nghe toàn bộ tiếng (`audio.mp3`, 00:00–01:28,5).

#### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:06–00:07 | nhẹ | Điểm cắt đầu nằm trong giây 5–8 nhưng nhảy sang một đoạn khác của **cùng một góc máy cố định** qua cửa sổ mô-đun Eagle (tạo cảm giác jump cut / hai cảnh kề trùng bố cục, chưa "sang cú máy khác"). Góc máy cửa sổ này còn lặp lại thêm 3 lần nữa trong 53 giây đầu (00:32, 00:36, 00:49). | Đổi đoạn 00:07–00:16 (hoặc từ 00:11 khi nhắc „Zwei Männer stehen darin, Neil Armstrong und Buzz Aldrin“) sang cú máy khác hẳn (ảnh/clip khoang lái, hai phi hành gia hoặc góc nhìn từ phòng điều khiển/tư liệu Apollo 11 khác). |
| 00:17–00:31 | nhẹ | Minh họa DSKY (15 s) dùng bản vẽ sơ đồ kỹ thuật chưa tẩy sạch: vẫn còn các mũi tên chú thích cũ chĩa vào cạnh trái/phải của bảng điều khiển; từ 00:18–00:31 các ô che màu đen đè lên số in gốc (`13`, `+92311`, `+13270`, `-46514`) bị lệch/thiếu kích thước nên nét chữ đen trắng cũ lòi nham nhở quanh mép hộp đen và quanh chữ `VERB 05 / NOUN 09 / 01202`. | Dùng ảnh thật DSKY cắt nền (ưu tiên theo luật sa bàn) hoặc tẩy sạch hoàn toàn mũi tên và chữ gốc trên asset PNG trước khi đặt lớp số hiển thị `VERB 05 / NOUN 09 / 01202` lên trên. |
| 00:36–00:39 | nhẹ | Phụ đề tiếng gốc o01 (`Sagt uns, was der Programmalarm 1202` / `bedeutet.`) bị lỗi tương phản ở phần cuối dòng 1: chữ `1202` rơi sang nền trời đen bị tối hẳn thành xám đậm (trong khi `Programmalarm` nằm trên nền Mặt Trăng sáng lại trắng rõ), rất khó đọc trên màn hình điện thoại — nghi do lớp chữ/phụ đề bị trộn độ mờ (opacity/blend mode) với nền. | Kiểm tra lại lớp render phụ đề O-TON để chữ luôn trắng đục 100% (`#FFFFFF`, không dùng blend mode ăn nền) kèm dải nền tối đều phía sau toàn bộ chiều rộng dòng chữ. |
| 00:45–00:48 | nhẹ | Ảnh chân dung Steve Bales bị cháy sáng nặng (dạng bản quét/photocopy tương phản gắt) và **còn sót mảnh ảnh của người/khung hình kế bên** ở cả mép trái và mép phải khung hình (rác mép tư liệu). | Thay bằng ảnh lưu trữ NASA sạch hơn của Steve Bales, hoặc phóng/cắt chặt hơn để loại bỏ hoàn toàn các mảnh ảnh thừa ở hai bên mép và giảm cháy sáng. |
| 00:57–01:06 | **nặng** | Thẻ chữ toàn màn hình `ÜBUNG · 5. JULI 1969` trên nền lưới đen trống kéo dài tới **10 giây liên tiếp** (gây chùng nhịp nặng ngay trong phần mở đầu, bắt đầu từ giây 57 khi chưa có chủ thể hình ảnh), và đặc biệt ở **01:04–01:06** khi lời đọc đã chuyển về ngày hạ cánh 20/7 (**„Heute hilft ihm ein Kollege aus einem Nebenraum.“**), màn hình **vẫn treo nguyên chữ `ÜBUNG · 5. JULI 1969`** — hình sai mốc ngày / không khớp lời ở chỗ chuyển mạch then chốt. | Thay nền lưới trống bằng tư liệu thật (phòng điều khiển/diễn tập NASA) kèm nhãn thời điểm ngắn gọn `5. Juli 1969` chỉ xuất hiện ở 00:57–01:03; cắt dứt khoát ở 01:04 sang hình phòng điều khiển / phòng sau (hoặc sơ đồ kết nối phòng sau) đúng lúc lời chuyển sang „Heute hilft ihm ein Kollege…“. |
| 01:07–01:10 | nhẹ | Hình tờ giấy viết tay („ein von Hand beschriebenes Blatt Papier“) vẽ bằng nét nguệch ngoạc gợn sóng đơn giản trên nền lưới đen, lộ rõ đồ họa máy sơ sài và nối tiếp 10 giây nền lưới trước đó thành 14 giây liền không có tư liệu thật. | Thay bằng asset PNG ảnh chụp/scan giấy viết tay thật (hoặc bảng mã báo động có chữ viết tay tự nhiên kiểu lịch sử, ví dụ mã `1201`/`1202`, đặt nền `role: "bg"` với ánh sáng/độ hạt đồng bộ). |
| 01:18–01:20 | nhẹ | Trên cảnh sa bàn (01:11–01:20), nhãn `WEST CRATER` bị mô hình cắt nền tàu Eagle che khuất phần đuôi (chỉ đọc được `WEST CRA`, mất `TER`); đến 01:20 thanh `TREIBSTOFF` góc trái dưới vẽ bằng màu xanh nhạt trên nền Mặt Trăng xám sáng nên gần như không đọc được trên điện thoại và chỉ kịp chớp ~1 giây trước khi cắt cảnh ở 01:21. | Đưa lớp chữ `WEST CRATER` lên trên lớp tàu Eagle (hoặc dịch nhãn sang trái vòng tròn nét đứt để không chạm tàu); đổi thanh `TREIBSTOFF` sang màu/nền tương phản cao hơn (thêm dải nền tối nhẹ) và cho xuất hiện sớm hơn (từ ~01:19, đúng nhịp „einer Tankanzeige, die gegen null läuft“). |

---

#### Kiểm tra nhanh các hạng mục đạt tốt
- **Âm thanh & trộn tiếng**: Rất sạch và chắc tay. Giọng Konrad rõ ràng, nhạc nền nằm dưới giọng không lấn, **nhạc tắt hoàn toàn** trong đoạn tiếng gốc o01 (00:36–00:40) rồi mới vào lại sau khoảng nghỉ 0,8 s; SFX tiết chế; tiếng gốc Armstrong rõ, phụ đề tiếng Đức đúng nghĩa, đúng 2 dòng, không ngoặc kép, có `Neil Armstrong · 1969` ở lần xuất hiện đầu tiên.
- **Giọng đọc & tên riêng (`qa/lexicon_ok.md`)**: Không phát hiện lỗi đọc sai, nuốt chữ hay lặp chữ. Mọi tên riêng, số và ngày kiểu Đức (`20. Juli 1969`, `Apollo 11`, `Eagle`, `Neil Armstrong`, `Buzz Aldrin`, `Zwölfhundertzwei`, `Houston`, `Steve Bales`, `26`, `zwölf`) đều đọc đúng chuẩn đã duyệt.
- **Logo R & luật chữ/nhãn**: Logo R 3 màu hiện liên tục ở góc phải trên trên mọi khung hình từ 00:00 đến 01:28,5, không bị chữ đè. Không có nhãn AI, không có `Symbolbild`, không có chữ nguồn/credit trên hình. Không có chú thích hình khó hiểu thừa.
- **Đúng thời đại & sàn tư liệu thật riêng của E005 (~55%)**: Tư liệu video/ảnh thật (phim 16 mm cửa sổ LM, Mission Control 1969, chân dung Steve Bales, ảnh Gene Kranz/phòng điều khiển có chuyển động máy) chiếm khoảng 48 s / 88,5 s (~54,2%, sát sàn riêng ~55% của E005; khi thay đoạn thẻ chữ `ÜBUNG · 5. JULI 1969` 10 giây bằng tư liệu thật sẽ vượt hẳn 65%). Có sa bàn trước mốc 2:00 (01:11–01:20). Không lọt thiết bị sai thời đại.

---

#### Bảng điểm (`docs/qc-checklist.md` — mục Chương)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 16 / 25 | Trừ lỗi nặng `ÜBUNG · 5. JULI 1969` kéo qua câu „Heute…“ (01:04–01:06), thẻ trống 10 s và `TREIBSTOFF` hiện muộn/quá ngắn. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 / 20 | Trộn âm đạt chuẩn, nhạc tắt sạch khi vào O-TON o01. |
| Chữ trên hình | 9 / 15 | Trừ lỗi `1202` bị tối khó đọc ở phụ đề o01, `WEST CRATER` bị tàu che, `TREIBSTOFF` thiếu tương phản, thẻ ngày treo lệch mạch lời. |
| Chuyển động, điểm cắt, không rác tư liệu | 9 / 15 | Trừ jump cut cùng góc máy ở 00:06–00:07, DSKY lộ số cũ/mũi tên, rác mép ảnh Steve Bales, giấy viết tay lộ đồ họa máy. |
| Đúng thời đại, đúng vật | 14 / 15 | Đúng tàu/người/bối cảnh 1969; trừ nhẹ lỗi treo ngày 5/7 lên lời kể ngày 20/7. |
| Giọng đọc đúng | 10 / 10 | Không lỗi phát âm, khớp `qa/lexicon_ok.md`. |
| **Tổng** | **78 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 78; LỖI NẶNG: 1
