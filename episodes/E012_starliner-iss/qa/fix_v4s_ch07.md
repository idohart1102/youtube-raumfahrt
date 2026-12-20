# Sửa v4s ch07 theo phiếu GPT soi ảnh ghép (lượt 1/2), phiên sua-noi-dung Opus

Bản lưu trước khi sửa: `edl.json.bak_v4s_ch07`. Chưa render, chưa chấm, chưa commit.

## Cảnh đã đổi
| Cảnh | Trước → sau | Lý do (phiếu GPT) |
|---|---|---|
| s045 (709,70–715,24) | F27@200 (họp báo, có logo NASA) → **F17@150** (Wilmore trên ISS, không logo) | Hình chỉ có phòng điều khiển; logo NASA chạm logo R |
| s045_b mới (715,24–719,77) | **still I87** (Wilmore đeo đèn trán ở cửa khoang, 2024), ở nhịp «Er hält das Mikrofon…» | như trên |
| s116 (o05, 719,77–726,77) | F29@163 (phòng điều khiển, tháng 6) → **still I36** (Starliner trên nền đen trung tính, đáy trống), khai `stand_in` | Bỏ clip ghép nối tháng 6; tiếng gốc 31/8 trên nền trung tính |
| s117 (726,77–732,63) | P01 (thanh chương đè áo) → **still I35** (Starliner nhỏ trên nền đen, đáy trống), `stand_in` | Lỗi nặng v5.9 |
| s058 (736,83–745,53) | F27@400 (chân Williams + logo NASA) → **F17@156** (ISS, không logo) | Lỗi nặng v5.9 + logo |
| s058_b mới (745,53–751,83) | **F17@166** (Williams trên trạm), ở nhịp «Für Wilmore und Williams…» | cắt về hai phi hành gia |
| s281 (803,57–808,57) | F16@404 → **F16@414,5** (khoang xuống thấp nhất) | F16 hết ở 420 s, khoang vẫn còn treo dù. Không có đoạn chạm đất hay túi khí |
| s039_ch07 (841,77–845,80) | P05 (mốc chạm mũ) → **clip F20@19,0** (Hague + Gorbunow ra cửa, 28/9/2024) | Lỗi nặng v5.9 |
| s039_ch07_r2 | **xóa**: s039 gộp cả hai tên | Không nhận ra Gorbunow trong ảnh nhóm P07 |
| s293 (853,67–858,23) | P02 (chữ đè tay) → **still I100** (Wilmore + Williams cùng khung), anchor y=0, motion none | Lỗi nặng v5.9; Williams hiện khi lời đọc tên Wilmore |
| s157_c | **xóa**: s293 kéo dài phủ «…Wilmore und Williams» | Hague/Gorbunow dưới câu nêu tên Wilmore/Williams |

## plan_lint sau sửa: KHÔNG ĐẠT (13 lỗi). Lỗi do em tạo ra, chưa sửa xong (hết trần lượt):
1. **Ảnh dùng 2 lần**: I87 (cũng ở s212), I35 (s170), I100 (s166); có thể cả I36 (s163, s300). Cần đổi sang ảnh chưa dùng: thử I37, I40, I41, I76 cho s116/s117; I170, I168, I99, I43 cho s045_b/s293. Lần thử tự chọn bằng script bị lỗi StopIteration nên không ghi gì.
2. **Đoạn vắt qua điểm cắt danh mục**: s045 F17 150+5,5; s058 F17 156+8,7; s058_b F17 166+6,3; s281 F16 414,5+5. Phải căn `in` khớp cảnh danh mục, hoặc chia ngắn lại.
3. **Trùng hình**: s058 gần trùng 100% với s275, s014_ch06, s045, s049 (cùng cuộn F17). Nên đổi s058 sang nguồn khác.
4. **s281**: F16 không có cảnh túi khí hay chạm đất. F11 (OFT-1, cùng khoang Calypso) có chữ nguồn đè hình, nên không dùng. Cần tư liệu mới, hoặc sửa bảng phủ.

Phương án dự phòng: khôi phục `edl.json.bak_v4s_ch07`, rồi chỉ giữ các thay đổi đã sạch lint là s039_ch07 (F20@19), xóa r2/s157_c và s293.
