# fix v5 · ch08 „Neun Monate“ (E012) · sua-noi-dung

Căn cứ: `qa/qc-chapter_ch08_v4.md` (70 điểm, 4 lỗi nặng). Không đổi lời, giọng, mốc `at` của cảnh cũ, audio_plan, oton. Chỉ sửa cảnh `ch08`. Không dùng SVG, không thêm nguồn mới (mọi nguồn đã khai trong footage.yaml).

## Cảnh đã đổi

| Cảnh | Mốc tuyệt đối | Cũ → mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s122 (giữ) + **s122b mới** | 858.2 → ~862 / ~862 → 866.0 | Cảnh phóng Crew-9 kéo hết câu nhận chỉ huy → chỉ giữ phần đầu, dưới „Kurz vor dem Start von Crew-9“ (tên chương nằm trọn trong cảnh này). Cảnh mới đặt ở `ch08_1:Kommando` | F21 (giữ) → I17 (ảnh chân dung tổ Expedition 72 tháng 10/2024, Williams ngồi giữa hàng đầu trong vai chỉ huy), still `in` | nặng 00:00–12.7 |
| s304 | 911.2–915.9 | Chân dung Maurer P15 (mốc trái „Sept. 2024“ đè lên bộ đồ) → ảnh Dragon Freedom tiến tới ISS 2024 (năm 2024) | I165 (NASA PD, chưa dùng ở tập) | nặng 00:52–56; nhẹ „00:52–56 dùng cảnh Crew Dragon“ |
| s051 | 929.9–934.0 | Phòng thí nghiệm F17@61.0 → Wilmore và Williams cầm micrô trên trạm | F27@214.0–218.1 (shot 213.8–220.0) | nặng 01:13.9–01:29 |
| s139 (+ bỏ s139_x1) | 934.0–939.1 | F17@219.2 / F17@238.2 → một cảnh liền: Williams nói vào micrô, Wilmore đứng cạnh | F27@398.3–403.3 (shot 398.0–404.8) | nặng 01:13.9–01:29 |
| s154 | 939.1–941.6 | F17@247.7 → ảnh Wilmore trên ISS 2024, still `in` | I167 (chưa dùng ở tập) | nặng 01:13.9–01:29 |
| s124 | 941.6–946.8 | F17@69.83 → ảnh Williams trên ISS tháng 11/2024, still `in` | P02 (chưa dùng ở tập) | nặng 01:13.9–01:29 |

Ghi chú về F27: đây là buổi họp báo của hai người từ ISS ngày 13/09/2024 (không phải buổi phỏng vấn CNN tháng 2/2025). Lời đọc không nói hình là buổi phỏng vấn, và hình đúng người, đúng nơi. Tiền kiểm cấm `stand_in` ở câu có tên riêng „CNN“ (F4 v5.2), nên trường này không khai; `year` ghi 2024 theo tư liệu. Cảnh s012_ch08 (F18, Wilmore 2025) giữ nguyên dưới cụm „spricht Wilmore“.

## Lỗi chưa sửa và lý do

- **s303, Whitson, chữ mốc đè vai (nặng): CHƯA SỬA.** Bộ dựng `Still` luôn phủ kín khung (`objectFit: cover`), nên trong edl không thu nhỏ hay nâng chân dung được. Em đã thử `kind: doc` nhưng tiền kiểm báo lỗi M7 (bắt buộc phóng `focus` ≥ 2,2, mà phóng thì phủ kín khung lại), nên em hoàn về bản cũ. Kho không có ảnh Whitson khác. Hướng đề nghị (ngoài phạm vi phiên này): (a) thêm cho bộ dựng chế độ chân dung thu nhỏ có viền tối (phải sửa `core/`, cần MrBeast cho phép theo luật cứng 16), hoặc (b) cảnh `illus` cách `b`, dùng PNG Whitson đã xóa nền đặt trên nền 9router, chủ thể cách đáy ≥ 180 px.
- Nhẹ, Kononenko ảnh 2022: giữ `year: 2022`. Nếu đổi thành 2024 thì phải khai `stand_in`, mà ảnh lại đúng người; phiếu chấm cũng ghi cảnh này khớp tên.
- Nhẹ, chưa làm: Columbus/Oberpfaffenhofen (không có ảnh Col-CC; I25 là Columbus năm 2019, người khác); dời hoặc ghép chân dung Gerst/Maurer/Sieber; ảnh EVA s008 (I06 đã khai là Williams EVA 1/2025, chỉ cần xác minh); tàu Progress s199; Crew-10 dạng chia ô s015; watermark NASA s202_x1; điểm vào o08 s203; ngữ điệu „und?“ (thuộc giọng, không đổi).
- Chưa mở xem I165 ở độ phân giải đầy đủ. Người soi ảnh ghép nên kiểm vùng đáy trái của s304 so với mốc „Sept. 2024“.

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch08.json`: **LỖI GỐC 1 · LỖI MỚI 0**, **CH02: KHÔNG ĐỔI**. Lỗi gốc còn lại là s291 (ch10, đoạn F15 vắt qua điểm cắt), không thuộc ch08. 20 cảnh báo, không cảnh báo nào nêu cảnh ch08.

**Đã `--apply`.** edl.json đã cập nhật; bản cũ lưu ở `qa/edl_v4_backups/`.
