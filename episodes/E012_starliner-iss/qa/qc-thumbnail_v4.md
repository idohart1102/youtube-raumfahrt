# Báo cáo QC Thumbnail — Tập E012 (`qc-thumbnail`, Space Studio Thumbnail Standard v2.1)

- **Tiêu đề đã duyệt** ([status.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/status.yaml#L8-L12), [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/promise.md#L11-L26)): *„Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“* (nghĩa: *Starliner: Vì sao NASA không đưa tổ bay về bằng tàu của Boeing* — 63 ký tự, khuôn K5).
- **Tình trạng xem trực tiếp media**: Đã mở xem trực tiếp và kiểm `ffprobe` đủ 2 phương án [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA1-starliner-200m.jpg) (`1280×720`, 312.818 byte), [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA2-doghouse-beweis.jpg) (`1280×720`, 246.579 byte) đặt cạnh 3 ảnh mẫu chuẩn [GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg), [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg) và [GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg). *(Ghi nhận rõ: trong thư mục chạy không có sẵn file phụ `*-check.jpg`; phép thử 168×94 px và tương phản sắc độ trắng đen được đánh giá trực tiếp trên hai ảnh gốc).*

---

## 1. Phương án 1 — [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA1-starliner-200m.jpg)
- **Chữ trên ảnh**: `200 M` · `STARLINER` / `STEUERUNG WEG?` *(nghĩa: 200 m · Starliner: mất điều khiển?)*

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Thông số kỹ thuật & vùng cấm `br` | ĐẠT | `1280×720` px, ~305 KB (< 2 MB). Góc dưới-phải `br` (`220×90 px`) hoàn toàn trống, không có logo kênh, nhãn AI hay ô thời điểm. |
| Chủ thể & Phần nền (`background`) | ĐẠT | Chủ thể tàu Starliner ảnh thật NASA PD ([footage.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/footage.yaml#L557-L571) `I03`, CFT 06/2024) tách nền sạch, chi tiết sắc nét, không upscale tạo sinh AI (logo NASA/Boeing sẵn trên vỏ tàu hợp lệ). Nền vũ trụ có sao và kết cấu chuyển mượt sang viền khí quyển xanh và mây Trái Đất, đồng bộ ánh sáng điện ảnh như [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg). *(Góp ý nhỏ không chặn: phần ngàm ghép ISS ở góc trên-phải còn dính theo mũi tàu từ ảnh đang ghép nối, có thể dìm tối nhẹ nếu muốn silhouette khoang tàu gọn hơn).* |
| Nhận diện `thumb_brand` DE & Chữ | ĐẠT | Barlow Condensed ExtraBold IN HOA, viền đen dày + đổ bóng chắc ở `bl`: khối `200 M` trắng lớn nhất (`stat > hook_l2 > hook_l1`), dòng 1 `STARLINER` trắng `#FFFFFF` (9 ký tự), dòng 2 `STEUERUNG WEG?` vàng rực `#FFD400` (14 ký tự). Đúng 3 từ hook (≤ 4 từ của T4), đúng 1 con số, khớp 100% Hook Sếp chốt. |
| Phụ kiện (mặc định 0 mũi tên) | ĐẠT | 0 phụ kiện, 0 mũi tên — sạch và tập trung đúng chuẩn v2.1. |
| Đối chiếu `facts.md` & Kịch bản | ĐẠT | `200 M` và tình huống mất liên tiếp động cơ / tạm mất điều khiển khớp [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md#L82-L84) (`F15`, `F16`) và xuất hiện ngay câu mở đầu giây đầu tiên của [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/script.de.md#L73-L79). |
| Curiosity Gap & Zero Spoiler | ĐẠT | Đặt câu hỏi kịch tính tại điểm chờ 200 m, giữ từ khóa neo `STARLINER` (`topic_anchor_allowed`), không lặp cụm tường thuật của tiêu đề, không lộ nguyên nhân hay kết cục bằng cả chữ lẫn hình. |
| Phép thử 1 giây (168×94 & trắng đen) | ĐẠT | Tương phản sắc độ cực cao giữa chữ trắng/vàng trên nền vũ trụ đen bên trái và thân tàu trắng sáng bên phải; che tiêu đề vẫn đọc ra ngay tàu Starliner và câu hỏi mất điều khiển ở cự ly 200 m trong 1 giây. |

- `Khớp DNA kênh (so GOLDEN_REF): 94/100`
- `Khuôn hợp chuyện (T4): PASS`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): PASS`

---

## 2. Phương án 2 — [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA2-doghouse-beweis.jpg)
- **Chữ trên ảnh**: `DIESE BOX` / `WAR SCHULD?` *(nghĩa: Cái hộp này là thủ phạm?)*

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Thông số kỹ thuật & vùng cấm `br` | ĐẠT | `1280×720` px, ~241 KB (< 2 MB). Góc dưới-phải `br` (`220×90 px`) trống, khung ngắm 4 góc nằm gọn phía trên/trái vùng thời lượng. Không logo, không nhãn AI. |
| Chủ thể & Phần nền (`background`) | ĐẠT | Ảnh thật NASA PD cắt cận trực tiếp vào hộp cách nhiệt hệ đẩy RCS (*„Doghouse“* — hộp lồi chứa động cơ đẩy) trên Module Dịch vụ Starliner với bề mặt Trái Đất phía dưới; hạt ảnh tự nhiên, không có chi tiết giả do AI upscale. Scrim tối bên trái có kết cấu mịn, chuyển mượt không mép cứng. *(Góp ý tinh chỉnh không chặn: lớp vignette tối hiện phủ hơi sâu sang bên phải làm hộp doghouse trắng hơi trầm xám; nếu nâng sáng cục bộ `spot` trong khung ngắm thêm ~15–20% thì chủ thể sẽ bật mạnh hơn nữa như [GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg)).* |
| Nhận diện `thumb_brand` DE & Chữ | ĐẠT | Barlow Condensed ExtraBold IN HOA ở `bl`: dòng 1 `DIESE BOX` trắng `#FFFFFF` (9 ký tự), dòng 2 `WAR SCHULD?` vàng rực `#FFD400` (11 ký tự), viền đen + đổ bóng sắc nét. Đúng 4 từ, 0 con số, khớp 100% Hook PA2 Sếp chốt. |
| Phụ kiện & Khác hướng (`PA1 != PA2`) | ĐẠT | Đúng 1 phụ kiện hợp khuôn T2: khung 4 góc `focus-bracket` màu vàng `#FFD400` khóa quanh hộp doghouse, 0 mũi tên. Khác hướng hoàn toàn so với PA1 về khuôn (`T2` vs `T4`), cỡ cảnh/chủ thể (cận cảnh chi tiết phần cứng vs toàn cảnh tàu) và cảm xúc (`to_mo` vs `cang_thang`). |
| Đối chiếu `facts.md` & Zero Spoiler | ĐẠT | Khớp cơ chế lỗi hộp doghouse tại [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md#L78-L90) (`F13`, `F20`, `F20a`). Câu hỏi mở, không trùng chữ nào với tiêu đề, không lộ đáp án (`Teflon`, `Hitze` / nhiệt) trên chữ hay trên hình. |
| Phép thử 1 giây (168×94 & trắng đen) | ĐẠT | Ở cỡ nhỏ và bản trắng đen, khối chữ `DIESE BOX / WAR SCHULD?` nổi rất rõ bên trái và khung ngắm 4 góc dẫn mắt ngay vào hộp linh kiện có 2 họng đẩy đen trên thân trụ tàu vũ trụ bên phải trong 1 giây. |

- `Khớp DNA kênh (so GOLDEN_REF): 85/100`
- `Khuôn hợp chuyện (T2): PASS`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): PASS`

---

## 3. Xếp hạng các phương án
1. **Hạng 1 — PA1 ([PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA1-starliner-200m.jpg)) — 94/100 (Bản khuyên dùng chính)**: Độ nổi khối, ánh sáng viền khí quyển Trái Đất, tương phản chủ thể tàu thật và sức nặng thị giác của khối `200 M` + `STARLINER / STEUERUNG WEG?` tiệm cận trực tiếp mẫu chuẩn [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg), nhận diện chủ đề tức thì trên mọi nguồn hiển thị.
2. **Hạng 2 — PA2 ([PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261218-005505/PA2-doghouse-beweis.jpg)) — 86/100 (Bản đối chiếu A/B khác hướng rõ)**: Góc điều tra bằng chứng phần cứng (`T2`) rất đắt giá cho khán giả thích mổ xẻ kỹ thuật, chữ và khung ngắm `#FFD400` sắc gọn, không có lỗi nặng (chỉ kém PA1 ở độ sáng rực của chủ thể bên phải).

KẾT LUẬN: ĐẠT; ĐIỂM: 90; LỖI NẶNG: 0
