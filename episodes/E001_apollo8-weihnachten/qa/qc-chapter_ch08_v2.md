Báo cáo kiểm nháp chương **ch08** (*Ein falscher Tastendruck* – Một phím bấm nhầm) của tập **E001**, kiểm trực tiếp trên [video.mp4](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch08_20261205-150445/video.mp4) (1280×720, 30 fps, 134,1 giây) và [audio.mp3](file:///Users/admin/IDOHART%20UNIVERSE/projects/youtube/8.%20niche%20Raumfahrt/episodes/E001_apollo8-weihnachten/qa/runs/qc-chapter_ch08_20261205-150445/audio.mp3) (134,1 giây). Đã xem trọn hình và nghe trọn tiếng.

### 1. Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:08–00:17 | nhẹ | Cảnh trong khoang Apollo 8 quá tối (gần 2/3 khung hình đen), khó thấy thao tác của phi hành gia; nhãn góc trái dưới bị bỏ trống không đồng nhất với cảnh trước/sau. | Thay bằng đoạn tư liệu khoang Apollo 8 sáng rõ hơn hoặc nâng sáng nhẹ; giữ nhất quán nhãn `An Bord von Apollo 8, Dezember 1968` khi cần. |
| 00:17–00:41 | nhẹ | Nhạc nền tiết tấu dồn hơi nổi dưới giọng đọc; nhạc không hạ/tắt gọn trước cú lật `Programm 01` (00:28–00:30). *(Ghi nhận: nhạc đã tắt sạch khi vào O-TON o06 lúc 00:41,5.)* | Hạ nhạc nền khoảng 2–3 dB ở đoạn 00:17–00:41 (và 00:50–01:26); tạo khoảng lặng hoặc hạ sâu nhạc 0,5–1 giây ngay trước câu `"Programm 01."`. |
| 00:35–00:36 | nhẹ | Điểm cắt vụn dưới 1,5 giây (~1 giây) trong tư liệu phòng điều khiển Houston (cảnh góc nghiêng trái ở 00:35 nhảy đột ngột sang góc rộng ở 00:36). | Dời điểm vào (in-point) của clip phòng điều khiển sang sau vết cắt (~00:36) để bỏ hẳn mảnh ~1 giây đầu. |
| 00:53–01:08 | nặng | **Hình không khớp lời ở chỗ then chốt**: lời kể về Margaret Hamilton viết phần mềm Apollo ở MIT và đưa con gái nhỏ Lauren vào phòng thí nghiệm chơi máy mô phỏng, nhưng hình lại chiếu cửa sổ khoang Apollo 8 (00:50–00:56), phi hành gia cười trong khoang (00:57–00:59) rồi chiếu các nam nhân viên phòng điều khiển Houston (01:00–01:08). | Đổi tư liệu sang ảnh phạm vi công cộng của NASA chụp Margaret Hamilton (ví dụ ảnh bà đứng cạnh chồng mã nguồn Apollo tại MIT) và ảnh/tư liệu phòng thí nghiệm MIT hoặc máy tính dẫn đường AGC/DSKY. |
| 01:03–01:05 | nhẹ | Lặp lại cùng cảnh/nhân vật phòng điều khiển Houston (người đàn ông áo trắng cà vạt đen đứng cạnh đồng nghiệp đeo kính) vừa dùng trong đoạn O-TON o06 ở 00:42–00:49, chỉ cách nhau 14 giây. | Sẽ hết khi thay đoạn 00:53–01:08 bằng tư liệu Margaret Hamilton / MIT như trên; nếu vẫn cần cảnh phòng điều khiển thì chọn góc/đoạn tư liệu khác hoàn toàn. |
| 01:04 và 01:06 | nhẹ | Tên tiếng Anh `"Lauren"` (con gái Margaret Hamilton) bị đọc hơi Đức hóa thành `"Loren"` (`/ˈloːʁən/`). | Thêm mục `Lauren` vào `core/lexicon.yaml` với phiên âm gần tiếng Anh hơn và chỉ tạo lại đoạn giọng chứa 2 câu này nếu cần chỉnh kỹ. |
| 01:18–01:26 | nặng | **Sai bối cảnh so với lời và thiếu nhãn `Symbolbild`**: lời kể về việc Margaret Hamilton tại MIT chỉ được phép thêm dòng cảnh báo trong tài liệu/phần mềm (`"Programm 01 nicht im Flug wählen"`), nhưng hình là phòng điều khiển NASA/Houston và không gắn nhãn `Symbolbild` (trái ngược với đoạn 01:00–01:08 có nhãn). | Thay bằng ảnh tài liệu hướng dẫn/sổ tay bay, máy tính AGC hoặc ảnh phòng thí nghiệm MIT; nếu bất đắc dĩ phải dùng cảnh minh họa phòng điều khiển thì bắt buộc gắn nhãn `Symbolbild`. |
| 01:26–01:27 | nhẹ | Đoạn cắt vụn dài ~1 giây (<1,5 giây) chiếu hàng nhân viên phòng điều khiển (có người mặc áo gile đỏ đứng sau) lọt giữa cảnh 01:18–01:25 và cảnh khoang Apollo 8 ở 01:27, gây giật mắt. | Cắt bỏ mảnh ~1 giây cuối của clip (dời điểm cắt ra sớm hơn 1 giây) hoặc thay bằng cảnh mới nối liền sang 01:27. |
| 01:44–01:53 | nặng | **Hình không khớp lời ở chỗ then chốt**: lời trực tiếp nhắc và tri ân Margaret Hamilton (mất tháng 9/2026) cùng nhóm MIT, nhưng màn hình lại chiếu 4 người đàn ông mặc vest tại Houston kèm nhãn `Kontrollraum Houston, Dezember 1968` suốt 9 giây, gây hiểu lầm về nhân vật và bối cảnh. | Thay bằng ảnh Margaret Hamilton (phạm vi công cộng NASA/MIT) kèm nhãn thời điểm phù hợp (ví dụ `Margaret Hamilton, MIT, 1969`), hoặc ảnh nhóm phần mềm MIT. |
| 02:02–02:06 | nhẹ | Đoạn phim `Bergung, 27. Dezember 1968` (trục vớt) khi lời nhắc khoang tàu đáp xuống Thái Bình Dương chỉ thấy mặt biển mờ và một khối sáng trắng nhòe giống vết phản chiếu ở mép dưới, không nhận diện rõ khoang tàu Apollo 8. | Đổi sang đoạn tư liệu trục vớt Apollo 8 rõ hình khoang tàu trên mặt nước / đội người nhái hoặc trực thăng tiếp cận (vẫn giữ nhãn `Bergung, 27. Dezember 1968`). |
| 02:03–02:05 | nhẹ | Bản thu đọc `"Um 9 Uhr 51 Ortszeit Houston"` (giờ địa phương Houston) trong khi `script.de.md` ghi `"Um 9 Uhr 51 Houstoner Zeit"`. Nghĩa đúng và tiếng Đức tự nhiên, nhưng lệch văn bản kịch bản. | Đồng bộ lại `script.de.md` thành `"Ortszeit Houston"` cho khớp bản thu (không cần tạo lại giọng vì bản thu nghe tự nhiên hơn). |
| 02:12–02:13 | nhẹ | Rác khung hình: một vòng dây/cáp màu đen lọt vào góc trên bên trái cảnh tàu sân bay USS Yorktown ngay trước khi mờ dần hết chương. | Cắt sớm hơn ~1,5 giây (hoặc crop nhẹ 5–8%) để loại phần dây đen ở góc trên trái. |

### 2. Nhận xét nhanh các điểm làm tốt
- **Nửa đầu (00:00–00:49) và các mốc chuyển cảnh chính**: tên chương `KAPITEL 8 / Ein falscher Tastendruck` đọc rõ, không đè nhãn; ảnh DSKY có nhãn `Symbolbild` khớp đúng câu gõ bàn phím; thẻ `P01 / Startprogramm – mitten im Flug aufgerufen` (chương trình khởi động – gọi giữa chuyến bay) bật đúng lúc, gọn, không chép nguyên văn lời đọc.
- **Tiếng gốc O-TON o06 (00:41,5–00:49,5)**: tiếng rõ, nhạc nền tắt hoàn toàn, phụ đề tiếng Đức và tên người nói (`Jim Lovell und Michael Collins (CapCom) · 25. Dezember 1968`) khớp chính xác với `oton.yaml`, không bị thẻ chữ đè.
- **Đúng thời đại & giọng đọc**: toàn bộ tư liệu đúng thời kỳ Apollo 1968, không lọt thiết bị hiện đại, không có nhiễu VHS hay viền đen 4:3; giọng Konrad đọc đúng hầu hết tên riêng, số, năm, giờ (`Deke Slayton`, `Lovell`, `Programm 01`, `Margaret Hamilton`, `27. Dezember`, `USS Yorktown`).

### 3. Bảng điểm (thang 100 điểm – mục "Chương")

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 14 / 25 | Lệch hình nặng ở toàn bộ tuyến Margaret Hamilton / MIT (00:53–01:08, 01:18–01:26, 01:44–01:53); cảnh mặt biển 02:02–02:06 không rõ khoang tàu. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 18 / 20 | O-TON rõ, nhạc tắt sạch khi có O-TON, SFX tiết chế; nhạc nền nhịp dồn hơi nổi (hạ 2–3 dB) và chưa hạ gọn trước cú lật `P01`. |
| Chữ trên hình: tên chương, thẻ, nhãn đúng luật, đọc được | 11 / 15 | Chữ sắc nét, dễ đọc; trừ điểm vì thiếu `Symbolbild` ở 01:18–01:26 và nhãn `Kontrollraum Houston` gây hiểu lầm ở 01:45–01:53. |
| Chuyển động, điểm cắt, không rác tư liệu | 10 / 15 | Có 2 điểm cắt vụn ~1 giây (00:35–00:36, 01:26–01:27), lặp cảnh Houston (01:03–01:05 vs 00:42–00:49), dây đen góc trái trên ở 02:12–02:13, cảnh 00:08–00:17 quá tối. |
| Đúng thời đại, đúng vật | 11 / 15 | Đúng thời đại 1968; trừ điểm vì dùng cảnh Houston/khoang tàu thay cho bối cảnh MIT & Margaret Hamilton. |
| Giọng đọc đúng | 9 / 10 | Đọc chuẩn hầu hết tên/số/năm; chỉ hơi Đức hóa `"Lauren"` và lệch nhỏ `"Ortszeit Houston"` so với kịch bản. |
| **Tổng** | **73 / 100** | **Còn 3 lỗi nặng → chưa đạt.** |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 73; LỖI NẶNG: 3
