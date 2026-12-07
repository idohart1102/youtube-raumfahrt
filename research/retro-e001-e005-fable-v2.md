# QC vòng 2 tổng kết E001-E005 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/retro-e001-e005.md tại commit 900a656 (bản 2). Nguyên văn đầu ra:

# Phiếu chấm vòng 2: `research/retro-e001-e005.md` (commit 900a656)

**Kết luận: 77/100, chưa đạt ngưỡng 80.** Bản 2 sửa đúng phần lớn lỗi vòng 1, nhưng hai đề xuất ưu tiên cao nhất (A0, A2) dựa trên dữ kiện sai. Ba chỗ sai (N1, N2, V1) bắt nguồn từ chính phiếu vòng 1 của em: lần đó em không mở code để kiểm, lần này đã mở.

Em chỉ đọc, không sửa file nào. Em đếm lại bằng script riêng trên `gates.jsonl`, `gemini_runs.jsonl`, `log.md`, `status.yaml` của 5 tập. Em không chạy test, `doctor.py`, `df`, và không kiểm số credit vidIQ hay số bài nhạc.

## Lỗi vòng 1 đã sửa chưa

| Lỗi vòng 1 | Kết quả |
|---|---|
| N3 (G10, A9), N4 (sổ lỗi 86/87), V7 (số), V10 (G16), V11 (xếp nhóm), V12 (giả thuyết), nhóm nhẹ | Sửa đúng |
| N1 chấm lại sau ĐẠT | Có thêm G15, số đếm đúng, nhưng diễn giải sai (xem N1 dưới) |
| N2 thiết kế lại A2 | Đã đổi sang GPT soi, nhưng trùng cổng đã có (N2 dưới) |
| N5 ước tính tự mâu thuẫn | Sửa phần lớn, còn lệch nội bộ (V3 dưới) |
| N6 đường cơ sở | Chỉ dùng E003, nhưng cận dưới chưa quy đổi (V3 dưới) |
| V8 tách lý do nâng core | Tách bằng từ khóa "Sếp", lệch sang phía ngược lại (V4 dưới) |
| V9 trần gỡ cờ | Số tập vượt trần đúng, mô tả cơ chế sai (V1 dưới) |

## 1. Nhóm gốc rễ còn sót

- **Người chấm dao động trên cùng một bản.** Không có nhóm và không có đề xuất nào cho việc này.
  - E004 ch00, cùng `in_sha 63df9a008da0`: 85 ĐẠT rồi 79 KHÔNG ĐẠT (`gates.jsonl` dòng 152, 170).
  - E003 ch04, cùng `3b86ac9ead0e`: lượt có phạm vi ĐẠT, lượt xác nhận 82 với 1 lỗi nặng.
  - E005 kịch bản 81 → 91 (vẫn trượt) → 87; E003 bản cuối 91,0 → 89,7.
  - Ngưỡng 85 với độ dao động khoảng ±6 điểm thì mỗi lượt gần ngưỡng là may rủi. Đây là một nguồn vòng lặp độc lập với G1 và G4.
- **Chưa phân tích vì sao GPT soi ảnh ghép ĐẠT mà Neon High vẫn trượt.** E005 trượt 11/11 chương lượt đầu vì "sai người/bối cảnh" (`qc-chapter_ch01_v1.md` dòng 23, `ch03_v1` 3 lỗi nặng), dù các cảnh đã qua cổng ảnh ghép. Đây là câu hỏi trung tâm của G1 và bản tổng kết bỏ qua.

## 2. Mức chặn lạc quan hoặc bi quan

- **G15 sai diễn giải (nặng).** Trong 17 lượt cùng `in_sha`, 12 lượt là "xác nhận toàn chương", một bước máy bắt buộc (`rz.py:333-338`, `gemini_run.py:453-457`, `pipeline.md:246`).
  - 3 trong 12 lượt đó trượt (E003 ch04 82 với 1 lỗi nặng; E005 ch02 82, ch01 83), tức bước này đang bắt lỗi thật.
  - 5 lượt còn lại: 4 lượt ở E004 xảy ra ngay sau khi tạo lại giọng và trộn lại âm (`gates.jsonl` dòng 164, 168 → 169-172), 1 lượt ở E003 ch04.
  - Vậy "17 lượt thừa hoàn toàn" là sai; thừa thật nhiều nhất 5 lượt trên 3 tập.
