# Báo cáo chấm gói đăng E005 (`qc-package`)

## Đánh giá theo thang điểm (`docs/qc-checklist.md`)
- **Dòng đầu mô tả (23/25):** Có cảnh cụ thể kèm thời điểm (`Mondlandung, 20. Juli 1969`) và câu hỏi lớn (`Wer sagt jetzt in Houston „Go“?`), khớp lời hứa và không lộ cú lật kỹ thuật (`Der Schalter`). Trừ nhẹ vì đoạn 2 nêu thẳng tên Steve Bales và Jack Garman ngay sau câu hỏi `Wer sagt jetzt in Houston „Go“?`.
- **Chương cụ thể, mốc khớp bản dựng (15/15):** 11 chương khớp hoàn toàn với `goi-dang/chapters.txt`; tên chương cụ thể, các chương chứa cú lật (`Der Schalter`, `Der Nebenraum`, `Die falsche Entscheidung`) giữ trung tính.
- **Quellen, Bild- und Tonmaterial, Zitate (23/25):** Đầy đủ, không chứa link, đối chiếu khớp với `footage.yaml`, `images.yaml` và `oton.yaml` (kể cả 4 nhóm ảnh AI còn dùng sau khi đã loại `ai-bankett`). Trừ nhẹ lỗi song hành danh từ ở một dòng liệt kê ảnh NASA và ghi nhận cảnh báo kỹ thuật trường `tool` trong `images.yaml`.
- **Transparenz (15/15):** Đầy đủ và chính xác cho cả giọng tổng hợp lẫn 4 minh họa AI (`Tonbandgerät, Simulatorraum, Schreibtisch, Herzschlagkurve`), khớp phần ghi chú khi đăng.
- **Hashtag và tag (10/10):** 3 hashtag và 18 tag bám sát nội dung, không nhồi. Ba từ khóa chính (`Mondlandung` 3 lần, `Apollo 11` 1 lần, `NASA` 1 lần trong phần văn xuôi) nằm tự nhiên; cảnh báo lặp của `meta_check.md` (11 lần `Apollo 11`, 17 lần `NASA`) chỉ phát sinh từ danh sách nguồn bắt buộc ở `Quellen` và `Bild- und Tonmaterial`.
- **Tiếng Đức, chính tả, trung tính và `[KANAL]` (10/10):** Tiếng Đức tự nhiên, đúng chính tả và dấu ngoặc chuẩn (`„…“`, `‚…‘`); không có tên kênh trong bản kho, giữ đúng chỗ `[KANAL]`.

## Bảng lỗi và đề xuất chỉnh sửa

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Dòng đầu mô tả | Nhẹ | Câu hỏi ở đoạn 1 hỏi „Wer sagt jetzt in Houston ‚Go‘?“ nhưng ngay đầu đoạn 2 đã nêu đích danh Steve Bales và Jack Garman, làm hơi giảm độ mở của câu hỏi. | `Mondlandung, 20. Juli 1969: Im Landeanflug meldet der Bordcomputer von Apollo 11 einen Alarm, den an Bord niemand kennt. Wie fällt in Houston binnen Sekunden die Entscheidung zwischen Abbruch und Landung?` (tùy chọn, không bắt buộc sửa) |
| Bild- und Tonmaterial | Nhẹ | Dòng liệt kê ảnh NASA thiếu song hành ngữ pháp: ghép danh từ chỉ ảnh (`Simulator-Fotos`, `DSKY-Fotos`, `Konfigurationszeichnung`) với danh từ chỉ vật/sự kiện (`die Mondfähre „Spider“...`, `die erste Nachbesprechung...`). | `NASA: Simulator-Fotos der Apollo-11-Besatzung (Juni 1969), DSKY-Fotos, Foto der Mondfähre „Spider“ von Apollo 9 im Erdorbit (AS09-21-3199, März 1969), Foto der ersten Nachbesprechung der Apollo-11-Crew (S69-40209, 27. Juli 1969), Konfigurationszeichnung der Mondfähre (MSFC) (gemeinfrei, teils bearbeitet)` |
| Hồ sơ phụ trợ (`images.yaml`) | Nhẹ | 6 mục ảnh AI (`ai-tonband`, `ai-simraum`, `ai-schreibtisch`, `ai-ekg`, `ai-simraum-stil`, `ai-schreibtisch-stil`) khai khóa `model` thay vì `tool` như `meta_check.md` kỳ vọng (không ảnh hưởng nội dung `metadata.md`). | Không sửa tiếng Đức (bổ sung khóa `tool:` trong `images.yaml` nếu cần dọn cảnh báo máy). |

KẾT LUẬN: ĐẠT; ĐIỂM: 96; LỖI NẶNG: 0
