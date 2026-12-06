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
   - Kiểm: `gemini_run.py --role fact-check <mã>` (Neon Med). Opus xử lý mọi dòng NGHI và SAI. Luồng v4: chạy song song với `qc-promise` (hai lượt không phụ thuộc nhau).
4. **Kịch bản (Opus)** `script.de.md`, theo khung A.11:
   - Phần ghi chú trên dòng `---`.
   - Mỗi câu một dòng, `[KAPITEL: Tên]`, `[O-TON o01]`, `[PAUSE 1.2s]`, `[RẼ]`.
   - Đoạn văn cách nhau một dòng trống, mỗi đoạn 3-8 câu. Mỗi đoạn là một lượt TTS, nên sửa một câu chỉ tạo lại giọng của đoạn đó.
   - **Không** có câu nào báo AI (giọng tổng hợp, ảnh AI) trong lời đọc (Sếp chốt 2026-12-05, từ E002). Minh bạch AI chỉ ở mô tả video và ô nhãn YouTube khi đăng.
   - `script_check.py` từ E002 **cấm** mọi câu báo AI trong lời đọc (không cần ngoại lệ).
   - Độ dài: khoảng 130 chữ/phút (`docs/voice-konrad.md`). Số chữ theo bảng sổ tay A.4: tập 22-26 phút cần khoảng 2.550-3.100 chữ.
   - Kèm `script.vi.md`: bản lược tiếng Việt cho Sếp và MrBeast đọc, không chặn tiến độ.
5. **Máy kiểm**: `script_check.py <mã>` phải ĐẠT trước khi gửi người chấm. Từ E003 máy còn chặn: 6 phút đầu không có `[O-TON]` (sổ lỗi 43), kịch bản giống tập khác trong kho (chuỗi 5 chữ trùng trên 6% hoặc từ 3 câu dài trùng nguyên văn; luật 8).
5b. **Bảng phủ tư liệu theo câu** (bước B4, bắt buộc từ E003 trước cổng kịch bản; luồng v3, `coverage.py`):
   - Trước đó: `facts.md` có khối `## Thực thể` (tên như trong kịch bản Đức | loại); `hook.yaml` 8-12 ứng viên hình mở → `gpt_review.py hook <mã>` (chạy nền khi viết tiếp).
   - `coverage.py <mã> --init` tạo `coverage.md`; Opus điền mỗi đoạn: mốc tư liệu (`F05 7:15-7:45; I02`), loại `đúng` / `đứng thay` / `minh họa` / `thiếu`. Máy kiểm theo câu: câu nêu nơi/người/sự việc cụ thể có tên riêng thì không dùng hình đứng thay (dùng `minh họa` hoặc viết lại câu); sàn tư liệu dự kiến 75% cả tập và 6 phút đầu; sa bàn/minh họa có chiều sâu trước 2:00; đoạn đầu gán hình mở trong hạng đầu của `qa/hook_rank.json`.
   - Đoạn `thiếu`: rút hoặc viết lại đoạn lời ngay (chương 8 E001 mất 4 giờ vì thiếu hình Hamilton). Đoạn `đứng thay`: lời không gán ngày cho hình.
   - `coverage.py <mã> --review`: GPT 6.2 sol xem 3 khung mỗi mốc kèm lời (cổng `coverage`). Luồng v4: lượt sau **chỉ soi dòng mới hoặc đã đổi**, dòng không đổi giữ kết luận cũ kể cả SAI; `--full` soi lại cả bảng. Dòng SAI thì đổi mốc hoặc sửa lời.
   - **Lối thoát** (luồng v4, V10): câu khẳng định cụ thể không có tư liệu hợp pháp thì đổi dòng đó sang `minh họa` (4 cách, `illus_reason`) hoặc viết lại câu. Ngoại lệ Opus (`status.py override --gate coverage`) chỉ khi cả hai không được, ghi rõ vì sao.
5c. **Tự kiểm 6 tiêu chí kênh mẫu** (luồng v4, V11; `docs/review-brief.md` mục "Kịch bản"): trước khi gửi cổng kịch bản, Opus tự soát kịch bản theo 6 tiêu chí và sửa. Tập trên `core_ver` cũ (E004, E005) làm bước này dù cổng chưa chấm tiêu chí.
6. **Cổng kịch bản (Neon High, tối đa 3 vòng)**: `gemini_run.py --role qc-script <mã>`.
   - Opus sửa gộp mọi lỗi trong một lượt rồi chạy lại.
   - Quá 3 vòng thì máy đặt `can_sep`, dừng và báo MrBeast.
7. Tên, số, viết tắt dễ đọc sai: thêm vào `core/lexicon.yaml` **trước** bước giọng.
