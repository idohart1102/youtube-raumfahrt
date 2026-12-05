### Chấm gói đăng tập E002 (`qc-package`)

**Phạm vi đã kiểm**: `goi-dang/metadata.md`, `qa/meta_check.md`, `promise.md`.
**Không kiểm được (chưa có / không nằm trong đầu vào)**: `goi-dang/chapters.txt` (chưa có, nên không đối chiếu được mốc chương với bản dựng thật); `facts.md`, `footage.yaml`, `oton.yaml` (không có để kiểm chéo đủ nguồn cho Dự án K, danh sách tư liệu/nhạc thực dùng và việc có phát sinh ảnh AI khi dựng hay không).

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Chương | Nặng | File `goi-dang/chapters.txt` chưa có; mốc thời gian trong `Kapitel` mới là ước tính tạm trước khi có giọng và bản dựng, không xác minh được độ khớp với bản dựng thật (lỗi vặt #19). | Sau `timeline.py`, thay toàn bộ mốc ước tính trong `Kapitel` bằng mốc thực tế từ `goi-dang/chapters.txt`, rồi chạy lại `meta_check.py` và `qc-package`. |
| Chương | Nhẹ | Hai tên chương `Das Ende einer Pause` và `Ein Lichtstrahl` hơi trừu tượng khi đọc lướt mục lục. | `1:30 Das Ende der Testpause` (hoặc `Das Ende des Teststopps`) và `13:57 Ein Lichtstrahl – die Verträge` (cập nhật mốc theo bản dựng thật). |
| Mô tả / Tiếng Đức | Nhẹ | Câu liệt kê ở đoạn 2 lồng `von … über … von … bis` rồi nối thêm hai cụm Akkusativ không có `bis zu`, đọc hơi gãy nhịp. | `Wir erzählen die Geschichte mit den Originalfilmen der US-Regierung: von zwei gescheiterten Starts über das Licht am Himmel zwischen Hawaii und Neuseeland bis hin zu einem unsichtbaren Strahlungsgürtel und dem Satelliten Telstar, der am Tag nach der Explosion startete.` |
| Quellen | Nhẹ | Dòng `Berichte von ZDF und SRF, November 2026` còn chung chung, thiếu tên bài/bản tin và ngày cụ thể. | `ZDFheute: „<Titel>“ (<Tag>. November 2026): <URL>` và `SRF News: „<Titel>“ (<Tag>. November 2026): <URL>` (ghi đúng theo `facts.md`). |
| Zitate | Nhẹ | Ghi `Fernsehansprache`, lệch nhẹ so với nguồn trong `Quellen` là bài phát biểu cả phát thanh và truyền hình (`Radio and Television Address`). | `– John F. Kennedy, Rundfunk- und Fernsehansprache vom 26. Juli 1963` |

### Điểm chi tiết
- **Dòng đầu mô tả, khớp lời hứa, không lộ cú lật**: 23/25 (mở bằng cảnh Honolulu có thời điểm rõ + câu hỏi lớn khớp tiêu đề, không lộ cú lật; trừ nhẹ do câu liệt kê ở đoạn 2).
- **Chương cụ thể, mốc khớp bản dựng**: 5/15 (lỗi nặng do thiếu `chapters.txt` và đang dùng mốc ước tính tạm).
- **Quellen, Bild- und Tonmaterial, Zitate**: 21/25 (nguồn chính phủ/khoa học và giấy phép `gemeinfrei` rõ ràng; trừ nhẹ nguồn ZDF/SRF chung chung và cách ghi `Fernsehansprache`).
- **Transparenz**: 15/15 (rõ ràng, đúng với khai báo không có ảnh AI; lưu ý cập nhật lại nếu khi dựng có phát sinh ảnh AI).
- **Hashtag và tag**: 10/10 (3 hashtag chuẩn, 19 tag bám sát nội dung, không nhồi, không tên kênh).
- **Tiếng Đức, chính tả, giọng văn trung tính**: 9/10 (đúng chính tả, trung tính với đề tài hạt nhân và thời sự 2026, giữ đúng `[KANAL]` không lộ tên kênh).

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 83; LỖI NẶNG: 1
