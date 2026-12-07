Báo cáo kiểm nháp chương **ch01 (`Der Graben` – Chiến hào / Hàng đầu phòng điều khiển)** của tập **E005**, kiểm trực tiếp từ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-091353/video.mp4) (720p, 30 fps, 103,0 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch01_20261207-091353/audio.mp3) (48 kHz, 103,0 s).

### Tóm tắt kiểm tra nhanh
- **Tỉ lệ tư liệu thật**: ước tính ~63 s / 103 s (**~61%**), đạt sàn riêng của tập E005 (≥ 55% trong 6 phút đầu). Khối đồ họa/sa bàn liền dài nhất ~20 s (`00:28–00:47`), dưới mức trần 30 s.
- **Âm thanh & giọng đọc**: giọng Konrad rõ, đọc đúng số, năm, ngày tháng kiểu Đức và khớp toàn bộ tên đã duyệt trong `qa/lexicon_ok.md` (`Houston`, `Trench`, `Guidance Officer`, `GUIDO`, `Steve Bales`, `Ottumwa`, `Iowa`, `Jack Garman`, `Gene Kranz`, `Capcom`, `Charlie Duke`). Nhạc nền êm, không lấn giọng. Chương này không có tiếng gốc (`O-TON`).
- **Chữ cấm, rác tư liệu & Logo R**: không có nhãn AI, không có `Symbolbild` (ảnh minh họa tượng trưng), không có chữ nguồn/credit, không có `KAPITEL`/số chương ở tên chương (`Der Graben` ở `00:00–00:02` sạch, dễ đọc). Không có viền đen 4:3, nhiễu băng hay trùng clip tư liệu. **Logo R** hiện liên tục ở góc phải trên xuyên suốt từ `00:00` đến `01:42`.
- **Chú thích hình khó hiểu**: không có (phù hợp phần lớn cảnh, trừ ảnh nhóm 5 người ở `01:17–01:20` gây khó nhận diện Gene Kranz).

### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:28–00:32 | nhẹ | Cutout (ảnh tách nền) của Steve Bales bị cháy sáng, tương phản đen trắng gắt kiểu bản photocopy (mặt và tờ giấy trắng bệt mất chi tiết), mép cắt quanh đầu/vai còn hơi gắt và đặt lệch phải trên nền lưới tối trống trải suốt 5 s. | Thay bằng bản ảnh gốc của Steve Bales có sắc độ xám đầy đủ (hoặc chạy mềm mép `check_cutout.py --soften` + đồng bộ lớp phủ `unify`), cân bố cục hoặc ghép thêm nền phòng điều khiển mờ. |
| 00:33–00:47 | nhẹ | Khung `00:33–00:35` (~3 s) **nền lưới trống hoàn toàn** không có chủ thể hay chữ trong khi lời đang đọc về năm sinh của Bales; từ `00:36–00:47` (~12 s) chỉ hiện 3 dòng chữ ngắn (`OTTUMWA 1942`, `NASA 1964`, `GEMINI 10`) trên nền lưới trống không hình ảnh, gây chùng nhịp (đoạn `00:37–00:41` kể về cha mẹ Bales nhưng hình đứng yên trên `OTTUMWA 1942`). Hai dòng `OTTUMWA 1942` và `NASA 1964` chép lại lời đọc. | Loại bỏ khoảng trống `00:33–00:35` (cho đồ họa/mốc vào ngay `00:33`); thay hoặc bổ sung tư liệu thật/sơ đồ bản đồ Iowa–Houston cho đoạn tiểu sử thay vì 15 s lưới trống chỉ có chữ; bỏ chữ lặp lời đọc, giữ mốc thông tin bổ sung (`GEMINI 10`). |
| 00:50–00:59 | nhẹ | Suốt ~10 s (`00:50` trống hoàn toàn, `00:51–00:59` đứng yên) chỉ hiện đúng một dòng chữ `KONTROLLRAUM · NEBENRÄUME` (Phòng điều khiển · Phòng phụ) trên nền lưới trống — vừa chép lại danh từ trong lời đọc, vừa tạo khoảng chùng nhịp lớn (gộp với `00:28–00:47` và chỉ xen 2 s tư liệu ở `00:48–00:49` khiến 30/32 s giữa chương toàn nền lưới). | Dựng sơ đồ minh họa thật sự thể hiện hàng ghế phòng điều khiển phía trước nối dây liên lạc riêng tới nhóm hỗ trợ phòng phụ, hoặc thay phần lớn thời lượng bằng tư liệu phòng điều khiển/phòng hỗ trợ. |
| 01:17–01:20 | nhẹ | Lời giới thiệu đích danh giám đốc bay Gene Kranz (*„der Flugdirektor, Gene Kranz“*), nhưng hình dùng ảnh nhóm 5 người mà không crop sát hay nhấn mạnh, khiến người xem dễ nhận nhầm người (Kranz ngồi phía sau bên trái, kém nổi hơn người ngồi hàng trước). | Thay bằng ảnh/tư liệu đơn của Gene Kranz ở phòng điều khiển Apollo 11, hoặc crop cận mặt ông từ ảnh gốc. |
| 01:26–01:30 | nhẹ | Cutout của Charlie Duke bị **cụt thẳng đứng ở mép vai/lưng bên phải** ngay trong khung hình và đặt lệch sát phải, bỏ trống ~2/3 nền lưới bên trái suốt 5 s. | Dùng ảnh nguyên khung của Charlie Duke tại bàn Capcom (hoặc chọn ảnh không bị cắt cụt thân người) thay cho cutout lệch mép. |
| 01:31–01:35 | nhẹ | Chuỗi 4 người (`GARMAN — BALES — KRANZ — DUKE`) **không đồng bộ** giữa các lớp cutout: ảnh Bales đen trắng cháy sáng gắt lệch hẳn tông xám mềm của 3 người còn lại; mép tay trái của Garman và vai/lưng phải của Duke bị cắt cụt thẳng đứng, phần thân dưới cả 4 người bị cắt ngang lơ lửng; nhãn `DUKE` hiện xong từ `01:33` hơi sớm ~1 s trước câu *„Kranz zu Duke“* (Kranz sang Duke). | Đồng bộ sắc độ/tương phản 4 cutout qua lớp phủ chung (`unify`), thay ảnh Bales/Duke/Garman không bị cụt mép hoặc làm mờ chân thân dưới, và dời mốc hiện nhãn `DUKE` khớp `01:34–01:35`. |

