Tôi đã xem toàn bộ hình (`video.mp4`, thực tế là 854×480p theo `ffprobe`, dài 02:02.8) và nghe toàn bộ tiếng (`audio.mp3`) của chương **ch08 – *Neun Monate*** (tập E012). Không sửa file nào.

So với lượt 1 (62 điểm, 9 lỗi nặng), chương đã cải thiện mạnh ở cụm phỏng vấn CNN và cảnh làm việc trên ISS (đã xử lý xong **7 lỗi nặng** và **1 lỗi nhẹ**), tuy nhiên vẫn còn **5 lỗi nặng** (gồm lỗi tồn đọng và lỗi mới phát sinh từ các cảnh thay thế/chuyển từ ảnh ghép).

---

### 1. Đối chiếu bảng lỗi lượt 1 (tình trạng)
- **00:14–00:18 (`s026`)**: **CÒN LỖI NẶNG** — đã bỏ được logo NASA cũ, nhưng clip thay thế lại là cảnh Wilmore đi cạnh xe mui trần đỏ trước tên lửa Atlas V (không phải tàu hàng tiếp tế). *(Giữ trong bảng lỗi).*
- **00:25–00:26 (`s027`)**: **ĐÃ HẾT** lỗi lower-third `NICK HAGUE – NASA ASTRONAUT`. *(Tuy nhiên cảnh mới phát sinh lỗi nặng v5.9 mới ở 00:28, ghi trong bảng lỗi).*
- **00:44–00:52 (`s048` → `s153`)**: **ĐÃ HẾT** — đã thay bằng clip Butch Wilmore thao tác trên tủ thí nghiệm ISS, sạch rác tư liệu.
- **00:53–01:02 (`s049`)**: **CÒN LỖI NHẸ** — vẫn giữ ảnh ~10 s, cắt sang Crew Dragon hơi trễ sau từ khóa. *(Giữ trong bảng lỗi).*
- **01:08–01:09 (`[RẼ]`)**: **CÒN LỖI NHẸ** — nhạc nền vẫn chạy đều, chưa ngắt/hạ lặng ngắn trước khi chuyển đoạn. *(Giữ trong bảng lỗi).*
- **01:12–01:15 (`s051`)**: **ĐÃ HẾT** — đã thay bằng cảnh 2 phi hành gia thao tác trên thiết bị ISS.
- **01:16–01:17 (`s139`)**: **ĐÃ HẾT** — đã thay bằng cảnh thao tác ống tiêm trong tủ găng tay ISS.
- **01:18–01:20 (`s139_x1`)**: **ĐÃ HẾT** — đã thay bằng cảnh thao tác hộp mẫu (`SAMPLE VIALS`) trong tủ găng tay ISS.
- **01:21–01:22 (`s139_x2` → `s154`)**: **ĐÃ HẾT** — đã thay bằng cảnh đóng nắp tủ găng tay ISS.
- **01:23–01:28 (`s124`)**: **ĐÃ HẾT** — đã thay bằng cảnh cận tay đeo găng cầm chi tiết thiết bị kim loại trên ISS (không còn phóng viên).
- **01:38–01:44 (`s015_ch08`)**: **ĐÃ HẾT** lỗi giữ hình quá lâu (khung chia đôi Crew-10 + thẻ `16. März 2025 · Ankunft Crew-10` đã cắt gọn tại 01:38). *(Tuy nhiên cảnh mới `s015_ch08_r2` phát sinh lỗi nặng mới, ghi trong bảng lỗi).*
- **01:45–02:02 (`s016_ch08` & `s017_ch08`)**: **CÒN LỖI NẶNG** — tách rõ thành 2 dòng theo hiện trạng từng cảnh trong bảng lỗi dưới đây.
- **01:56–02:00 (`o08`)**: **CÒN LỖI NHẸ** — vẫn ghi `Sprecher, NASA · 2025` (giống đực) cho giọng nữ, khoang tàu trôi sát/sau phụ đề. *(Giữ trong bảng lỗi).*

