### Báo cáo chấm gói đăng — E012 (vai `qc-package`)

#### Phạm vi kiểm tra & giới hạn
- Đã đối chiếu trực tiếp các tệp được cung cấp: `metadata.md`, `chapters.txt`, `promise.md`, `meta_check.md`, theo `docs/qc-checklist.md` và `docs/review-brief.md`.
- **Phần không kiểm tra trực tiếp được (không đoán):** không có tệp video bản dựng thật để đối chiếu mốc cắt bằng `ffprobe` (chỉ xác nhận 11/11 mốc khớp `chapters.txt`); không có `facts.md`, `footage.yaml`, `images.yaml`, `oton.yaml` nên không thể xác minh đầy đủ số lượng ảnh AI thực tế, nguồn nhạc nền, hay danh sách từng clip/giấy phép (ví dụ có ảnh CC/Wikimedia cần ghi `bearbeitet` hay không).

---

#### Bảng chấm điểm theo `docs/qc-checklist.md`

| Mục | Tối đa | Điểm | Ghi chú ngắn |
|---|---:|---:|---|
| Dòng đầu mô tả: một cảnh + câu hỏi lớn, khớp lời hứa, không lộ cú lật | 25 | 17 | Dòng đầu chưa có cảnh + thời điểm; đoạn 2 lộ cơ chế kỹ thuật và kết quả bỏ phiếu. |
| Chương cụ thể, mốc khớp bản dựng | 15 | 13 | 11/11 mốc khớp `chapters.txt`; tên chương `9:44 Einstimmig` hơi lộ kết quả. |
| Quellen, Bild- und Tonmaterial, Zitate đủ và đúng | 25 | 15 | 1 lỗi nặng về tình trạng bản quyền Boeing; nguồn chung chung, thiếu mục trích dẫn (`Zitate`) cho nhân vật khác. |
| Transparenz đúng | 15 | 9 | Có khai báo giọng AI và ảnh AI, nhưng lộ tên file kỹ thuật nội bộ trong mô tả công khai. |
| Hashtag và tag đúng nội dung, không nhồi | 10 | 10 | 4 hashtag, 18 tag (263 ký tự), đúng nội dung, không nhồi, không có link, dùng đúng `[KANAL]`. |
| Tiếng Đức đúng chính tả, lời trung tính với đề nhạy cảm | 10 | 8 | Chính tả, ngoặc kép Đức (`„…“`), giọng trung tính tốt; còn 1 chỗ lệch thì và 1 chỗ lặp từ. |
| **Tổng** | **100** | **72** | **1 lỗi nặng, 7 lỗi nhẹ** |

---

