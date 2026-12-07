Báo cáo kiểm tra nháp chương **ch03 („Die falsche Entscheidung“)** của tập **E005** (từ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch03_20261207-115122/video.mp4) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch03_20261207-115122/audio.mp3), tổng thời lượng 02:12). Đã xem trọn hình và nghe trọn tiếng.

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:24–00:41 | nhẹ | Cảnh sa bàn `SIMULATOR / KONTROLLRAUM` kéo dài 18 giây nhưng quá tĩnh: khung phòng điều khiển bên phải gần như đứng yên suốt cảnh, và 8 giây cuối (00:34–00:41) không có diễn biến hình ảnh mới khi lời kể đoạn đối thoại căng thẳng của Richard Koos → gây chùng nhịp. Ngoài ra, mô hình LM đơn sắc bên trái hơi lệch tông màu/chất ảnh so với ảnh màu ấm bên phải. | Rút ngắn cảnh sa bàn còn ~10–12 giây (đến ~00:35) rồi cắt sang 1 cảnh tư liệu phòng điều khiển cho đoạn đối thoại 00:35–00:41; thêm chuyển động camera nhẹ (hoặc clip động) cho khung `KONTROLLRAUM` và lớp phủ màu/hạt đồng bộ hơn. |
| 00:42–00:51 | nhẹ | Cảnh kéo dài 10 giây dùng ảnh linh kiện DSKY/AGC tháo rời, tắt nguồn, bày trên nền vải đỏ trong xưởng cho đoạn lời „Mitten im Anflug meldet der simulierte Bordcomputer einen Programmalarm…“ → đúng vật/thời đại nhưng yếu không khí đang bay báo động. | Rút gọn ảnh linh kiện xuống 4–5 giây hoặc thay bằng ảnh/cảnh cận DSKY đang bật đèn/hiển thị trong bối cảnh vận hành. |
| 00:52–00:54 & 01:00–01:14 | nhẹ | Chân dung tách nền đen trắng Steve Bales bị đẩy tương phản quá gắt (vùng mặt/má cháy trắng mất chi tiết, mắt kính bết đen, viền cổ/mặt loang lổ — kém xa độ nét ảnh Garman và Kranz); ảnh lại bị lặp ngay sau 5 giây thẻ `ABBRUCH` và giữ tĩnh suốt **15 giây liền** (01:00–01:14) với biểu cảm cười tươi, trong khi lời 01:05–01:14 nhắc chi tiết quan trọng („zwei Hinweise… Beide Computer an Bord zeigten normale Werte“). | Dùng ảnh gốc Steve Bales có dải sáng/nét tốt hơn và làm mịn mép cắt (`check_cutout.py --soften`); tách đoạn 01:00–01:14 thành 2–3 cảnh, chèn tư liệu phòng điều khiển hoặc minh họa 2 máy tính trên tàu hiển thị giá trị bình thường ở 01:07–01:14. |
| 01:25–01:28 | nhẹ | Đoạn phim quay cận rung lắc chiếc gạt tàn thuốc và cặp kính mắt trên mặt bàn tối khó hiểu, không ăn nhập với câu cao trào „alle zu Tode erschreckt. Vor allem den Flugdirektor.“ | Bỏ đoạn clip 4 giây này, cắt thẳng sang cảnh nhân viên điều khiển căng thẳng hoặc vào sớm cảnh cận Gene Kranz từ 01:26. |
| 01:44–01:46 | nhẹ | Hộp thẻ đồ họa `ALARMCODES` trên nền bàn làm việc (01:45–01:46) hiện ra nhưng ~70% phần thân hộp bên dưới **trống rỗng** rồi cắt sang cảnh sau ở 01:47 trước khi hiện nội dung; đồng thời lệch mốc lời (hiện lúc „Also setzen sie sich hin“, biến mất ngay trước từ „Alarmcodes“ ở 01:47). | Chỉnh lại animation/thời lượng để nội dung trong hộp hiện đầy đủ đúng lúc lời đọc „Alarmcodes“ (01:47), hoặc bỏ hộp trống này đi và giữ nền minh họa bàn làm việc sạch. |

