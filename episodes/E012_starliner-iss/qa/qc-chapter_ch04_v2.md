Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch04_20261219-015212/video.mp4) (1280×720, 30 fps, 93,8 s) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-chapter_ch04_20261219-015212/audio.mp3). Đây là **lượt chấm lại có phạm vi (lượt 2)** cho chương `ch04` (*Beweise, die verglühen*).

### 1. Tình trạng lỗi lượt trước
- **Đã hết (1 lỗi nặng — không đưa vào bảng):**
  - `01:14–01:18` (`s015`): Đã thay bằng cảnh phi hành gia làm việc trong tình trạng không trọng lực bên trong trạm ISS (có Suni Williams), khớp lời kể.
- **Còn nguyên / đổi clip nhưng vẫn lỗi nặng (7 lỗi nặng):** `s003_ch04`, `s007_ch04_b`, `s008_ch04_b`, `s055` (chưa đổi), `s055_p2`, `s013_ch04`, `s131_b`. Lưu ý: 3 clip bị loại ở lượt 1 bị đảo vị trí cho nhau (clip phóng Falcon 9 chuyển sang `s007_ch04_b`, clip 2 MC NASA TV chuyển sang `s008_ch04_b`, còn `s013_ch04` lại lọt nguyên bảng slate báo chí Boeing năm 2019).
- **Còn nguyên (5 lỗi nhẹ):** `00:00–00:05`, `00:06–00:10`, `00:17–00:22`, `00:30–00:33`, `00:34–00:56`.

