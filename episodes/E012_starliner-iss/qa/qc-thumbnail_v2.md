# Báo cáo QC Thumbnail — Tập E012 (`Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte` — *Starliner: Vì sao NASA không đưa tổ bay về bằng tàu của Boeing*)

- ** Chuẩn áp dụng:** Space Studio Thumbnail Standard v2.1 (`DE: E011+`), [title-thumbnail-rules.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/core/rules/title-thumbnail-rules.md), [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/promise.md), [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md).
- **File đã mở xem trực tiếp & đo `ffprobe`:**
  - [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/PA1-starliner-200m.jpg) (`1280×720`, JPEG, `292.691 bytes` ≈ 286 KB).
  - [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/PA2-doghouse-beweis.jpg) (`1280×720`, JPEG, `300.409 bytes` ≈ 293 KB).
  - 3 ảnh mẫu chuẩn v2.1: [GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg), [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg), [GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg).
  - *(Ghi chú: trong thư mục chạy không có file `*-check.jpg`; đánh giá trực tiếp trên file gốc `1280×720` kèm phép kiểm thu nhỏ `168×94` và sắc độ trắng đen).*

---

## 1. Phương án 1 — [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/PA1-starliner-200m.jpg)
Chữ trên ảnh: **`200 M`** · **`STARLINER / STEUERUNG WEG?`** (*200 m · Starliner / Mất điều khiển?*)

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Thông số kỹ thuật & trần sạch | ĐẠT | `1280×720` px, ~286 KB (< 2 MB). Không logo kênh, không nhãn AI / `Symbolbild` (*ảnh minh họa*), không ô thời điểm, góc dưới-phải `br` trống hoàn toàn. 0 phụ kiện / 0 mũi tên (đúng mặc định v2.1). |
| Nhận diện `thumb_brand` DE & chính tả | ĐẠT (cần chỉnh tỷ lệ dòng) | Font Barlow Condensed ExtraBold IN HOA, viền đen + đổ bóng sắc nét; dòng 1 trắng `#FFFFFF`, dòng 2 vàng rực `#FFD400` đúng kênh `Raumzeugen`. Đúng nguyên văn câu Hook Sếp đã chốt ở [status.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/status.yaml) (**giữ nguyên chữ, tuyệt đối không tự đổi chữ**). Tuy nhiên dòng 2 `STEUERUNG WEG?` (*mất điều khiển?*) đang cao gần bằng dòng 1 `STARLINER` — cần cho dòng 2 vàng to vượt trội hơn dòng 1 như `GOLDEN_REF_1` và `GOLDEN_REF_2`. |
| Khớp dữ kiện `facts.md` & 60 giây đầu | ĐẠT | `200 M` (*200 mét*) khớp `F16` và xuất hiện ngay câu đầu tiên (0:00) của [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/script.de.md#L73) (`Rund zweihundert Meter vor der Internationalen Raumstation...` — *Khoảng hai trăm mét trước Trạm Vũ trụ Quốc tế...*). |
| Khớp DNA kênh (Chủ thể & Nền so `GOLDEN_REF_1` / `GOLDEN_REF_2`) | **KHÔNG ĐẠT (LỖI NẶNG)** | 1) **Lớp tối (`scrim`) đè chìm nửa trái chủ thể:** Thay vì tách nền chủ thể đặt **trên** lớp scrim (`nền → gradient tối trái → chủ thể` như `GOLDEN_REF_1` và `GOLDEN_REF_2`), lớp gradient đen kéo tràn tới ~65% chiều ngang và phủ trực tiếp lên nửa trái tàu Starliner, làm nửa trái khoang lái và hộp `doghouse` (*hộp cách nhiệt cụm động cơ*) chìm hẳn trong bóng đen.<br>2) **Mảng đen phẳng trống rỗng góc trên-trái:** Toàn bộ vùng `x: 0..55%`, `y: 0..45%` phía trên chữ `200 M` là mảng đen/xám than phẳng chỉ phủ hạt noise đều, thiếu hẳn chiều sâu không gian (sao, đường cong khí quyển Trái Đất hoặc bóng trạm ISS như [thumb-plan.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/goi-dang/thumb-plan.yaml#L44) đã đề ra).<br>3) **Chủ thể tối và cụt chóp:** Chóp mũi ghép nối của Starliner bị cắt cụt ở mép trên; nửa phải thân tàu xám xỉn nằm trên nền mây xám-trắng cùng sắc độ, mất độ nổi khối điện ảnh.<br>**Cách sửa:** Dùng `real_cutout` tàu Starliner NASA PD thấy rõ dáng hình nón khoang lái + Module Dịch vụ, đặt bên phải **nằm trên** lớp scrim để 100% thân tàu sáng rõ; ghép trên nền không gian tối có đường cong khí quyển Trái Đất xanh sáng / sao (hoặc rìa trạm ISS mờ xa); phóng to khối `200 M` đẩy cao lên vùng giữa-trên bên trái như `0,002 MM` của `GOLDEN_REF_2`. |
| Khuôn hợp chuyện (`T4 Con số`) | ĐẠT | Chọn khuôn `T4 Con số` rất trúng khoảnh khắc tàu khựng lại ở mốc 200 m trước trạm ISS. `200 M` là khối chữ lớn nhất bên trái (`stat > hook_l2 > hook_l1`), Hook 3 từ (≤ 4 từ), ≤ 14 ký tự/dòng, khác khuôn với PA2 (`T2`) và tập trước. |
| Curiosity Gap & Zero Spoiler | ĐẠT | Mở câu hỏi nghịch lý trực diện, giữ từ khóa neo `STARLINER` hợp lệ (`topic_anchor_allowed`), không lặp cụm tiêu đề, không lộ đáp án kỹ thuật hay kết cục cả bằng chữ lẫn hình. |
| Phép thử 1 giây (`168×94` & trắng đen) | **KHÔNG ĐẠT (LỖI NẶNG)** | Ở `168×94 px` và bản trắng đen (che tiêu đề): chữ đọc rõ, nhưng **không nhận ra chủ thể tàu vũ trụ trong 1 giây** vì nửa trái tàu mất hút trong mảng đen, đầu tàu bị cắt cụt, còn nửa phải xám trung tính hòa lẫn vào nền mây xám cùng độ sáng (không có khoảng đen vũ trụ hay đường cong Trái Đất/trạm ISS tách viền, dễ nhìn nhầm thành khối trụ trên mây ở độ cao 200 m). **Cách sửa:** Tách nền tàu sáng rõ đặt trên nền không gian tối/đường cong Trái Đất để silhouette (*hình bóng đường viền*) tàu trắng nổi bật tức thì ở bản trắng đen. |

- `Khớp DNA kênh (so GOLDEN_REF): 68/100`
- `Khuôn hợp chuyện (T4): PASS`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): FAIL`

---

## 2. Phương án 2 — [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-202729/PA2-doghouse-beweis.jpg)
Chữ trên ảnh: **`DIESE BOX / WAR SCHULD?`** (*Cái hộp này / Là thủ phạm?*) + nhãn khung ngắm **`DOGHOUSE`** (*hộp cách nhiệt cụm động cơ đẩy*)

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| Thông số kỹ thuật & trần sạch | ĐẠT | `1280×720` px, ~293 KB (< 2 MB). Không logo kênh, không nhãn AI, góc dưới-phải `br` trống. Dùng đúng 1 phụ kiện `focus-bracket` vàng `#FFD400`, 0 mũi tên, không dấu vết upscale tạo sinh AI. |
| Nhận diện `thumb_brand` DE & chính tả | ĐẠT (cần chỉnh tỷ lệ dòng) | Font Barlow Condensed ExtraBold IN HOA, dòng 1 trắng `#FFFFFF`, dòng 2 và `focus-bracket` vàng `#FFD400` đúng chuẩn `Raumzeugen`. Đúng nguyên văn câu Hook Sếp đã chốt ở [status.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/status.yaml) (**giữ nguyên chữ Hook**). Cần tăng độ chênh cỡ chữ để dòng 2 `WAR SCHULD?` (*là thủ phạm?*) to hơn rõ rệt so với dòng 1 `DIESE BOX` (*cái hộp này*). |
| Khớp dữ kiện `facts.md` & 60 giây đầu | ĐẠT | Hộp `doghouse` trên Module Dịch vụ khớp `F13`, `F20`, `F20a` trong [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md#L78) (không chứa con số). |
| Khớp DNA kênh (Chủ thể & Nền so `GOLDEN_REF_1` / `GOLDEN_REF_3`) | **KHÔNG ĐẠT (LỖI NẶNG)** | 1) **Scrim đen đè chìm nửa thân tàu và lẹm vào vùng bằng chứng:** Lớp gradient đen phủ toàn bộ nửa trái (`x: 0..58%`) đè lên nửa trái thân tàu Starliner, làm nhãn `DOGHOUSE` nằm trên vùng thân tàu bị bôi đen và làm tối luôn cạnh trái của chính hộp `doghouse` bên trong khung ngắm.<br>2) **Mảng đen phẳng góc trên-trái:** Vùng `x: 0..48%`, `y: 0..60%` trống rỗng, đen phẳng, không có chiều sâu không gian.<br>3) **Điểm bằng chứng tối xỉn, nền chưa làm mờ:** So với `GOLDEN_REF_3` (điểm sét đánh trong khung `focus-bracket` sáng rực trên nền mây tối), hộp `doghouse` trong khung vàng đang tối xám xỉn (tối hơn cả vỏ tàu phía trên-phải và nền sa mạc/biển Đỏ sáng nét phía dưới-phải, nền mặt đất chưa được làm mờ/dìm tối theo luật khuôn `T2`).<br>**Cách sửa:** Đặt chủ thể Starliner tách nền **nằm trên** scrim tối trên bối cảnh không gian quỹ đạo tối/Trái Đất làm mờ (`blur` + dìm sáng nền); tăng sáng & tương phản cục bộ (`spot` nhẹ, không tạo sinh AI) đúng vùng hộp `doghouse` trong khung vàng `#FFD400` để chiếc hộp nổi bật nhất khung hình. |
| Khuôn hợp chuyện (`T2 Bằng chứng`) | ĐẠT | Khuôn `T2 Bằng chứng` khoanh `focus-bracket` vào hộp `doghouse` thể hiện đúng vật chứng kỹ thuật cốt lõi của tập, khác hướng hoàn toàn với PA1 (`T4 Con số`). |
| Curiosity Gap & Zero Spoiler | ĐẠT | Đặt câu hỏi mở trực tiếp vào chi tiết phần cứng (`DIESE BOX / WAR SCHULD?` — *Cái hộp này / Là thủ phạm?*), không lộ cơ chế nhốt nhiệt / gioăng Teflon hay kết luận báo cáo PIT. |
| Phép thử 1 giây (`168×94` & trắng đen) | **KHÔNG ĐẠT (LỖI NẶNG)** | Che tiêu đề, xem ở `168×94 px` và trắng đen: câu Hook `DIESE BOX / WAR SCHULD?` không có tên tàu/từ khóa vũ trụ; nhãn `DOGHOUSE` (~18 px) thu còn ~2,3 px không thể đọc; logo NASA thu còn chấm xám ~6 px; thân tàu bị cắt cụt chóp đầu, mất nửa trái trong mảng đen và nằm trên nền địa hình sa mạc phẳng không có bầu trời vũ trụ. Khán giả nhìn 1 giây **không nhận ra đây là tàu vũ trụ trên quỹ đạo**, còn vật trong khung ngắm chỉ là mảng xám tối mờ.<br>**Cách sửa:** Giữ nguyên Hook Sếp chốt, nhưng khung hình phải thấy rõ dáng tàu vũ trụ Starliner sáng nét trên nền không gian tối/đường chân trời quỹ đạo Trái Đất mờ, đồng thời làm sáng rõ khối hộp `doghouse` trong `focus-bracket` (bỏ hoặc phóng gọn nhãn phụ nếu gây rối ở `168×94`). |

- `Khớp DNA kênh (so GOLDEN_REF): 64/100`
- `Khuôn hợp chuyện (T2): PASS`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): FAIL`

---

## 3. Xếp hạng các phương án
1. **Hạng 1 — PA1 (`PA1-starliner-200m.jpg`, 68/100):** Bố cục `T4 Con số` (`200 M` + `STARLINER / STEUERUNG WEG?` — *200 m + Starliner / Mất điều khiển?*) có phần chữ rất mạnh và rõ ngữ cảnh hơn ở cỡ nhỏ, nhưng cần dựng lại lớp chủ thể tách nền sáng rõ đặt **trên** scrim tối kèm nền quỹ đạo/không gian có chiều sâu để qua cổng DNA và Phép thử 1 giây.
2. **Hạng 2 — PA2 (`PA2-doghouse-beweis.jpg`, 64/100):** Ý tưởng `T2 Bằng chứng` khoanh `focus-bracket` vào hộp `doghouse` rất tốt về góc kể, nhưng vì Hook không có từ khóa vũ trụ nên hình ảnh bắt buộc phải cho thấy rõ dáng tàu vũ trụ trên nền không gian và làm sáng nổi hộp `doghouse` bên trong khung ngắm.

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 66; LỖI NẶNG: 4
