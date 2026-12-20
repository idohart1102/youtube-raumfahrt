# Sửa v4s ch06 + ch08 theo GPT soi ảnh ghép (lượt 1/2) · E012 · 2026-12-19

timeline.py đã cấp mã mới cho các cảnh đổi: s292 → **s302**, s008_ch08_x1 → **s303**, s049 → **s304**.

| Cảnh | Lỗi GPT | Đã đổi |
|---|---|---|
| s292 → s302 (ch06, `ch06_1:Die#2`, ~4,5 s) | Ảnh I91 là cảnh thu hồi tàu ban đêm tháng 9, trong khi lời đang kể quyết định ngày 24/8 | Ảnh tĩnh I91 → clip **F14b 136,0–140,5 s** (họp báo NASA 24/8/2024, Nelson phát biểu, nằm trọn cảnh danh mục F14b@135.6). Đoạn này khác các đoạn F14b đã dùng (30 / 175 / 214,9 / 400,5). Nhường I91 cho đoạn kể cuộc hạ cánh. |
| s008_ch08_x1 → s303 (ch08, `ch08_3:Den`) | Lời gọi tên Peggy Whitson, nhưng hình là EVA của Williams (F19) | Clip F19@70 → ảnh tĩnh **P11 Peggy Whitson** (NASA PD, KSC-02pd0637), year 2001, motion in, anchor y 0,15 (giữ trọn mặt). P11 chưa dùng ở đâu khác. |
| s049 → s304 (ch08, `ch08_4:Europas`) | Hình Wilmore/Williams nằm dưới câu nói về phi hành gia châu Âu | Clip F17@120,82 → ảnh tĩnh **P15 Matthias Maurer** (NASA PD, jsc2020e056158_alt, ESA, Crew-3), year 2020, motion in, anchor y 0,15 (theo plan_lint báo xén mặt). Gỡ luôn lỗi trùng hình s049/s058 trong danh sách. |

Không đổi lời, mốc, audio. Không SVG, không ảnh AI, không tải nguồn mới. Sàn tư liệu thật 91,4% (plan_lint lần 1).

## plan_lint
- Lần 1 (`--auto-fix`): ở cảnh của em còn 2 lỗi: s302 (F14b 95,0 chưa có trong danh mục) và s304 (anchor). Em đã sửa cả hai: đổi in 95,0 → 136,0 và anchor y 0,3 → 0,15 (s303 cũng 0,15).
- Lần 2: **không chạy được**. Ngay ở lần 1, bộ chống lặp của plan_lint đã ngắt (chữ ký lỗi d11e3a035664 lặp tới vòng 6), bật `can_sep: true` trong status.yaml, nên rz.guard chặn mọi lần chạy sau, kể cả `--dry-run`. Em không tự gỡ cờ: phải có `status.py resume E012 --gate plan-lint --by sep`.
- 12 lỗi còn lại **không thuộc ch06/ch08**, có từ trước:
  - Đoạn nguồn vắt qua điểm cắt: s045, s058, s058_b (F17), s281 (F16), s301 (F20).
  - Ảnh dùng 2 lần: I36 (s163/s300), I87 (s212/s045_b), I35 (s170/s117), I100 (s166/s293).
  - Trùng hình: s058 với s275, s014_ch06, s045. Hai cảnh s275 và s014_ch06 thuộc ch06, nhưng gốc lỗi là s058 ở ch07.
  Các lỗi này cần phiên của chương tương ứng sửa, rồi báo MrBeast/Sếp mở cổng plan-lint.
