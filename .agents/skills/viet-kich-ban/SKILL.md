---
name: viet-kich-ban
description: Bước 3 của Raumzeugen - số liệu thô, brief, facts.md, kịch bản tiếng Đức theo chương và bản lược tiếng Việt, qua máy kiểm A.9 và cổng Neon High. Dùng sau khi có phiếu lời hứa (dong-goi giai đoạn 1). Opus viết; Gemini chỉ chấm.
---

# Viết kịch bản
Luật: hiến pháp; sổ tay A (A.1-A.11); `promise.md`; `docs/review-brief.md` mục "Kịch bản".

1. **Số liệu thô (Carbon Med)**: `gemini_run.py --role research <mã>`, rồi chép phần trả lời vào `raw.md`.
2. **Brief (Opus)** `brief.md`:
   - Thang câu hỏi, kiểu cấu trúc (A.6), nhóm độ dài (ghi vào `status.yaml` ô `length_group`).
   - Điều mới so với video tiếng Đức cùng đề, góc DACH.
3. **Dữ kiện (Opus)** `facts.md`: mỗi dòng có mã (F01 …), dữ kiện, nguồn kèm link. Mọi con số, ngày, lời trích trong kịch bản phải có dòng ở đây.
   - Kiểm: `gemini_run.py --role fact-check <mã>` (Neon Med). Opus xử lý mọi dòng NGHI và SAI.
4. **Kịch bản (Opus)** `script.de.md`, theo khung A.11:
   - Phần ghi chú trên dòng `---`.
   - Mỗi câu một dòng, `[KAPITEL: Tên]`, `[O-TON o01]`, `[PAUSE 1.2s]`, `[RẼ]`.
   - Đoạn văn cách nhau một dòng trống, mỗi đoạn 3-8 câu. Mỗi đoạn là một lượt TTS, nên sửa một câu chỉ tạo lại giọng của đoạn đó.
   - **Không** có câu nói rõ giọng tổng hợp (Sếp chốt 2026-12-05, từ E002). Tập có ảnh AI thì nói rõ ảnh AI trong 90 giây đầu. Minh bạch giọng tổng hợp chỉ ở mô tả và nhãn YouTube.
   - `script_check.py` (core, đang khóa) vẫn đòi câu cũ: tới khi sửa, Opus ghi ngoại lệ cổng `script-machine` bằng `status.py override` kèm lý do; khi chấm `qc-script` truyền `--note` báo tiêu chí 7 đã đổi.
   - Độ dài: khoảng 130 chữ/phút (`docs/voice-konrad.md`). Số chữ theo bảng sổ tay A.4: tập 22-26 phút cần khoảng 2.550-3.100 chữ.
   - Kèm `script.vi.md`: bản lược tiếng Việt cho Sếp và MrBeast đọc, không chặn tiến độ.
5. **Máy kiểm**: `script_check.py <mã>` phải ĐẠT trước khi gửi người chấm.
6. **Cổng kịch bản (Neon High, tối đa 3 vòng)**: `gemini_run.py --role qc-script <mã>`.
   - Opus sửa gộp mọi lỗi trong một lượt rồi chạy lại.
   - Quá 3 vòng thì máy đặt `can_sep`, dừng và báo MrBeast.
7. Tên, số, viết tắt dễ đọc sai: thêm vào `core/lexicon.yaml` **trước** bước giọng.
