# Sửa v5 · E012 ch00 (theo qc-chapter_ch00_v4, 80/100, 1 lỗi nặng)

Bản ứng viên: `qa/v5_tools/cand_ch00.json` (chép từ edl.json hiện tại). Không đổi lời, giọng, mốc `at`, audio_plan, oton. Chỉ sửa cảnh `ch == ch00`. Không SVG, không nhãn, không nguồn mới (chỉ F01, F30 đã khai).

Ghi chú: edl.json hiện tại **không còn** các sửa của v4 (s240 lại là I167 Wilmore trong ISS, s217 lại là I143 đã ghép, s009 không có `push`). Vì vậy v5 làm lại từ đầu, có tránh các phương án đã vướng máy.

## Cảnh đã đổi (trong bản ứng viên)

| Cảnh | Mốc (tuyệt đối) | Cũ → mới | Nguồn | Dòng phiếu v4 |
|---|---|---|---|---|
| s240 | 17,43–24,20 s „Kommandant Butch Wilmore … hält die Kapsel auf ihrem Haltepunkt“ | still I167 (Wilmore sửa thiết bị trong ISS) → clip F01 in 307,2 (đến ~313,97, trong shot 307,1–315,0) | F01 NASA Docking Day Highlights 6/6/2024, PD | **Lỗi nặng ~16–24 s.** Hình từ camera ghép của chính Starliner nhìn về cổng ISS (đèn tín hiệu đỏ/trắng) trong ngày 6/6. Đúng nơi (Starliner chưa ghép), đúng ngày, có góc nhìn của người lái, bỏ hẳn ảnh trong ISS. Lưu ý: khung cho thấy capsule đã ở khá gần cổng, không ở 200 m. Các shot xa hơn trong F01 (147,8 / 171,0 / 186,3) đều bị máy bắt trùng hình 100 % với s003_ch00, s257, s279 hoặc s291, vì cả cụm 140–232 s là một lần quay liền từ một camera. |
| s217 | 36,57–43,33 s „… den Rückzug von der Station, ohne anzudocken“ | still I143 (đã ghép Harmony) → clip F01 in 225,4 (đến ~232,2, trong shot 224,62–232,31) | F01, PD | Nhẹ ~36–42 s: Starliner và cổng ISS còn cách nhau, chưa ghép. Không lộ trước kết cục. |
| s005_ch00 | 24,20–30,47 s „Am Servicemodul …“ | F01 in 219,0 → in 217,0 (đến ~223,27) | F01, PD | Máy báo lỗi: đoạn 219,0+6,3 vắt qua điểm cắt 224,62 của phim gốc. Dời vào trọn shot 216,92–224,62, thân Starliner trắng bên trái, cổng ISS bên phải. Lỗi nhẹ „không thấy Servicemodul“ **chưa sửa được**, xem dưới. |
| s009_ch00 | 48,57–53,40 s | thêm `push: true` | F30, PD | Nhẹ: logo NASA dưới logo R. Đẩy khung chậm để giảm phần logo. Chưa chắc hết logo. |

## Lỗi chưa sửa và lý do

1. **~24–30 s „Servicemodul“ không thấy Servicemodul (nhẹ):** images.yaml không có ảnh thật Servicemodul/hộp động cơ nào còn trống (chỉ có các PNG 3D doghouse đã dùng ở chương khác). Trong F01 không có shot đuôi Starliner chưa dùng. Em giữ cảnh Starliner cạnh ISS.
2. **12–16 s / 30–36 s gần trùng hình (nhẹ):** chưa đổi. Mọi shot Starliner khác trong F01 đều bị dHash bắt trùng với cảnh khác của tập.
3. **Logo NASA trên F30:** chỉ có `push`. Muốn hết hẳn thì cần crop theo cảnh (core) hoặc khai nguồn sạch.
4. **Lần chuyển cảnh đầu:** s156 bắt đầu ở 6,3 s theo timeline.json, nằm trong 5,0–6,5 s, không cần đổi. HeroCard không đổi.
5. **s240 vẫn không có mặt Wilmore:** kho không có tư liệu buồng lái CFT ngày 6/6 đã khai giấy phép. Hình dùng camera của chính capsule, còn tên Wilmore để lời mang.

## Kết quả tiền kiểm cuối

```
Kết luận: KHÔNG ĐẠT (1 lỗi, 20 cảnh báo)
- tư liệu thật 91,4 % (video thuần 59,5 %)
- s279: đoạn F01 197.6+7.7 s nguồn không nằm trọn trong một cảnh danh mục đã mô tả
CH02: KHÔNG ĐỔI
```

- Ch00 sạch lỗi trên máy: hết lỗi vắt shot của s005_ch00, không có lỗi trùng hình hay A-B-A mới.
- Lỗi duy nhất còn lại là **s279 (ch06)**. Lỗi này **có sẵn trong edl.json gốc** (tiền kiểm bản gốc chưa sửa cũng báo 2 lỗi: s005_ch00 + s279). Nó nằm ngoài phạm vi phiên này, em không được đụng.

## Đã --apply chưa

**CHƯA.** precheck chỉ cho áp khi lint 0 lỗi, mà s279 (ch06) chặn. Cách gỡ: phiên sửa ch06 dời s279 vào trọn một shot (ví dụ F01 in 201,54: 201,54 + 7,7 = 209,24 vẫn vượt mép 209,23 một chút, nên cần rút cảnh hoặc chọn shot khác, và kiểm trùng hình), rồi chạy `precheck.sh qa/v5_tools/cand_ch00.json --apply` trên bản ứng viên đã gộp phần sửa ch06. Có thể áp phần ch00 bằng cách chép 4 cảnh trên vào bản ứng viên của ch06.

**Cập nhật người chạy máy (worker task_ad07b05317f8):** đã áp bản ứng viên này vào edl.json qua precheck.sh --apply sau khi precheck đổi luật thành "không thêm lỗi mới so với edl.json gốc" (lỗi s279 ch06 có sẵn từ trước, để phiên ch06 sửa).
