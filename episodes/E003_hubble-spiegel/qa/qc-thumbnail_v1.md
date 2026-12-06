# Báo cáo chấm cổng `qc-thumbnail` – Tập E003

**Tình trạng đọc file & media:**
- Thư mục chạy cách ly không có bản sao ảnh và `ffprobe` ngoài thư mục chạy bị sandbox chặn; tuy nhiên đã mở và xem trực tiếp bằng công cụ đọc file đủ 2 phương án thành phẩm tại [P1-hubble-13mm.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P1-hubble-13mm.jpg), [P2-nicollier.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P2-nicollier.jpg) cùng 2 tờ kiểm thu nhỏ 168×94 + trắng đen tương ứng của bản v5.2 tại [P1v52-hubble-13mm-check.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-nhap/P1v52-hubble-13mm-check.jpg) và [P2v52-nicollier-check.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-nhap/P2v52-nicollier-check.jpg).
- File [metadata.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/metadata.md) hiện còn là khung trống (do chạy thumbnail sớm theo luồng v4); đối chiếu tiêu đề đã duyệt („Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“ – *Kính thiên văn quan trọng nhất thế giới bị mù – chỉ vì 2 micromet*), lời hứa và lịch sử xoay vòng qua [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/promise.md), [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/facts.md), [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/script.de.md) và [so-dong-goi.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/research/so-dong-goi.md).

---

