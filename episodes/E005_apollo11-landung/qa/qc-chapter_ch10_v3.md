### Đánh giá nháp chương `ch10` ("Stop, Wait, Go") – Tập E005
- **Thời lượng**: `01:51.87` (1280×720, 30 fps; phần lời kết thúc lúc `01:32`, còn ~19,8 giây hình Mặt Trăng và nhạc giảm dần sạch chữ/nhãn cho màn hình kết).
- **Trạng thái kiểm**: Đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch10_20261207-142406/video.mp4) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/runs/qc-chapter_ch10_20261207-142406/audio.mp3). Không có tiếng gốc (`O-TON`) trong chương này. Logo R góc phải trên hiện liên tục từ đầu đến cuối; không có nhãn AI, không có `Symbolbild`, không có chữ nguồn/credit.

---

### Bảng lỗi chi tiết

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:00–00:13 | Nhẹ | Nền tên chương `Stop, Wait, Go` dùng đồ họa nét vẽ hình học đơn giản (hình chữ nhật, vòng tròn, vạch đứng) lộ đồ họa máy, khó nhận ra ngay chủ thể "bàn tiệc" ở 00:00–00:02; đoạn 00:03–00:09 giữ gần như đứng yên suốt 7 giây gây hơi chùng nhịp. | Thay bằng tư liệu thật sự kiện lễ vinh danh/tiệc chào mừng Apollo 11 tháng 8/1969 (hoặc sa bàn dùng asset PNG theo luật sa bàn) và thêm chuyển động/nhịp chuyển cảnh cho đoạn 00:03–00:09. |
| 00:14–00:18 & 00:23–00:28 | Nhẹ | Lặp đúng một bức ảnh chân dung Steve Bales hai lần chỉ cách nhau 4 giây. Bản 00:14–00:18 phóng to cháy sáng, cụt sát đỉnh đầu và còn mảng đen mờ của người xung quanh ở hai mép; bản cắt nền 00:23–00:28 (`s239`) bị ăn lẹm khuyết một mảng đen rõ ở má phải (bên phải khung hình) do ảnh gốc cháy sáng. | Chỉ giữ một lần dùng bức ảnh này (đổi 00:14–00:18 sang tư liệu/ảnh khác của Steve Bales hoặc cảnh lễ trao huy chương/phòng điều khiển); với bản cắt nền ở `s239`, lấy ảnh gốc độ tương phản tốt hơn và chỉnh lại mặt nạ + làm mềm mép (`check_cutout.py --soften`) để không khuyết mặt. |
| 00:23–00:26 (`s239`) | Nhẹ | Chú thích `Steve Bales · August 1969` là thừa: Steve Bales là nhân vật chính của cả tập (không phải lần đầu xuất hiện), chính ảnh này vừa xuất hiện ở 00:14–00:18 dưới câu giới thiệu tên ông và mốc `13. AUGUST 1969 · LOS ANGELES` cũng vừa hiện ở 00:03–00:13. Ảnh chân dung tự rõ, không thuộc diện hình khó hiểu cần chú thích. | Gỡ chú thích `Steve Bales · August 1969` ở cảnh `s239`. |
| 00:49–00:57 | Nhẹ | Lời kể nhấn mạnh "danh sách viết tay dưới tấm nhựa" (*handgeschriebene Liste... unter einer Plastikfolie*), nhưng hình là bảng 2 dòng chữ máy tính (`1201 GO` / `1202 GO`) đứng yên suốt 9 giây trên nền lưới tối — lộ đồ họa máy đơn điệu, chưa gợi chất "viết tay/tấm nhựa" và hơi chùng nhịp. | Thêm minh họa/asset gợi tờ giấy viết tay bọc nhựa hoặc rút ngắn thời lượng hiển thị bảng và cắt sang tư liệu bàn điều khiển phòng sau để giữ nhịp. |

---

