### Chấm gói đăng tập E012 (`qc-package`)

#### 1. Bảng lỗi và đề xuất sửa

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Dòng đầu mô tả (đoạn 1) | Nhẹ | Câu 3 (*„Am Ende flog Starliner leer zur Erde zurück – die beiden NASA-Astronauten folgten erst nach 286 Tagen.“*) hơi làm lộ kết cục sớm ngay phần trên nếp gấp. Dù không lộ cú lật kỹ thuật/tổ chức và tiêu đề đã nêu NASA không đưa tổ bay về bằng Boeing, cách mở *„Am Ende…“* vẫn giảm nhẹ độ tò mò (tương tự lý do `promise.md` loại vế *„ohne Crew verließ“* khỏi tiêu đề). Ngoài ra, `Wilmore und Williams` xuất hiện lần đầu ở câu 2 chưa có tên riêng (`Butch` / `Suni`). | `Die beiden NASA-Astronauten Butch Wilmore und Suni Williams kehrten erst nach 286 Tagen zurück – warum entschied sich die NASA gegen Boeing?` *(hoặc giữ nguyên nếu muốn chốt hẳn tiền đề 286 ngày, bỏ từ „Am Ende“).* |
| Mô tả (đoạn 2) | Nhẹ | Cụm *„verborgene Probleme“* (vấn đề bị che giấu) hơi gợi sắc thái cố tình giấu giếm; thực chất lỗi nằm kín bên trong vỏ *doghouse* (kỹ thuật/nhiệt). | `Es geht um verdeckte technische Probleme in den Triebwerksgehäusen, ...` |
| Chương (`Kapitel`) | Nhẹ | Tên chương `9:44 Einstimmig` (nhất trí/đồng thuận) lộ trực tiếp kết quả cuộc họp ngày 24/08/2024 (chương cú lật/quyết định). Luật C.1 yêu cầu tên chương trung tính ở chương có cú lật. | `9:44 Die Entscheidung` *(hoặc `9:44 24. August 2024`)* |
| `Quellen` & `Zitate` | Nhẹ | Dùng *„u. a.“* (trong số đó) ở cả dòng họp báo NASA lẫn dòng trích dẫn; chưa liệt kê cụ thể tên các nguồn bổ sung nếu tập có nhắc (ví dụ nguồn về hợp đồng giá cố định hay tài liệu thử nghiệm White Sands). | Liệt kê cụ thể thêm các nguồn/nhân vật trích dẫn chính nếu có trong `facts.md` và `oton.yaml` (ví dụ: bổ sung ngày/báo cáo cụ thể thay vì gộp sau `u. a.`). |

---

#### 2. Bảng điểm theo `docs/qc-checklist.md` (Gói đăng)

| Mục | Điểm | Nhận xét nhanh |
|---|---:|---|
| Dòng đầu mô tả: một cảnh cộng câu hỏi lớn, khớp lời hứa, không lộ cú lật | 22 / 25 | Có cảnh + thời điểm + địa điểm rõ (`Juni 2024, 200 Meter vor der ISS`), khớp số `200 M` trên thumbnail PA1 và có câu hỏi lớn khớp `promise.md`. Không lộ cú lật kỹ thuật (Teflon, PIT Type-A, tạm mất 6 bậc tự do). Trừ nhẹ 2 lỗi nhỏ ở bảng trên. |
| Chương cụ thể, mốc khớp bản dựng | 13 / 15 | 11/11 tên chương và mốc giây khớp tuyệt đối với `chapters.txt`. Tên chương nhìn chung cụ thể, gợi hình; trừ nhẹ vì `9:44 Einstimmig` lộ kết quả đồng thuận. |
| `Quellen`, `Bild- und Tonmaterial`, `Zitate` đủ và đúng | 23 / 25 | Không có link URL (ghi hoàn toàn bằng chữ). Đủ 3 khối chính (`Quellen`, `Bild- und Tonmaterial`, và trích dẫn gộp rõ). Khớp các mốc chính trong `promise.md` (24/08/2024, 13/09/2024, 31/03/2025, 19/02/2026). Trừ nhẹ vì còn dùng `u. a.`. |
| `Transparenz` đúng | 15 / 15 | Khai báo rõ giọng đọc là giọng tổng hợp AI (*KI-generierte synthetische Stimme*) và nêu cụ thể 3 đồ họa AI (2 nền quỹ đạo/studio + 1 mô hình 3D hiện tượng bọt hơi), phân tách rõ với tư liệu lưu trữ thật và đồ họa thông tin. |
| Hashtag và tag đúng nội dung, không nhồi | 10 / 10 | 4 hashtag (`#Starliner #NASA #ISS #Boeing`) gọn, đúng trọng tâm. 18 tag (263 ký tự) đều khớp nội dung tập, không từ khóa lạc đề, không nhãn giật gân. Từ khóa chính trong `Keywords` xuất hiện tự nhiên trong mô tả, không có câu gượng ép. |
| Tiếng Đức đúng chính tả, lời trung tính với đề nhạy cảm | 10 / 10 | Chính tả, ngữ pháp, giống danh từ và dấu câu chuẩn Duden (gạch ngang `–` có khoảng trắng, `u. a.` đúng chuẩn, dấu phẩy mệnh đề quan hệ đúng). Không có tên kênh thật, dùng đúng `[KANAL]` ở câu kêu gọi đăng ký. Đề tài không có người chết hay yếu tố Quốc xã; giọng văn khách quan, trung tính. |
| **Tổng** | **93 / 100** | **0 lỗi nặng**, 4 lỗi nhẹ. |

---

#### 3. Các phần không có file để kiểm chứng trực tiếp (không đoán)
- **Mốc chương so với bản dựng cuối**: Không có file video/audio trong gói chấm nên chỉ xác nhận khớp 100% với `chapters.txt`, chưa đối chiếu được mốc giây thực tế trong video.
- **Độ đầy đủ của `Quellen`, `Bild- und Tonmaterial` và giấy phép**: Không có `facts.md`, `footage.yaml`, `oton.yaml` nên không thể kiểm tra chéo xem tập có dùng tư liệu CC-BY cần ghi tên tác giả/bản nhạc cụ thể, hoặc tư liệu từ nguồn khác (ví dụ ULA, White Sands Test Facility, Wikimedia Commons) hay sót lời trích nào không.
- **Con số `Drei` (3) ảnh AI trong `Transparenz`**: Không có `images.yaml` hoặc `edl.json` nên chưa xác minh được số lượng ảnh AI thực tế đưa vào bản dựng.
- **Tình trạng duyệt tiêu đề / vidIQ**: `promise.md` gửi kèm vẫn ghi trạng thái *„TẠM KHÓA CHỜ SẾP DUYỆT“* và điểm vidIQ tiêu đề là `83`; không có `status.yaml` để kiểm tra chốt duyệt cuối cùng.
- **Sàn tư liệu thật riêng của tập**: Không áp dụng cho vai `qc-package` và không có `edl.json`/bảng số liệu tư liệu trong gói chấm.

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
