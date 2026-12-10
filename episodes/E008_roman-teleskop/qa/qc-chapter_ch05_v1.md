Báo cáo kiểm nháp chương **ch05 („Auf der Streichliste“)** của tập **E008** (đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261210-205029/video.mp4) 02:40 720p và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch05_20261210-205029/audio.mp3)).

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:34–00:36 | nhẹ | Chữ tiếng Anh lớn của phim nguồn NASA („Attitude Control System“) nằm giữa khung suốt ~3 giây trong khi lời chỉ nói về công sức cải tạo (*„wie viel Arbeit im Umbau steckte“*), không liên quan đến hệ thống điều khiển tư thế. | Cắt tránh đoạn có chữ tiếng Anh của clip nguồn hoặc đổi sang cảnh kỹ sư lắp ráp phòng sạch không có chữ. |
| 00:37 | nhẹ | Đầu tiếng gốc `o02` (Julie McEnery) dính một âm tiết thừa bị cắt cụt (*„…n“*) ngay trước *„um, we needed to change…“*. | Dời mốc `in` của `o02` trong `oton.yaml` trễ thêm ~0,4–0,5 giây (từ 5,35 s sang ~5,8 s) để vào sạch ngay trước *„We needed to change…“*. |
| 00:58–00:59 | nhẹ | Lời đọc *„Spiegel, Kamera“* (gương, máy ảnh) nhưng vật thể chính trong phòng sạch bị bọc kín trong lều nhựa, trong khi áp phích lớn bên trái chiếm ~25% khung lại hiện rõ gương lục giác vàng của kính James Webb („Space Telescope“), dễ gây nhầm mắt cho người xem. | Phóng cắt nhẹ sang phải để loại áp phích Webb, hoặc thay bằng cảnh thấy trực tiếp gương hoặc cụm máy ảnh của Roman. |
| 01:33–01:35 | nhẹ | Dòng chú thích tiếng Anh to của phim nguồn góc trên trái (*„First, the CORONAGRAPH INSTRUMENT is connected to the Instrument Carrier.“*) xuất hiện ~2,5–3 giây lúc lời đang nói giá tiền (*„Ein Observatorium für rund 3,5 Milliarden Dollar.“*), không liên quan đến lời và nhắc sớm thiết bị của chương 7. | Dời điểm bắt đầu clip trễ thêm ~2,5–3 giây (từ sau 01:36 khi chữ tiếng Anh đã tắt hẳn) hoặc thay cảnh khác. |
| 01:44–01:45 | nhẹ | Biển logo xanh NASA trên tường phòng sạch quét vào góc phải trên, nằm đè ngay phía sau logo kênh `R` suốt ~1,5 giây. | Cắt sớm cảnh này khoảng 1,5 giây trước khi logo NASA đi vào góc phải trên, hoặc phóng/dịch khung để tránh va logo `R`. |
| 01:51–01:59 | nhẹ | Dùng lặp nguyên bức ảnh tĩnh phòng sạch ánh đèn xanh (kính Roman + xe nâng `SKYJACK` + kỹ sư nhìn lên bên trái) đã dùng ở 01:03–01:05 (chỉ cách 46 giây) và giữ suốt ~9 giây làm hơi chùng nhịp. | Thay đoạn 01:51–01:59 bằng 1–2 cảnh tư liệu lắp ráp/thử nghiệm Roman mới chưa dùng (mỗi cảnh ~4–5 giây). |
| 02:13–02:16 | nhẹ | Trong sa bàn phòng sạch, hộp nhãn `ROCHESTER, NEW YORK / Reinraum` không chạm vào chủ thể gương nhưng mép trên hộp hơi đè lên góc dưới trái (`└`) của khung 4 góc; ngoài ra mô hình tàu Roman bên trái hơi sát thanh dòng thời gian đáy (~135–145 px quy đổi 1080p, chưa chạm chữ/thanh). | Dịch hộp nhãn `ROCHESTER, NEW YORK` sang trái/xuống thêm ~20–30 px (vẫn nằm trên thanh chương) để tách hẳn khung 4 góc, và nhích nhẹ mô hình Roman bên trái lên cao hơn một chút (cách đáy ≥ 180 px ở 1080p). |
| 02:19–02:24 | **nặng** | **Hình không khớp lời ở câu đúc kết then chốt + bảng chữ tiếng Anh lớn**: suốt 6 giây lời đang khép vòng tròn về câu hỏi tiêu đề (*„Die NRO hat ihre Spiegel hergegeben, weil sie sie nicht mehr brauchte.“*), nhưng màn hình lại hiện một trang slide PowerPoint nền trắng dày đặc chữ tiếng Anh (*„Science Definition Team #2“*, danh sách 22 nhà khoa học và sơ đồ *„AFTA“*) chiếm >55% khung, hoàn toàn không liên quan đến lời đọc. | Bỏ hoàn toàn slide `Science Definition Team #2`; thay bằng 1–2 cảnh tư liệu phòng sạch / gương Roman (hoặc ảnh tư liệu hợp lệ về cụm gương thô/nhà xưởng) khớp với ý NRO cho gương và kính sắp bị hủy. |

---

### Rà soát nhanh các hạng mục đạt yêu cầu
- **Tên chương & thẻ/thanh (v5.9)**:
  - Tên chương `Auf der Streichliste` (00:00–00:02) gọn, không có chữ „KAPITEL“ hay số chương, dễ đọc.
  - Không có nhãn AI, không có nhãn „Symbolbild“, không có dòng credit/nguồn.
  - **Thẻ thông tin 1** (`01:29.9`, `Zugesagter Start · Mai 2027`, ~3,1 s): đúng `facts.md`/kịch bản, dễ đọc trên nền tối, không đè tàu hay thanh đáy.
  - **Thẻ thông tin 2** (`02:33.7`, `Ende August 2026 · Kennedy Space Center`, ~4,6 s): đúng sự kiện, bổ sung tên địa điểm cụ thể (*Kennedy Space Center*) so với lời (*Florida*), dễ đọc, không đè tên lửa hay thanh đáy.
  - **Thanh dòng thời gian chương** (`2021 → Aug. 2026`): mảnh, gọn, chạy đều, không giống slide.
  - **Sa bàn** (00:00–00:17, 01:06–01:20, 02:00–02:16): dùng đường dẫn gập 45° và khung 4 góc đúng chuẩn v5.9, không có vòng tròn nét đứt, không chữ nào đè lên chủ thể.
- **Tiếng gốc `o02` & âm thanh**: nhạc nền nằm dưới giọng đều tay, tắt hẳn khi phát `o02` (00:37–00:48) và hạ nhịp tốt ở điểm `[RẼ]` (01:05–01:06); SFX tiết chế; phụ đề tiếng Đức đúng từng chữ với `oton.yaml`, tối đa 2 dòng, không ngoặc kép, tên `Julie McEnery · 2026` chỉ hiện ở khối đầu và đọc rõ (chỉ cần cắt gọn âm tiết thừa ở đầu clip).
- **Giọng đọc (Konrad)**: đọc chuẩn xác toàn bộ kịch bản, số liệu (`2021`, `2025`, `2026`, `2027`, `3,5 Milliarden Dollar`) và các tên đã duyệt trong `lexicon_ok.md` (`Julie McEnery`, `Roman` = „Rohmen“, `Scientific American`, `Rochester`, `NRO` = „En-Er-O“); không nuốt chữ, không lặp chữ.
- **Logo R & đúng vật/thời đại**: Logo `R` hiện liên tục ở góc phải trên suốt toàn bộ chương; mọi cảnh tàu/phòng sạch/tên lửa đều đúng kính Roman và Falcon Heavy (biển *Europa Clipper* trên tường PHSF lúc 02:25–02:28 là chi tiết phòng xử lý thực tế tại KSC, tàu ở giữa vẫn đúng là Roman).

---

### Bảng chấm điểm (thang 100, `docs/qc-checklist.md`)

| Mục | Điểm tối đa | Điểm chấm | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 16 | Trừ nặng slide `Science Definition Team #2` (02:19–02:24) và trừ nhẹ áp phích Webb (00:58–00:59) |
| Âm thanh (nhạc, SFX, tiếng gốc, phụ đề) | 20 | 19 | Nhạc/phụ đề rất tốt; trừ nhẹ âm tiết thừa đầu `o02` (00:37) |
| Chữ trên hình (tên chương, thẻ, thanh dòng thời gian, sa bàn) | 15 | 14 | 2 thẻ thông tin + thanh chương đạt chuẩn v5.9; trừ nhẹ hộp nhãn chạm khung 4 góc (02:13–02:16) |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 8 | Trừ 2 đoạn lọt chữ tiếng Anh phim nguồn (00:34, 01:33), lặp ảnh 9 giây (01:51–01:59) và logo NASA dưới logo R (01:44) |
| Đúng thời đại, đúng vật | 15 | 14 | Đúng tàu Roman, bối cảnh 2021–2026 (chỉ trừ nhẹ độ nhiễu thị giác của áp phích Webb) |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, tự nhiên, khớp `lexicon_ok.md` |
| **Tổng** | **100** | **81** | Còn 1 lỗi nặng (02:19–02:24) nên chưa đạt cổng |

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 1
