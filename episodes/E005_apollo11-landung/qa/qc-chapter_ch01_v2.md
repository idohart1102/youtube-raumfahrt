### Đối chiếu bảng lỗi lượt trước (lượt 1: 68,0 điểm, 2 lỗi nặng)

1. **00:19–00:23 (nặng — sai người Gene Kranz lúc mô tả GUIDO, cảnh `s256`)**: **Đã hết** (không đưa vào bảng). Đã đổi sang ảnh tư liệu cận bàn điều khiển phòng điều khiển NASA (màn hình CRT hiển thị dữ liệu, dãy nút đèn, nhân viên chỉ thấy góc khuất mờ không nhận nhầm người) có đẩy camera chậm, khớp vai trò GUIDO.
2. **00:28–00:32 (nhẹ — ảnh cắt nền Steve Bales cháy sáng, mép răng cưa, cảnh `s024`)**: **Còn lỗi** (cảnh chưa đổi) → giữ trong bảng mức `nhẹ`.
3. **00:33–00:47 (nhẹ — 3 giây lưới đen trống và 12 giây thẻ tiểu sử đơn điệu)**: **Còn lỗi** (chưa đổi) → giữ trong bảng mức `nhẹ`.
4. **00:50–00:59 (nhẹ — thẻ `KONTROLLRAUM · NEBENRÄUME` tĩnh chép lời, chùng nhịp)**: **Còn lỗi** (chưa đổi) → giữ trong bảng mức `nhẹ`.
5. **01:17–01:20 (nhẹ — ảnh nhóm 5 người chưa làm rõ Gene Kranz)**: **Còn lỗi** (chưa đổi) → giữ trong bảng mức `nhẹ`.
6. **01:26–01:30 (nặng — cảnh cửa sổ nhìn xuống Mặt Trăng lúc giới thiệu Capcom Charlie Duke, cảnh `s271`)**: **Đã hết** (không đưa lỗi nặng vào bảng). Đã đổi sang ảnh cắt nền đen-trắng đúng Charlie Duke đeo tai nghe Capcom tại Houston; không còn gây hiểu nhầm Duke ở trên tàu. Tuy nhiên cảnh `s271` mới có lỗi nhẹ về bố cục/mép cắt (ghi mới trong bảng).
7. **01:31–01:35 (nhẹ — chữ/đường nối bị che và đồng bộ sa bàn, cảnh `s036`)**: **Đã hết phần che chữ/đường nối** (4 nhãn `GARMAN`, `BALES`, `KRANZ`, `DUKE` và 3 đường nối xanh đã đặt gọn bên dưới 4 chân dung, hiện đúng nhịp và đọc rõ). **Còn lỗi** phần đồng bộ ánh sáng và mép cắt của 4 chân dung (ảnh Bales vẫn cháy sáng lệch hẳn 3 người còn lại, mép cắt ngang thân/tay còn cụt thẳng) → giữ phần còn lỗi trong bảng mức `nhẹ`.

---

