# Bàn giao E003 (luồng v4, V2: một phiên một bước)
Cập nhật: 2026-12-06 13:00, sau upgrade-core 469709ac35a1 (luồng v4 + luật thumbnail v5.0).

## Đang ở đâu
- Bước 3 (kịch bản): `can_sep: true` (cổng script quá trần 3 lượt). MrBeast duyệt thêm 1 lượt (msg_71b4177786a4); lệnh `status.py resume` bị bộ phân loại quyền chặn, Sếp chạy tay (item 21).
- Sau khi gỡ cờ: `coverage.py E003` → `--review` (ch03_1 sẽ SAI như cũ: không có hình hợp pháp cho đoạn chế giễu; theo V10 dùng lối thoát minh họa hoặc ngoại lệ Opus) → `gemini_run.py --role qc-script E003` vòng 4 (lời nhắc mới có 6 tiêu chí V11). Trượt chỉ vì lỗi nhẹ: ngoại lệ Opus rồi đi tiếp; lỗi nặng mới: báo MrBeast.

## Xong
- Tư liệu F01-F32 (F04 bỏ, F29 loại + xóa); raw, brief, facts (F01-F60), promise (qc-promise v2 ĐẠT 88), kịch bản Đức ~1.940 chữ + `script.vi.md`, oton o01-o03 (đã kiểm người nói), hook.yaml (GPT hạng 1: h1 Thornton giữ cánh pin).
- Bảng phủ: máy ĐẠT; GPT còn 1 SAI ch03_1 (3 ngoại lệ Opus đã ghi).
- Thử tên: 44/47 đạt; Endeavour (Endèwwer), Musgrave (Mássgrejw) chưa đạt sau 5 vòng → `voice.py --skip-audition`, cổng giọng nghe lại.
- Thumbnail: 2 phương án ở `goi-dang/thumb/` (P1 Hubble „1,3 MM“ vidIQ 81; P2 Nicollier „HUBBLE-RETTUNG“ vidIQ 81), phiếu `goi-dang/thumb-phieu.md`. Chưa chạy: `gpt_review.py thumb`, `qc-thumbnail`, `status.py thumb-offer` (bị can_sep chặn).

## Việc dở
- Giọng: lần chạy đầu lỗi đoạn rỗng do dòng [RẼ] (đã sửa định dạng). Chạy lại qua `heavy.py` sau khi cổng kịch bản ĐẠT.
- Dựng (4b-4e), render: chỉ khi E002 render xong (máy 16 GB); mọi lệnh nặng bọc `core/scripts/heavy.py run --`.

## Quyết định cần nhớ
- Tiêu đề Sếp duyệt, không đổi. Logo R, nhịp cảnh, không nhãn AI/Symbolbild, không chữ nguồn trên hình.
- F14 (họp báo 1990) đã nén lại để tiết kiệm ổ; F14 0:20-1:50 dùng cho ch01_5, o01 ở 121,0 s.
- Đoạn ch01_6, ch00_3 là sa bàn quang học (minh họa cách a); ch02_2 sơ đồ null corrector; ch04_4 vòi sen → COSTAR; ch08_2 hai gương Roman/Hubble.
- Luật chữ trên hình mới (656cd8e, core c4a6f879378d): ở bước kế hoạch cảnh đánh dấu `edl.json otons.<id>.speaker: true` cho 3 lời then chốt: o01 Douglas Broome 27.06.1990 (công bố cầu sai), o02 Richard Covey 04.12.1993 (bắt Hubble), o03 Barbara Mikulski 13.01.1994 („the trouble with Hubble is over“); cờ cảnh hình người nói là `speaker_shot`.
