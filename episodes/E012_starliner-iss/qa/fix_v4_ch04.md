# Sửa v4 · E012 ch04 „Beweise, die verglühen“ (sau qc-chapter_ch04_v3)

Bản lưu trước khi sửa: `qa/edl.json.bak_v4_ch04`. Không có gói `qa/packs/sua-noi-dung_ch04*.md`, nên em sửa thẳng theo phiếu v3. Mốc lời giữ nguyên. Em gộp 3 cặp cảnh trong cùng khoảng thời gian (xóa s007_ch04_b, s008_ch04_b, s235; cảnh đứng trước kéo dài phủ khoảng đó). Không đổi lời, giọng, audio_plan hay tiếng gốc.

## Cảnh đã đổi

| Cảnh (mốc tương đối / tuyệt đối) | Cũ | Mới | Nguồn | Lý do (dòng phiếu v3) |
|---|---|---|---|---|
| s177 (11–17 s / 394,57–400,80, „verglüht in der Atmosphäre“) | still I162 (kỹ thuật viên lắp ESA PQM năm 2017, mặt đất) | clip F16 in 202,0 (đến ~208,2): quả cầu plasma hồng ngoại lúc vào khí quyển, có stand_in | F16 NASA JSC 7/9/2024, PD | **Nặng 11–16 s**: theo đúng phiếu, kéo hình hồng ngoại lên đúng chữ „verglüht“. Hình là khoang hồi quy nên khai stand_in, lời không khẳng định đó là mô-đun. |
| s004_ch04 (17–23 s) | F16 261,87 | giữ nguyên clip, thêm stand_in (khoang hạ dù) | F16, PD | Nhẹ 16–22 s: khai nguồn là khoang hồi quy. |
| s007_ch04 (+ gộp s007_ch04_b) (41–48 s / 424,83–431,40, „zwanzig große Triebwerke … 18-mal“) | F09 31,6 + F08 128,5 (nhân viên nữ phòng điều khiển, nhãn đè áo) | clip F08 in 47,6 (đến ~54,2): cận đáy mô-đun dịch vụ, thấy các vòi động cơ lớn | F08 NASA KSC hot fire 2019, PD | **Nặng 44–46 s**: bỏ người, đưa vòi động cơ lớn vào. Đáy khung là giàn thử, không có người hay vỏ tàu. |
| s008_ch04 (+ gộp s008_ch04_b) (48–53 s / 431,40–436,67, „Düsen gebündelt in Kästen … außen am Modul“) | F09 9,55 + 14,95 (khoang treo cẩu, nhãn đè vỏ và áo phản quang) | clip F08 in 66,0 (đến ~71,3): cụm doghouse gắn ngoài thành mô-đun dịch vụ trên bệ thử | F08, PD | **Nặng 46–56 s**: hình đúng vật cài trước #5. Đáy khung là lan can và mặt đất. |
| s009_ch04 (53–58 s / 436,67–441,20, „Doghouses, Hundehütten“) | still I26 (khoang hạ xuống SM, nhãn chạm vỏ) | clip F08 in 72,5 (đến ~77,0): cùng cụm doghouse, đoạn sau | F08, PD | **Nặng 46–56 s**: dời doghouse lên đúng chữ „Doghouses“, như phiếu khuyên ở mục Nhịp. |
| s178 (58–65 s, White Sands) | I160 | giữ ảnh, thêm stand_in (ESA PQM 2022) | images I160, PD | Nhẹ 56–64 s: khai stand_in nội bộ, không gắn nhãn. |
| s179 (65–74 s / 449,03–458,07, „feuern … Hunderte Zündimpulse“) | still I161 (khối thử đang được cẩu, không có lửa) | clip F08 in 26,0 (đến ~35,0): vòi phun mô-đun dịch vụ đang phun lửa ở White Sands | F08, PD | **Nặng 64–74 s**: hình đúng hành động. Đây là đợt thử 2019 nên khai stand_in, lời không chỉ vào năm của hình. |
| s012_ch04 (79–86 s / 463,03–470,17, „Schub … bricht ein“) | F08 91,1 (tấm doghouse tĩnh) | clip F08 in 36,0 (đến ~43,1): lửa phun rồi tắt dần thành khói | F08, PD | Nhẹ 78–86 s: thấy lực đẩy sụt. Bỏ lần dùng thứ ba của cùng khung doghouse tĩnh. |
| s180 (+ gộp s235) (87–94 s / 470,17–477,43, „… am Boden wiederholen … in der Hundehütte“) | still I159 (vòi có nắp đỏ, ESA) + still I129 (tháp ULA) | clip F08 in 80,0 (đến ~87,3): cụm doghouse trên bệ thử tới hết chương | F08, PD | **Nặng 90–93,8 s** + nhẹ 86–90 s: kết chương bằng đúng cụm doghouse. Bỏ khung tháp ULA lặp ý với cảnh đầu chương. |

