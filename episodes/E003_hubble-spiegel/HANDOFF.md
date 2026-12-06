# Bàn giao E003 (luồng v4, V2: một phiên một bước)
Cập nhật: 2026-12-06 tối, bước 4e (render chương).

## Đang ở đâu
- Bước 4e: ảnh ghép ĐẠT (lượt 5; p046 p053 p075 p128 theo ngoại lệ Opus `qa/asset_override.md`, MrBeast duyệt). Trộn âm xong (-14 LUFS). Render 9 chương + qc-chapter Neon High đang chạy nền (script `render_qc.sh` ở scratchpad phiên, log `/private/tmp/claude-501/e003_rq/`).
- Sau đó: sửa theo phiếu `qa/qc-chapter_chNN_vN.md` → bản cuối (`render.py --final`, `qc-final`, `vs-reference`, `qc-package`) → signoff → `deliver.py` (thumbnail chờ Sếp chọn).

## Xong
- Kịch bản (qc-script v4 ĐẠT 89), giọng (qc-voice v4 ĐẠT 97), plan_lint ĐẠT (77,6% tư liệu thật; 0-6 phút 76%; 12:00-15:07 71%).
- Thumbnail: 2 phương án đã thumb-offer (PA1 Hubble 1,3 mm vidIQ 84; PA2 Nicollier vidIQ 81), chờ Sếp chọn.
- Metadata `goi-dang/metadata.md`, meta_check ĐẠT (từ khóa Hubble / Teleskop / Nancy Grace Roman).

## Chú ý
- KHÔNG chạy `contact_sheet --stale` + `gpt_review sheet` khi còn cảnh ngoại lệ: máy chấm lại và đếm lượt → can_sep (sổ lỗi 72). Cảnh mới: `contact_sheet.py --only <id>` rồi `gpt_review.py sheet --pages <trang mới>`.

## Quyết định cần nhớ
- Tiêu đề Sếp duyệt, không đổi. Logo R, nhịp cảnh, không nhãn AI/Symbolbild, không chữ nguồn trên hình.
- F14 (họp báo 1990) đã nén lại để tiết kiệm ổ; F14 0:20-1:50 dùng cho ch01_5, o01 ở 121,0 s.
- Đoạn ch01_6, ch00_3 là sa bàn quang học (minh họa cách a); ch02_2 sơ đồ null corrector; ch04_4 vòi sen → COSTAR; ch08_2 hai gương Roman/Hubble.
- Luật chữ trên hình mới (656cd8e, core c4a6f879378d): ở bước kế hoạch cảnh đánh dấu `edl.json otons.<id>.speaker: true` cho 3 lời then chốt: o01 Douglas Broome 27.06.1990 (công bố cầu sai), o02 Richard Covey 04.12.1993 (bắt Hubble), o03 Barbara Mikulski 13.01.1994 („the trouble with Hubble is over“); cờ cảnh hình người nói là `speaker_shot`.