### Bảng lỗi hiện tại (lượt 2 — chấm lại có phạm vi)

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:28–00:32 (`s024`, cảnh kề) | nhẹ | **Sa bàn / ảnh cắt nền lỗi đồng bộ và mép cắt** *(còn từ lượt trước)*: ảnh cắt nền đen-trắng Steve Bales cháy sáng/tương phản quá gắt (mặt trắng xóa, kính và áo bết đen), mép tóc và cổ áo còn răng cưa/lấm tấm trắng, đứng lệch góc phải trên nền lưới đen trống trơn không nhãn hay bối cảnh. | Thay ảnh gốc Steve Bales có dải sáng tự nhiên hơn, làm mềm mép cắt (`check_cutout.py --soften`), phủ lớp đồng bộ màu/hạt và cân bố cục khung hình. |
| 00:33–00:47 | nhẹ | **Khoảng trống hình và nhịp chùng** *(còn từ lượt trước)*: từ 00:33–00:35 (~3 giây) màn hình hoàn toàn trống trơn chỉ còn nền lưới đen; 00:36–00:47 (12 giây) chỉ có 3 dòng chữ đơn điệu (`OTTUMWA 1942`, `NASA 1964`, `GEMINI 10`), đặc biệt 00:37–00:41 kể cha mẹ Bales đứng hình ở `OTTUMWA 1942`. | Nối liền ảnh Bales sang thẻ mốc để xóa 3 giây lưới đen trống ở 00:33–00:35; rút gọn thẻ chữ hoặc chèn thêm tư liệu phòng điều khiển NASA thời kỳ đầu (1964–1966). |
| 00:50–00:59 | nhẹ | **Thẻ chữ chép lời và gây chùng nhịp** *(còn từ lượt trước)*: gần 10 giây liền chỉ có nền lưới đen (00:50 trống, 00:51–00:59 tĩnh một dòng `KONTROLLRAUM · NEBENRÄUME`), chép trực tiếp từ khóa lời đọc (*„im Kontrollraum stehen weitere Teams in Nebenräumen“*) mà không có sơ đồ liên kết phòng trước – phòng sau hay tư liệu hỗ trợ. | Thay bằng sa bàn sơ đồ ngắn nối phòng điều khiển với phòng sau (không chép lại lời đọc) hoặc cắt bớt thời lượng thẻ để chèn tư liệu phòng hỗ trợ. |
| 01:17–01:20 | nhẹ | **Hình thiếu rõ chủ thể nhân vật** *(còn từ lượt trước)*: lời giới thiệu riêng *„der Flugdirektor, Gene Kranz“*, nhưng hình dùng ảnh nhóm 5 người (Kranz ngồi giữa không nổi bật hơn 4 người còn lại), người xem khó nhận ra ai là Kranz. | Thay bằng cảnh/ảnh cận Gene Kranz hoặc phóng cắt rõ vào Gene Kranz trong ảnh gốc. |
| 01:26–01:30 (`s271`, cảnh đã đổi) | nhẹ | **Bố cục và mép cắt nền sa bàn bị cụt thẳng** *(lỗi mới ở cảnh đã đổi)*: ảnh cắt nền Charlie Duke bị cắt thẳng đột ngột ở tay phải (phía bên trái khung) và cắt ngang cụt lửng giữa thân lơ lửng trên khoảng đen phía dưới, đứng ép mép phải để trống ~65% lưới đen bên trái không bối cảnh/nhãn. | Hạ chân ảnh cắt nền sát cạnh dưới khung hoặc làm mờ dần mép dưới/mép tay, bổ sung yếu tố đồ họa nhẹ (nhãn vai trò/đường truyền hoặc bối cảnh console) để cân khung hình. |
| 01:31–01:35 (`s036`, cảnh đã đổi) | nhẹ | **Lỗi đồng bộ ánh sáng và mép cắt trong sa bàn 4 người** *(phần còn lại từ lượt trước; lỗi che chữ/đường nối đã sửa xong)*: ảnh Steve Bales vẫn cháy sáng/tương phản gắt lệch hẳn tông xám của Garman, Kranz và Duke; chân dung Duke bị cụt thẳng ở mép tay trái khung và đặt thấp hơn Kranz, thiếu thẳng hàng đáy. | Thay ảnh cắt nền Steve Bales cùng dải sáng với 3 ảnh còn lại, áp lớp đồng bộ màu/hạt chung (`unify`), căn thẳng đáy và làm mềm mép dưới 4 ảnh cắt nền. |

---

### Ghi chú kiểm tra các hạng mục khác
- **Cảnh kề không lỗi mới**: `s021` (00:14.0–00:18.5), `s034` (01:21.4–01:26.4), `s037` (01:36.4–01:38.5) cắt mượt, đúng bối cảnh phòng điều khiển 1969, không rác tư liệu.
- **Tỉ lệ tư liệu thật**: khoảng ~58–59% thời lượng chương (đạt sàn riêng 55% của tập E005); không có khối minh họa liền vượt quá 30 giây.
- **Chữ, nhãn, logo R**: tên chương `Der Graben` (00:00–00:02) đúng luật (không có „KAPITEL“ hay số chương), không có nhãn AI/Symbolbild/chữ nguồn; logo R hiện liên tục từ `00:00` tới `01:42`.
- **Âm thanh và giọng đọc**: nhạc nền êm dưới giọng, không lấn giọng, không SFX quá tay, không có tiếng gốc trong chương; phát âm tiếng Đức tự nhiên, các tên riêng (*Houston, Trench, Guidance Officer, GUIDO, Steve Bales, Ottumwa, Iowa, Jack Garman, Gene Kranz, Capcom, Charlie Duke*) khớp `qa/lexicon_ok.md`, không lỗi đọc/lặp/nuốt chữ.

### Điểm chi tiết (thang 100 — mục "Chương")
- Hình khớp lời, đúng lúc: **19/25**
- Âm thanh (nhạc dưới giọng, SFX tiết chế): **20/20**
- Chữ trên hình (tên chương, thẻ, nhãn đúng luật, đọc được): **11/15**
- Chuyển động, điểm cắt, không rác tư liệu: **10/15**
- Đúng thời đại, đúng vật: **15/15**
- Giọng đọc đúng: **10/10**

KẾT LUẬN: ĐẠT; ĐIỂM: 85; LỖI NẶNG: 0
