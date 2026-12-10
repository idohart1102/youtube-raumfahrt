Đã xem toàn bộ hình ([video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch00_20261210-232439/video.mp4), 102,83 giây, 1280×720, 30 fps) và nghe toàn bộ tiếng ([audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch00_20261210-232439/audio.mp3), 102,83 giây) của chương `ch00` tập E008.

### Bảng lỗi theo mốc giây

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:49–00:52 | nhẹ | Cảnh minh họa/sa bàn (`3. HAUPTSPIEGEL` — gương chính thứ 3, `TEILE / 3. Gerät` — linh kiện thiết bị thứ 3) dùng 3 vòng tròn 2D xanh vẽ phẳng bằng máy làm chủ thể gương, lộ đồ họa máy và lệch đồng bộ về ánh sáng, khối, phối cảnh so với nền kho tối và chồng thùng hàng có đổ bóng bên phải (tờ luật mục 7 và 12). | Thay 3 vòng tròn vẽ phẳng bằng asset PNG gương thật tách nền hoặc asset 9router có ánh sáng/phối cảnh khớp nền kho, rồi chạy lớp đồng bộ màu/hạt chung. |
| 00:55–00:57 | nhẹ | Hình là đoạn timelapse (tua nhanh) thiết bị trong buồng thử nghiệm tròn có người/dây di chuyển liên tục, hơi lệch sắc thái với lời `"Eingelagert in einem Reinraum, ohne Aufgabe"` ("được cất giữ trong phòng sạch, không có nhiệm vụ"). | Đổi sang một cảnh tĩnh/chậm hơn về thiết bị bọc nilon lưu kho (kiểu cảnh 01:33–01:36) hoặc góc phòng sạch ít chuyển động người hơn. |
| 01:29–01:30 | nhẹ | Điểm kết tiếng gốc `o01` (Jared Isaacman) cắt hơi gắt ngay sau từ `"NASA team"`, còn lọt chút đuôi hơi/âm tiết kế tiếp trước khi chuyển sang giọng Konrad. | Cắt sớm điểm ra (`dur`) của `o01` khoảng 0,1–0,15 giây hoặc thêm fade-out 50–80 ms để dứt tiếng êm hơn. |
| 01:37–01:38 | nhẹ | Lặp lại đúng đoạn clip cẩu khung tròn có hai bồn cầu bọc giấy bạc trước bức tường lọc khí xanh (HEPA) với cùng 3 kỹ thuật viên mặc đồ phòng sạch và biển vàng `"CAUTION"` đã dùng ở `00:38–00:41` (tờ luật mục 5 và lỗi vặt #16). | Thay cảnh `01:37–01:38` bằng một cảnh phòng sạch/cẩu thiết bị Roman khác chưa dùng trong `footage.yaml`, hoặc kéo dài nhẹ cảnh `01:35–01:36` và `01:39–01:42`. |

### Nhận xét nhanh các hạng mục đạt tốt
- **Nhịp mở đầu & v5.9**: Cảnh mở tâm Ngân Hà ấn tượng; lần chuyển cảnh đầu ở ~00:05,5–00:06,0 (đúng khung 5,0–6,5 giây); thẻ hook Cấp 1 (`07.12.2026 · SAN FRANCISCO / 300 MILLIONEN STERNE / Zehn Milliarden Pixel`) bật lúc ~00:07 (≤ 7,0 giây) trên cảnh sân khấu AGU, hiện ~4 giây, đặt gọn ở vùng tối dưới trái, không chạm màn hình/diễn giả và nằm trên dải 40 px đáy.
- **Chữ trên hình & Logo R**: Chú thích kỹ thuật ở 00:49–00:52 dùng đúng kiểu neo + đường gập 45° + đoạn ngang đặt ở khoảng trống, không đè vật; phụ đề `o01` tối đa 2 dòng, không ngoặc kép, khớp `oton.yaml`, dòng `Jared Isaacman · 2026` chỉ hiện ở khối đầu và đọc rõ ở cỡ điện thoại; không có nhãn cấm (không Symbolbild, không nhãn AI, không credit/nguồn); logo R góc phải trên hiện liên tục suốt 00:00–01:42.
- **Đúng thời đại, đúng vật & giọng đọc**: Các cảnh tư liệu (ảnh tâm Ngân Hà, sân khấu AGU, gương Roman, trụ sở NRO, vệ tinh do thám Mỹ trưng bày, Viện MPIA Heidelberg, Jared Isaacman) khớp đúng lời và bối cảnh; nhạc nền dưới giọng và tắt sạch trong `o01`; giọng Konrad đọc đúng, tự nhiên và khớp danh sách đã duyệt ở `qa/lexicon_ok.md`.

### Bảng điểm (thang 100 — mục "Chương")

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Hình khớp lời, đúng lúc | 25 | 23 | Trừ 2 đ do cảnh timelapse thử nghiệm ở 00:55–00:57 hơi lệch ý "cất giữ không nhiệm vụ". |
| Âm thanh: nhạc dưới giọng, tắt đúng chỗ, SFX tiết chế, tiếng gốc rõ | 20 | 19 | Trừ 1 đ do điểm kết `o01` lúc 01:29–01:30 cắt hơi gắt. |
| Chữ trên hình | 15 | 15 | Đạt đầy đủ chuẩn v5.9, phụ đề `o01` và logo R liên tục. |
| Chuyển động, điểm cắt, không rác tư liệu | 15 | 11 | Trừ 2 đ do lặp clip 00:38–00:41 ở 01:37–01:38; trừ 2 đ do gương vẽ phẳng 2D lệch đồng bộ ở 00:49–00:52. |
| Đúng thời đại, đúng vật | 15 | 15 | Không sai vật hay sai thời đại. |
| Giọng đọc đúng | 10 | 10 | Đọc chuẩn, khớp `lexicon_ok.md`, ngữ điệu tự nhiên. |
| **Tổng** | **100** | **93** | **0 lỗi nặng, 4 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