### Soi các hạng mục bắt buộc khác
- **Chú thích trên hình (`00:08.8 s072` — „Armstrong im LM-Simulator · Juni 1969“)**: **ĐẠT**. Đúng sự thật với hình và năm sự kiện (1969), rất cần thiết để khán giả không nhầm với chuyến bay thật, hiển thị 1 dòng Mono gọn ~3,5–4 giây đầu cảnh (không kiểu slide), không phải hình đứng thay gây hiểu nhầm.
- **Chữ trên hình & Logo R**: Tên chương „Die falsche Entscheidung“ đúng luật (không có „KAPITEL“ hay số chương); không có nhãn „Symbolbild“, chữ báo AI hay credit nguồn. Logo R hiện liên tục ở góc phải trên xuyên suốt 00:00–02:11, không bị chữ đè. Không có cảnh dưới 1 giây hay rác tư liệu (khung đen, VHS, viền 4:3).
- **Âm thanh & Giọng đọc**: Chương không có `[O-TON]`. Giọng Konrad đọc rõ, tự nhiên, ngữ điệu câu hỏi tốt; các tên riêng (`Garman`, `Richard Koos`, `Koos`, `Bales`, `Gene Kranz`, `Zwölfhundertzwei`, `Zwölfhunderteins`, `Apollo 11`) đều khớp `qa/lexicon_ok.md`, không nuốt/lặp chữ. Nhạc nền nằm gọn dưới giọng, ngắt tốt ở cú lật „Abbruch“ (00:56), SFX tiết chế.
- **Lưu ý tỉ lệ tư liệu thật (sàn riêng E005: 55% cả tập & 6 phút đầu, 50% mỗi đoạn 6 phút sau)**: Riêng chương `ch03` có khoảng ~57,5 s / 132 s (**~44%**) tư liệu thật (khối minh họa liền dài nhất ~23 s, đạt ngưỡng ≤ 30 s). Dù sàn tính theo cả tập và từng khối 6 phút, việc rút ngắn cảnh sa bàn 18 s (00:24–00:41) và cảnh chân dung Bales 15 s (01:00–01:14) bằng tư liệu phòng điều khiển sẽ giúp chương đỡ chùng nhịp và giữ an toàn sàn tư liệu thật cho đoạn 6 phút chứa `ch03`.

### Chấm điểm (Thang 100 — mục „Chương“)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 19/25 | Lệch nhịp hộp `ALARMCODES` (01:45), clip gạt tàn/kính lệch ý (01:25), đoạn „zwei Hinweise“ thiếu hình bổ trợ (01:07), ảnh linh kiện DSKY tháo rời hơi yếu (00:42). |
| Âm thanh | 20/20 | Nhạc dưới giọng tốt, ngắt nhạc gọn ở „Abbruch“ (00:56), SFX tiết chế. |
| Chữ trên hình | 13/15 | Tên chương và chú thích `00:08.8` đạt chuẩn; trừ lỗi hộp `ALARMCODES` bị trống thân ở 01:45–01:46. |
| Chuyển động, điểm cắt, không rác tư liệu | 10/15 | Logo R ổn định, không rác/cảnh < 1 s; trừ lỗi chùng nhịp 15 s Bales (kèm chất lượng ảnh cắt nền cháy trắng/lặp gần) và 18 s sa bàn tĩnh. |
| Đúng thời đại, đúng vật | 15/15 | Đúng thời đại 1969, đúng nhân vật và thiết bị. |
| Giọng đọc đúng | 10/10 | Đọc chuẩn, khớp `lexicon_ok.md`, không lỗi phát âm hay lặp/nuốt chữ. |
| **Tổng** | **87/100** | Không có lỗi nặng; khuyến nghị chỉnh các lỗi nhẹ ở 01:45, 01:00–01:14 và 01:25 nếu còn vòng sửa. |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
