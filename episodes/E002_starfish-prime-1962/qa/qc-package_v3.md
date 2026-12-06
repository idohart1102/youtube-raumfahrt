### Đánh giá gói đăng tập E002 (`goi-dang/metadata.md`)

**Đối chiếu dữ liệu đã đọc:** `promise.md`, `qa/meta_check.md`, `goi-dang/metadata.md`, `goi-dang/chapters.txt`, `goi-dang/thumb/README.md`, `footage.yaml`, `images.yaml`, `oton.yaml`, `facts.md`. *(Lưu ý: không truy cập mạng nên không đối chiếu trực tiếp tiêu đề bài báo gốc trên trang SRF News.)*

#### Bảng lỗi và góp ý

| Mục | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Chương cụ thể, mốc khớp bản dựng | Nhẹ | Hai tên chương „Das Ende einer Pause“ (*Hồi kết của một quãng nghỉ*) và „Ein Lichtstrahl“ (*Một tia sáng*) hơi trừu tượng so với chuẩn đặt tên cụ thể. Tuy nhiên mốc thời gian đã khớp 100% với `goi-dang/chapters.txt` và tên chương đã khóa khớp với chữ trên hình bản dựng cuối nên có thể giữ nguyên. | *(Giữ nguyên theo bản dựng; nếu làm ở tập sau nên đặt cụ thể hơn, ví dụ: „Ende des Teststopps“ / „Der Vertrag von 1963“)* |
| Quellen | Nhẹ | Chưa liệt kê nguồn cho phần Dự án K của Liên Xô (EMP Commission / IEEE 1998 trong `facts.md` mục F34) và tiêu đề bài SRF News đang lấy theo đường dẫn URL, chưa kiểm lại nguyên văn trên trang gốc. | `- Report of the Commission to Assess the Threat to the United States from Electromagnetic Pulse (EMP) Attack (2008): https://www.empcommission.org/docs/A2473-EMP_Commission-7MB.pdf` *(và kiểm lại nguyên văn tiêu đề bài SRF trước khi đăng)* |
| Ghi chú nội bộ (ngoài phần đăng YouTube) | Nhẹ | Phần đầu file `goi-dang/metadata.md` vẫn còn dòng chú thích cũ „Mốc chương là ước tính tạm...“, dù thực tế 8 mốc chương đã được cập nhật khớp hoàn toàn với `goi-dang/chapters.txt`. | *(Cập nhật ghi chú tiếng Việt đầu file để tránh người đăng hiểu nhầm mốc chưa chốt)* |

---

#### Chấm điểm theo `docs/qc-checklist.md` (Gói đăng)

1. **Dòng đầu mô tả (25/25):** Có thời điểm và hình ảnh cụ thể („8. Juli 1962, kurz vor 23 Uhr: Über Honolulu wird die Nacht zum Tag.“ — *8/7/1962, gần 23 giờ: Trên bầu trời Honolulu, đêm hóa thành ngày*) kèm câu hỏi lớn („Was passiert, wenn eine Atomwaffe im Weltraum explodiert?“ — *Chuyện gì xảy ra khi một vũ khí hạt nhân phát nổ ngoài không gian?*). Khớp lời hứa trong `promise.md`, gợi mở tò mò mà không làm lộ cú lật (vệ tinh chết, Dự án K).
2. **Chương cụ thể, mốc khớp bản dựng (14/15):** Toàn bộ 8 mốc (`0:00` đến `13:54`) khớp tuyệt đối với `goi-dang/chapters.txt`. Mốc `0:00` đổi từ „Prolog“ (*Mở đầu*) sang „Honolulu, Juli 1962“ cụ thể hơn. Các chương có cú lật („Das unsichtbare Echo“ — *Tiếng vọng vô hình*, „Telstar“, „Die andere Seite“ — *Phía bên kia*) đều trung tính, không lộ nội dung. Trừ 1 điểm nhẹ do 2 tên chương hơi trừu tượng.
3. **Quellen, Bild- und Tonmaterial, Zitate (23/25):**
   - `Bild- und Tonmaterial`: Khớp đầy đủ toàn bộ tư liệu đang dùng trong `footage.yaml` và `oton.yaml` (bỏ đúng `F06` đã loại), ghi đủ tên tác phẩm, tác giả, giấy phép kèm liên kết và ghi chú chỉnh sửa (`bearbeitet` — *đã chỉnh sửa*) cho cả 4 ảnh CC (`I11`–`I14`), nền bản đồ NASA Blue Marble (`I15`) và đồ họa tự dựng (`eigene Darstellung` — *hình tự dựng*).
   - `Zitate`: Đủ và đúng nguyên văn 2 câu trích Kennedy (`o01`, `o02`).
   - Trừ 2 điểm nhẹ cho mục `Quellen` (thiếu nguồn EMP Commission cho Dự án K và tiêu đề bài SRF chưa kiểm đối chiếu trang gốc).
4. **Transparenz (15/15):** Chính xác theo thực tế tập (`images.yaml` trống, không có ảnh AI; khai đúng giọng kể tổng hợp và nguồn tư liệu gốc). Không có tên kênh trong tiêu đề/mô tả/tag, giữ đúng chỗ `[KANAL]`.
5. **Hashtag và tag (10/10):** 3 hashtag (`#StarfishPrime #Raumfahrtgeschichte #KalterKrieg`) và 19 tag (327 ký tự) sát nội dung, không nhồi từ khóa, không giật tít.
6. **Tiếng Đức và giọng điệu (10/10):** Tiếng Đức tự nhiên, chuẩn chính tả, dấu ngoặc kép kiểu Đức (`„…“`) đúng quy chuẩn; giọng điệu khách quan, trung tính đối với đề tài vũ khí hạt nhân và tin thời sự năm 2026.

KẾT LUẬN: ĐẠT; ĐIỂM: 97; LỖI NẶNG: 0
