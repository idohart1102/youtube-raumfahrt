---
name: qc-tap
description: Bước 5-6c của Raumzeugen - thumbnail và metadata, ghép bản cuối từ cache, Neon High duyệt bản cuối 3 đoạn, so kênh mẫu, Opus chốt mắt và điền bảng kiểm Điều 9 rồi bật cờ giao. Dùng khi mọi chương đã ĐẠT lớp chặn 3.
---

# QC cuối và chốt
1. **Thumbnail và metadata (Opus)**: skill `dong-goi` giai đoạn 2; thumbnail làm theo skill `tao-thumbnail` (mẫu thắng, chấm vidIQ, **đối chiếu nguyên tắc kênh** trước khi chốt).
   - Thumbnail ở `goi-dang/thumb/*.png`. Metadata ở `goi-dang/metadata.md` (bảng Titel, khối Beschreibung có `[KANAL]`, khối Tags).
   - Titel phải là tiêu đề Sếp đã duyệt (`promise.md` mục 2, skill `dat-tieu-de`). Từ khóa chính không có trong tiêu đề thì phải có trên thumbnail, ở câu đầu Beschreibung và trong Tags (`dat-tieu-de` mục 6).
   - **Chép mốc chương từ `goi-dang/chapters.txt`**, không tự gõ.
   - `gpt_review.py thumb <mã>` (đúng thời đại, đúng vật), rồi `gemini_run.py --role qc-thumbnail <mã>` (tối đa 3 vòng). Chấm vidIQ bắt buộc (Sonnet chạy `vidiq_upload_image` rồi `vidiq_score_thumbnail`), ghi điểm bằng `status.py vidiq <mã> --score <điểm> --thumb <file>`; dưới 80 thì sửa. Hết credit thì báo MrBeast và ghi cờ `status.py vidiq <mã> --pending --reason "…"` (vào kho với cờ "chưa chấm vidIQ", chấm bù trước khi đăng; luật v4.9 mục 5.6). Có bản chốt đạt thì `prune.py <mã>` dọn nháp `goi-dang/thumb-nhap/` (skill `tao-thumbnail` mục 8).
   - `meta_check.py <mã>` (C.3), rồi `gemini_run.py --role qc-package <mã>`.
2. **Bản cuối**: `render.py <mã> --final`.
   - Ghép từ cache, không render lại; máy kiểm chuẩn file.
   - Cắt 3 đoạn 480p vào `qa/review/`.
3. **Lớp chặn 4 (Neon High)**: `gemini_run.py --role qc-final <mã>`.
   - 3 lượt, mỗi lượt kèm toàn bộ kịch bản, phiếu lời hứa, metadata.
   - Đạt khi ≥ 85 điểm và 0 lỗi nặng; mục tiêu ≥ 90. Tối đa 2 vòng sửa; mỗi lần sửa là sửa cảnh, render chương, rồi ghép lại.
4. **So kênh mẫu**: `gemini_run.py --role vs-reference <mã>`. Bắt buộc ở 3 tập đầu của mỗi kênh (máy chặn chốt). Sau đó tự giác làm mỗi 5 tập (máy không chặn).
5. **Opus chốt (bước 6c)**:
   - Đọc báo cáo của Neon High.
   - **Chốt mắt** 6-8 khung ở điểm then chốt (mở, cú lật lớn, đoạn mất mát, kết): `preview.py <mã> --at <giây1>,<giây2>,…` (giây trong `render/final.mp4`) → `goi-dang/preview.png`. Opus xem ảnh này.
   - `status.py dieu9 <mã>`, rồi điền `qa/dieu9.md` (11 dòng, có căn cứ). Dòng 11 điền "chờ giao" (sổ kho do `deliver.py` ghi sau khi chốt).
   - `status.py signoff <mã>`: máy kiểm đủ cổng và Điều 9, khóa mã băm bản cuối, metadata, phụ đề, thumbnail.
