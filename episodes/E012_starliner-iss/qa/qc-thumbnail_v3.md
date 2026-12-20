# Báo cáo QC Thumbnail — Tập E012 (`Starliner & die ISS`)

- **Tiêu đề đã duyệt** ([status.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/status.yaml#L8-L12), [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/promise.md#L9-L26)): *„Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“* (nghĩa: *Starliner: Vì sao NASA không đưa tổ bay về bằng tàu của Boeing* — 63 ký tự, khuôn K5).
- **Thông số kỹ thuật (`ffprobe`)**:
  - [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/PA1-starliner-200m.jpg): `1280×720`, JPEG, `299.128 bytes` (~292 KB < 2 MB).
  - [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/PA2-doghouse-beweis.jpg): `1280×720`, JPEG, `313.806 bytes` (~306 KB < 2 MB).
  - Ghi chú file kiểm: thư mục chạy không có sẵn file `*-check.jpg` hay `*-devices.jpg`; đã mở và đối chiếu trực tiếp hai file gốc đặt cạnh 3 ảnh mẫu chuẩn [GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/GOLDEN_REF_1_DNA_sample1_T1_toan_canh_voyager1.jpg), [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg), [GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/GOLDEN_REF_3_T2_sample3_T2_bang_chung_apollo12.jpg) và ảnh tư liệu gốc [I03-Starliner-docked-ISS-Harmony.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/media/raw/I03-Starliner-docked-ISS-Harmony.jpg).

---

## 1. Phương án 1 — [PA1-starliner-200m.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/PA1-starliner-200m.jpg) (`T4 Con số`)

- **Chữ trên ảnh**: `200 M` (200 mét) + `STARLINER` (tàu Starliner) / `STEUERUNG WEG?` (mất điều khiển?).

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| **1. Chủ thể & độ sạch tách nền (`real_cutout`)** | **Cần sửa** | Ảnh thật NASA PD ([I03-Starliner-docked-ISS-Harmony.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/media/raw/I03-Starliner-docked-ISS-Harmony.jpg) xoay 180°), đúng tàu Starliner CFT, nhưng khi cắt rời khỏi cổng ghép nối ISS đã bị **cắt phẳng theo một đường thẳng chéo dài ~300 px lơ lửng giữa nền sao đen** (`x≈850..1145, y≈75..195`), chém cụt mất nửa nắp chóp mũi mở (*hatch cover*) dù trong ảnh gốc `I03` nắp chóp tròn này còn nguyên 100%. Viền cắt quanh đáy tàu đè lên mây còn hơi răng cưa/viền sẫm nhẹ. **Cách sửa**: tách nền lại từ `I03` giữ trọn biên tròn nắp chóp mũi + đường cong cơ khí thật của cổ ghép nối (hoặc phóng lớn/đẩy tàu lên trên-phải để mép ghép nối tràn hẳn ra ngoài mép khung trên-phải). |
| **2. Nền & chiều sâu điện ảnh** | **Đạt** | Nền quỹ đạo Trái Đất + khí quyển xanh và bầu trời sao sâu có kết cấu thật, scrim tối bên trái chuyển mượt, đồng bộ hướng sáng rất tốt với mẫu [GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/GOLDEN_REF_2_T4_sample2_T4_con_so_hubble.jpg). |
| **3. Màu nhận diện (`thumb_brand` DE) & bố cục chữ** | **Đạt** | Font Barlow Condensed ExtraBold IN HOA, viền đen + đổ bóng sắc nét; `200 M` và dòng 1 `STARLINER` trắng `#FFFFFF`, dòng 2 `STEUERUNG WEG?` vàng rực `#FFD400`; đặt đúng vùng `bl`, góc dưới-phải `br` (`220×90 px`) trống sạch; 0 mũi tên, 0 logo. |
| **4. Khuôn `T4 Con số` & đối chiếu dữ kiện** | **Đạt** | Phân cấp chuẩn `stat (200 M) > hook_l2 > hook_l1`; hook 3 từ (≤ 4 từ), dòng ≤ 14 ký tự; đúng chữ Sếp chốt. Con số `200 M` khớp [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/facts.md#L83) (`F16`) và xuất hiện ngay câu đầu tiên của [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/script.de.md#L73) (< 60 giây). |
| **5. Curiosity Gap & Zero Spoiler** | **Đạt** | Kết hợp với tiêu đề mở ngay câu hỏi căng thẳng ở điểm chờ 200 m trước trạm mà không lộ kết cục (4/5 động cơ cứu lại được, lỗi Teflon hay về bằng SpaceX). |
| **6. Phép thử 1 giây (168×94 & trắng đen)** | **Đạt** | Chữ cực nổi trên nền tối trái; nhận diện ngay tàu vũ trụ trên quỹ đạo và nghịch lý mất điều khiển ở khoảng cách 200 m trong 1 giây. |

- `Khớp DNA kênh (so GOLDEN_REF): 82/100`
- `Khuôn hợp chuyện (T4): PASS`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): PASS`

---

## 2. Phương án 2 — [PA2-doghouse-beweis.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/qa/runs/qc-thumbnail_20261217-203639/PA2-doghouse-beweis.jpg) (`T2 Bằng chứng`)

- **Chữ trên ảnh**: `DIESE BOX` (cái hộp này) / `WAR SCHULD?` (là thủ phạm?) + nhãn phụ `DOGHOUSE` (hộp cách nhiệt động cơ doghouse).

| Mục | Đạt? | Ghi chú/cách sửa |
|---|---|---|
| **1. Chủ thể & độ sạch tách nền (`Khớp DNA kênh < 80`)** | **KHÔNG ĐẠT (LỖI NẶNG)** | Dùng lại nguyên file tách nền của PA1 nhưng đặt thẳng đứng khiến **đường cắt ngang phẳng lỳ ở đỉnh tàu và nửa nắp chóp mũi nằm lơ lửng ngay ở `y ≈ 46 px`** (cách mép trên gần 50 px nền sao đen), nhìn rõ như ảnh cắt dở dán lên nền. Dưới đáy tàu (`x≈988, y≈655`, giữa 2 góc khung vàng dưới) còn sót vệt rác pixel trắng; 2 góc dưới của `focus-bracket` thò hẳn ra ngoài thân tàu đè lên vùng mây trắng-xanh. **Cách sửa**: chuyển sang khung cắt cận (`plate` hoặc crop cận ≥ 640 px) vào Module Dịch vụ & hộp `doghouse`, cho phần thân trên tràn khuất khỏi khung để triệt tiêu hoàn toàn vết cắt đỉnh tàu. |
| **2. Khuôn `T2 Bằng chứng` & độ khác hướng `PA1 != PA2`** | **KHÔNG ĐẠT (LỖI NẶNG)** | Theo [core/rules/title-thumbnail-rules.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/core/rules/title-thumbnail-rules.md#L51) (mục 3.8.A & 3.8.C.1), [promise.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/promise.md#L98-L105) và [thumb-plan.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/goi-dang/thumb-plan.yaml#L55), khuôn `T2 Bằng chứng` phải **cắt sát 1 điểm chi tiết lạ (cạnh ngắn ≥ 640 px, cấm upscale AI) + làm mờ/tối bối cảnh xung quanh**, đồng thời khác hướng rõ về chủ thể/góc máy so với PA1. Hiện tại PA2 dùng **y hệt 100% ảnh nền Trái Đất và y hệt ảnh toàn thân tàu ở cùng tỉ lệ với PA1** (chỉ xoay lại ~20°), làm hai phương án trùng hình ~85% và đánh mất bản chất cắt cận bằng chứng của `T2`. **Cách sửa**: dùng ảnh gốc độ phân giải cao [I03-Starliner-docked-ISS-Harmony.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/media/raw/I03-Starliner-docked-ISS-Harmony.jpg) hoặc [I07-Starliner-Harmony-port-July2024.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/media/raw/I07-Starliner-Harmony-port-July2024.jpg) (hoặc ảnh cận Module Dịch vụ [I15-Starliner-CFT-service-module-mate-2.jpg](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/e012-starliner-iss/episodes/E012_starliner-iss/media/raw/I15-Starliner-CFT-service-module-mate-2.jpg)), cắt cận lớn (≥ 640 px) tập trung vào cụm hộp `doghouse` và cụm lỗ động cơ RCS, làm tối/mờ nhẹ phần vỏ tàu & bối cảnh xung quanh. |
| **3. Màu nhận diện (`thumb_brand` DE) & chữ Hook** | **Đạt** | Giữ đúng chữ Hook Sếp đã chốt `DIESE BOX / WAR SCHULD?` (4 từ, ≤ 14 ký tự/dòng, trắng `#FFFFFF` + vàng `#FFD400`, vùng `bl`, góc `br` không có chữ); **giữ nguyên tuyệt đối câu Hook này khi sửa hình**. |
| **4. Curiosity Gap & Zero Spoiler** | **Đạt** | Đặt câu hỏi điều tra trực tiếp về bộ phận gây lỗi mà không tiết lộ cơ chế gioăng Teflon hay nghịch lý giữ nhiệt. |
| **5. Phép thử 1 giây (168×94 & trắng đen)** | **KHÔNG ĐẠT (LỖI NẶNG)** | Không có từ khóa `STARLINER` trong chữ nên câu hỏi `DIESE BOX / WAR SCHULD?` phụ thuộc hoàn toàn vào việc nhìn thấy rõ "cái hộp" trong 1 giây. Do để nguyên toàn thân tàu từ xa, hộp `doghouse` màu trắng bị chìm trắng-trên-trắng vào thân Module Dịch vụ (< 3% diện tích khung); khi thu về `168×94 px` và chuyển trắng đen, khung `focus-bracket` mất tương phản trên nền vỏ trắng và mây trắng bên dưới, còn chữ nhãn `DOGHOUSE` chỉ cao ~3,7 px bị bết đặc không đọc được → người xem không nhận ra "cái hộp này" đang chỉ vật gì. **Cách sửa**: phóng cận cụm `doghouse` đủ lớn chiếm trọng tâm nửa phải trên nền tối tương phản, đặt khung 4 góc `#FFD400` ôm gọn cụm hộp (bỏ nhãn chữ bé `DOGHOUSE` hoặc chỉ dùng khung 4 góc sạch để nổi bật ở 168×94). |

- `Khớp DNA kênh (so GOLDEN_REF): 74/100`
- `Khuôn hợp chuyện (T2): FAIL`
- `Curiosity Gap & Zero Spoiler: PASS`
- `Phép thử 1 giây (168×94 & trắng đen): FAIL`

---

## 3. Xếp hạng & Hướng dẫn sửa gộp cho vòng tiếp theo

1. **Hạng 1 — PA1 (`PA1-starliner-200m.jpg`, 83/100)**: Đạt cả 4 chỉ số cốt lõi, bố cục `T4 Con số` và chiều sâu nền rất sát mẫu chuẩn `GOLDEN_REF_2_T4`. Chỉ cần **vá lại mặt nạ cắt đỉnh tàu từ ảnh gốc `I03`** (giữ nguyên vẹn nắp chóp mũi tròn + biên cong cổ ghép nối hoặc cho tràn qua mép khung trên-phải, làm sạch viền cắt) là lên mức ~92/100. **Giữ nguyên 100% chữ `200 M` và `STARLINER / STEUERUNG WEG?`.**
2. **Hạng 2 — PA2 (`PA2-doghouse-beweis.jpg`, 68/100 — Trượt cổng)**: Cần dựng lại phần hình đúng chuẩn khuôn `T2 Bằng chứng` đã khóa trong `promise.md` & `thumb-plan.yaml` — **cắt cận (≥ 640 px, không upscale AI) vào cụm hộp `doghouse` trên Module Dịch vụ** với bối cảnh tàu/không gian xung quanh dìm tối/mờ nhẹ, khung 4 góc `#FFD400` khóa gọn vào hộp `doghouse` có độ tương phản rõ ở cả `168×94 px` và bản trắng đen, đồng thời tạo sự khác hướng thật sự so với cảnh toàn thân tàu của PA1. **Giữ nguyên 100% chữ Hook Sếp đã chốt `DIESE BOX / WAR SCHULD?`.**

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 75; LỖI NẶNG: 3