### 2. Bảng lỗi hiện tại

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| `00:00–00:05` | nhẹ | **Còn từ lượt 1 — Hình lệch phép so sánh (`s001_ch04`):** Lời ví von tháo động cơ máy bay bị lỗi đưa lên bệ thử (*„Bei einem Flugzeug…“*), hình vẫn là tên lửa Atlas V + Starliner trên bệ phóng. | Giữ 2–3 s đầu làm nền tên chương hoặc thay bằng tư liệu thật kiểm tra/tháo động cơ máy bay (khai `stand_in` nội bộ, không gắn nhãn). |
| `00:06–00:10` | nhẹ | **Còn từ lượt 1 — Hình quá tối (`s002_ch04`):** Cảnh Trái Đất từ quỹ đạo rất tối, tàu chỉ là chấm nhỏ, không rõ mô-đun dịch vụ thiếu lá chắn nhiệt. | Thay bằng góc cận/trung mô-đun dịch vụ Starliner rõ sáng, hoặc gộp vào sa bàn kỹ thuật 3D ở cảnh kế tiếp. |
| `00:11–00:16` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Sai pha sự kiện & rác HUD đè logo (`s003_ch04`):** Đổi sang clip hồng ngoại (`03:54:52–03:54:57`) theo dõi khoang hồi quyển — chỉ thấy một đốm sáng đơn lẻ, **không** cho thấy mô-đun dịch vụ tách khỏi khoang và bốc cháy như lời kể. Đồng thời chữ HUD góc phải trên (`NARR`, timestamp) nằm **trực tiếp dưới logo R**, vòng tròn định vị góc dưới trái đè thanh `Juni 2024`, và cắt sang `s004_ch04` (`03:56:17`) gây trùng nguồn/jump cut. | Thay bằng sa bàn kỹ thuật 3D (PNG nền trong qua 9router hoặc ảnh thật NASA xóa nền, **cấm SVG**) thể hiện rõ khoang tách khỏi mô-đun dịch vụ; nếu dùng clip hồng ngoại ở chỗ phù hợp phải phóng/crop sạch toàn bộ HUD hai góc trên và vòng tròn góc dưới trái. |
| `00:17–00:22` | nhẹ | **Còn từ lượt 1 — Rác HUD nguồn & trễ nhịp (`s004_ch04`):** Vẫn dùng clip hồng ngoại (`03:56:17–03:56:22`) có HUD góc phải trên (`NARR`, timestamp) đè dưới logo R và vòng tròn góc dưới trái bị thanh `Juni 2024` cắt ngang; hình vẫn đang tái nhập trong khi lời đã chuyển sang ý kỹ sư phải tái hiện lỗi trên mặt đất. | Thay bằng cảnh kỹ sư/bệ thử nghiệm động cơ trên mặt đất sạch chữ nguồn (nếu giữ clip hồng ngoại ở cảnh trước thì crop sạch HUD). |
| `00:30–00:33` | nhẹ | **Còn từ lượt 1 — Hình rất tối:** Nền đen gần hoàn toàn, chỉ thấy Starliner nhỏ với 3 đèn dẫn đường khi lời nhắc 28 động cơ đẩy nhỏ. | Thay bằng ảnh/clip cận cụm vòi đẩy RCS trên mô-đun dịch vụ Starliner rõ nét (có chuyển động camera). |
| `00:34–00:56` | nhẹ | **Còn từ lượt 1 — Lặp chuỗi cảnh cùng góc lắp ráp:** Vẫn dùng 4 lát cắt cùng chuỗi cẩu khoang Starliner trong xưởng C3PF (`00:34–00:37`, `00:38–00:43`, `00:48–00:49`, `00:53–00:56`). | Khi thay `s007_ch04_b` và `s008_ch04_b`, xen thêm góc cận mô-đun dịch vụ hoặc sa bàn PNG 3D để đổi nhịp. |
| `00:44–00:47` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Sai tàu và sai nội dung (`s007_ch04_b`):** Bỏ clip MC nhưng lại thay bằng cảnh phóng tên lửa **SpaceX Falcon 9 / Crew-9**, không liên quan tới câu so sánh 20 động cơ lớn mạnh gấp 18 lần động cơ nhỏ của Starliner. | Loại bỏ clip Falcon 9. Thay bằng cảnh cận động cơ/vòi đẩy Starliner sạch chữ nguồn hoặc sa bàn 3D PNG nền trong so sánh hai nhóm động cơ (chú thích đặt vùng trống phía trên, cách đáy ≥ 180 px, cấm SVG). |
| `00:50–00:52` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Rác chữ đài truyền hình & sai nội dung (`s008_ch04_b`):** Đưa chính clip 2 bình luận viên NASA TV bị loại ở lượt 1 (`LEAH CHESHIER / LAUNCH AMERICA / JIM MAY`) sang đây; dải tên chiếm >15% khung, đè trực tiếp thân hai người và sát thanh chương. Nội dung hoàn toàn lệch với câu mô tả các hộp vòi đẩy nhô ra ngoài mô-đun dịch vụ. | Xóa hẳn clip này khỏi tập. Thay bằng góc cận ngoại thất mô-đun dịch vụ Starliner nhìn rõ các cụm vỏ hộp vòi đẩy nhô ra ngoài. |
| `00:57–01:04` | **nặng** | **Còn từ lượt 1 — Sai sự kiện, địa điểm, thời điểm (`s055`, ngay điểm `[RẼ]`):** Chưa được đổi; lời kể kỹ thuật viên lắp động cơ lên bệ thử tại **White Sands, New Mexico**, nhưng hình (8 s) vẫn là cảnh quỹ đạo tối om có lóe sáng khi Starliner rời ISS. | Thay bằng tư liệu thử nghiệm động cơ Starliner tại White Sands hoặc sa bàn kỹ thuật 3D PNG nền trong (có thể tận dụng/cắt góc từ cảnh thử tĩnh hợp lệ). |
| `01:05–01:13` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Sai sự kiện, địa điểm và sắc thái (`s055_p2`):** Thay bằng cảnh phi hành đoàn rung chuông chào đón, cười nói vui vẻ bên trong trạm ISS (9 s), trong khi lời đang mô tả chuỗi hàng trăm xung đánh lửa liên tiếp tại bãi thử White Sands. | Loại bỏ clip chào đón trên ISS. Thay bằng tư liệu động cơ trên bệ thử đang đánh lửa theo xung (hoặc sa bàn kỹ thuật 3D PNG nền trong mô phỏng chuỗi xung). |
| `01:27–01:30` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Rác tư liệu nghiêm trọng & sai thời điểm (`s013_ch04`):** Bỏ Falcon 9 nhưng lại lọt nguyên **bảng slate thông tin sản xuất/báo chí Boeing năm 2019** nền đen kèm tiêu đề tiếng Anh, `TRT 2:52`, tên, số điện thoại và email liên hệ (`rebecca.a.regan@boeing.com`...) suốt 4 giây. | Cắt bỏ hoàn toàn đoạn slate. Thay bằng cảnh vận hành bệ thử, kéo dài/cắt góc khác của cảnh thử tĩnh ở `01:19–01:26`, hoặc ảnh kỹ thuật kiểm tra động cơ sạch chữ. |
| `01:31–01:33` | **nặng** | **Đã đổi nhưng vẫn lỗi nặng — Sai đối tượng kỹ thuật trọng tâm (`s131_b`):** Đã bỏ được clip EVA và logo NASA đè logo R, nhưng thay bằng cảnh nhân viên ngồi trước laptop trong phòng điều khiển. Câu kết chương nhấn mạnh nguyên nhân vẫn nằm trong cụm „Hundehütte“ (Doghouse), hình không thể hiện được vật thể này. | Thay bằng ảnh/tư liệu kỹ thuật thật chụp cận cụm „Hundehütte“ trên mô-đun dịch vụ Starliner hoặc mô hình 3D PNG có khung 4 góc HTML/CSS chỉ vào cụm vỏ (cấm SVG). |

