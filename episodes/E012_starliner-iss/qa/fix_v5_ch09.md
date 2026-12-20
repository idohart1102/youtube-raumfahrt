# Fix v5 ch09 „Die Verantwortung“ (E012), phiên sua-noi-dung vòng v5

Căn cứ: `qa/qc-chapter_ch09_v4.md` (76/100, 2 lỗi nặng). Không đổi lời, giọng, mốc `at`, audio_plan, oton. Chỉ sửa cảnh `ch09`. Không SVG, không nhãn.

## Bảng cảnh đổi

| Cảnh | Mốc (tuyệt đối / trong chương) | Cũ → Mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s010c_ch09 | 1081.6–1086.3 / 01:40.6–01:45.3 | F15@1206 (Starliner rời ISS 6/9/2024, sai thời điểm) → **F29@152.8** (phòng điều khiển trong lúc tiếp cận/ghép ngày 6/6/2024, nhân viên đứng dậy, một người áo xanh quay người) | F29 NASA Boeing CFT Rendezvous and Docking, PD NASA; nằm trọn shot F29@152.6 (6,0 s) | NẶNG 01:40–01:49 |
| s299 | 1086.3–1090.87 / 01:45.3–01:49.9 | F15@1212.8 (cảnh rời trạm, có `stand_in`) → **F29@163.4** (phòng điều khiển, người áo xanh ra hiệu, cùng ngày 6/6/2024); bỏ `stand_in` | F29, PD NASA; nằm trọn shot F29@163.2 (7,3 s) | NẶNG 01:40–01:49 (phần 01:45–01:49) |
| s013_ch09 | 1104.23–1114.03 / 02:03.2–02:13.0 | I89 (quầy bán đồ ăn NASA HQ, băng rôn nhãn hàng, pizza) → **I110** (bàn họp báo lãnh đạo NASA + Boeing về CFT, 5/6/2024, Starliner trên màn hình), `motion: in`, `year: 2024` | I110 KSC-20240605-PH-KLS04_0067, PD NASA (đã khai footage.yaml) | NẶNG 02:02–02:12 |
| s010_ch09 | 1077.6–1081.6 / 01:36.6–01:40.6 | Giữ F28@0, thêm `motion: in`, `anchor {x:0.42, y:0.6}` để phóng về trái-dưới, đẩy logo „NASA ● LIVE“ khỏi vùng logo R | F28, PD NASA | nhẹ 01:36–01:40 |

Ghi chú ý đồ: câu „mất điều khiển cả 6 bậc tự do“ giờ nằm trên chính phòng điều khiển Starliner trong ngày tiếp cận (đúng thời điểm, đúng sắc thái căng), câu „Damals hieß es nur…“ tiếp tục ở phòng điều khiển cùng ngày. Lời nhận lỗi của Isaacman về „quyết định kỹ thuật và vận hành“ nằm trên bàn lãnh đạo NASA và Boeing của chính chuyến CFT.

## Phương án đã thử và trượt tiền kiểm (đừng lặp)
- Cảnh tài liệu PIT (D02 dòng 1.a cho s295/s010c, D04 dòng „culture prioritized…“ cho s013): trượt vì **tối đa 2 cảnh tài liệu/chương** (ch09 đã có s283, s032) và **mỗi ảnh chỉ dùng 1 lần** (D02, D04).
- F29@177 (khoang tàu lúc tiếp cận): trùng hình 100% với s253 (F01@400, ch01).
- F01@148 và F01@140.3 (tàu ở xa lúc tiếp cận): trùng hình 100% với s003_ch00 và s291 (khung gần như tối).
- F28@54.3 cho s010_ch09: trùng hình với s290 (F01@290, ch10).

## Lỗi chưa sửa và lý do
- **s295** (01:48–01:54 phiếu, nhẹ, sảnh trưng bày Artemis dưới câu „offiziellen Bericht“): giữ nguyên I88. Phương án phiếu (bìa/trang báo cáo PIT) vướng trần 2 cảnh tài liệu/chương và luật dùng ảnh 1 lần; không có ảnh báo cáo/thông cáo khác đã khai. Đề nghị: vòng sau cân nhắc xin `reuse_ok` cho D01 (bìa, chỉ dùng ở ch01 s256) kèm ngoại lệ trần tài liệu, hoặc khai thêm ảnh thông cáo NASA 19/2/2026.
- **s296** (Fincke dưới lời gián tiếp Isaacman, nhẹ): chưa sửa. I23 (Dragon Freedom) hoặc ảnh hợp đồng 2014 có thể dùng, nhưng em ưu tiên giữ bản đã đạt tiền kiểm.
- **s204** (Isaacman Farnborough 07/2026, nhẹ): chưa sửa; mọi ảnh Isaacman đã khai (I175–I180) đều cùng sự kiện Farnborough.
- **Cảnh đáp biển logo NASA dưới R (00:00–00:18, 01:22–01:28), cảnh flycam 18 s, cận Wilmore 46 s, trang báo cáo trượt vào (s283), chữ trang dưới logo R (s032)**: lỗi nhẹ, chưa sửa trong trần lượt.
- **Whisper bỏ trống 01:01.6–01:30, „räumte/räumt“**: thuộc giọng, ngoài phạm vi phiên (không đổi giọng). Người chạy máy cần nghe lại / chạy Whisper riêng đoạn này.

## Kết quả tiền kiểm cuối
- `precheck.sh qa/v5_tools/cand_ch09.json`: LỖI GỐC 1 (s291 ch10, F15 1900+22 s vắt qua điểm cắt, không thuộc ch09) · **LỖI MỚI 0** · **CH02: KHÔNG ĐỔI**.
- Không có cảnh báo nào nhắc s010_ch09, s010c_ch09, s299, s013_ch09.

## Trạng thái ghi
- **Đã `--apply`** vào `edl.json` (bản cũ lưu ở `qa/edl_v4_backups/`). Chưa render; cần render nháp lại ch09 và chấm lại `qc-chapter` vòng v5.