#### Bảng lỗi chi tiết

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Quellen / Bild- und Tonmaterial | **Nặng** | Ghi gộp `Boeing und NASA: öffentliche Missionsarchive (Public Domain)` (tư liệu của NASA là phạm vi công cộng, còn Boeing là tập đoàn tư nhân nên không mặc nhiên là Public Domain — sai sự thật về giấy phép và dễ gây rủi ro bản quyền). | `- NASA (Public Domain, NASA Johnson Space Center, Kennedy Space Center, NASA TV)`<br>`- NASA / Boeing (über das offizielle NASA-Medienarchiv veröffentlicht, gemäß NASA Media Usage Guidelines)` *(đối chiếu lại `footage.yaml` trước khi chốt)* |
| Dòng đầu mô tả | Nhẹ | Câu đầu chỉ có câu hỏi lớn (`Waren Butch Wilmore und Suni Williams wirklich auf der ISS gestrandet?`), chưa mở bằng một cảnh cụ thể có thời điểm (mốc `Juni 2024` và cảnh `200 Meter vor der Station` bị đẩy xuống tận câu 3). | `Juni 2024, rund 200 Meter vor der ISS: Beim ersten Crewflug des Boeing Starliner fallen nacheinander Triebwerke aus. Waren Butch Wilmore und Suni Williams wirklich im All gestrandet?` |
| Mô tả (không lộ cú lật) | Nhẹ | Đoạn 2 tiết lộ sớm nguyên nhân kỹ thuật (`Teflon-Dichtungen`, `Hitze der „Doghouses“`) — trái nguyên tắc không spoiler của `promise.md` — và lộ luôn kết quả bỏ phiếu (`einstimmig`). | `Es geht um verborgene Probleme in den Triebwerksgehäusen, um Beweise, die beim Wiedereintritt verglühten, und um Tests in White Sands. Im Mittelpunkt steht die Sitzung am 24. August 2024, in der die NASA entschied, die Crew nicht mit Boeing zurückzuholen.` |
| Chương | Nhẹ | Tên chương `9:44 Einstimmig` (Đồng thuận) hơi lộ kết quả cuộc họp 24/08 thay vì giữ trung tính cho chương có bước ngoặt. | `9:44 Die Sitzung vom 24. August` *(hoặc `9:44 Die Entscheidung`)* |
| Quellen / Zitate | Nhẹ | Mục `Quellen` còn quá chung chung (`NASA-Pressekonferenzen und Statusberichte 2024–2025`), chưa nêu các mốc chính (như họp báo quyết định 24/08/2024, NASA Commercial Crew Blog) và chưa ghi rõ nguồn trích dẫn (`Zitate`) cho các nhân vật khác nếu có xuất hiện trong tập (theo `promise.md` có Steve Stich và phát biểu 02/2025). | Bổ sung chi tiết theo `facts.md` / `oton.yaml`, ví dụ:<br>`- NASA-Pressekonferenzen (u. a. 24. August 2024, 13. September 2024) und Statusberichte des Commercial Crew Program 2024–2025`<br>`- Aussagen und Zitate u. a. von Steve Stich (NASA) sowie Butch Wilmore und Suni Williams (Pressekonferenz am 31. März 2025)` |
| Transparenz | Nhẹ | Để lộ **tên file kỹ thuật nội bộ** bằng tiếng Anh `(e012_bg_orbit_dark, e012_bg_studio_dark, e012_oxline_vapor_bubbles_3d)` trong phần mô tả công khai cho khán giả. | `Drei technische Hintergrund- und Modellgrafiken (dunkler Orbit- und Studiohintergrund sowie eine 3D-Darstellung der Dampfblasenbildung) wurden KI-gestützt erstellt;` *(đối chiếu lại `images.yaml` xem đúng 3 ảnh không)* |
| Transparenz | Nhẹ | Câu `alle übrigen Aufnahmen sind reales Archivmaterial` có thể chưa chính xác nếu video có thêm đồ họa chữ, sa bàn tách nền hoặc mô hình minh họa không phải AI. | `… alle übrigen Foto- und Videoaufnahmen stammen aus realem Archivmaterial, ergänzt um sachliche Infografiken.` |
| Tiếng Đức | Nhẹ | (1) Không thống nhất thì động từ trong đoạn 2: `verformten` (quá khứ) đi cùng `verglühen` (hiện tại). (2) Trong đoạn 1 lặp nguyên cụm họ tên `Butch Wilmore und Suni Williams` (câu 1 & câu 3) và lặp từ `zurück` hai lần trong cùng câu cuối (`flog … leer zurück … kehrten … zur Erde zurück`). | (1) Đổi `verglühen` → `verglühten`.<br>(2) Đổi câu 3 dùng `mit den beiden Astronauten an Bord`; câu cuối: `Am Ende flog Starliner leer zur Erde zurück – die beiden NASA-Astronauten folgten erst nach 286 Tagen.` |

---

#### Kiểm tra nhanh các điểm đạt
- **Tiêu đề:** `Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte` (63 ký tự) khớp `promise.md` phương án #1.
- **Từ khóa chính (`Keywords`):** `Starliner` (4), `NASA` (8), `Boeing` (4), `ISS` (3) — máy xác nhận `ĐẠT`, nằm khá tự nhiên, không có câu gượng chỉ để nhồi từ khóa.
- **Link & tên kênh:** Không có link trong mô tả; giữ đúng placeholder `[KANAL]`, không lộ tên kênh `Raumzeugen`.
- **Hashtag & Tag:** 4 hashtag (`#Starliner #NASA #ISS #Boeing`) và 18 tag (263 ký tự) đúng nội dung, không nhồi.
- **Nhạy cảm & chính tả:** Không có người chết/Quốc xã; giọng văn trung tính, không giật gân; chính tả và dấu câu tiếng Đức chuẩn.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 72; LỖI NẶNG: 1
