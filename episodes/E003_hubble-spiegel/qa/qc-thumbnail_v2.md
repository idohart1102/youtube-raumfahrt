# Báo cáo chấm Thumbnail tập E003 (`qc-thumbnail`)

**Ghi chú kiểm tra file trực tiếp:**
- Thư mục chạy cách ly `qa/runs/qc-thumbnail_20261206-184306` không chứa bản sao ảnh và lệnh `ffprobe` bị giới hạn quyền ngoài thư mục làm việc (`Operation not permitted`). Người chấm đã mở và xem trực tiếp bằng công cụ đọc ảnh hai file phương án chốt trong `goi-dang/thumb/` là [PA1-hubble-13mm-vidiq84-vi-hubble-1-3-milimet.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/PA1-hubble-13mm-vidiq84-vi-hubble-1-3-milimet.jpg) và [PA2-nicollier-vidiq81-vi-cuoc-giai-cuu-hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb/PA2-nicollier-vidiq81-vi-cuoc-giai-cuu-hubble.jpg), ảnh ghép [thumb-chon.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-chon.jpg), cùng hai tờ kiểm thu nhỏ 168×94 và trắng đen [P1v52-hubble-13mm-check.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-nhap/P1v52-hubble-13mm-check.jpg), [P2v52-nicollier-check.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-nhap/P2v52-nicollier-check.jpg).
- File [metadata.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/metadata.md) hiện còn là khung mẫu trống (chưa điền tiêu đề và mô tả); việc đối chiếu tiêu đề duyệt „Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“ (Kính thiên văn quan trọng nhất thế giới bị mù, chỉ vì 2 micromet), lời hứa, dữ kiện và lịch sử xoay vòng được kiểm trên [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/promise.md), [thumb-phieu.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/thumb-phieu.md), [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/facts.md), [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/script.de.md) và [so-dong-goi.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/research/so-dong-goi.md).

---

## 1. Phương án 1: `PA1-hubble-13mm-vidiq84-vi-hubble-1-3-milimet.jpg`
- **Biến thể**: A – Vật thể (kính Hubble bên phải, chữ bên trái).
- **Chữ trên ảnh**: `HUBBLE` / `1,3 MM` (nghĩa tiếng Việt: Hubble / 1,3 milimet).
- **Điểm vidIQ**: 84 (ghi nhận tại [vidiq_thumb.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/vidiq_thumb.md)).

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Phép thử 1 giây & cỡ nhỏ 168×94 / trắng đen | Đạt | Che tiêu đề nhìn bản 168×94 màu và trắng đen: đọc ngay `HUBBLE` + `1,3 MM`, nhận ra ngay khối trụ kính thiên văn bọc bạc, cánh pin, tay máy và nền Trái Đất phía sau. |
| Chủ thể sáng, chiếm 45–55% khung & không mép cứng | Đạt | Tổ hợp thân kính Hubble + tay máy + nền Trái Đất chiếm ~50% khung phải, bề mặt kim loại phản sáng rõ. Lớp phủ tối `#05080f` sau chữ chuyển mượt ~25–30% chiều ngang sang ảnh, không lộ mép cắt dọc (đúng v5.1). *Góp ý nhẹ*: đỉnh ống kính chạm sát mép trên khung hình. |
| Chữ chính (số từ, font, màu, không nhãn thời điểm) | Đạt | 3 cụm từ theo khoảng trắng (`HUBBLE`, `1,3`, `MM` — đạt cả mốc ≤ 4 từ và v5.2 ≤ 6 từ). Font Barlow Condensed ExtraBold in hoa cao > 110 px, chiếm ~23% diện tích; trắng `#e9eef5` + xanh băng `#8fd3ff`, không cam/vàng; dấu phẩy thập phân chuẩn Đức (`1,3`); đã bỏ ô nhãn thời điểm Mono đúng v5.2. |
| Góc dưới phải trống (~220×90 px) | Đạt | Góc dưới phải chỉ có nền mây Trái Đất và chân thân kính, hoàn toàn trống chữ và không mất chi tiết quan trọng khi YouTube đè nhãn thời lượng. |
| Khớp tiêu đề, phiếu lời hứa & dữ kiện 60s đầu | Đạt | Tiêu đề vắng tên riêng „Hubble“ nên chữ `HUBBLE` gánh đúng điểm neo chủ đề; con số `1,3 MM` bổ sung nguyên nhân gốc (thấu kính trong thiết bị đo lệch 1,3 mm — khớp `facts.md` F02), không lặp „2 Mikrometern“ (2 micromet) của tiêu đề, và có mặt ngay trong 60 giây đầu của `script.de.md` (dòng 38). |
| Không giật tít, không khuôn đối thủ, không logo/nhãn cấm | Đạt | Không từ giật tít, không mũi tên/vòng tròn đỏ, không màu cam hay huy hiệu kiểu Sternenakte / Tiefe & Ferne; không logo R, không nhãn „Symbolbild“ (ảnh đứng thay) / „KI-Illustration“ (minh họa AI) hay chữ credit trên hình. |
| Đúng thời đại & nguồn tư liệu hợp pháp | Đạt | Khung hình thật từ băng NASA SVS 13082 (`F05` trong [footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/footage.yaml), phim 16 mm sứ mệnh SM1 tháng 12/1993, phạm vi công cộng), đúng kính Hubble và tàu Endeavour, không dùng AI. |
| Xoay vòng bố cục, tên file v5.3 & ngưỡng vidIQ | Đạt | Biến thể A khác biến thể C của tập ngay trước (E002). Điểm vidIQ 84 ≥ 80. Tên file mang đủ điểm `vidiq84` và nghĩa tiếng Việt `vi-hubble-1-3-milimet` đúng luật v5.3. |