### Soi riêng mục CHÚ THÍCH TRÊN HÌNH
1. **`00:22.9 s239`: `"Steve Bales · August 1969"`**
   - **Đúng sự thật**: Khớp bối cảnh sự kiện tháng 8/1969 và đúng người.
   - **Cần thiết**: **Không cần** (lỗi nhẹ đã ghi ở bảng trên) — chân dung tự rõ, lặp người không phải lần đầu và vừa chiếu đúng ảnh đó ngay trước 4 giây.
   - **Kiểu slide / hình đứng thay**: Không giống slide (1 dòng Mono gọn, rõ), không phải hình đứng thay.
2. **`01:02.6 s379`: `"Margaret Hamilton · MIT, 1969"`**
   - **Đúng sự thật**: Chính xác với bức ảnh tư liệu nổi tiếng chụp Margaret Hamilton bên chồng mã nguồn Apollo tại MIT năm 1969.
   - **Cần thiết**: **Cần thiết** — lời lúc này kể việc bà qua đời năm 2026 ở tuổi 90 trong khi ảnh chụp bà thời trẻ, nên chú thích `MIT, 1969` giúp người xem hiểu rõ mốc thời gian ảnh, tránh nhầm lẫn.
   - **Kiểu slide / hình đứng thay**: Đạt — một dòng Mono gọn góc dưới trái, có lớp nền tối nhẹ nên đọc tốt trên cỡ điện thoại dù nền tường sáng; không phải hình đứng thay.

---

### Bảng điểm (theo `docs/qc-checklist.md` – Chương)

| Mục | Điểm | Nhận xét ngắn |
|---|---:|---|
| Hình khớp lời, đúng lúc | 22/25 | Các mốc chính (Nixon, Bales, phòng điều khiển, DSKY 1202, Garman, Hamilton, bước chân Armstrong, tàu Eagle) khớp lời tốt; trừ điểm nhẹ ở bảng chữ máy 00:49–00:57 chưa gợi "viết tay/tấm nhựa" và bàn tiệc nét vẽ trừu tượng 00:00–00:09. |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20/20 | Nhạc kết nằm gọn dưới giọng đọc, không lấn giọng, nâng nhẹ mượt ở khoảng nghỉ 00:37–00:39 và fade out êm cuối tập. Không có SFX thô. |
| Chữ trên hình | 13/15 | Tên chương đúng luật (không `KAPITEL`/số), nhãn `13. AUGUST 1969 · LOS ANGELES`, `JACK GARMAN · 1944–2016` và chú thích Margaret Hamilton đều chuẩn, dễ đọc; trừ điểm chú thích thừa ở `s239`. |
| Chuyển động, điểm cắt, không rác tư liệu | 11/15 | Điểm cắt mượt, không cảnh dưới 1 giây, không rác tư liệu/viền đen, Logo R đầy đủ, tỉ lệ tư liệu thật vượt sàn tập (~64% cả chương, ~56% phần lời), vùng màn hình kết 01:32–01:51 sạch đẹp. Trừ điểm lặp ảnh Steve Bales sát nhau, mép cắt khuyết má ở `s239` và 2 đoạn đồ họa máy giữ tĩnh khá lâu. |
| Đúng thời đại, đúng vật | 15/15 | Toàn bộ tư liệu NASA 1969, chân dung nhân vật và màn hình DSKY (`VERB 05 NOUN 09`, `01202`, `PROG`) đều đúng thời đại Apollo 11 và đúng sự vật. |
| Giọng đọc đúng | 10/10 | Giọng Konrad rõ, tự nhiên; toàn bộ tên riêng (khớp `qa/lexicon_ok.md`), số liệu và ngày tháng năm (`13. August 1969`, `400.000`, `2001`, `2016`, `30. September 2026`, `90 Jahren`...) đọc chính xác, không nuốt/lặp chữ hay lỗi âm. |
| **Tổng** | **91/100** | Không có lỗi nặng; 4 lỗi nhẹ đều là điểm đánh bóng hình ảnh/chú thích. |

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0
