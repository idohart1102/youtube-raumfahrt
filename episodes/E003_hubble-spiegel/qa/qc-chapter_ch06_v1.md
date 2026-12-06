### Báo cáo chấm nháp chương `ch06` (`Fünf Ausstiege`) – Tập E003

- **Tệp đã xem/nghe trực tiếp**: [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch06_20261206-201819/video.mp4) (1280×720, 30 fps, 145,3 s) và [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch06_20261206-201819/audio.mp3) (48 kHz stereo, 145,3 s).
- **Tổng quan**: Phần âm thanh, nhạc nền, giọng đọc Konrad, chữ tên chương và logo R làm rất tốt. Chương có **1 lỗi nặng về sai vật thể** ở cao trào EVA-4 (lắp COSTAR): dùng liên tiếp 3 ảnh của camera hình cái nêm **WFPC2** minh họa cho lời khẳng định đích danh thiết bị đo sáng cũ (HSP) và **COSTAR** („die Brille“, „träge wie ein Kühlschrank“), trong khi ảnh thật của COSTAR (hộp chữ nhật lớn như tủ lạnh) lại đặt ở 02:05–02:06.

---

### Bảng lỗi theo mốc giây

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 01:27–01:28, 01:33–01:44 | **Nặng** | **Sai vật so với lời khẳng định cụ thể**: Lời kể ngày 4 lắp **COSTAR** („die Brille“, „träge wie ein Kühlschrank“) và rút thiết bị đo sáng cũ (**HSP** – hộp chữ nhật trục dọc), nhưng cả 3 ảnh (01:27–01:28, 01:33–01:35, 01:36–01:44) đều chụp **WFPC2** (camera xuyên tâm hình cái nêm màu bạc có gân chữ V, nắp che gương lấy sáng 45° ở mũi, đặt trên giá bọc vàng có chữ `JPL` – đơn vị chế tạo WFPC2). Ngược lại, ảnh thật lắp **COSTAR** (hộp chữ nhật lớn như tủ lạnh) lại bị đặt xuống đoạn tổng kết 02:05–02:06. | Đưa các ảnh cận WFPC2 (01:27–01:28, 01:36–01:44) lên đoạn 01:05–01:26 (đúng lúc lời mô tả WFPC2 „Form eines Keils“ và „empfindlicher Spiegel“). Thay đoạn 01:27–01:28 và 01:33–01:44 bằng ảnh COSTAR hiện ở 02:05–02:06 kết hợp thêm clip video/ảnh thật NASA STS-61 EVA-4 (Kathryn Thornton & Tom Akers rút HSP và đẩy hộp chữ nhật COSTAR vào khoang Hubble). |
| 01:27–01:44 | Nhẹ | **Chuỗi ảnh tĩnh dài (~18 s) làm nhịp chùng**: Dùng 4 ảnh tĩnh liên tiếp giữa hai đoạn video mượt, riêng ảnh 01:36–01:44 đứng ~9 s với chuyển động zoom rất chậm (lại lệch vật thể). | Khi thay đúng tư liệu EVA-4 (COSTAR/HSP), ưu tiên clip video quay thật của NASA STS-61 (luật „Video trước, ảnh sau“); nếu giữ ảnh tĩnh COSTAR thì giữ ≤ 4–5 s. |
| 02:11 | Nhẹ | **Cảnh quá ngắn gây nháy hình**: Cảnh cận cánh tay robot thả Hubble ở 02:11 lướt qua rất nhanh (chỉ kịp xuất hiện ở 1 mốc giây), có nguy cơ sát hoặc dưới ngưỡng cứng 1,0 s. | Kiểm tra độ dài cảnh này trong `edl.json`; kéo dài lên tối thiểu 2,5–3,0 s (cắt bớt ~1–1,5 s ở cảnh 02:07–02:10 hoặc 02:12–02:16) để hành động thả Hubble rõ ràng hơn. |

---

### Đánh giá theo từng tiêu chí (`docs/qc-checklist.md` – Chương)

| Mục | Điểm | Nhận xét ngắn |
|---|---|---|
| Hình khớp lời, đúng lúc | **18 / 25** | Đoạn 00:00–01:26 (EVA-1 cửa Hubble, EVA-2 thả cánh pin mặt trời trôi trên Trái Đất) và 01:45–02:24 (phòng điều khiển, thả Hubble, Endeavour hạ cánh đêm) khớp lời rất tốt. Bị trừ mạnh do gắn nhầm ảnh WFPC2 vào đoạn COSTAR/HSP (01:27–01:44) và đặt ảnh COSTAR xuống 02:05–02:06. |
| Âm thanh | **20 / 20** | Nhạc nền cân bằng tốt, luôn nằm dưới giọng; tắt gọn đúng chỗ trước cú rẽ `[RẼ]` tại 01:26–01:27 rồi chuyển sang nền nhạc mới mượt; SFX tiết chế; không có O-TON trong chương này. |
| Chữ trên hình | **15 / 15** | Tên chương `Fünf Ausstiege` (00:00–00:02) đúng luật (chỉ tên chương, không „KAPITEL“/số chương), đọc rõ trên nền tối. Không có nhãn loại hình, không nhãn AI, không chữ nguồn/credit. Không cần chú thích hình khó hiểu. Logo R hiện liên tục suốt chương (00:00–02:24), kể cả trên nền sáng (00:17–00:22, 02:17–02:20). |
| Chuyển động, điểm cắt, không rác tư liệu | **12 / 15** | Không có khung đen, viền đen 4:3, nhiễu băng VHS hay logo đài truyền hình; cảnh 01:59–02:04 là phần nối tiếp (không lặp đoạn) sau cảnh chen 01:57–01:58. Trừ điểm vì chuỗi 4 ảnh tĩnh 01:27–01:44 và cảnh nháy rất nhanh ở 02:11. |
| Đúng thời đại, đúng vật | **6 / 15** | Đúng thời đại (toàn bộ tư liệu thật STS-61 năm 1993), nhưng mắc **1 lỗi nặng về sai vật** ở 01:27–01:28 và 01:33–01:44 (WFPC2 thay cho HSP và COSTAR). |
| Giọng đọc đúng | **10 / 10** | Giọng Konrad rõ, tự nhiên, không nuốt chữ/lặp chữ/vỡ tiếng; các tên và thuật ngữ (`Musgrave`, `Hoffman`, `Thornton`, `Akers`, `Nicollier`, `WFPC2`, `COSTAR`, `Endeavour`, `Somalia`, `Florida`, ngày tháng và con số) khớp `qa/lexicon_ok.md`. |
| **Tổng** | **81 / 100** | Còn 1 lỗi nặng nên chưa đạt cổng. |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 1
