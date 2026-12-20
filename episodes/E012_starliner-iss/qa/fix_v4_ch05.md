# E012 · ch05 „Die Thermoskanne" — sửa nội dung vòng v4 (theo qc-chapter_ch05_v3, 59/100, 9 lỗi nặng)

Người sửa: Opus 5.5 Medium (sua-noi-dung). Bản lưu trước khi sửa: `edl.json.bak_v4_ch05`.
Không có gói `qa/packs/sua-noi-dung_ch05*.md`: em sửa thẳng theo phiếu v3.
Không đổi lời, giọng, audio_plan, tiếng gốc hay mốc lời. ID cảnh dưới đây là ID sau khi chạy `timeline.py` (máy đã đổi tên một số cảnh).

## Cảnh đã đổi

| Mốc chương | Cảnh cũ → mới | Nguồn mới | Lý do (dòng phiếu) |
|---|---|---|---|
| 0:00–0:10 | s176 (I46, khoang trong tháp) + s056_b (F08 người ở máy tính) → **s267** illus | 9router `e012_ox_valve_poppet_3d` (mặt cắt van poppet oxy hóa RCS, gioăng Teflon còn nguyên) + nền `e012_bg_studio_dark` | 3 lỗi nặng: 0:00 sai vật (van), 0:05 chữ thanh chương đè áo, 0:05 thiếu gioăng Teflon. Cũng hết lỗi nhẹ tên chương chạm người công nhân ở 0:01 |
| 0:10–0:20 | s174 (I47, tên lửa ULA) + s139_x2 (F09 xưởng 2019) → **s268** illus | 9router `e012_ox_valve_seal_swollen_3d` (cùng van, gioăng mềm, phồng, lấn vào đường dẫn) | 2 lỗi nặng: 0:10 và 0:16 sai vật ở câu cơ chế hỏng. Cũng hết lỗi nhẹ trùng xưởng 0:17 / 0:39 |
| 0:26–0:31 | s184 (I86, lắp module 2022) → **s269** illus | 9router `e012_doghouse_pod_3d` (cụm doghouse trên module dịch vụ, refs F08 + I15) | lỗi nặng 0:26–0:44: không có doghouse |
| 0:31–0:38 | s004_ch05 + s004_ch05_b (F08 phòng điều khiển 2019) → **s270** illus | 9router `e012_doghouse_heat_trapped_3d` (mặt cắt doghouse, nhiệt dồn lại, OMAC bên cạnh nung thêm) | như trên (Thermoskanne) |
| 0:38–0:44 | s061 (F09 xưởng 2019) → **s061** clip | F08 @110.8 (cụm doghouse thật khai hỏa, White Sands 2019), `stand_in`, `reuse_ok` | như trên (động cơ lớn bên cạnh làm nóng) |
| 0:44–0:47 | s057 (I85 Pad Abort 2019, 13,4 s) → **s271** clip 3,3 s | F08 @98.6 (doghouse khai hỏa, bài thử trước bay 2019), `stand_in`, `reuse_ok` | lỗi nặng 0:44–0:56: hình ngược lời; rút cảnh |
| 0:47–0:58 | (phần còn lại của s057) → **s272** illus | `e012_doghouse_pod_3d`, khung thu về trọn cụm, `reuse_ok` | „komplette Hundehütte … niemand geprüft / Heimweg" |
| 0:58–1:02 | s185 (I174, chân dung họp báo) → **s159** still | I39 (Starliner ghép ở ISS, 15/6/2024, góc khác cảnh kết I03), anchor y 0 | lỗi nặng 0:56: cú rẽ sai sự kiện, sai sắc thái |
| 1:05–1:09 | s187 (I58, lễ ký kết „LEADING THE FINAL FRONTIER") → **s273** clip | F08 @94.0 (các vòi khai hỏa), `stand_in`, `reuse_ok` | lỗi nặng 1:04–1:08: không liên quan |
| 1:28–1:33 | s010_ch05 (F08 phòng điều khiển 2019) | giữ clip, thêm `stand_in` | lỗi nhẹ 1:27 |

Sau sửa, các khối minh họa liền nhau dài nhất: 0:12–0:38 (26,4 s, dưới trần 30 s, xen `s109` thật 1,8 s ở 0:10). Sàn tư liệu thật cả tập trước lần chạy cuối: 95,1% (cửa sổ 6–12 phút 96%), dư rất xa sàn 75/75/65.

## Chưa sửa xong / còn chặn

1. **4 asset 9router chưa được tạo.** Em đã khai đủ prompt, bảng màu vật liệu, `refs` trong `images.yaml` (`e012_ox_valve_poppet_3d`, `e012_ox_valve_seal_swollen_3d`, `e012_doghouse_pod_3d`, `e012_doghouse_heat_trapped_3d`; ảnh ref `media/ref/F08_doghouse_90s.jpg` lấy từ F08 NASA PD). Khi em gọi `gen_images.py` thì máy từ chối: `claude-opus-5-5` không nằm trong chuỗi người chạy máy của bước tao_anh. **Người chạy máy (gemini-4-neon-medium → claude-sonnet-5-5) cần chạy:**
   `gen_images.py E012 --only e012_ox_valve_poppet_3d,e012_ox_valve_seal_swollen_3d,e012_doghouse_pod_3d,e012_doghouse_heat_trapped_3d --runner <model>`, rồi `prep_assets.py`, `check_cutout.py`, và soi ảnh ghép „đúng chi tiết" (van phải là van poppet điện từ của tàu, không có tay quay).
2. **plan_lint chưa chạy được tới 0 lỗi.** Lần chạy `plan_lint --auto-fix` đầu tiên dừng sớm vì lặp cùng chữ ký lỗi `21895fca00f5` (73 lỗi gốc, phần lớn ở ch00/ch01/ch04: F01/F15 vắt điểm cắt danh mục, D01/I30 dùng 2 lần, cảnh trùng khung F01). Lần dừng đó bật `can_sep: true` trong `status.yaml`, nên các lần chạy plan_lint sau đều bị chặn. Em không tự `status.py resume` vì việc này thuộc MrBeast. Ở lần chạy có kết quả (trước khi em giảm F08 lần hai), lỗi dính ch05 là F08 vắt cảnh danh mục, trùng khung với cảnh F08 ở ch04, và ảnh 3D chưa có. Em đã chỉnh: đưa 3 đoạn F08 vào trong cảnh danh mục @93.6, @98.4, @110.6, thêm `reuse_ok`, bỏ 2 đoạn F08 thừa (s109 quay về F09 như cũ). Chưa chạy lại để xác nhận.
3. **Cảnh báo đứng thay:** phần đứng thay của ch05 còn khoảng 13–18 s (F08 2019 + s109 + s010_ch05), vẫn có thể trên ngưỡng 15% của F3. Không có tư liệu thật nào ghi lần thử đốt khi đang ghép (27/7/2024) hay phòng điều khiển Boeing 2024 có giấy phép.
4. **Lỗi nhẹ chưa sửa:**
   - 0:20–0:26 bọt khí, van vẽ thành van cổng có tay quay: cần tạo lại `e012_oxline_vapor_bubbles_3d` (người chạy máy làm, vì tính vào trần 2 lượt).
   - 1:08 „Boeing hält …" đang đặt trên I111 (lãnh đạo NASA). Ảnh đội Boeing năm 2024 trong kho (I70–I73, I90, I93) đều có người tràn vào dải đáy 170 px, nên sẽ phạm luật 8.7.
   - 1:14–1:26, 1:32–1:38: F14 (họp báo 24/8). Không có tư liệu phòng họp kỹ thuật tháng 7–8/2024. Ảnh tổ bay I146 tràn dải đáy.
   - ~1:27 „Service-Moduls" thuộc phần giọng/lexicon, ngoài phạm vi edl.
5. Rủi ro dải đáy của I39 (s159): thân tàu nằm giữa dải đáy, hai góc là mây/Trái Đất. Cần kiểm `frame_check.py` sau khi render.
