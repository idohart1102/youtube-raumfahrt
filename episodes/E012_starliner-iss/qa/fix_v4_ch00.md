# Sửa v4 · E012 ch00 (sau qc-chapter_ch00_v3)

Bản lưu trước khi sửa: `edl.json.bak_v4`. Mốc lời giữ nguyên, không chia/gộp cảnh, không đổi lời, giọng, audio_plan hay tiếng gốc.

## Cảnh đã đổi

| Cảnh (mốc) | Cũ | Mới | Nguồn | Lý do (dòng phiếu v3) |
|---|---|---|---|---|
| s240 (17,4–24,2 s, „Kommandant Butch Wilmore … hält die Kapsel auf ihrem Haltepunkt“) | still I132 (Atlas V trên bệ SLC-41, pha trước phóng) | clip F01 in 186,0 (đến ~192,8) | F01 NASA JSC Docking Day Highlights 6/6/2024, PD | **Lỗi nặng ~16–24 s.** Camera ngoài ISS quay Starliner đang treo ở điểm giữ trước trạm, đúng pha 6/6. Đoạn này chưa ai dùng, không trùng cảnh 0–6 s hay 30–36 s. Nguồn NASA không có khung buồng lái có Wilmore (đã xem hết 61 shot của F01). |
| s003_ch00 (13,0–17,4 s) | clip F01 in 120 (khung gần đen, Starliner là chấm nhỏ) | clip F01 in 178,6 (đến ~183,0) | F01, PD | Nhẹ ~12–16 s: thay bằng cú gần hơn trong cùng đợt tiếp cận. Capsule rõ, nằm phải-trên, đáy là nền đen và vành Trái Đất. |
| s005_ch00 (24,2–30,5 s, „Am Servicemodul schaltet die Bordsoftware …“) | clip F29 in 30 (toàn cảnh MCC, có bug NASA LIVE, màn hình chiếu cửa nối sau khi cập) + chú thích „Mission Control, Houston“ | clip F01 in 219,0 (đến ~225,3), bỏ chú thích | F01, PD | Nhẹ ~24–30 s và bug ~25–29 s: cận Starliner kèm Servicemodul lúc tiếp cận cạnh ISS, đúng vật, đúng pha. F01 đoạn này không có bug. Bỏ chú thích MCC vì hình không còn là MCC. |
| s217 (36,6–43,3 s, „… den Rückzug von der Station, ohne anzudocken“) | still I143 (Starliner **đã cập** Harmony) | clip F01 in 225,4 (đến ~232,2) | F01, PD | Nhẹ ~36–42 s: Starliner còn treo trước trạm, chưa cập. Không chồng s013_ch01 (bắt đầu từ 232,31). |
| s216 (30,5–36,6 s, „5 von 28 …“) | I141, anchor y 0,35 (capsule cụt mép trên) | I141, anchor y 0,12 | images I141, PD | Nhẹ ~30–36 s: ảnh dọc 1280×1920, khung 16:9 lấy phần 0–37 % trên cùng nên thấy trọn capsule. Dải đáy là không gian tối. |
| s156 (6,3–13,0 s) | hero pos `bl` (nằm trên thân mô-đun ISS) | hero pos `tl` | — | Nhẹ ~7–11 s: đưa thẻ hook lên vùng đen trái-trên, tránh vỏ mô-đun. Starliner nằm phải-trên nên không bị đè. Thời điểm hiện thẻ giữ nguyên (at 0,3, khoảng 6,6 s, vẫn ≤ 7,0 s). |
| s009_ch00 (48,6–53,4 s) | clip F30 in 5 | thêm `push: true` | F30, PD | Nhẹ ~49–51 s (logo NASA góc phải trên): đẩy khung chậm để giảm phần logo. **Chưa chắc hết logo**, xem bên dưới. |

Đã kiểm tay: các đoạn F01 mới không chồng nhau và không chồng cảnh khác của tập (178,6–183,0 / 186,0–192,8 / 219,0–225,3 / 225,4–232,2; lân cận s104 194,0, s255 đến 218,35, s013_ch01 232,31). Nguồn F01 dài 862 s. Cả 4 cảnh mới là clip tư liệu thật nên tỉ lệ tư liệu thật của chương tăng (s240 đổi từ ảnh đứng sang clip). Không SVG, không nhãn, không stand_in mới. Ch00 không có thanh chương, và các cảnh mới không có thẻ ở dải đáy.

## Chưa sửa được / chưa chạy

1. **timeline.py và plan_lint.py không chạy được.** Tập đang có cờ `can_sep: true`, lý do: „plan-lint lặp lại cùng chữ ký lỗi cec1e00918ca … vòng 2, 30 lỗi gốc“. `rz` chặn mọi script. Em không tự gỡ cờ vì gỡ cờ là quyết định của Sếp/MrBeast (`status.py resume E012 --reason "..."`). Sau khi gỡ cờ cần chạy lại theo thứ tự: `timeline.py E012`, rồi `plan_lint.py E012 --auto-fix`, rồi `plan_lint.py E012`. 30 lỗi gốc đó có từ trước vòng sửa này và có thể nằm ở chương khác. Chưa kiểm được chúng.
2. **Logo NASA trên F30 (s009_ch00):** mọi nguồn cảnh đáp biển đã khai (F30, F23) đều có logo NASA ở góc phải trên. Clip trong schema không có crop/zoom riêng từng cảnh. Đổi `crop_at` trong footage.yaml sẽ đụng s001_ch09, s028, s031 ở chương khác nên em không đổi. Hiện chỉ có `push`. Nếu người chấm vẫn bắt lỗi này thì cần thêm crop theo cảnh vào core (một tập chạy trên một bản core) hoặc khai thêm nguồn sạch.
3. „Kommandant Butch Wilmore“ vẫn chưa có hình Wilmore: không có tư liệu NASA buồng lái ngày 6/6 đã khai giấy phép. Phiếu chấp nhận phương án hình camera ngoài quay Starliner đang giữ vị trí.
4. Lần chuyển cảnh đầu (s001_ch00 đến s156 tại 6,3 s) không đổi.
