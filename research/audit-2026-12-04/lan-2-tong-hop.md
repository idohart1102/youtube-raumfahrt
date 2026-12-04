# Tổng rà soát lần 2 trước khi sản xuất hàng loạt (2026-12-04)
Ba nguồn:
- Opus 5.5 tự rà.
- Một subagent đọc độc lập (báo cáo ghi lại trong phiên làm việc).
- Gemini 4 Neon High (`lan-2-gemini.md`, chấm 5/10).

**Kết luận chung**: luật và kiến trúc đã đủ (khoảng 8/10). **Chưa sẵn sàng chạy hàng loạt** vì thiếu tầng thực thi: bộ mẫu Remotion dùng chung, các script kiểm, các skill, tài liệu QC.

## Đã sửa trong lượt này (khớp những gì Sếp đã duyệt ở bộ máy bản 4)
- Ai soi hình: sổ tay B.1 và D, `AGENTS.md`, hiến pháp Điều 9 ô 4 giờ ghi **GPT 6.2 sol** soi hình, Neon High soi khớp hình với lời.
- vidIQ bắt buộc ở bước 1: `AGENTS.md`, la bàn 1.7 nguyên tắc 6.
- Sổ tay D trỏ tới bộ máy bản 4 và tóm tắt các cổng; câu "Gemini duyệt" thành "Neon High duyệt bản cuối".
- La bàn: nhịp "2-4 ngày/tập" thành "khoảng 1 tập/ngày, gối đầu 3 tập".
- `footage-sources.md`: câu "không ghi chữ AI trên hình" khớp hiến pháp 4.5.
- A.9 thêm kiểm câu nói rõ giọng tổng hợp; nhãn "KI-Illustration" cỡ 24 px khớp sàn ở `card-rules.md`.
- Màn hình kết: phần tử gắn lúc đăng theo kênh, video trong kho để trống vùng cuối.
- `docs/kho.md` thêm cột góc kể; `AGENTS.md` liệt kê `pilot/apollo13-test/`; `.gitignore` thêm `__pycache__/`.

## Còn mở, chờ Sếp quyết
Xem tin nhắn trả lời Sếp cùng ngày.