---

### 2. Bảng lỗi cần sửa (lượt 2)

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:14–00:19 (`s026`) | nặng | **Hình không khớp lời / sai sự kiện, sai vật (còn từ lượt 1, khớp cảnh báo ảnh ghép):** Clip mới quay Butch Wilmore đi cạnh xe mui trần đỏ trước tên lửa ULA Atlas V trên bệ phóng (tiền phóng Starliner), hoàn toàn không minh họa câu *„Frachter aus den USA und aus Russland versorgen die Station…“*. | Thay bằng tư liệu sạch watermark quay tàu vận tải Cargo Dragon/Cygnus (Mỹ) và/hoặc Progress (Nga) tiếp cận hoặc ghép nối ISS (ưu tiên giai đoạn 2024–2025). |
| 00:25–00:28 (`s027`) | nặng | **LỖI NẶNG v5.9 (mới ở cảnh đã đổi, khớp cảnh báo ảnh ghép):** Ở khung cuối (~00:28), mốc chữ bên phải của thanh dòng thời gian (`18. März 2025`) đè trực tiếp lên cổ tay/cánh tay phi hành gia đang thao tác với thiết bị thí nghiệm (*Sealed Box*). | Chọn góc máy rộng hơn, cắt kết thúc cảnh trước khi tay hạ xuống vùng thanh thời gian, hoặc đổi khung hình/clip để toàn bộ bàn tay và thiết bị nằm phía trên thanh chương. |
| 01:38–01:44 (`s015_ch08_r2`) | nặng | **Sai sự kiện / không khớp lời + LỖI NẶNG v5.9 (mới ở cảnh đã đổi, khớp cảnh báo ảnh ghép):** Thay bằng cảnh họp báo Starliner của Norm Knight kèm thẻ lower-third nguồn tiếng Anh lớn (`NASA \| NORM KNIGHT \| DIRECTOR, NASA FLIGHT OPERATIONS DIRECTORATE`) đè lên thân người, trong khi lời đang kể tàu Freedom tách ISS ngày 18/03/2025 (*„Zwei Tage später legt Freedom… ab“*). | Thay hoàn toàn bằng tư liệu NASA sạch quay tàu Crew Dragon Freedom tách khỏi ISS ngày 18/03/2025, không có thẻ họp báo. |
| 01:45–01:52 (`s016_ch08`) | nặng | **Rác tư liệu (telemetry nguồn) + LỖI NẶNG v5.9 (còn từ lượt 1, biểu hiện mới, khớp cảnh báo ảnh ghép):** Chữ/số telemetry của nguồn (`DFLT 48`, `54:23`, `OFF - DISARM`, tọa độ…) hiện dày đặc ở 4 cạnh khung hình, chồng trực tiếp lên thanh dòng thời gian (`Okt. 2024`, `18. März 2025`), lọt vào dải 40 px sát đáy và cọ sát/chồng vùng logo R ở góc phải trên. | Dùng bản feed sạch không telemetry, hoặc phóng cắt (crop/zoom) đủ mạnh để loại bỏ toàn bộ viền chữ telemetry và vùng chữ góc phải trên mà vẫn giữ trọn khoang tàu và 4 dù. |
| 01:53–02:02 (`s017_ch08`) | nặng | **Rác tư liệu đè logo kênh (còn từ lượt 1):** Logo NASA nguồn (biểu tượng hình cầu + chữ NASA) vẫn còn nguyên ở góc phải trên, chồng trực tiếp lên logo R của kênh xuyên suốt cảnh flycam đàn cá heo và đoạn O-Ton `o08`. | Phóng cắt nhẹ (crop/zoom ~12–15%) để đẩy logo NASA ra khỏi góc phải trên (nhân tiện dịch nhẹ khung lên trên để khoang tàu thoáng hơn khỏi hộp phụ đề) hoặc thay bản feed sạch. |
| 00:53–01:02 (`s049`) | nhẹ | **Nhịp cảnh hơi dài / trễ nhịp (còn từ lượt 1):** Ảnh trong ISS giữ nguyên ~10 s; lời nhắc *„Crew Dragon“* ở ~01:01 nhưng tới 01:03 mới cắt sang tàu. | Cắt sớm cảnh Crew Dragon (01:03) về khoảng 01:00–01:01 cho khớp từ khóa. |
| 01:08–01:09 | nhẹ | **Chuyển nhịp nhạc `[RẼ]` (còn từ lượt 1):** Ngay trước đoạn chuyển sang phỏng vấn CNN (*„Knapp fünf Wochen vor der Landung“*), nhạc nền vẫn giữ nhịp đều liên tục, chưa có khoảng hạ/ngắt ngắn. | Hạ hoặc tắt nhạc ngắn (~0,5–1 s) ngay trước câu 01:09 rồi mới vào lại nhẹ hơn. |
| 01:56–02:00 (`o08`) | nhẹ | **Chi tiết phụ đề O-Ton (còn từ lượt 1):** Nhãn ghi `Sprecher, NASA · 2025` (giống đực) trong khi giọng trên băng là giọng **nữ** (*„And splashdown, Crew-9 back on Earth!“*). Ở 01:58–02:00 khoang tàu trôi sát/sau hộp phụ đề. | Đổi nhãn thành `Sprecherin, NASA · 2025` (cập nhật trong `oton.yaml` nếu quy ước cho phép); dịch nhẹ khung lên khi xử lý crop logo NASA ở trên. |

