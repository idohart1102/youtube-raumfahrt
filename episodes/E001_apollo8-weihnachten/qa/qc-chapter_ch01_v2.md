### Đánh giá nháp chương `ch01` (*Ein Plan im August*) — tập E001

Đã xem toàn bộ [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch01_20261205-110318/video.mp4) (720p, 30 fps, 162,7 giây / 02:42) và nghe toàn bộ [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch01_20261205-110318/audio.mp3) (162,7 giây). Chương không có đoạn tiếng gốc (`O-TON`) và không có ảnh AI.

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:02 | nhẹ | Chữ tiêu đề chương `KAPITEL 1 / Ein Plan im August` nằm quá sát phía trên nhãn `Symbolbild / NASA-Pressekonferenz, 1968` ở góc dưới trái, làm dòng nhãn bị tối/chật, khó đọc trên điện thoại cho tới khi tiêu đề biến mất ở 00:03. | Trì hoãn hiện nhãn nguồn/Symbolbild tới sau 00:02,5 (khi tiêu đề chương tắt), hoặc đẩy tiêu đề chương lên cao hơn để tách hẳn vùng nhãn góc dưới trái. |
| 00:23–00:27 | nhẹ | Hình phóng Saturn V (`Start Apollo 8, 21. Dezember 1968`) chưa khớp ý lời đang nói về lịch trình lung lay và lời hứa của Tổng thống Kennedy; đồng thời cảnh phóng Apollo 8 bị dùng lặp tới 3 lần ngay trong chương 1 (00:23, 01:42, 02:15) dù chương này mới kể giai đoạn lên kế hoạch tháng 8–11/1968. | Đổi đoạn 00:23–00:27 sang tư liệu Tổng thống Kennedy phát biểu (NASA/NARA) hoặc tư liệu phòng họp/xưởng lắp ráp NASA để khớp lời và tránh lặp cảnh phóng Saturn V. |
| 00:37–00:49 | nhẹ | Ảnh tĩnh chân dung George M. Low kéo dài 13 giây (vượt mốc 12 giây, hơi chùng ở phần cuối). | Rút thời lượng ảnh còn khoảng 9–10 giây, chuyển sang tư liệu phòng làm việc/Houston sớm hơn từ câu *"wandert 1940 in die USA aus"* (khoảng 00:47). |
| 00:41 và 00:51 | **nặng** | Lỗi phát âm tên riêng `Houston`: ở cả hai chỗ (*"ein Mann in Houston"*, *"In Houston leitet er jetzt"*), giọng đọc nuốt mất âm đầu `/h/`, nghe thành *"Justen"* (`/ˈjuːstən/`) thay vì `/ˈhjuːstən/`. | Thêm mục chuẩn hóa phát âm `Houston` vào `core/lexicon.yaml` (để bật rõ âm `H` đầu) và tạo lại các đoạn giọng chứa từ này. |
| 00:44–00:46 | nhẹ | Thẻ `George M. Low / * 1926 in Wien · NASA Houston` đặt ngay trên chú thích ảnh `George M. Low, Foto: 1970` khiến tên `George M. Low` bị lặp hai lần chồng nhau ở góc dưới trái; dòng `* 1926 in Wien` cũng chép lại lời vừa đọc (*"Geboren 1926 in Wien"*). | Rút gọn chú thích ảnh thành `Foto: 1970` khi đã có thẻ nhân vật, và đổi dòng phụ trên thẻ thành thông tin chức danh bổ sung không lặp lời đọc. |
| 01:00–01:04 | nhẹ | Lệch nhịp hình–lời: ở 01:01–01:02 lời nói *"Und zwar nicht nur um die Erde"* (không chỉ quanh Trái Đất) nhưng hình đã chiếu bề mặt Mặt Trăng, sang 01:05 mới cắt sang hình Trái Đất. | Dời/đảo mốc cắt: hiện hình Trái Đất đúng lúc *"um die Erde"* (01:01), rồi mới cắt sang Mặt Trăng khi lời vào *"Sondern bis zum Mond"* (01:03). |
| 01:17–01:28 | nhẹ | Dùng lại cùng một đoạn tư liệu bề mặt Mặt Trăng mờ của Apollo 8 (cùng khung cửa sổ vát góc trên trái và hố thiên thạch đặc trưng) vừa xuất hiện ở 01:00–01:04 (cách nhau 13 giây). Ngoài ra, nối tiếp cảnh Mặt Trăng 01:11–01:16 tạo thành 18 giây liên tiếp chỉ thấy bề mặt Mặt Trăng trong khi lời đang kể về tàu Liên Xô **Sond 5** mang rùa bay vòng Mặt Trăng (gây chùng, muốn tua). | Thay đoạn 01:17–01:28 bằng nguồn khác hẳn, gắn với bối cảnh tàu Sond 5 / chạy đua vũ trụ (tư liệu hợp pháp về Sond 5, sa bàn quỹ đạo bay vòng Mặt Trăng hoặc tư liệu báo chí/phòng điều khiển). |
| 01:42–01:47 | **nặng** | Sai vật, sai sứ mệnh, sai thời điểm ở chỗ then chốt và thiếu nhãn `Symbolbild`: lời kể rõ *"Im Oktober 1968 fliegt Apollo 7 elf Tage lang um die Erde"* (tháng 10/1968, Apollo 7 bay bằng tên lửa **Saturn IB**), nhưng hình lại chiếu cảnh phóng tên lửa **Saturn V của Apollo 8** kèm nhãn `Start Apollo 8, 21. Dezember 1968` (không có `Symbolbild`), gây mâu thuẫn trực tiếp giữa lời đọc và hình/nhãn. (Ngoài ra có vài đốm bụi phim đen ở 01:45, 01:47). | Đổi sang tư liệu phóng thật của **Apollo 7 (Saturn IB, 11. Oktober 1968)** hoặc cảnh quỹ đạo Apollo 7 từ kho NASA; không dùng cảnh phóng Saturn V của Apollo 8 cho đoạn kể về Apollo 7. |
| 01:55 | nhẹ | Cú cắt thừa cực ngắn (<1 giây) ở đuôi clip phòng điều khiển: chớp nhanh mặt nhân viên hói đầu (từng xuất hiện ở 01:35) rồi cắt ngay sang ảnh tổ bay Apollo 8 ở 01:56, gây giật mắt. | Cắt bớt khoảng 1 giây ở điểm `out` của clip phòng điều khiển (dứt ở 01:54,5) và cho ảnh tổ bay Apollo 8 vào sớm hơn tương ứng. |
| 02:05–02:08 | nhẹ | Hai khối chữ đè dính vào nhau trong cảnh sa bàn: thẻ `LTA-B / Ballast statt Mondfähre · ca. 9 t` ở góc dưới trái chạm sát vào dòng chú thích `APOLLO 8: KOMMANDO- UND SERVICEMODUL` (chữ `B` dính trực tiếp vào chữ `A`, đọc như `LTA-BAPOLLO 8:...`). Thẻ `LTA-B` đặt dưới mô-đun CSM bên trái thay vì gắn với ô nét đứt bên phải cũng dễ gây nhầm đối tượng. | Dời thẻ `LTA-B / Ballast statt Mondfähre · ca. 9 t` sang bên phải (ngay dưới ô nét đứt biểu thị vị trí khoang tàu đổ bộ) hoặc tách khoảng cách rõ ràng khỏi dòng `APOLLO 8: KOMMANDO- UND SERVICEMODUL`. |
| 02:15–02:41 | nhẹ | Nhạc nền ở đoạn cuối chương (từ 02:15 trở đi) dày và cao hơn rõ so với nửa đầu chương (00:00–01:25), hơi tranh dải trung với giọng Konrad (chưa lấn át hoàn toàn nhưng thiếu đồng đều). | Hạ nhạc nền khoảng 2–3 dB từ 02:15 đến 02:41 (hoặc tăng mức nén ducking theo giọng đọc). |
| 02:31 | nhẹ | Rác tư liệu và cảnh chớp ngắn (~1 giây): lọt khung bàn tay cầm bảng viết tay tiếng Anh `"INSIDE APOLLO VIII"` ở đầu clip trước khi cắt sang cảnh phi hành gia trong khoang ở 02:32. | Dời điểm `in` của clip khoang tàu muộn thêm khoảng 1,5 giây để cắt sạch khung bảng `"INSIDE APOLLO VIII"`. |

