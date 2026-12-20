# fix v5 ch03 „Ein akzeptiertes Leck“ (sua-noi-dung, Opus 5.5)

Căn cứ: `qa/qc-chapter_ch03_v4.md` (80/100, 1 lỗi nặng). Không đổi lời, giọng, mốc `at`, audio_plan, oton. Chỉ sửa cảnh `ch == ch03`. Không có SVG, không thêm nhãn.

## Cảnh đã đổi

| Cảnh | Mốc (từ đầu chương) | Cũ → mới | Nguồn (giấy phép) | Dòng phiếu |
|---|---|---|---|---|
| s005 | 1:25.9–1:31.7 „Während der Schlafphase…“ | F07@124.9: tổ bay ngồi giao ban ở phòng điều khiển mặt đất (stand_in) → **ảnh I22**: Suni Williams bên trong khoang Starliner trên quỹ đạo, tháng 6/2024 (iss071e245418), motion in. Bỏ `stand_in`. | NASA, PD | **NẶNG** 1:24–1:31 (sai trạng thái mặt đất / quỹ đạo) |
| s018_ch03 | 1:20.0–1:25.9 „In der ersten Nacht im Orbit…“ | F01@74: Trái Đất ban ngày, có chấm đen giữa khung → **ảnh I142**: Starliner trên quỹ đạo ban đêm, có cực quang (dời lên từ s218) | NASA, PD (đã khai) | nhẹ 1:19–1:24 (ban ngày + chấm đen) |
| s218 | 1:31.7–1:36.6 „Nach dem Andocken finden die Teams ein viertes Leck…“ | I142 (cực quang, đã dời lên) → **ảnh I143**: Starliner đã cập ISS (iss071e171115), motion out | NASA, PD | đi kèm khi dời I142 |

Đã thử và bỏ:
- F01@140 cho s005 và F01@515 cho s218: dHash báo gần như trùng 100% với s003_ch00, s291 và s006 (nền vũ trụ tối của cùng cuộn phim).
- I15 cho s015_ch03: ảnh đã dùng ở ch04, vi phạm luật mỗi ảnh tĩnh chỉ dùng 1 lần. Đã trả s015_ch03 về bản cũ.

## Lỗi chưa sửa và lý do

- **Đảo trình tự phóng 1:04–1:20** (s016_ch03 / s017_ch03 dưới o02): chưa đổi điểm vào F03 vì phải căn lại theo o02. Để vòng sau hoặc cho Opus làm kế hoạch cảnh.
- **Phụ đề o02 „Atlas fünf“ → „Atlas V“** và hộp phụ đề che chân bệ: ngoài quyền phiên này (không được sửa oton). Cần chỉnh `oton.yaml sub` riêng.
- **Rác số „4182“ (s007_ch03, F03) và „41Ø1“ (s011_ch03 và s011_ch03_r2, F04)**: chưa crop.
- **Cùng một đoạn flycam dùng 2 lần trong 10 s** (s013_ch03 và s015_ch03): thử I15 nhưng bị chặn vì ảnh đã dùng ở ch04. Ứng viên cho vòng sau: một ảnh I126–I131 „Lift and Mate“ chưa dùng (phải xem ảnh trước).
- **Câu „Heliumleck“ 0:38–0:40 (s011_ch03)** chưa có hình họp báo hay sa bàn: cần nguồn mới hoặc tạo sa bàn PNG 9router.
- **Gordon Cooper (s108)**: tùy chọn. Có thể dùng P13 (chân dung Cooper, s64-31847, PD, chưa dùng) cho vòng sau.
- **Nhịp 0:15–1:03 có nhiều cảnh bệ phóng**: chưa xử lý.
- **„Helium-Leg“ (giọng) và „Vielen Dank“ ở đuôi chương**: thuộc khâu giọng, ngoài phạm vi phiên này.

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch03.json`: **ĐẠT, 0 lỗi** (20 cảnh báo cũ), LỖI GỐC 0, LỖI MỚI 0, **CH02: KHÔNG ĐỔI**. Tư liệu thật 91,4%.

## Ghi vào tập

**Đã `--apply`**: „ĐÃ ÁP vào edl.json (bản cũ lưu ở qa/edl_v4_backups/)“, 0 lỗi mới, CH02 không đổi.

Lúc áp, máy đánh số lại mã cảnh. Mã mới trong `edl.json`:
- s018_ch03 → **s218** (I142)
- s005 → **s157** (I22)
- s218 → **s217** (I143)
