### Nhận xét tổng quan gói đăng E005 (`goi-dang/metadata.md`)

- **Phạm vi kiểm tra**: Đã đối chiếu trực tiếp `goi-dang/metadata.md`, `goi-dang/chapters.txt`, `promise.md` và `qa/meta_check.md`. Không có file video bản dựng, `facts.md`, `footage.yaml`, `images.yaml`, `oton.yaml` trong gói dữ liệu cung cấp, nên **chưa thể kiểm chéo trực tiếp** mốc chương với video thật, độ đầy đủ tuyệt đối của từng nguồn tư liệu và việc thực tế có dùng ảnh AI hay không.
- **Đánh giá 2 cảnh báo từ máy (`qa/meta_check.md`)**: Từ khóa `Apollo 11` (10 lần) và `NASA` (18 lần) chủ yếu nằm trong danh sách liệt kê bắt buộc ở mục `Quellen` và `Bild- und Tonmaterial`. Trong 3 đoạn mô tả chính, mỗi từ chỉ xuất hiện 1 lần → **không nhồi từ khóa**.
- **Tuân thủ luật kênh**: Tiêu đề khớp bản Sếp đã duyệt (`promise.md`), không có tên kênh (giữ đúng `[KANAL]`), không có link URL trong mô tả, 11 mốc chương khớp hoàn toàn `goi-dang/chapters.txt`, tên chương cụ thể và giữ trung tính ở các chương cú lật (`Der Schalter`, `Der Nebenraum`), tiếng Đức tự nhiên và đúng chính tả.

### Bảng lỗi

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Dòng đầu mô tả | Nhẹ | Cụm mở đầu „Mondlandung, 20. Juli 1969:“ hơi cộc lốc, có cảm giác đặt từ khóa `Mondlandung` lên đầu như nhãn. | `20. Juli 1969, kurz vor der Mondlandung: Im Landeanflug meldet der Bordcomputer von Apollo 11 einen Alarm, den an Bord niemand kennt. Wer sagt jetzt in Houston „Go“?` |
| Mô tả (đoạn 1–2) | Nhẹ | Dòng đầu đặt câu hỏi „Wer sagt jetzt in Houston ‚Go‘?“, nhưng ngay đoạn 2 đã nêu thẳng tên „Steve Bales“ và tờ giấy của „Jack Garman“, phần nào giải đáp sớm câu hỏi vừa mở (dù không lộ cú lật kỹ thuật về công tắc radar). | Giữ câu hỏi mở thiên về quyết định hoặc lược tên riêng ở đoạn 2, ví dụ đổi câu cuối đoạn 1 thành: `Abbrechen – oder „Go“ sagen?` |
| Transparenz | Nhẹ | Câu „Archivaufnahmen und Tondokumente stammen aus den oben genannten Originalquellen der NASA.“ hơi hẹp, chưa bao quát các tư liệu ngoài NASA đã liệt kê ở mục `Bild- und Tonmaterial` (Wikimedia Commons, Internet Archive Book Images / Flickr Commons). | `Die Erzählstimme in diesem Video ist synthetisch erzeugt. Archivaufnahmen und Tondokumente stammen aus den oben genannten Original- und Archivquellen. KI-generierte Bilder wurden nicht verwendet; Grafiken und Modell-Szenen sind aus echten Fotos zusammengesetzt.` |

### Chấm điểm theo `docs/qc-checklist.md` (Gói đăng)

- **Dòng đầu mô tả (cảnh + câu hỏi lớn, khớp lời hứa, không lộ cú lật)**: 22/25
- **Chương cụ thể, mốc khớp bản dựng** *(đối chiếu qua `chapters.txt`)*: 15/15
- **Quellen, Bild- und Tonmaterial, Zitate đủ và đúng**: 24/25
- **Transparenz đúng**: 13/15
- **Hashtag và tag đúng nội dung, không nhồi**: 10/10
- **Tiếng Đức đúng chính tả, lời trung tính**: 10/10

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0
