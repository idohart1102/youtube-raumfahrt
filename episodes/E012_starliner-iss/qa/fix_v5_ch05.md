# E012 · ch05 „Die Thermoskanne" — sửa nội dung vòng v5 (theo qc-chapter_ch05_v4, 71/100, 3 lỗi nặng)

Người sửa: Opus 5.5 Medium (sua-noi-dung). Bản ứng viên: `qa/v5_tools/cand_ch05.json`. Không đổi lời, giọng, mốc `at`, audio_plan, tiếng gốc. Chỉ sửa cảnh ch05. Không SVG.

## Cảnh đã đổi

| Cảnh | Mốc tuyệt đối (mốc chương) | Cũ → mới | Nguồn | Dòng phiếu |
|---|---|---|---|---|
| s267 illus | 477.43–487.6 (0:00–0:10) | lớp chủ thể van `x 0.5, y 0.341, w 0.66` → `x 0.56, y 0.30, w 0.54` (thu nhỏ khoảng 18%, đẩy sang phải và lên trên; đáy ống van giờ khoảng y 0.63, tên chương ở khoảng y 0.8, cách nhau hơn 40 px) | giữ `e012_ox_valve_poppet_3d` | **nặng** 0:01: tên chương chạm ống van |
| s159 → **s309** (máy đổi tên) | 535.0–539.0 (0:57–1:01) | still I39 (vỏ Starliner tràn kín đáy khung) → clip **F08 @110.8–114.8** (shot danh mục F08@110.6: các vòi lần lượt khai hỏa), `stand_in` | F08 NASA PD, White Sands 2019 | **nặng** 0:57: chữ mốc đè vỏ tàu |
| s273 clip | 542.82–546.6 (1:05–1:09) | F09 @5.1 (mở bằng khung đen; cảnh khoang cẩu trong xưởng lần thứ ba) → **F08 @132.1–135.9** (shot F08@132.0: kỹ sư đeo tai nghe trong phòng điều khiển bài thử), `stand_in` | F08 NASA PD | **nặng** 1:05: khung đen; kèm lỗi nhẹ 1:05–1:09 (cảnh xưởng thứ ba) |

Lý do không dùng ảnh khác cho s159:
- I39 khổ 3:2 và vỏ tàu phủ kín cả dải đáy, nên đổi `anchor` hay `focus` đều không làm trống hai góc dưới.
- I144 cũng là vỏ tàu kín khung.
- I07 (crop vùng chân trời và đỉnh tàu) đạt về bố cục, nhưng ảnh này đã dùng ở s005_ch04. Muốn dùng lại phải có `reuse_ok`, mà cờ này cần GPT xác nhận trên bản render thật (`gpt_review.py reuse`), không làm được trên bản ứng viên. Vì vậy em bỏ phương án này.

## Đã thử rồi bỏ
- s271 → F08 @91.3 (thử từng vòi, cho câu „einzeln getestet"): làm nảy lỗi mới M9 „hơn 3 cảnh đứng thay liền nhau cùng nguồn F08". Em trả s271 về F09 @31.6 như cũ để giữ phần sửa lỗi nặng.

## Lỗi nhẹ chưa sửa
- 0:05–0:10 chưa có chú thích hay khung 4 góc chỉ gioăng Teflon: hết lượt.
- 0:09→0:11 van đổi kiểu, và 0:10–0:20 (s109/s268) chưa thấy gioăng phồng: cần tạo asset 9router mới, việc của người chạy máy (trần 2 lượt).
- 0:20–0:26 (s002_ch05) van cổng có tay quay: cần tạo lại `e012_oxline_vapor_bubbles_3d` có `refs`, việc của người chạy máy.
- 0:39–0:43 (s061) hình mờ và cháy sáng: chưa xử lý.
- 0:44–0:56 (s271, s009_ch04): s271 không đổi được vì vướng M9 (xem trên). Còn lỗi chữ „August 2024" chạm công nhân ở 0:45.
- 1:09–1:12 (s167) „Boeing hält …" đặt trên hình lãnh đạo NASA: ảnh đội Boeing trong kho đều có người tràn dải đáy (theo fix_v4).
- 1:13 (s008_ch00) ảnh tổ bay dùng lại; 1:14–1:26 và 1:32–1:38 là họp báo F14: chưa có nguồn thay đã khai.
- 1:27–1:31 (s010_ch05): đã có `stand_in` từ trước.
- ~1:27 „Service-Moduls": thuộc phần giọng, ngoài phạm vi edl.
- Cần để ý: sau khi sửa, ch05 có 3 cảnh F08 khai hỏa hoặc phòng điều khiển 2019 (s061, s309, s273), cộng s010_ch05 cũng là phòng điều khiển F08 nhưng ở shot khác (122.4 so với 132.0). Phần đứng thay của chương tăng, có thể vượt cảnh báo 15% của F3.

## Tiền kiểm cuối
`precheck.sh cand_ch05.json` → 1 lỗi, 20 cảnh báo; **LỖI MỚI: 0**; LỖI GỐC: 1 (s291, **ch10**, F15 1900.0+22.0 vắt điểm cắt danh mục; không thuộc ch05 nên em không sửa); **CH02: KHÔNG ĐỔI**. Tư liệu thật cả tập 91,4%.

## Đã `--apply`: CÓ
Đã kiểm `edl.json`: s267, s309 và s273 mang giá trị mới. Cần render lại ch05 và chạy `frame_check` để xác nhận: tên chương không còn chạm van, s309 và s273 không còn khung đen.
