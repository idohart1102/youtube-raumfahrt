Sếp ơi, em đã chấm xong gói đăng E012. Em không sửa file nào. Ngoài các tài liệu Sếp đưa, em đã đối chiếu thêm với `render/final.mp4` (qua ffprobe), `goi-dang/de.srt`, `edl.json`, `images.yaml`, `footage.yaml` và `facts.md`.

# Chấm gói đăng E012: Starliner (qc-package, Neon Med)

**Những gì em đã kiểm:**
- **Mốc chương:** video dài 21:20,6. Câu mở của cả 10 chương trong `de.srt` khớp đúng mốc ghi trong mô tả: 1:02,2 · 2:37,2 · 4:29,2 · 6:23,6 · 7:57,4 · 9:44,5 · 11:49,7 · 14:18,2 · 16:21,8 · 18:52,3. Chương cuối bắt đầu ở 18:52, cách cuối video 2:28.
- **Ảnh AI:** `edl.json` dùng đúng 7 ảnh: 2 nền, van, gioăng phồng, đường ống có bọt hơi, và 2 ảnh hộp động cơ. Hai ảnh `e012_sm_sep_burn_3d` và `e012_sm_four_doghouses_3d` có trong kho nhưng không lên hình. Vậy chữ „Sieben“ trong mục Transparenz là đúng.
- **Footage:** tất cả là NASA Public Domain. Có một cảnh ghi nguồn „NASA/Boeing“, khớp với dòng NASA/Boeing trong mục Bild- und Tonmaterial.
- **Lời đọc so với Quellen:** phần ghi nguồn thiếu một số chỗ (xem bảng). Lời đọc có các đoạn: diễn giải phỏng vấn CNN (15:27), trích lời Isaacman trong ngoặc kép (18:47), hợp đồng cắt từ 6 xuống 4 chuyến (18:55), DLR Oberpfaffenhofen (15:07), và Airbus Bremen / ArianeGroup Lampoldshausen (19:51).

**Những gì em không thẩm được:**
- Em không xem hình video, thumbnail hay khung tên chương.
- Em không nghe nguồn nhạc. `build/audio/mix.json` không ghi nguồn nên câu „lizenzfreie bzw. eigene Produktionsbibliothek“ chưa kiểm được.
- Tỉ lệ tư liệu thật (sàn riêng của tập: cả tập ~75%, 6 phút đầu ~75%, mỗi đoạn 6 phút ~65%) không thuộc phạm vi gói đăng nên em không đo lại. Em chỉ kiểm câu Transparenz („alle übrigen … aus realem Archivmaterial“). Câu này khớp EDL.

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Quellen | Nhẹ | Thiếu nguồn cho đoạn diễn giải phỏng vấn Wilmore với CNN (Q05, lời đọc 15:27–15:49). Đây là nguồn duy nhất của ý „nicht gestrandet“. | Thêm dòng: `- Interview von Butch Wilmore mit CNN (Februar 2025), sinngemäß wiedergegeben` |
| Quellen / Zitate | Nhẹ | Isaacman được trích nguyên văn trong ngoặc kép („Wir korrigieren diese Fehler“, 18:47) và lời của ông được diễn giải (18:15–18:46), nhưng dòng Zitate không ghi tên ông. | Đổi dòng Zitate thành: `- Aussagen und Zitate u. a. von Bill Nelson, Steve Stich und Jared Isaacman (NASA) sowie Butch Wilmore und Suni Williams` |
| Quellen / Zitate | Nhẹ | Phần trong ngoặc „(Pressekonferenz am 31. März 2025)“ khiến người đọc hiểu mọi lời của Wilmore và Williams đều từ buổi này. Thực tế O-Ton của Williams (Q06) là từ họp báo trên ISS ngày 13/09/2024. | `… sowie Butch Wilmore und Suni Williams (Pressekonferenzen vom 13. September 2024 und 31. März 2025)` |
| Quellen | Nhẹ | Thiếu nguồn cho các dữ kiện ở chương cuối và chương 8: sửa đổi hợp đồng 11/2025 (F37), lịch Starliner-1 (F40), Orion ESM do Airbus/ArianeGroup làm (F43, F44), DLR Col-CC (F42). | Thêm: `- NASA: Vertragsänderung Commercial Crew (November 2025) und aktueller Zeitplan für Starliner-1` · `- ESA und DLR: Informationen zum Europäischen Servicemodul (ESM) und zum Columbus-Kontrollzentrum Oberpfaffenhofen` |
| Dòng đầu mô tả | Nhẹ | „folgten erst nach 286 Tagen“ dễ bị hiểu là 286 ngày sau khi Starliner về. Thực ra 286 ngày là cả sứ mệnh, tính từ lúc phóng (khóa M2). | `… – die beiden NASA-Astronauten kehrten erst nach insgesamt 286 Tagen im All zurück.` |
| Dòng đầu mô tả | Nhẹ | Wilmore và Williams được gọi tên trần, chưa giới thiệu là ai. Người xem chỉ đọc 1–2 dòng đầu trong ô tìm kiếm sẽ không biết đó là ai. Phần cảnh có thời điểm, câu hỏi lớn và lời hứa đều đạt. Mô tả không lộ cú lật: không nhắc PIT, mất điều khiển 6 bậc tự do hay lời nhận trách nhiệm. | `Waren die Astronauten Butch Wilmore und Suni Williams auf der ISS gestrandet?` |
| Chương | Nhẹ | „Prolog“ là tên chung chung, không cụ thể. Các chương có cú lật đều mang tên trung tính, đạt: „Die Verantwortung“, „Nach heutigem Stand“. | `0:00 Kurz vor dem Andocken` |

**Các phần không có lỗi:**
- **Transparenz đúng:** ghi giọng tổng hợp, và 7 ảnh AI khớp EDL cả về số lượng lẫn loại ảnh.
- **Hashtag và tag:** 4 hashtag và 18 tag đều đúng nội dung, không nhồi.
- **Từ khóa:** Starliner, NASA, Boeing và ISS nằm tự nhiên trong câu, không có câu gượng chỉ để lặp từ khóa.
- **Link và tên kênh:** mô tả không có link. Dòng kêu gọi đăng ký dùng ngôi du và giữ đúng placeholder `[KANAL]`.
- **Đề nhạy cảm:** tập không có người chết và không dính Quốc xã.
- **Tiếng Đức:** đúng chính tả, tự nhiên, dùng ngoặc kép kiểu Đức đúng.

**Điểm:**

| Hạng mục | Điểm |
|---|---|
| Dòng đầu mô tả | 22/25 |
| Chương | 13/15 |
| Quellen, Bild- und Tonmaterial, Zitate | 17/25 |
| Transparenz | 15/15 |
| Hashtag và tag | 10/10 |
| Tiếng Đức | 10/10 |
| **Tổng** | **87/100** |

KẾT LUẬN: ĐẠT; ĐIỂM: 87; LỖI NẶNG: 0