- **G5 "Còn hở" quá bi quan (vừa).** `status.py:732-737` chặn cứng `resume` khi chạm trần 6 trừ khi lý do ghi "MrBeast quyết"; `pipeline.md:247` cũng ghi vậy. Dòng "chỉ in lưu ý" (`status.py:176-177`) chỉ thuộc lệnh `override`. E003-E005 vượt trần vì MrBeast duyệt từng lần, đúng thiết kế. Nên là "Chặn một phần"; chỗ hở thật là sau lần 7 không có hệ quả gì.
- **G1 nêu thiếu chốt chặn (nặng, gắn với A2).** Câu "không người soi nào xem khung kèm câu lời trước Neon High" không đúng. `contact_sheet.py:1-6` đã cho GPT soi từng cảnh 3-4 khung đầu/giữa/cuối, kèm lời đang đọc và năm sự kiện, chú thích và logo vẽ như bản render.
- **G2 mô tả sai luật hiện có (vừa).** `topic-compass.md:72` đã đòi "phiếu đề ghi 5-8 cảnh then chốt kèm nguồn hình". Chỗ hở là không ai kiểm bước này và không đo bằng khung, không phải "chỉ đòi ~75% bằng phán đoán". Mức "Còn hở" giữ được.
- **G10 "Chặn một phần" đúng**, các chốt chặn có thật (`config.yaml:42-43`, `rz.py:778`, E003 `log.md` dòng 497).
- **G8 "Đã chặn" chấp nhận.** G4: em không chạy test nên chưa xác nhận câu "2/3 test không chạy ở worktree sạch".

## 3. Số liệu

**Khớp khi đếm lại:**
- Lượt chấm chương 46/32/32/29/41; tới ĐẠT đầu 128, sau ĐẠT 52, cùng bản 17, ĐẠT rồi trượt 16.
- `plan_lint` 43/11, 86/37, 104/54, 75/32, 153/100.
- Gỡ cờ 28/18/11/9/13; nâng core 0/3/11/18/23.
- Bảng phủ GPT 10/10, 14/9, 12/6; Neon High 67/48/53/42/57; phút Gemini 306/279/217/185/271.
- Đồng hồ 16,8/27,9/14,8/23,7/32,4 giờ; 3 tập trong 32,7 giờ; sàn E005 hạ 3 lần.

**Sai hoặc lệch:**
- **Tách lý do nâng core (vừa).** Đếm theo chữ "Sếp" bỏ sót các lần mang luật Sếp mà lý do không ghi chữ đó.
  - E004: 9 luật Sếp, 6 lỗi công cụ, 3 khác (bản tổng kết ghi 8/10). Ví dụ `log.md` dòng 178 là thumbnail v5.4.
  - E005: khoảng 10 luật Sếp, 10 lỗi công cụ, 2 khác (bản ghi 7/16). Ví dụ dòng 177 luật sa bàn, 207 sàn tính ảnh thật, 604 bản dịch.
  - Kết luận 3 "phần lớn là lỗi công cụ" sai, thực tế khoảng một nửa. Kéo theo B2 ("7-8 lần/tập", thực 8-10) và A3 ("10-16 lần", thực 6-10).
- **Cận dưới đường cơ sở (vừa).** "11-15 giờ cho tập 22-26 phút" lấy cận dưới 11,1 giờ là chính E003 dài 15,4 phút, chưa quy đổi. Quy đổi tuyến tính ra 15,9-18,8 giờ; hợp lý là khoảng 13-18 giờ.
- **Tổng nhóm A tự lệch.** Mục 4.1 ghi bớt 1,5-3 giờ, bảng 5.1 chỉ bớt 1-1,5 giờ (9-12 → 8-10,5). Neon High ghi bớt 15-25 lượt, bảng chỉ bớt 10 (30-40 → 20-30).
- **Nhẹ:** `tom-tat-so.txt` vẫn ghi E003 14 lần nâng core. E005 có 23 dòng nhưng 22 lần đổi core thật. Gemini ghi "54-86 lượt", đếm được 52-82. "Luật 2 vòng" nằm ở `title-thumbnail-rules.md:177`, không ở `dang-tai`.

## 4. Mâu thuẫn tài liệu

M1-M12 đúng; em kiểm lại dòng của M1, M3, M4, M5, M7, M8, M9, M12. Còn sót:
- `decisions.md:330` "phải xong trước tập thật đầu tiên" và `:332` "đang 9 bài" (cùng loại M10, khác file).
- Bản tổng kết mâu thuẫn với `pipeline.md:247` về trần gỡ cờ.
- Kết luận 2 ghi "v5 chưa chạy trên tập nào" trong khi mục 1.1 ghi E005 chạy v5 một phần (`status.yaml phan_vai: v5`, `log.md` dòng 556). Cần ghi rõ phần nào đã chạy.

## 5. Đề xuất

