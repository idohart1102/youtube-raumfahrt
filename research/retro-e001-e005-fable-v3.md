# QC vòng 3 tổng kết E001-E005 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/retro-e001-e005.md tại commit bc43125 (bản 3). Nguyên văn đầu ra:

# Phiếu chấm vòng 3: `research/retro-e001-e005.md` (commit bc43125)

**Kết luận: 84/100, đạt ngưỡng 80.** Hai lỗi nặng vòng 2 đã sửa đúng, số liệu chính khớp khi đếm lại, không còn lỗi nặng. Còn 4 lỗi vừa và 6 lỗi nhẹ; lỗi V1 bắt nguồn từ chính phiếu vòng 2 của em.

Em chỉ đọc, không sửa file nào. Em đếm lại bằng script riêng trên `gates.jsonl`, `gemini_runs.jsonl`, `log.md` của 5 tập và mở code để kiểm chốt chặn. Em không chạy test, `doctor.py`, `df`. Em không kiểm tỉ lệ cảnh trượt lượt soi đầu (26-87%), số token (ngoài 668 phút của E003), credit vidIQ và số bài nhạc.

## Lỗi vòng 1 và vòng 2 đã sửa chưa

| Lỗi | Kết quả |
|---|---|
| Vòng 1: N3, N4, V7, V9-V12 và nhóm nhẹ | Sửa đúng, giữ nguyên ở bản 3 |
| Vòng 2 N1 (G15/A0 coi 17 lượt là thừa) | Sửa đúng: 12 lượt xác nhận (3 trượt), 4 ở E004, 1 ở E003, khớp sổ cổng. Còn một lập luận sai ở A0 (V2 dưới) |
| Vòng 2 N2 (A2 trùng `sheet-run`) | Sửa đúng: A2 thành việc phân tích, bỏ số 8-12 lượt |
| Vòng 2 V3 (G5), V6 (đường cơ sở), V7 (A9/B7), V8 (G2/A1) | Sửa đúng; `status.py:732-737`, `topic-compass.md:72`, `pipeline.md:246-247` khớp |
| Vòng 2 V4 (phân loại nâng core) | Sửa đúng: em đọc từng dòng E004 (9/7/2) và E005 (10/11/1), khớp |
| Vòng 2 V5 (người chấm dao động) | Có G17 và A14, nhưng bằng chứng lẫn hai ca khác bản (V1 dưới) |

## 1. Nhóm gốc rễ còn sót

- **Người chấm thiếu luật hoặc brief mơ hồ nên chấm oan.** Sổ lỗi 15, 44, 65 (người chấm chương không nhận tờ luật), 69 (GPT loại thumbnail vì câu dặn mơ hồ), 70, 84. Dòng 65 và 69 không được trích ở nhóm nào. Đây là một trong các giả thuyết A2 định kiểm, nên cần có nhóm riêng.
- **Lặp hình và cờ dùng lại tự khai.** Sổ lỗi 41, 45, 55 không được trích; chỉ 64 nằm trong G1. Phiếu E004 `qc-chapter_ch00_v2.md` (79 điểm) vẫn trừ vì lặp cảnh ATM cách nhau 6 giây.
- **Không có số chất lượng so kênh mẫu.** `vs-reference` chỉ bắt buộc 3 tập đầu (`status.py:58`), E004 và E005 không chạy. Bản tổng kết chỉ nhắc 67,3 của E001, không nêu E002 và E003.

## 2. Mức chặn

- **G17 "Còn hở" đúng, nhưng 2 trong 4 bằng chứng không phải cùng bản.**
  - E003 bản cuối 91,0 → 89,7 là hai bản khác nhau: `in_sha fe952d41455e` và `70f633587aba` (`gates.jsonl` dòng 259, 273).
  - Kịch bản E005 81 → 91 → 87 có các cổng khác xen giữa (dòng 53, 57, 63), nhiều khả năng đã sửa; em chưa so `in_sha`.
  - Chỉ còn E004 ch00 (85 → 79) và E003 ch04 là cùng bản thật. Con số "±6 điểm" vì vậy dựa trên một cặp.
- **G8 "Đã chặn" hơi lạc quan.** Chính dòng đó ghi sao lưu giọng trước `--redo` (sổ lỗi 40) vẫn làm tay. Nên là "Chặn một phần".
- **G5:** bộ đếm trần cộng cả ngoại lệ của Sếp và MrBeast (`status.py:455-460`), nên số thật cao hơn 11/9/13. Kết luận "vượt trần ở 3 tập" không đổi.
- **Các nhóm còn lại hợp lý.** Chốt chặn em kiểm có thật: `rz.py:330-337` và `:778`, `config.yaml:42-43`, `status.py floor` đòi "Sếp quyết", `deliver.py:364`, 29 file test, `test_prune_exact.py`, `test_review_lock.py`, các script v5.

## 3. Số liệu

**Khớp khi đếm lại:**
- Lượt chấm chương 46/32/32/29/41 (180), 46 chương, trượt lượt đầu 36; tới ĐẠT đầu 128, sau ĐẠT 52, cùng bản 17, ĐẠT rồi trượt 16.
- `plan_lint` 43/11, 86/37, 104/54, 75/32, 153/100; ảnh ghép 24/12, 24/22, 32/18, 19/14, 36/24.
- Gỡ cờ 28/18/11/9/13; nâng core 0/3/11/18/22 (E005 có 23 dòng).
- Bảng phủ GPT 10/10, 14/9, 12/6; Neon High 67/48/53/42/57; Gemini 82/74/63/52/76 lượt, 306/279/217/185/271 phút.
- Đồng hồ 16,8/27,9/14,8/23,7/32,4 giờ; 3 tập trong 32,7 giờ; mọi lượt bản cuối; bảng 1.2 của E003; thumbnail E005 20/14.

