# Sửa nội dung ch01 vòng v5 (E012), theo phiếu qc-chapter_ch01_v4.md

Không đổi lời, giọng, mốc `at`, audio_plan hay oton. Chỉ sửa cảnh có `ch == ch01`. Không dùng SVG. Mọi nguồn đều đã khai trong `footage.yaml` (NASA PD).

Ghi chú máy: cảnh `clip` trong bộ dựng (`core/remotion/src/components/Scenes.tsx`) không có anchor hay crop. Bộ dựng chỉ phóng 1,03 từ tâm, nên không "phóng cắt dưới trái" để đẩy logo NASA LIVE ra ngoài được. Cách duy nhất là thay đoạn nguồn F28/F29 bằng một đoạn không có logo đó.

## Bảng cảnh đã đổi (đã --apply)

| Cảnh | Mốc trong chương | Cũ → mới | Nguồn / shot danh mục | Dòng phiếu |
|---|---|---|---|---|
| s013_ch01 | 00:17.3–00:22.5 | F28@39.3 (có logo NASA LIVE) → F01@299.3 (cận vành ghép nối, đèn đỏ/trắng, không logo) | F01 shot 299.3–307.1 | nặng: logo NASA LIVE (sửa được 1/3 quãng) |
| s157 | 00:35.2–00:38.7 | ảnh I22 (Williams tràn đáy, thanh chương đè áo) → clip F15@1094.0 (khoang Starliner trắng nhìn ngang, đang nối ISS). Khớp „Dieselbe Kapsel sollte die beiden … nach Hause bringen“. Đã khai `stand_in` (6/9/2024 thay 6/6/2024) | F15 shot 1094.0–1100.3 | nặng: thanh chương đè chủ thể |
| s257 | 00:56.1–00:59.7 | F01@163.2 (tàu sát đáy) → F01@170.8 (cùng lần tiếp cận, shot sau) | F01 shot 170.8–178.5 | nặng: thanh chương cắt tàu |

## Lỗi chưa sửa và lý do

- **NẶNG, còn một phần: logo NASA LIVE ở 00:06–00:17 (s249 F29@69.0, s251 F28@8.0).** Các phương án đã thử và trượt tiền kiểm (vòng sau đừng lặp):
  - s249 → F01@35.0 (MCC sạch): gần trùng hình 100% với s258 (F01@45.2, cùng chương).
  - s249 → F15@741.5 (MCC): gần trùng với s023 (F15@757.1, ch07).
  - s251 → F01@140.0 (tàu ở xa): gần trùng với s003_ch00, s257 và s291 (khung đen có chấm tàu đều cho dHash giống nhau).
  - F01@181.4 và F01@201.5 chồng đoạn với s003_ch00 và s279.
  - Đề xuất vòng sau: dùng F01@27.5–31.8 (MCC, 4,3 s) kèm `reuse_ok` hoặc tách cảnh. Cách khác là thêm vào bộ dựng một trường crop/anchor cho clip (đây là việc của `core/`, MrBeast quyết). Cũng có thể tìm bản feed NASA sạch cho lúc tiếp cận.
- **Cần GPT/Neon xác nhận khung s257 F01@170.8.** Danh mục mô tả "đầu nối chìm một phần trong bóng tối, Trái Đất phía trên". Tôi chưa xem khung này, nên chưa chắc tàu cách đáy ≥ 180 px. Nếu vẫn sát đáy thì thử F15@1106.7 hoặc khung nửa sau của shot.
- Lỗi nhẹ, chưa làm vì đã hết lượt:
  - 00:49–00:52, trang báo cáo D01: chưa có trang bìa đã khai.
  - 01:04–01:08 (s168, s212): chưa có ảnh họp báo mùa hè 2024 nào khớp hơn.
  - 01:10–01:16 (s022_ch01): cảnh đã khai `stand_in`, nhưng F01 không có cảnh loa trong cabin.
  - 01:16–01:22 (s170, ảnh I35 lặp dạng I36 ở s163).

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch01.json`: **ĐẠT (0 lỗi, 20 cảnh báo)**. LỖI GỐC 0, LỖI MỚI 0, **CH02: KHÔNG ĐỔI**. Tư liệu thật 91,4%.

**Đã --apply** vào edl.json. Bản cũ lưu ở `qa/edl_v4_backups/`.
