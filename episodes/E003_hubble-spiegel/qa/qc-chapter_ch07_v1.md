Đã xem toàn bộ hình [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch07_20261206-202107/video.mp4) và nghe toàn bộ tiếng [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/runs/qc-chapter_ch07_20261206-202107/audio.mp3) của chương `ch07` („Das Bild“ — *Bức ảnh*, dài 84,3 giây).

### Bảng lỗi ghi nhận

| Mốc | Mức | Lỗi | Cách sửa |
|---|---|---|---|
| 00:10–00:15 | nhẹ | Góc phải trên cảnh màn hình CRT còn lọt mép màn hình phụ nền xanh có chữ giao diện tư liệu nằm ngay dưới logo R (và thanh công cụ trắng ở mép trên). | Phóng nhẹ (`zoom`/crop ~8–10%) lệch sang trái và xuống dưới để cắt sạch mép màn hình phụ dưới logo R và thanh công cụ mép trên. |
| 00:21–00:22 | nhẹ | Mép dưới khung hình ảnh ghép M100 bị lọt dòng chữ tiếng Anh gốc bị cắt nửa chừng (*„Wide Field/Planetary Camera 1“* và *„Wide Field/Planetary Camera 2“*) trước khi hiệu ứng phóng đẩy nó ra ngoài ở 00:23. | Phóng nhẹ hoặc nâng khung hình (`anchor` lên trên một chút) ngay từ đầu cảnh `p116` để cắt hẳn viền trắng và dòng chữ tiếng Anh ở mép dưới. |
| 00:21–00:24 | nhẹ | Chú thích `p116` (*„Galaxie M100 vor und nach der Reparatur, 1993“* — *Thiên hà M100 trước và sau khi sửa, 1993*) không cần thiết vì hình song song mờ/nét vốn tự rõ và lời đang đọc gần như trùng nguyên văn (*„das Zentrum der Galaxie M100, einmal vor, einmal nach der Reparatur“* — *tâm thiên hà M100, một bên trước, một bên sau khi sửa*). | Bỏ chú thích `p116` (hoặc nếu muốn làm rõ năm chụp khác năm họp báo 1994 thì chỉ rút gọn không lặp lời đọc, nhưng tốt nhất là bỏ vì ảnh tự rõ). |
| 00:30 | nhẹ | Cảnh cắt từ ảnh ghép đôi sang khung đơn ở giữa (ảnh nét M100) đúng ngay lúc lời đọc *„Rechts: Spiralarme…“* (*Bên phải: các nhánh xoắn ốc…*), khiến chữ „Rechts“ (*bên phải*) mất đối chiếu trái-phải trên màn hình. | Dời điểm cắt sang khung đơn trễ hơn khoảng 0,5–1 giây (sau chữ „Rechts“), hoặc dùng chuyển động phóng vào nửa phải của ảnh ghép đôi. |
| 00:56.5–00:57.8 | nhẹ | Đuôi clip tiếng gốc `o03` (khoảng 1 giây sau khi dứt câu) để lọt khoảnh khắc máy quay lia xuống cắt mất mặt bà Mikulski khi bà đang giơ dở tấm bảng chữ tiếng Anh *„BEFORE COSTAR“* bị nhòe rồi cắt đột ngột sang Hubble ở 00:58. | Cắt đuôi cảnh `o03` sớm hơn khoảng 0,8–1 giây (ngay sau khi bà dứt câu *„is over“* và hạ mắt xuống), chuyển sang cảnh Hubble sớm hơn một nhịp. |
| 01:08–01:13 | nhẹ | Mô hình 3D Hubble xoay trên nền xám rất sáng/trắng tạo cú chói gắt ngay sau nền đen kịt của Hubble Deep Field (01:07) rồi lại về không gian tối (01:14); hình xoay vỏ ngoài cũng hơi chung chung với câu *„Spätere Instrumente haben die Korrektur gleich eingebaut“* (*Các thiết bị sau này đã gắn sẵn bộ hiệu chỉnh*). | Đổi nền mô hình 3D sang nền tối/lưới sa bàn đồng bộ với phong cách kênh, hoặc thay bằng tư liệu thật cận cảnh thiết bị/bảo trì Hubble để tránh cú lóe sáng trắng. |