Đã kiểm tay:
- Các đoạn nguồn không chồng nhau trong tập. F08: 26,0–35,0 / 36,0–43,1 / 47,6–54,2 / 66,0–71,3 / 72,5–77,0 / 80,0–87,3. Các lần dùng F08 khác đều từ 122,37 trở đi. F16 202,0–208,2 không chồng 125 / 261,87 / 328,97 / 354,9.
- Em đã soi khung ở 26,2 / 30 / 34,8 / 36,2 / 40 / 43 / 47,8 / 53,9 / 66,2 / 71 / 72,7 / 76,8 / 80,2 / 87 (F08) và 202,2 / 205 / 208 (F16).
- Mọi cảnh mới đều ≥ 4,5 s và đều là clip tư liệu thật, nên tỉ lệ tư liệu thật của chương tăng (4 ảnh đứng đã thành clip).
- Không SVG, không nhãn. Mọi stand_in mới khai trong edl.json. Lời không đổi.
- Góc phải trên của F08 rơi vào dải đen 4:3, không có bug kênh khác.

## Chưa sửa được / chưa chạy

1. **timeline.py và plan_lint.py không chạy được.** Cờ `can_sep: true` (plan-lint lặp chữ ký cec1e00918ca, 30 lỗi gốc) khiến `rz` chặn mọi script. Gỡ cờ là việc của Sếp/MrBeast (`status.py resume E012 --reason "..."`). Sau khi gỡ cờ, chạy theo thứ tự: `timeline.py E012`, rồi `plan_lint.py E012 --auto-fix`, rồi `plan_lint.py E012`. Có thể V5 bắt lệch năm: cảnh 2019 nằm trong chương 2024 (đã khai stand_in như s012 cũ).
2. **F08 là khung 4:3 có dải đen hai bên, và có chữ ghi hình cháy sẵn** („WSTF 300 AREA“ ở trên, mã giờ „17A STARBOARD“ ở dưới) trong các đoạn 26–54 s. Clip không có crop/zoom theo từng cảnh, nên em không cắt bỏ được (cùng giới hạn đã ghi ở ch00). Nhãn thanh chương sẽ nằm trên dải đen hoặc chữ ghi hình, không nằm trên người hay vỏ tàu. Người chấm vẫn có thể ghi lỗi nhẹ. Nếu muốn sạch hẳn thì cần thêm crop theo cảnh vào core, hoặc lấy khung tĩnh từ F08 khai thành ảnh.
3. **HUD hồng ngoại F16** (s177, s004): clip không crop được nên còn HUD. Lỗi nhẹ.
4. **Không sửa** (nhẹ, chưa có hình thay đạt dải đáy):
   - s001 (0–6 s, tên lửa dưới câu „Techniker“): ảnh kỹ thuật viên I162 có người tràn xuống dải đáy.
   - s002 (5–11 s, khung tối) và s042 (29–35 s, khung đen): kho không có cận SM/RCS nào có đáy trống.
   - s005 (22–28 s): chỉ cần soi lại ở 720p.
   - Quãng nghỉ ở cú lật ~56 s: thuộc audio, ngoài phạm vi vòng này.