### 3. Ghi nhận nhanh các mục đạt
- **Âm thanh & giọng đọc (`audio.mp3`):** Giọng Konrad đọc rõ, đều, không vấp/nuốt chữ; tên riêng và con số (*Starliner, Calypso, 18-mal, Doghouses, White Sands, New Mexico, Wilmore, Williams*) khớp `lexicon_ok.md`. Nhạc nền đặt dưới giọng, không lấn, tăng nhẹ hợp lý ở `[RẼ]` (`00:57`) và kết gọn. Chương không có `O-Ton`.
- **Tên chương, thanh thời gian, logo R:** Tên chương *Beweise, die verglühen* đúng luật (không chữ `KAPITEL`/số). Thanh `Juni 2024 ——— Juli 2024` gọn, đúng mốc. Logo R có mặt liên tục từ đầu đến cuối (chỉ bị HUD nguồn che nền ở `00:11–00:22`). Không có nhãn AI, `Symbolbild`, SVG hay viền đen 4:3.
- **Cảnh khớp tốt:** `00:23–00:29` (Starliner cập bến ISS), `01:14–01:18` (phi hành gia làm việc trong ISS), `01:19–01:26` (thử tĩnh động cơ trên bệ thử).

### 4. Bảng điểm (thang 100)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 5 / 25 | 7 lỗi nặng lệch nội dung/sự kiện/vật thể + 5 lỗi nhẹ; mới chỉ khắc phục được `s015`. |
| Âm thanh (nhạc, SFX, O-Ton) | 19 / 20 | Nhạc cân bằng tốt, không lấn giọng, chuyển mượt. |
| Chữ trên hình | 8 / 15 | Trừ nặng do bảng slate tiếng Anh 2019 (`01:27–01:30`), dải tên MC NASA TV >15% khung (`00:50–00:52`) và HUD đè logo R/thanh chương (`00:11–00:22`). |
| Chuyển động, điểm cắt, không rác tư liệu | 5 / 15 | Lọt slate báo chí có số điện thoại/email, rác banner MC, 12 s HUD kèm jump cut `03:54→03:56`, lặp xưởng C3PF. |
| Đúng thời đại, đúng vật | 4 / 15 | Nhầm Falcon 9, MC NASA TV, rời ISS, lễ rung chuông ISS, slate 2019, phòng điều khiển. |
| Giọng đọc đúng | 10 / 10 | Chuẩn phát âm, tự nhiên, không lỗi kỹ thuật. |
| **Tổng** | **51 / 100** | |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 51; LỖI NẶNG: 7