### Soi riêng chú thích trên hình (`CHÚ THÍCH TRÊN HÌNH`)
- **00:20.9 `p116` — „Galaxie M100 vor und nach der Reparatur, 1993“** (*Thiên hà M100 trước và sau khi sửa, 1993*):
  1. **Đúng sự thật với hình và kịch bản?** Có — cả hai ảnh M100 đều được chụp trong năm 1993 (ảnh trước sửa tháng 11/1993, ảnh sau sửa ngày 31/12/1993) rồi NASA công bố tại họp báo ngày 13/01/1994, nên ghi `1993` không sai sự thật.
  2. **Có cần thiết không?** Không (**lỗi nhẹ**) — hình ghép mờ/nét tự rõ và chú thích lặp gần nguyên văn câu đang đọc.
  3. **Có giống slide không?** Không — một dòng ngắn font Mono góc dưới trái, mờ vào/ra gọn, không hộp to/gạch đầu dòng/tiêu đề.
  4. **Hình đứng thay?** Không áp dụng (đây là ảnh thật của chính thiên hà M100).

### Các mục đạt tốt
- **Âm thanh & tiếng gốc (`o03`)**: Nhạc nền êm dưới giọng, hạ và tắt sạch hoàn toàn trong suốt tiếng gốc của Barbara Mikulski (00:45.5–00:56), vào lại mượt ở 00:56.5; không SFX ồn. Phụ đề `o03` đúng lời, tối đa 2 dòng, không ngoặc kép, dòng tên + năm (`Barbara Mikulski · 1994`) chỉ hiện ở khối đầu và đọc rõ cỡ điện thoại. Không có người nói vô danh trong chương.
- **Chữ & logo**: Thẻ tên chương ở 00:00–00:02 chỉ ghi *„Das Bild“* (*Bức ảnh*), không có „KAPITEL“ hay số chương. Không có nhãn „Symbolbild“, nhãn báo AI, chữ nguồn/credit hay dấu FALSCH. Logo R hiện liên tục từ 00:00 đến cuối chương (vẫn thấy rõ có quầng nhẹ trên nền sáng 01:08–01:13). Hình minh họa gương dự phòng *„Kodak“* ở 01:20–01:23 rõ ràng, đúng chất minh họa lưới tối.
- **Thời đại & vật thể**: Chuẩn xác toàn bộ (STScI Baltimore 1993, họp báo NASA 01/1994, ảnh M100, Pillars of Creation, Hubble Deep Field, ảnh đi bộ không gian tháo COSTAR năm 2009 có chữ COSTAR trên thiết bị). Đặc biệt động tác giơ ngón tay minh họa kích thước kính áp tròng của bà Mikulski khớp rất tốt với lời ở 00:41–00:44.
- **Giọng đọc**: Konrad đọc chuẩn xác toàn bộ kịch bản, số, ngày tháng (*13. Januar 1994*, *2009*) và tên riêng (*Baltimore*, *M100*, *Barbara Mikulski*, *Hubble Deep Field*, *COSTAR*, *Smithsonian*) khớp hoàn toàn với [lexicon_ok.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/lexicon_ok.md), không nuốt chữ, không lặp, không vỡ tiếng.

### Bảng chấm điểm (thang 100)

| Mục | Điểm | Ghi chú |
|---|---|---|
| Hình khớp lời, đúng lúc | 23/25 | -1 điểm cắt ngay chữ „Rechts“ (00:30); -1 hình 3D xoay vỏ ngoài hơi chung chung (01:08–01:13) |
| Âm thanh | 20/20 | Cân bằng tốt, tắt nhạc sạch khi có `o03`, phụ đề đúng luật |
| Chữ trên hình | 11/15 | -2 chú thích `p116` thừa và lặp lời; -1 chữ tiếng Anh bị cắt mép dưới (00:21–00:22); -1 chữ giao diện màn hình phụ dưới logo R (00:10–00:15) |
| Chuyển động, điểm cắt, không rác tư liệu | 13/15 | -1 đuôi clip `o03` cắt dở dang bảng „BEFORE COSTAR“ (00:56.5–00:57.8); -1 cú lóe nền xám trắng ở cảnh 3D (01:08–01:13) |
| Đúng thời đại, đúng vật | 15/15 | Chính xác toàn bộ chương |
| Giọng đọc đúng | 10/10 | Đọc chuẩn, mượt, khớp từ điển đã duyệt |
| **Tổng** | **92/100** | 0 lỗi nặng, 6 lỗi nhẹ |

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