## Phương án 1: [P1-hubble-13mm.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P1-hubble-13mm.jpg) — „HUBBLE / 1,3 MM“ (Hubble / 1,3 milimet)

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Phép thử 1 giây (v5.2, mục 3.1.0) | Đạt | Che tiêu đề, nhìn 1 giây ở 168×94 nhận ra ngay tên riêng nổi tiếng „HUBBLE“ (kính Hubble) và hình trụ bạc của kính thiên văn kèm cánh tay máy trên nền Trái Đất. |
| Chủ thể sáng, chiếm 45–55% khung (mục 3.1.6) | Đạt | Khối Hubble + cánh tay máy + nền Trái Đất bên phải chiếm ~48% khung; phần trên thân kính, tay máy trắng và Trái Đất sáng rõ. Ghi chú nhẹ: bụng dưới thân trụ hơi trầm bóng đổ tự nhiên của phim 16 mm nhưng vẫn tách khối rõ, không cần nâng sáng quá tay. |
| Chữ chính, cỡ 168×94 & trắng đen (mục 3.1.3, 3.1.7) | Đạt | 3 từ („HUBBLE“ trắng `#e9eef5`, „1,3 MM“ xanh băng `#8fd3ff`), đạt cả ngưỡng ≤ 4 từ của brief và ≤ 6 từ của v5.2. Font Barlow Condensed ExtraBold > 110 px, dấu phẩy thập phân chuẩn Đức, đọc rất rõ ở 168×94 màu và trắng đen. |
| Lớp tối chuyển mượt & bỏ nhãn thời điểm (v5.1, v5.2) | Đạt | Nền tối bên trái chuyển mượt 25–35% sang ảnh, không có mép cắt cứng. Đã bỏ hoàn toàn ô nhãn thời điểm Mono trên ảnh (nhắc nhẹ: xóa dòng mô tả nhãn thời điểm cũ còn sót ở dòng 27 của [thumb-phieu.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-phieu.md) trước khi trình Sếp). |
| Góc dưới phải trống & không logo/nhãn (mục 3.1.1, 3.3) | Đạt | Vùng ~220×90 px góc dưới phải chỉ có nền mây Trái Đất, không vướng chữ hay chi tiết chính. Không có logo R, không nhãn „KI-Illustration“ (minh họa AI) hay „Symbolbild“ (ảnh đứng thay), không chữ nguồn. |
| Khớp tiêu đề & lời hứa 60 giây đầu (mục 2.3, 5.3) | Đạt | Bù đúng tên neo „HUBBLE“ vắng mặt trên tiêu đề; con số „1,3 MM“ (thấu kính bộ đo lệch 1,3 mm – F02 trong [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/facts.md#L24)) không lặp „2 Mikrometern“ (2 micromet) của tiêu đề và xuất hiện ngay dòng 38 của [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/script.de.md#L38) (< 60 giây đầu). |
| Không giật tít, không khuôn đối thủ (mục 2.1, 3.1.4) | Đạt | Không từ cấm, không vòng tròn/mũi tên giả, không màu cam/vàng hay khuôn „Gebaut für X Jahre“ (được chế tạo cho X năm) / „echte Aufnahmen“ (cảnh quay thật) của kênh khác. |
| Đúng thời đại & nguồn hợp pháp (mục 3.2, 3.3) | Đạt | Khung hình thật trích từ F05 (`NASA SVS 13082`, sứ mệnh STS-61 tháng 12/1993, phạm vi công cộng) trong [footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/footage.yaml#L31-L40), khớp vật và thời đại. |
| Biến thể xoay vòng & điểm vidIQ (mục 3.4, 3.1.6) | Đạt | Biến thể A (Vật thể), khác biến thể C của tập ngay trước E002 trên cùng bộ áo `raumzeugen`. Điểm vidIQ: **84** (≥ 80, đạt thử cỡ nhỏ) theo [vidiq_thumb.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/vidiq_thumb.md#L3). |

---

## Phương án 2: [P2-nicollier.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P2-nicollier.jpg) — „HUBBLE-RETTUNG“ (Cuộc giải cứu Hubble)

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Phép thử 1 giây (v5.2, mục 3.1.0) | Đạt | Ở 168×94 đọc ngay được từ khóa „HUBBLE-RETTUNG“ (Cuộc giải cứu Hubble) và nhận ra chân dung phi hành gia đeo tai nghe liên lạc trong khoang tàu. (Riêng phần hình mặc áo khoang lái đời thường nên ít gợi không gian vũ trụ tức thì bằng P1 nếu chưa đọc chữ, nhưng tổng thể chữ + hình vẫn đạt). |
| Chủ thể sáng, chiếm 45–55% khung (mục 3.1.6) | Đạt (góp ý nhẹ) | Chân dung Claude Nicollier bên phải chiếm ~45–48% khung. Điểm trừ nhẹ: gương mặt nằm dưới bóng trần khoang lái nên hơi trầm tối hơn đèn trần phía trên và vai áo dưới (nhất là ở bản trắng đen 168×94); nếu cần tối ưu sau này nên nâng sáng nhẹ riêng vùng mặt. |
| Chữ chính, cỡ 168×94 & trắng đen (mục 3.1.3, 3.1.7) | Đạt | 1 từ ghép ngắt 2 dòng („HUBBLE-“ trắng, „RETTUNG“ xanh băng), gạch nối đúng chính tả tiếng Đức, ≤ 4 từ (và ≤ 6 từ v5.2). Cao > 110 px, đọc rất rõ ở 168×94 màu và trắng đen. |
| Lớp tối chuyển mượt & bỏ nhãn thời điểm (v5.1, v5.2) | Đạt | Lớp tối sau chữ chuyển mượt sang phải, không lộ đường cắt dọc. Đã bỏ ô nhãn thời điểm Mono trên ảnh theo v5.2 (cần xóa dòng chữ nhãn cũ ở dòng 27 của [thumb-phieu.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-phieu.md)). |
| Góc dưới phải trống & không logo/nhãn (mục 3.1.1, 3.3) | Đạt | Vùng ~220×90 px góc dưới phải chỉ có phần vai áo và mép tài liệu mờ, không vướng chữ hay mặt chủ thể. Không logo R, không nhãn AI/Symbolbild, không chữ credit. |
| Khớp tiêu đề & lời hứa (mục 2.3, 5.3) | Đạt | Đưa tên neo „HUBBLE“ lên thumbnail, không lặp chữ tiêu đề; khớp nửa sau kịch bản (STS-61 giải cứu kính, góc DACH phi hành gia Thụy Sĩ Claude Nicollier ở ch05–ch06). Ghi chú nhẹ: chữ „RETTUNG“ (giải cứu) và nét mặt cười lộ hướng kết có hậu sớm hơn độ căng thẳng của P1. |
| Không giật tít, không khuôn đối thủ (mục 2.1, 3.1.4) | Đạt | Không từ cấm, không đồ họa cam/vàng (màu cam-đỏ của áo là màu trang phục thật trong ảnh lưu trữ NASA, hợp lệ). |
| Đúng thời đại, người thật & nguồn hợp pháp (mục 3.2, 3.3) | Đạt | Ảnh thật NASA `sts061-07-003` (F17 trong [footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/footage.yaml#L151-L160), ngày 04/12/1993 trên tàu Endeavour, phạm vi công cộng). Đúng bối cảnh sứ mệnh lịch sử, không dùng AI vẽ hay sửa mặt người thật. |
| Biến thể xoay vòng, khác hướng P1 & điểm vidIQ (mục 3.4, 3.5) | Đạt | Biến thể B (Con người), khác biến thể C của E002 và khác hướng rõ với P1 về chủ thể (người ↔ vật), bố cục (B ↔ A) và cảm xúc (nhẹ nhõm/con người ↔ tò mò con số kỹ thuật). Chân dung đặt bên phải thay vì bên trái để giữ hướng nhìn tự nhiên của ảnh gốc NASA và không lật ngược số „2“ sau lưng (hợp lý). Điểm vidIQ: **81** (≥ 80) theo [vidiq_thumb.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/vidiq_thumb.md#L4). |

---

## Xếp hạng các phương án

1. **Hạng 1 (Khuyên chọn trình Sếp làm Phương án 1): [P1-hubble-13mm.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P1-hubble-13mm.jpg)** (vidIQ 84)
   - *Lý do:* Nhận diện bối cảnh vũ trụ tức thì trong 1 giây (kính Hubble + tay máy + Trái Đất), giữ trọn sức căng tò mò của tiêu đề và nối cặp con số nhân–quả rất đắt („1,3 MM“ lệch trên mặt đất → „2 Mikrometern“ mù trên quỹ đạo) ngay từ phút đầu video.
2. **Hạng 2 (Phương án 2 khác hướng rõ để trình Sếp cùng P1): [P2-nicollier.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/P2-nicollier.jpg)** (vidIQ 81)
   - *Lý do:* Đạt mọi luật cứng và tạo đối trọng rõ ràng với P1 bằng góc con người DACH (phi hành gia Thụy Sĩ Claude Nicollier) và thông điệp giải cứu trực diện, dù độ sáng vùng mặt và sức gợi không gian vũ trụ ở cỡ nhỏ kém P1 một bậc.

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