---

### Bảng điểm theo `docs/qc-checklist.md` (Chương — 100 điểm)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú ngắn |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 16 | Lỗi nặng Apollo 8 minh họa cho Apollo 7 (01:42); lệch nhịp Trái Đất/Mặt Trăng (01:00); đoạn Sond 5 dài 12s chỉ chiếu Mặt Trăng (01:17); cảnh phóng 00:23 chưa khớp ý Kennedy. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 18 | Giọng sạch, SFX tiết chế, không có O-TON bị lấn; trừ nhẹ do nhạc nền đoạn 02:15–02:41 hơi cao hơn đầu chương. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 15 | 9 | Chữ thẻ `LTA-B` đè dính `APOLLO 8:` ở 02:05–02:08; nhãn chật dưới tên chương (00:00–00:02); thẻ George M. Low lặp tên và lặp lời (00:44–00:46). |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 10 | Cú cắt thừa <1s (01:55), bảng `"INSIDE APOLLO VIII"` (02:31), lặp lại nguyên đoạn Mặt Trăng (01:00 và 01:17), ảnh tĩnh dài 13s (00:37–00:49). |
| Đúng thời đại, đúng vật | 15 | 10 | Lỗi nặng 01:42–01:47 dùng Saturn V / Apollo 8 (12/1968) cho Apollo 7 (10/1968, Saturn IB) thiếu `Symbolbild`; các cảnh còn lại đúng thời đại và ghi nhãn tốt. |
| Giọng đọc đúng | 10 | 8 | Hầu hết số, năm, tên riêng và viết tắt (`LM-3`, `Sond 5`, `LTA-B`, `George Low`, `384.000`) đọc chuẩn, tự nhiên; trừ lỗi đọc `Houston` mất âm `H` (00:41, 00:51). |
| **Tổng** | **100** | **71** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 71; LỖI NẶNG: 2
