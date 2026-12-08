### Báo cáo chấm gói đăng (qc-package) — Tập E007 (`parmitano-eva23`)

**Phạm vi kiểm tra:** Đã đọc trực tiếp `goi-dang/metadata.md`, `goi-dang/chapters.txt`, `qa/meta_check.md`, `promise.md` và đối chiếu với `script.de.md`, `footage.yaml`, `images.yaml`, `oton.yaml`.
**Lưu ý giới hạn:** Phiên này không mở video/audio bản dựng cuối nên chỉ đối chiếu được mốc chương giữa `metadata.md` và `goi-dang/chapters.txt` (khớp 11/11 chương), không kiểm trực tiếp mốc giây trên file video thành phẩm.

### Bảng lỗi và đề xuất sửa

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Mô tả (đoạn 3) | Nhẹ | Lộ gần hết các cú lật của tập: cảnh báo ở EVA-22 trên EMU 3011, nguyên nhân 8 lỗ tắc ở Fan-Pump-Separator do bộ lọc chuẩn bị dưới mặt đất, cách khắc phục (Saugpolster + Schnorchel) và việc nước tái diễn ở Kopra 2016, Maurer 2022. Đồng thời cụm `Wasser im Raumanzug` lặp lại ở 2 câu liền nhau. | `Im Untersuchungsbericht der NASA (MIB 2014) zeigt sich später, welche Rolle frühere Hinweise auf Wasser im Raumanzug spielten – und wo die eigentliche Ursache für den Defekt an EMU 3011 lag. Außerdem geht es darum, wie die NASA und die ESA auf den Beinahe-Unfall reagierten und ob das Problem mit Wasser im Raumanzug bei späteren Einsätzen an der ISS endgültig gelöst werden konnte.` |
| Mô tả (đoạn 2) | Nhẹ | Ghi `Kühlwasser` hơi lộ sớm nguồn nước trước khi kịch bản loại trừ túi nước uống; cụm `ohne Funk` hơi tuyệt đối so với kịch bản (trên đường về liên lạc đứt quãng/`kaum noch da`, vào chốt gió mới `praktisch tot`). | `Während EVA-23 an der Internationalen Raumstation ISS sammelten sich rund 1,5 Liter Wasser im Helm des ESA-Astronauten Luca Parmitano. […] Als die ISS in den Erdschatten eintrat, musste Luca Parmitano blind und fast ohne Funk zurück zur Luftschleuse Quest finden.` |
| Chương | Nhẹ | Tên hai chương `13:54 Acht verstopfte Löcher` và `18:47 Wieder Wasser` hơi nghiêng về nêu kết quả ở đoạn lật/kết (tuy khớp với tên chương đã cố định trong `chapters.txt` và kịch bản). | Giữ nguyên để khớp `chapters.txt` trong bản dựng hiện tại; nếu dựng lại thẻ chương có thể cân nhắc tên trung tính hơn như `13:54 Im Labor` và `18:47 Jahre später`. |
| Quellen | Nhẹ | Đủ nguồn cho năm 2013–2015, nhưng phần cuối tập có nêu các mốc 2014 (Gerst), 2016 (Kopra) và 2022 (Maurer, dừng EVA ~7 tháng) chưa có dòng nguồn tương ứng trong `Quellen`. | Thêm 1 dòng: `- NASA / ESA: Missionsberichte und Statusmeldungen zu ISS-Außenbordeinsätzen (EVA-27, 2014; EVA-35, 2016; EVA-80, 2022)` |
| Transparenz | Nhẹ | Ghi tên công cụ nội bộ `(9router)` không có ý nghĩa với khán giả Đức; vế `auf Basis offizieller NASA-Referenzzeichnungen` bao trùm cả các ảnh nền minh họa vốn không có ảnh tham chiếu (`refs: []` trong `images.yaml`). | `Die Erzählstimme ist synthetisch erzeugt (KI-Stimme). Einzelne schematische Hintergründe und technische Schnittgrafiken in den Erklär-Sequenzen (u. a. Helm-Querschnitt, Fan-Pump-Separator, ISS-Schema, NBL-Hintergrund) wurden mithilfe von KI-Bildwerkzeugen, zum Teil auf Basis offizieller NASA-Referenzzeichnungen, erstellt; sämtliche realen Missionsaufnahmen stammen aus gemeinfreien NASA-Archiven.` |

### Bảng điểm theo tiêu chí (`docs/qc-checklist.md`)

- **Dòng đầu mô tả (cảnh + câu hỏi lớn, khớp lời hứa, không lộ cú lật):** 16/25 *(dòng đầu đạt chuẩn, có tên `Luca Parmitano`, `Außenbordeinsatz`, `ISS` trong 150 ký tự đầu; trừ điểm do đoạn 3 lộ cú lật và đoạn 2 lộ nhẹ `Kühlwasser` / `ohne Funk`)*.
- **Chương cụ thể, mốc khớp bản dựng:** 14/15 *(11/11 chương khớp `chapters.txt`, cụ thể, trừ nhẹ do 2 tên chương sau hơi lộ kết quả)*.
- **Quellen, Bild- und Tonmaterial, Zitate đủ và đúng:** 23/25 *(đủ nguồn chính, giấy phép NASA Public Domain và ESA CC BY-SA 3.0 IGO `(bearbeitet)` khớp `footage.yaml`, không có link; trừ nhẹ do thiếu dòng nguồn cho các mốc 2014–2022)*.
- **Transparenz đúng:** 13/15 *(khai báo đúng giọng tổng hợp và hình AI, giữ đúng `[KANAL]` không lộ tên kênh; trừ nhẹ do dính `(9router)` và cách diễn đạt ảnh tham chiếu)*.
- **Hashtag và tag đúng nội dung, không nhồi:** 9/10 *(5 hashtag, 15 tag chuẩn và khớp `promise.md`; trừ nhẹ do lặp cụm từ khóa ở 2 câu liền nhau đoạn 3)*.
- **Tiếng Đức đúng chính tả, lời trung tính với đề nhạy cảm:** 10/10 *(chính tả, ngữ pháp tự nhiên, giọng văn khách quan)*.

KẾT LUẬN: ĐẠT; ĐIỂM: 85; LỖI NẶNG: 0
