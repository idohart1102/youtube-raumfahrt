### Đánh giá gói đăng tập E005 (Apollo 11)

**Bảng điểm theo mục (`docs/qc-checklist.md`):**
- **Dòng đầu mô tả (cảnh + câu hỏi lớn, khớp lời hứa, không lộ cú lật):** 22/25 — Dòng đầu mở bằng cảnh có thời điểm rõ ràng (`Mondlandung, 20. Juli 1969: Im Landeanflug...`) kết hợp câu hỏi lớn (`Wer sagt jetzt in Houston „Go“?`), khớp hoàn toàn với `promise.md`. Tuy nhiên, đoạn 3 tự trả lời luôn câu hỏi kết (`: Es war ein Team.`) làm lộ ý chốt cuối tập và giảm độ tò mò; động từ `gerettet hat` cũng hơi mạnh so với lưu ý chính xác trong `promise.md`.
- **Chương cụ thể, mốc khớp bản dựng:** 15/15 — 11 chương khớp hoàn toàn với `goi-dang/chapters.txt`, tên chương cụ thể, không có chữ/số chương thừa, giữ trung tính ở các chương có cú lật (`Die falsche Entscheidung`, `Der Schalter`, `Der Nebenraum`).
- **Quellen, Bild- und Tonmaterial, Zitate đủ và đúng:** 25/25 — Đối chiếu khớp `facts.md`, `footage.yaml`, `images.yaml` và `oton.yaml`. Không có link trong mô tả (toàn bộ nguồn ghi bằng chữ), ghi rõ giấy phép (`gemeinfrei`, `CC0`) và trạng thái `bearbeitet`. Ba lời trích đúng nội dung, đúng người nói, đúng ngày (câu rút gọn của Nixon ghi rõ `sinngemäß`).
- **Transparenz đúng:** 15/15 — Khai rõ giọng kể tổng hợp và xác nhận không dùng ảnh AI (đã đối chiếu khớp `images.yaml`, toàn bộ là ảnh thật tách nền/sa bàn cách b).
- **Hashtag và tag đúng nội dung, không nhồi:** 10/10 — 3 hashtag và 18 tag (250 ký tự) sát chủ đề. Hai cảnh báo của máy trong `qa/meta_check.md` (`Apollo 11` 10 lần, `NASA` 19 lần) là do tên tài liệu/ảnh trong phần `Quellen` và `Bild- und Tonmaterial`; trong 3 đoạn văn mô tả chính, các từ khóa xuất hiện tự nhiên (`Mondlandung` 3 lần, `Apollo 11` 1 lần, `NASA` 2 lần), không có câu gượng ép.
- **Tiếng Đức đúng chính tả, lời trung tính, không có tên kênh:** 9/10 — Chính tả chuẩn, văn phong tài liệu trung tính, không xuất hiện tên kênh (giữ đúng chỗ `[KANAL]`). Có 1 chỗ diễn đạt tiếng Đức hơi gượng (`eine Antwort, die ... erzählt wird`).

### Bảng lỗi cần lưu ý

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Mô tả (đoạn 3 – không lộ kết) | Nhẹ | Tự trả lời luôn câu hỏi cuối tập (`: Es war ein Team.`) làm lộ ý chốt; từ `gerettet hat` hơi mạnh so với góc kể trong `promise.md`. | `Am Ende steht die Frage, wer die erste Mondlandung wirklich möglich gemacht hat – und warum im Kontrollraum am Ende niemand allein entschied.` |
| Tiếng Đức (đoạn 3) | Nhẹ | Cụm `eine Antwort, die bis heute bei der NASA erzählt wird` chưa tự nhiên (tiếng Đức dùng *eine Antwort geben*, còn *erzählen* đi với *Geschichte/Satz*). | (Nếu sửa theo dòng trên sẽ hết lỗi này; hoặc đổi thành: `eine Antwort, die bis heute bei der NASA weitergegeben wird` / `eine Geschichte, die bis heute bei der NASA erzählt wird`) |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
