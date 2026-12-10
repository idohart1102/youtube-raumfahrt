Báo cáo kiểm tra nháp chương **ch03 ("Hubbles Zwilling?")** của tập **E008** (đã xem toàn bộ [video.mp4](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch03_20261210-204338/video.mp4) và nghe toàn bộ [audio.mp3](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/runs/qc-chapter_ch03_20261210-204338/audio.mp3), dài 140,1 giây).

### Bảng lỗi phát hiện

| Mốc | Mức (nặng/nhẹ) | Lỗi | Cách sửa |
|---|---|---|---|
| 00:48–00:54 | **Nặng** | **Tiếng gốc `o05` cắt dư câu chưa dịch và lệch mốc phụ đề**: Sau câu *"But it's more than that."* (00:49–00:50), băng tiếng gốc của Julie McEnery chạy dư thêm ~3,5 s nguyên câu *"Roman will move and stop and be ready to take the next image very quickly"* (không có trong `oton.yaml`, không được dịch). Đồng thời phụ đề tiếng Đức bị trễ 2–3 s: lúc 00:49–00:51 vẫn giữ câu cũ (*„Auf einen Blick sieht Roman mehr als hundertmal so viel Himmel wie Hubble.“*), đến 00:52–00:54 khi cô nói câu mới thì phụ đề lại hiện *„Aber das ist nicht alles.“* — sai nội dung đang phát. | Cắt gọn `dur` của `o05` trong `oton.yaml` (từ 12,55 s xuống ~8,5–9,0 s, kết thúc ngay sau *"But it's more than that."*) và canh lại mốc 3 khối phụ đề khớp đúng nhịp câu tiếng Anh (hoặc nếu giữ câu cuối thì dịch bổ sung đầy đủ vào `sub` và canh lại mốc). |
| 02:10–02:14 | Nhẹ | **Viền đen dọc (pillarbox) và khối chữ tiếng Anh lớn**: Ảnh poster WFIRST để hở hai dải đen dọc rất rộng hai bên khung 16:9 (~35% chiều ngang), đồng thời chứa đoạn chữ tiếng Anh dài (*"This 2.4 meter telescope will search for clues..."*) chiếm > 30% khung hình suốt 5 s (vượt ngưỡng ≤ 15% và ≤ 2 s, lời chỉ nhắc tên WFIRST). | Đổi chế độ phóng cắt (`cover`) hoặc thay bằng tư liệu WFIRST/phòng sạch khác không có khối văn bản tiếng Anh dài và lấp đầy khung 16:9, xóa sạch viền đen hai bên. |
| 02:15–02:19 | Nhẹ | **Viền đen dọc (pillarbox)**: Ảnh bà Nancy Grace Roman tỉ lệ gần 4:3 đặt giữa khung 16:9, để sót hai mảng đen rất rộng ở hai mép trái/phải suốt 5 s cuối chương. | Chuyển ảnh sang chế độ `cover` (phóng lấp đầy chiều ngang 16:9, canh khung giữ trọn khuôn mặt bà ở phần trên) để bỏ viền đen hai bên. |
| 00:19–00:20 | Nhẹ | **Hình dễ nhầm kính Webb (JWST)**: Dưới câu *"Roman beobachtet vor allem im nahen Infrarot."* dùng ảnh biểu tượng "Cosmic Cliffs" (tinh vân Carina) chụp bằng kính JWST (có tia nhiễu xạ 6+2 cánh đặc trưng của gương lục giác Webb), dễ khiến khán giả hiểu nhầm là ảnh Roman chụp. | Thay bằng ảnh cận hồng ngoại thật hoặc ảnh mô phỏng hồng ngoại của chính kính Roman. |
| 00:38.3–00:41.6 | Nhẹ | **Nhịp hiện thẻ thông tin `Julie McEnery · NASA` hơi sát phụ đề tên**: Nhân vật xuất hiện từ 00:34 (đúng câu giới thiệu tên và chức danh), nhưng đến 00:38.3 mới bật thẻ nhân vật, ngay sau đó 00:42 phụ đề tiếng gốc lại hiện `Julie McEnery · 2026` (không đè nhau nhưng bị sát, lặp tên liên tiếp trong 4 giây). | Dời thẻ `Julie McEnery · NASA` lên cảnh giới thiệu đầu tiên lúc 00:34.5–00:37.8 (cũng khớp hơn với câu lời giới thiệu cô). |

### Kiểm tra các mục bắt buộc khác
- **Chú thích hình khó hiểu**: Không có (hình trong chương đều tự rõ, không cần thêm chú thích).
- **Thẻ thông tin & thanh dòng thời gian chương**:
  - `00:03.9` `Roman · Hauptspiegel 2,4 m` (3,7 s): đúng `facts.md`/kịch bản, một dòng gọn góc dưới trái, không đè thân kính Roman (nằm giữa khung), không đè thanh đáy.
  - `00:38.3` `Julie McEnery · NASA` (3,33 s): đúng sự thật, đúng người, tắt trước khi phụ đề `o05` hiện lúc 00:42 (không đè phụ đề), chỉ nên dời sớm lên 00:34.5 như nêu ở bảng lỗi.
  - Thanh chương `Hubble · 1990 → Roman · 2026`: đúng mốc lịch sử, mảnh, gọn sát đáy 40 px, không giống slide, không va chữ khác.
- **Đồ họa & thẻ v5.9 (01:00–01:09)**: Hình so sánh trường nhìn `HUBBLE 0,056° × 0,056°` và `ROMAN · 0,8° × 0,4° / mehr als der Vollmond` đạt chuẩn v5.9 — dùng khung 4 góc + đường dẫn gập 45° + hộp nhãn ở vùng trống, không vòng nét đứt, không đè chủ thể, không chạm nhau, không va logo R hay dải 40 px đáy.
- **Tên chương (00:00–00:03)**: `Hubbles Zwilling?` đúng luật (không "KAPITEL"/số chương), đọc rõ.
- **Logo R**: Hiện liên tục ở góc phải trên xuyên suốt từ 00:00 đến 02:19, không bị đồ họa hay chữ đè.
- **Âm thanh & giọng đọc Konrad**: Nhạc nền cân bằng dưới giọng, tắt dứt khoát trong đoạn tiếng gốc `o05` (00:42–00:54), SFX tiết chế. Konrad đọc đúng và nhất quán toàn bộ tên đã duyệt trong `qa/lexicon_ok.md` (`Roman` → "Rohmen", `Julie McEnery` → "Dschuli McEnery", `WFIRST` → "Weh-Först", `Teledyne`, `Hubble`) và toàn bộ con số (`2,4 m`, `0,8 × 0,4°`, `18`, `300 Megapixel`, `828 kg`, `186 kg`), không nuốt chữ hay lặp chữ.

### Chấm điểm chi tiết (Thang 100 điểm – `docs/qc-checklist.md`)
- Hình khớp lời, đúng lúc: **23/25**
- Âm thanh (nhạc, SFX, tiếng gốc & phụ đề): **14/20** *(trừ nặng do lỗi `o05`)*
- Chữ trên hình (tên chương, thẻ, thanh chương, đồ họa v5.9): **12/15**
- Chuyển động, điểm cắt, không rác tư liệu: **11/15** *(trừ do 2 cảnh pillarbox cuối)*
- Đúng thời đại, đúng vật: **14/15**
- Giọng đọc đúng: **10/10**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 84; LỖI NẶNG: 1