### Chấm điểm chi tiết (thang 100 – mục „Chương“)

| Mục | Điểm | Nhận xét |
|---|---|---|
| Hình khớp lời, đúng lúc | 17 / 25 | Mở đầu, kết chương và đoạn Garman/máy tính IBM khớp tốt; trừ điểm vì 2 đoạn lưới trống chỉ chữ (`00:33–00:47`, `00:50–00:59`) và ảnh nhóm 5 người chưa chỉ rõ Gene Kranz (`01:17–01:20`). |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 / 20 | Trộn âm sạch, nhạc nền luôn dưới giọng, tiết chế tốt; không có lỗi âm thanh. |
| Chữ trên hình | 11 / 15 | Tên chương `Der Graben` đúng luật, không nhãn cấm/nguồn; trừ điểm do thẻ `OTTUMWA 1942`, `NASA 1964` và `KONTROLLRAUM · NEBENRÄUME` chép lại lời đọc. |
| Chuyển động, điểm cắt, không rác tư liệu | 10 / 15 | Logo R liên tục mọi khung, không rác tư liệu/viền đen/cảnh dưới 1 s; trừ điểm khung trống `00:33–00:35`, nhịp chùng đoạn `00:28–00:59` và lỗi mép cắt/đồng bộ cutout. |
| Đúng thời đại, đúng vật | 15 / 15 | Toàn bộ tư liệu phòng điều khiển Houston, phòng máy tính IBM và nhân vật đều đúng thời kỳ Apollo 11 năm 1969. |
| Giọng đọc đúng | 10 / 10 | Đọc chuẩn tiếng Đức, số, năm và nhất quán các tên riêng theo `qa/lexicon_ok.md`, không nuốt/lặp chữ hay vỡ tiếng. |
| **Tổng** | **83 / 100** | Không có lỗi nặng; nên tinh chỉnh các đoạn lưới trống và cutout nếu muốn nhịp giữa chương chặt hơn. |

KẾT LUẬN: ĐẠT; ĐIỂM: 83; LỖI NẶNG: 0