---

## 2. Phương án 2: `PA2-nicollier-vidiq81-vi-cuoc-giai-cuu-hubble.jpg`
- **Biến thể**: B – Con người (chân dung phi hành gia Claude Nicollier bên phải, chữ bên trái; khác hướng rõ với PA1 về chủ thể người ↔ vật và cảm xúc giải cứu ↔ bí ẩn sai số kỹ thuật).
- **Chữ trên ảnh**: `HUBBLE-` / `RETTUNG` (`HUBBLE-RETTUNG`, nghĩa tiếng Việt: cuộc giải cứu Hubble).
- **Điểm vidIQ**: 81 (ghi nhận tại [vidiq_thumb.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/qa/vidiq_thumb.md)).

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Phép thử 1 giây & cỡ nhỏ 168×94 / trắng đen | Đạt | Chữ `HUBBLE-RETTUNG` nổi rõ và đọc được ngay ở 168×94 lẫn trắng đen; nhận ra ngay chân dung phi hành gia đeo tai nghe liên lạc trong khoang lái và hiểu chủ đề giải cứu kính Hubble. |
| Chủ thể sáng, chiếm 45–55% khung & không mép cứng | Đạt (nhắc nhẹ) | Chân dung đầu và vai áo của Claude Nicollier chiếm ~48% khung phải; lớp tối sau chữ chuyển mượt ~30% chiều ngang không mép cứng. *Điểm trừ nhẹ*: vùng mặt Nicollier hơi trầm trong bóng khoang tàu so với vệt đèn trần sáng mạnh sát mép trên đầu (ở bản trắng đen 168×94 độ tương phản vùng mặt hơi chìm vào nền khoang). Nếu cần tối ưu thêm ở lần sau, chỉ nên nâng nhẹ sáng vùng mặt và dìm nhẹ vệt đèn trần mà không làm bệt hay giả AI. |
| Chữ chính (số từ, font, màu, không nhãn thời điểm) | Đạt | 1 từ ghép tiếng Đức có gạch nối chuẩn chính tả (`HUBBLE-RETTUNG`, tách 2 dòng, ≤ 4 từ và ≤ 6 từ). Font Barlow Condensed ExtraBold in hoa cao > 110 px, diện tích ~25%; màu chữ trắng `#e9eef5` + xanh băng `#8fd3ff` đúng bộ áo (màu đỏ cam trên người là màu áo thật trong ảnh NASA, không phải đồ họa trang trí); không có ô nhãn thời điểm Mono đúng v5.2. |
| Góc dưới phải trống (~220×90 px) | Đạt | Góc dưới phải chỉ có phần vai áo và góc tài liệu nội thất mờ, không có chữ hay chi tiết trọng tâm bị che bởi nhãn thời lượng. |
| Khớp tiêu đề, phiếu lời hứa & khác hướng rõ với PA1 | Đạt | Mang từ khóa chủ đề `HUBBLE` (vắng trong tiêu đề) kèm `RETTUNG` (cuộc giải cứu — khớp nửa sau kịch bản sửa chữa STS-61 và vai trò người Thụy Sĩ cầm tay máy ở góc DACH), không lặp từ nào trong tiêu đề. Khác hướng rõ rệt với PA1 đúng luật v5.0 mục 3.5. *Lưu ý nhỏ*: bố cục đặt chữ trái – người phải (ngược chiều mô tả mặc định trái – phải của biến thể B ở mục 3.4, nhưng hợp hướng mắt nhân vật nhìn sang trái về phía chữ). |
| Không giật tít, không khuôn đối thủ, không AI sửa mặt | Đạt | Ảnh thật của người thật còn sống trong bối cảnh làm nhiệm vụ trên tàu (đúng mục 3.2), không qua AI hay refine, không sửa nét mặt/biểu cảm; không logo kênh, không nhãn hay chữ nguồn trên hình. |
| Đúng thời đại & nguồn tư liệu hợp pháp | Đạt | Ảnh gốc NASA `sts061-07-003` (`F17` trong [footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/footage.yaml), phạm vi công cộng), chụp ngày 04/12/1993 trên khoang lái sau tàu Endeavour đúng sứ mệnh STS-61. |
| Xoay vòng bố cục, tên file v5.3 & ngưỡng vidIQ | Đạt | Biến thể B khác biến thể C của tập ngay trước (E002) — Sếp chọn PA1 hay PA2 đều giữ đúng luật xoay vòng. Điểm vidIQ 81 ≥ 80. Tên file mang đủ `vidiq81` và `vi-cuoc-giai-cuu-hubble` đúng luật v5.3. |

