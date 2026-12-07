### Chấm gói đăng tập E005 (`qc-package`)

#### 1. Chấm điểm theo bảng kiểm (`docs/qc-checklist.md`)
- **Dòng đầu mô tả (25/25)**: Mở bằng cảnh có thời điểm cụ thể („Mondlandung, 20. Juli 1969: Im Landeanflug…“) kèm câu hỏi lớn („Wer sagt jetzt in Houston ‚Go‘?“); khớp lời hứa trong [promise.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/promise.md), không lộ cú lật (nguyên nhân công tắc radar/800 Hz, thực tế nhiên liệu ~45 giây, băng ghi phòng phụ).
- **Chương & mốc (15/15)**: 11 chương khớp hoàn toàn với [chapters.txt](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/goi-dang/chapters.txt); tên chương cụ thể, gọn, giữ trung tính ở các chương có cú lật (`Der Schalter`, `Der Nebenraum`, `Stop, Wait, Go`).
- **Quellen, Bild- und Tonmaterial, Zitate (23/25)**:
  - Không có link URL trong mô tả (nguồn ghi bằng chữ).
  - `Bild- und Tonmaterial` đầy đủ và khớp với [footage.yaml](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/footage.yaml), [images.yaml](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/images.yaml) và bản dựng [edl.json](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/edl.json) (đúng 4 minh họa AI được dùng: máy băng, phòng mô phỏng, bàn làm việc, đường nhịp tim; `ai-bankett` không dùng trong bản dựng nên không liệt kê là chính xác).
  - Thiếu 1 nguồn sách trong `Quellen` cho câu trích trực tiếp của Steve Bales ở ch09 (`script.de.md` dòng 478, dẫn từ Murray & Cox 1989 trong [facts.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/facts.md#L53)).
- **Transparenz (15/15)**: Khai rõ giọng tổng hợp, liệt kê đúng 4 minh họa AI cách điệu và nguồn tư liệu gốc; khớp với ghi chú tick nhãn nội dung AI khi đăng.
- **Hashtag, tag & từ khóa (10/10)**: 3 hashtag và 18 tag bám sát nội dung, không nhồi. Hai cảnh báo của máy trong [meta_check.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/qa/meta_check.md) (`Apollo 11` 10 lần, `NASA` 17 lần) đã kiểm tra: phần văn xuôi mô tả chỉ dùng `Apollo 11` 1 lần và `NASA` 1 lần, số còn lại đều nằm tự nhiên trong danh mục tên tài liệu/kho lưu trữ ở `Quellen` và `Bild- und Tonmaterial`; `Mondlandung` xuất hiện 3 lần tự nhiên.
- **Tiếng Đức, tính trung tính & tên kênh (9/10)**: Tiếng Đức tự nhiên, đúng chính tả và quy cách dấu ngoặc Đức; nội dung trung tính; không có tên kênh và có đúng chỗ giữ chỗ `[KANAL]`. Chỉ có 1 lỗi nhỏ về viết hoa không nhất quán trong `Zitate`.

#### 2. Bảng lỗi

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Quellen | Nhẹ | Kịch bản ch09 trích trực tiếp lời Steve Bales (nguồn `facts.md` F34 là sách Murray & Cox 1989) nhưng chưa liệt kê trong mục `Quellen` của [metadata.md](file:///Users/admin/orca/workspaces/8. niche Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/goi-dang/metadata.md). | Bổ sung vào `Quellen`: `- Charles Murray und Catherine Bly Cox: Apollo: The Race to the Moon (1989)` |
| Zitate | Nhẹ | Chữ `go` viết thường trong `„We're go on that alarm.“`, chưa khớp bản ghi ALSJ (`Go`) và chưa nhất quán với cách viết `„Go“` trong tiêu đề và đoạn mở đầu. | `- „We're Go on that alarm.“ – Charlie Duke, CAPCOM, 20. Juli 1969` |

*(Ghi chú ngoài mô tả: `qa/meta_check.md` có 8 cảnh báo kỹ thuật ở `images.yaml` vì ghi `model:` thay vì `tool:` cho các mục `origin: ai`; không ảnh hưởng văn bản mô tả đăng YouTube.)*

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
