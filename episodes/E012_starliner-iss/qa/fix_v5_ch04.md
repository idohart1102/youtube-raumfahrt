# Sửa v5 · E012 ch04 „Beweise, die verglühen“ (theo qc-chapter_ch04_v4, 64/100, 4 lỗi nặng)

Chỉ sửa cảnh ch04. Không đổi lời, giọng, mốc `at`, audio_plan, oton. Không SVG, không nhãn. Bộ dựng chỉ phóng clip cố định 1,03 (không có zoom/crop theo cảnh), nên lỗi chữ gốc/bug kênh khác chỉ sửa được bằng cách đổi đoạn nguồn.

## Cảnh đổi
| Cảnh | Mốc (chương / tuyệt đối) | Cũ → Mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s007_ch04 | 0:41–0:47 / 424,83–430,60 | clip F08 45,2 (camera đáy, chữ „20°/-31°“ ở dải đáy) → still I85 (Starliner thử thoát hiểm trên bệ White Sands 11/2019, động cơ thoát hiểm + OMAC khai hỏa), motion in, stand_in | I85 NASA KSC-20191104-PH-JSC01_0002, PD (đã khai) | **Nặng 0:43–0:46** chữ gốc dải đáy; nhẹ lặp góc camera đáy |
| s178a | 0:57–1:00 / 441,20–444,30 | still I28 (đám đông giao ban đêm) → still I05 (Starliner CFT ở White Sands 2024), không stand_in (câu chỉ nêu nơi) | I05, PD (đã khai) | **Nặng ~0:56–1:00** hình không khớp lời |
| s178 | 1:00–1:05 / 444,30–449,03 | still I160 (ESA PQM) → clip F08 20,3 (mô-đun dịch vụ Starliner trên bệ thử White Sands, trước lúc khai hỏa), stand_in 2019 | F08 NASA, PD | **Nặng ~1:00–1:04** sai hệ thống |
| s265 | 1:05–1:08 / 449,03–452,00 | F08 20,3 → F08 28,0 (bắt đầu khai hỏa) | F08, PD | nhẹ lặp góc (dời điểm vào, bỏ một lần dùng) |
| s265c | 1:11–1:14 / 455,30–458,07 | F08 28,0 → F08 41,0 (vòi đang phát lửa, shot F08@41.0) | F08, PD | nhẹ lặp góc / A-B-A 1:07→1:11 |

Kiểm đoạn F08 không chồng: 20,3–25,0 / 28,0–31,0 / 34,52–40,94 (s012) / 41,0–43,8 / 51,1–56,9 (ch05) / 72,5–77,0 (s264).

## Chưa sửa và lý do
1. **NẶNG 1:09 bug „NASA +LIVE“ (s265b, F28 24,0): CHƯA SỬA.** Cả F28 có bug suốt cuộn. Đã thử thay bằng cụm doghouse F08 (trùng dHash 100% với s264 vì camera cố định; dính F4 vì câu có tên „Starliner“ mà hình là stand_in), F01 147,7 (trùng hình s003_ch00/s291), F01 163,4 (trùng hình s257). Mọi ảnh Starliner tiếp cận ISS 2024 (I01, I02, I35, I36, I141) đã dùng ở chương khác. Cần: (a) thêm crop/zoom theo cảnh cho clip vào core (sau đó phóng ~115% neo trái-dưới), hoặc (b) khai thêm nguồn Starliner tiếp cận ISS 6/6/2024 không bug, hoặc (c) cho phép dùng lại một ảnh I35/I141 kèm reuse_ok.
2. Nhẹ, chưa sửa: s001 (tên lửa dưới câu „Techniker“), s263/s004 HUD hồng ngoại F16 (clip không crop được), s042 khung tối, s025_ch01 (I15) chưa thấy rõ doghouse, s264 viền đen 4:3 của F08, s012 không thấy rõ lực đẩy sụt, s184 ảnh đứng yên. s265c/s012 F08 camera đáy vẫn có chữ mã giờ gốc ở dải đáy (lỗi nhẹ, nghi ở 1:13), vì clip không phóng cắt được.
3. Quãng nghỉ trước cú rẽ ~0:53: thuộc phần audio, nằm ngoài phạm vi.
4. LỖI GỐC s291 (F15, ch khác) không thuộc ch04, không đụng tới.

## Tiền kiểm cuối
LỖI GỐC (edl.json hiện tại): 1 · LỖI MỚI do bản ứng viên: 0 CH02: KHÔNG ĐỔI 
Kết quả: ĐÃ --apply (ĐÃ ÁP vào edl.json (bản cũ lưu ở qa/edl_v4_backups/))