**Sai hoặc thiếu cơ sở:**
- **Kết luận 3 đếm số lần, không đo chi phí.** Nhiều lần nâng core xảy ra khi tập chưa có cache hay điểm chương, lý do tự ghi vậy: E005 dòng 5, 6, 40, 41, 118, 119; E004 dòng 5, 16, 19. V14(b) vốn cho phép nâng trước bước 4b. Vì không tách trước/sau lần render đầu, các số "1-3 giờ/tập" (G3), "0,5-2 giờ mỗi đợt" (B2) và "0,3-1 giờ" (A4) chưa có cơ sở.
- **A4 nhắm vào loại không có trong dữ liệu.** Bảng phân loại chỉ có luật Sếp, lỗi công cụ, khác; không lần nào được xếp là "cải tiến".

## 4. Mâu thuẫn tài liệu

M1-M15 đúng; em kiểm lại dòng của M1, M3, M4, M5, M7, M9, M12, M13. Còn sót:
- `AGENTS.md` ghi hiến pháp "bản 5.4", `channel-dna.md:2` ghi "Bản 5.5".
- `dong-goi/SKILL.md:14` ghi luật tiêu đề "(v5.0, …)", file luật là v5.4.
- `quet-song/SKILL.md:15` ghi "phiếu 5-6 đề, ít nhất 7 đề mỗi tuần (đủ 1 tập/ngày)". `AGENTS.md:7` đặt 2 tập/ngày và mục Đề xuất đề ghi "3-5 đề".
- "Luật 2 vòng" của thumbnail giai đoạn 3 (A8, G7): em tìm chữ "2 vòng" trong file luật và các skill `dong-goi`, `dang-tai` thì không thấy. Chỉ có `tao-thumbnail/SKILL.md:44` ghi "1-2 vòng" ở bảng credit. Dòng 177 em trích ở phiếu vòng 2 là sai (đó là "22 vòng bay"). Hoặc luật này chưa được viết, hoặc A8 cần trích đúng nguồn.

## 5. Đề xuất

- **A0:** lý do "chặn theo `in_sha` sẽ đụng lượt chấm sau đổi giọng/âm" sai. Chữ ký chương đã gồm tiếng (`sigs.py:137-170`), đổi giọng trong chương thì `in_sha` đổi. Bốn lượt E004 (dòng 169-172) giữ `in_sha` cũ, tức chấm lại đúng bản không đổi, và một lượt trong đó lật 85 thành 79. Nên thêm: `gemini_run.py` từ chối chấm lại `in_sha` đã ĐẠT bằng lượt toàn chương, trừ lượt xác nhận `--full` sau lượt có phạm vi.
- **A4:** giữ phần đếm theo loại, bỏ con số lợi ích cho tới khi tách được trước/sau render.
- **B2:** đúng nhóm B. Lợi ích nên tính theo số lần nâng sau lần render đầu, không phải 8-10 lần/tập.
- **Xếp nhóm:** A1, A2, A3, A5-A15 và B1, B3, B4, B6, B7 đúng. A9 phụ thuộc B7 là đúng thứ tự. Không đề xuất nào hạ chất lượng.
- **Ước tính:** token lấy từ v5, hợp lý. Giờ làm thật 8,5-11 và sản lượng 1,5-2 tập/ngày (2-2,5 khi có B1) chấp nhận được như ước thô. Câu "mỗi làn 8-10 giờ làm thật/ngày" chưa ghi nguồn; E003 cho khoảng 45% đồng hồ là làm thật, tức gần 11 giờ.

## 6. Lỗi và cách sửa

**Nặng:** không có.

**Vừa**
1. **V1, G17 lẫn bằng chứng khác bản.** Sửa: chỉ giữ E004 ch00 và E003 ch04; chuyển E003 bản cuối và kịch bản E005 sang "khác bản, chỉ tham khảo"; bỏ "±6", ghi "chưa đo, A14 sẽ đo".
2. **V2, A0 lập luận sai về chữ ký chương.** Sửa: ghi rõ chữ ký gồm tiếng; thêm việc từ chối chấm lại bản đã ĐẠT toàn chương.
3. **V3, kết luận 3 và G3/B2/A4 đếm số lần thay cho chi phí.** Sửa: thêm cột trước/sau lần render đầu vào `nang-core-theo-loai.txt`; chỉ ước giờ cho phần sau; đổi "gốc rễ thời gian" thành "một nguồn tốn thời gian, chưa đo".
4. **V4, thiếu hai nhóm:** người chấm thiếu luật (15, 44, 65, 69, 70, 84) và lặp hình (41, 45, 55, 64). Sửa: thêm nhóm hoặc gộp có trích dẫn vào G17 và G1; đưa "brief người chấm" vào danh sách nguyên nhân của A2.

**Nhẹ**
5. G8 đổi thành "Chặn một phần", hoặc máy hóa sao lưu trước `--redo`.
6. Thêm ba chỗ lệch ở mục 4 vào A5 (bản hiến pháp, `dong-goi:14`, `quet-song:15`).
7. A8 trích đúng nguồn "≤ 2 vòng", hoặc đề nghị MrBeast viết luật đó.
8. G5 ghi bộ đếm gồm cả ngoại lệ của Sếp và MrBeast.
9. Thêm điểm `vs-reference` của E002, E003 vào bảng số liệu.
10. Ghi nguồn cho "8-10 giờ làm thật mỗi làn/ngày".

Đây là vòng cuối: các lỗi trên không chặn việc dùng bản tổng kết. MrBeast nên đọc mục 5 trước khi làm A0 và A4, và trước khi trình B2.