---

## 3. Xếp hạng các phương án

1. **Hạng 1 (khuyên chọn): Phương án 1 – `PA1-hubble-13mm-vidiq84-vi-hubble-1-3-milimet.jpg` (vidIQ 84)**
   - Vượt trội ở phép thử 1 giây và cỡ nhỏ 168×94: hình ảnh kính thiên văn Hubble thật lơ lửng trước Trái Đất cho cảm giác vũ trụ tức thì ngay cả trước khi đọc chữ; chữ `HUBBLE` bù khuyết tên riêng cho tiêu đề, còn con số `1,3 MM` tạo độ tò mò kỹ thuật sắc gọn, đối xứng đẹp với „2 Mikrometern“ (2 micromet) trong tiêu đề mà không lặp ý.
2. **Hạng 2 (phương án đối chứng tốt): Phương án 2 – `PA2-nicollier-vidiq81-vi-cuoc-giai-cuu-hubble.jpg` (vidIQ 81)**
   - Đạt đầy đủ luật cứng và khác hướng rõ rệt (chân dung con người + góc Thụy Sĩ + cảm xúc giải cứu), rất hợp nếu Sếp muốn ưu tiên yếu tố con người hoặc chạy thử nghiệm A/B („Test & Compare“); đứng sau PA1 vì gương mặt trong khoang tàu hơi thiếu sáng nhẹ so với vệt đèn trần và bối cảnh vũ trụ ở 168×94 không bật nhanh bằng hình thân kính Hubble ngoài quỹ đạo của PA1.

*(Lưu ý cho bước kế tiếp ngoài cổng thumbnail: nhớ điền đầy đủ tiêu đề đã duyệt và mô tả vào [metadata.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/wahoo/episodes/E003_hubble-spiegel/goi-dang/metadata.md) trước khi chạy cổng `qc-package`.)*

KẾT LUẬN: ĐẠT; ĐIỂM: 92; LỖI NẶNG: 0