- **A0 (nặng):** lợi ích tính cao gấp 3-5 lần, và "rủi ro chất lượng: không" là sai.
  - Bớt được nhiều nhất khoảng 2 lượt mỗi tập, tức 5-10 phút, không phải 0,5-1 giờ.
  - Chặn theo `in_sha` sẽ đụng bước xác nhận bắt buộc.
  - Ở E004, 4 lượt chấm lại sau khi đổi giọng vẫn mang `in_sha` cũ. Cần kiểm chữ ký chương có gồm âm thanh không; nếu không, A0 sẽ chặn nhầm lượt chấm chính đáng.
  - Giữ lại phần `carry` sau nâng core, với điều kiện giữ `chapter_carry_check`.
- **A2 (nặng):** trùng cổng `sheet-run`. Cùng người soi (GPT), cùng loại đầu vào, mà E005 vẫn trượt 11/11, nên "bớt 8-12 lượt" không có cơ sở. Nên thay bằng việc đọc 11 phiếu `qc-chapter_*_v1` của E005, đối chiếu từng lỗi nặng với kết luận ảnh ghép của đúng cảnh đó, rồi mới chọn cách sửa (brief GPT, ảnh tham chiếu nhận diện người, hay soi bản render).
- **A9 (vừa):** không giải được đúng sự cố đã xảy ra. `--purge-due` chỉ xóa thứ đã tới hạn, còn lần E003 phải rút hạn sớm. Chặn cứng dưới 20 GB khi ổ còn 22 GB sẽ dừng làn thường xuyên. Cần thêm một mục B: cho xóa sớm khi Drive đã đối chiếu xong và ổ dưới ngưỡng, vì đụng luật 12 giờ của Sếp.
- **A6, A11:** trùng một phần. `deliver.py published` đã có (`deliver.py:364`), thiếu là không ai chạy. `coverage_check.md` đã ghi kết luận và ghi chú từng dòng (`coverage.py:334`), chỉ thiếu phân loại.
- **A1:** nên viết là "bắt buộc và đo bằng khung cho điều đã có ở `topic-compass.md:72`". Chi phí 5-8 giờ máy mỗi tuần chấp nhận được.
- **Xếp nhóm:** A1, A3, A4, A5, A7, A8, A10, A13 và B1-B4, B6 đúng. Thiếu đề xuất cho G5 và cho nhóm người chấm dao động.
- **Ước tính:** token hợp lý vì lấy từ v5. Giờ chưa đáng tin vì cận dưới sai và A0, A2 tính quá. Em ước nhóm A thực bớt 0,5-1,5 giờ mỗi tập. Kết luận "1,5-2 tập/ngày trên máy hiện tại, 2-2,5 khi có B1" chấp nhận được như ước thô.

## 6. Điểm và cách sửa

**77/100.**

**Nặng**
1. G15/A0 coi 17 lượt cùng bản là thừa. Sửa: tách 12 lượt xác nhận bắt buộc (3 trượt) và 5 lượt khác; ước lại A0; ghi rủi ro; kiểm chữ ký chương với âm thanh.
2. A2 trùng `sheet-run`, và kết luận 2 nêu thiếu chốt chặn. Sửa: thay A2 bằng phân tích "GPT ĐẠT, Neon trượt" trên E005; bỏ số 8-12 lượt cho tới khi có kết quả.

**Vừa**
3. G5: trần có chặn cứng ở `resume`. Sửa mô tả, đổi mức, đề xuất hệ quả sau lần 7 (ví dụ bắt buộc ghi sổ lỗi mới cho gỡ tiếp).
4. Tách lý do nâng core bằng từ khóa. Sửa: phân loại tay 3 cột (luật Sếp / lỗi công cụ / khác), sửa kết luận 3, B2, A3.
5. Thiếu nhóm người chấm dao động. Sửa: thêm nhóm; đề xuất đo ở E006 bằng cách chấm 2 lần cùng bản trên 3-4 chương, rồi mới quyết luật quanh ngưỡng.
6. Đường cơ sở và tổng nhóm A lệch. Sửa: 13-18 giờ; một bộ số duy nhất cho giờ và lượt Neon High.
7. A9 chưa giải sự cố. Sửa: thêm mục B xóa sớm có điều kiện; chặn cứng chỉ sau khi có đường dọn.
8. G2 và A1 mô tả sai luật hiện có; "v5 chưa chạy" mâu thuẫn mục 1.1. Sửa chữ.

**Nhẹ**
9. `tom-tat-so.txt` còn số 14; 23 so với 22; 54-86 so với 52-82; trích "2 vòng" sai file.
10. A6, A11 ghi rõ phần đã có.
11. Thêm `decisions.md:330, 332` vào A5.
