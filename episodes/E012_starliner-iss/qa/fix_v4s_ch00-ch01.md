# fix v4s ch00-ch01 · E012 · sua-noi-dung (Opus 5.5 Medium) · phiếu GPT soi ảnh ghép lượt 1/2

Bảng `## Cần sửa` (qa/sheet_review.md) chỉ có 1 dòng thuộc ch00/ch01: s022_ch01 (page_130). ch00: không có dòng nào.

| Cảnh | Lỗi | Đã đổi |
|---|---|---|
| s022_ch01 (`ch01_5:Aus`, 7,0 s) | [major] F15@1100 là cảnh Starliner rời ISS 6/9/2024, đặt dưới lời kể tiếng lạ từ loa ngày 31/8/2024; không khai stand_in | Giữ nguồn F15 (NASA PD), đổi `in` 1100.0 → **418.0** (418–425 s): toàn cảnh phòng điều khiển Houston lúc Starliner còn nối ISS, trước khi tháo ra; hình yên tĩnh, không có cảnh tàu tách ra, không lower-third, không logo nguồn; dải đáy ~10% là mép bàn/bảng điều khiển, không có người hay vật chính (đã kiểm 5 khung 418/420/422/424/425,5). Thêm `stand_in` nội bộ (không có nhãn trên hình). Không đổi lời, mốc hay audio. F15 418 s chưa cảnh nào dùng (đoạn gần nhất là 630 s). |

Ghi chú: không đụng tới s259 (F15@1400, `ch01_6:Weshalb`), s256 và s257 vì không có trong bảng Cần sửa của sheet_review hiện tại.

## Máy
`timeline.py E012` và `plan_lint.py E012 --auto-fix` **KHÔNG CHẠY ĐƯỢC**: tập đang dừng `can_sep: true` (status.yaml: "plan-lint lặp lại cùng chữ ký lỗi d11e3a035664 ở vòng 6, 14 lỗi gốc"). Phiên sửa nội dung không tự `status.py resume`. Cần MrBeast resume rồi chạy lại timeline + plan_lint.
