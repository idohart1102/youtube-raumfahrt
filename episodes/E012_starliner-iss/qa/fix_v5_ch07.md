# Sửa v5 ch07 «Calypso fliegt allein»: sau phiếu qc-chapter_ch07_v4 (62/100, 6 lỗi nặng)

Mốc tính từ đầu chương (ch07 ≈ 709,67 s tuyệt đối). Bản chép: `qa/v5_tools/cand_ch07.json`. Bản cũ của edl.json do precheck lưu ở `qa/edl_v4_backups/`.

## Cảnh đã đổi

| Cảnh | Mốc | Cũ → mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s300 (o05) | 10,1–17,1 | I76 (thật ra là **Crew Dragon** trên nền đen) → **I39** still, anchor (0,5; 0,0), motion out, `stand_in` | NASA PD iss071e193498: Starliner cập ISS năm 2024, cận vỏ tàu, góc dưới trái là mây | nặng 00:10–00:16: sai vật (Dragon dưới tiếng ping Starliner). Hết cảnh dùng lại Dragon ở 00:11 nên phần sau của dòng nhẹ 02:22 cũng được giải quyết |
| s023 | 78,6–83,0 | clip F15@757,13 (áo trắng tiền cảnh dính thanh chương) → **I127** still, anchor (0,5; 0,3), motion in | NASA PD KSC-20240416 «CFT Starliner Lift and Mate»: khoang Calypso năm 2024, góc dưới trái là lan can | nặng 01:19: chữ thanh chương đè người. Hình khớp câu «Fehler … an der Kapsel selbst» |
| s030_ch07 | 88,9–93,9 | F16@354,9 → **F16@385,3** (trọn shot 385,1–392,6) | NASA PD, CFT tiếp đất 7/9/2024 | nặng 01:30: khoang sát đáy. Ở khung 387 s khoang cách đáy khoảng 216 px, thấy rõ **3 dù** (cùng sửa dòng nhẹ 01:29) |
| s281 | 93,9–98,9 | clip F16@413,8 (khoang còn treo dù) → **I90** still, anchor y=1,0, motion in | NASA PD NHQ202409060008: xe thu hồi STARLINER và đội đón trên cát White Sands, đêm tiếp đất | nặng 01:33: hình ngược trạng thái lời. Bản F16 không có cú chạm đất (từ 422 s là màn đen) |
| s032_ch07 | 98,9–106,2 | I90 → **I28** still, anchor y=0,0, motion out | NASA PD NHQ202409060025: đội đón ở White Sands, đêm 6/9/2024 | I90 chuyển lên s281. Câu «ist zurück, nur ohne sie» đi với cảnh người chờ ở bãi đáp |
| s121 | 124,6–127,8 | **bỏ cảnh** P09 (Wilson); s120 P08 Cardman kéo dài lấp chỗ | — | nặng 02:04: P09 là ảnh 4:3, Wilson đứng bên trái. Đổi anchor kiểu nào thì áo và miếng vá vẫn nằm dưới chữ mốc trái. Không có ảnh Wilson khác đã khai |

## Lỗi chưa sửa và lý do

1. **Nặng, s045 (00:00–05,6), vẫn là F17@151,8 (phòng thí nghiệm ISS).** Em đã thử 3 phương án, cả 3 đều vỡ tiền kiểm:
   - I03 (Starliner cập Harmony): ảnh đã dùng ở ch05. Muốn dùng `reuse_ok` thì phải có GPT xác nhận.
   - I39: precheck báo trùng 100% với cảnh s257. Dùng ở s300 thì đạt.
   - Khai `stand_in`: bị chặn vì câu có tên riêng «Starliner» (F4).

   Hướng tiếp: người chạy máy chạy `gpt_review.py reuse` cho I03 ở s045 để duyệt `reuse_ok`, hoặc tìm đoạn F01/F28 có Starliner đã cập (cảnh docked, không phải đoạn tiếp cận).
2. **Thử nghiệm bị loại:** s300 = clip F01@163,3. Precheck báo trùng hình với s257, nên em trả về I39.
3. **Đã sửa nhưng hình chưa khớp hẳn lời:**
   - s281 không có cú chạm đất bằng túi khí. Tư liệu CFT đã khai không có cảnh này. I05 có khoang trên đất nhưng vỏ khoang tràn góc dưới trái, sẽ thành chữ đè vật.
   - Không còn ảnh Wilson trong chương, mà lời vẫn nêu tên bà.
4. **Lỗi nhẹ chưa làm:** để giữ trần lượt, các lỗi này cần ứng viên mới.
   - s045_b: không thấy micrô.
   - s117: không nhận ra người.
   - s046: cảnh chân áo đỏ.
   - s195: ảnh I74 đứng yên.
   - s232 / s233: I140 / I139 vỡ khối, cùng cụm ảnh.
   - s008: khung tối 8 s.
   - s029_ch07: nền sương 4 s.
   - s119: logo NASA ở góc phải trên.
   - s036_ch07: Falcon phóng sớm.
   - s120: chưa xác nhận người trong ảnh là Cardman.
   - s197 / s293: không thấy ghế và bộ đồ.
5. **Cần soi lại khi render:**
   - I39 / I127 / I28: kiểm chữ thanh chương ở góc dưới trái (`frame_check.py`).
   - F16@385,3: kiểm khoang có giữ ≥ 180 px suốt 5 s không.

## Tiền kiểm cuối

`precheck.sh qa/v5_tools/cand_ch07.json`:
- LỖI GỐC 1: s291, F15@1900 vắt qua điểm cắt. Lỗi này thuộc ch10, không phải ch07.
- LỖI MỚI 0.
- CH02: KHÔNG ĐỔI.

**Đã `--apply`.** precheck trả «ĐÃ ÁP vào edl.json».