---

### 3. Nhận xét nhanh & Bảng điểm (thang 100)
- **Thẻ & tên chương:** Tên chương `Neun Monate` (00:00–00:02) đúng luật (không có "KAPITEL"/số). Hai thẻ mốc `30. Januar 2025 · Außeneinsatz US-EVA 92` (00:29) và `16. März 2025 · Ankunft Crew-10` (01:34) chính xác, bổ sung thông tin mới, đọc rõ ở 480p, không đè chủ thể.
- **Minh họa / SVG:** Không có cảnh minh họa/SVG trong chương này (100% tư liệu thật).
- **Giọng đọc & âm thanh:** Giọng Konrad rõ, tự nhiên, không nuốt chữ/lặp chữ, đọc đúng toàn bộ tên riêng theo `lexicon_ok.md`. Nhạc nền cân bằng tốt dưới giọng và tắt gọn khi vào O-Ton `o08` (chỉ thiếu nhịp ngắt nhỏ ở `[RẼ]` 01:08–01:09). Phụ đề O-Ton không ngoặc kép, khớp lời gốc.

| Mục | Điểm | Ghi chú |
|---|---:|---|
| Hình khớp lời, đúng lúc | 14/25 | Trừ mạnh 2 cảnh lệch hẳn (`s026`, `s015_ch08_r2`), trừ nhẹ nhịp `s049`. |
| Âm thanh (nhạc, SFX, O-Ton) | 18/20 | Tốt, `o08` rõ và tắt nhạc sạch; trừ nhẹ `[RẼ]` 01:08–01:09. |
| Chữ trên hình | 8/15 | Trừ `s027` (v5.9 đè tay), `s015_ch08_r2` (lower-third đè người), `s016_ch08` (telemetry đè thanh/40 px đáy), `o08` (`Sprecher`). |
| Chuyển động, điểm cắt, không rác tư liệu | 8/15 | Cắt mượt hơn; trừ rác telemetry `s016_ch08`, logo NASA chồng logo R `s017_ch08`, lower-third `s015_ch08_r2`. |
| Đúng thời đại, đúng vật | 9/15 | Trừ `s026` (Atlas V/xe thay tàu hàng) và `s015_ch08_r2` (họp báo thay tàu Freedom tách trạm). |
| Giọng đọc đúng | 10/10 | Đạt chuẩn. |
| **Tổng** | **67/100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 67; LỖI NẶNG: 5
