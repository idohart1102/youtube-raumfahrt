# QC vòng 1 tổng kết E001-E005 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-07)
Bản được chấm: research/retro-e001-e005.md tại commit efc92eb (bản 1). Nguyên văn đầu ra:

**Kết luận: 71/100, chưa đạt ngưỡng 80.** Khung 14 nhóm và phần lớn số đếm thô đúng, nhưng có 6 lỗi nặng về dữ kiện và ước tính, trong đó lợi ích của A2 (đề xuất chính) bị tính quá cao.

Em chỉ đọc, không sửa file nào trong repo hay thư mục tập. Em đếm lại bằng script riêng trên `qa/gates.jsonl`, `qa/gemini_runs.jsonl`, `log.md`, `status.yaml` của 5 tập. Em không chạy `doctor.py`, không kiểm `df`/`vm_stat`, không kiểm số credit vidIQ và số bài nhạc.

## 1. Nhóm lỗi gốc rễ bị bỏ sót

- **Chấm lại chương đã ĐẠT.** 52/180 lượt chấm chương xảy ra sau lượt ĐẠT đầu tiên của chính chương đó (E002 7, E003 16, E004 19, E005 10).
  - 17 lượt chấm lại đúng bản đã ĐẠT, cùng `in_sha` (E003 8, E004 7, E005 2). Ví dụ E004 `gates.jsonl` dòng 153 và 169: ch01 cùng `in_sha 63340e912deb`, 92 rồi 92; dòng 155 và 172: ch03 cùng `f84af427afea`.
  - 16 lượt là "ĐẠT rồi trượt" sau khi đổi cảnh hoặc nâng core.
  - Bản tổng kết gộp cả 180 lượt vào G1/G5 ("vòng sửa") và lấy đó làm cơ sở cho A2. Sổ lỗi 28 chỉ chặn chấm lại bản đã KHÔNG ĐẠT, chưa chặn bản đã ĐẠT.
- **Vòng kịch bản và bảng phủ.** Không có nhóm nào cho bước này, dù đây là bước dài nhất theo đồng hồ (E003 796 phút, `metrics_E003.yaml`).
  - Cổng `coverage` (GPT): E003 10 lượt/10 trượt, E004 14/9, E005 12/6.
  - `coverage-machine`: 30/8, 34/6, 32/14. Cổng `script`: trượt 2-3 lượt mỗi tập.
  - E005 `log.md` dòng 47: điểm kịch bản 81→91→87, "lỗi nặng mỗi lượt khác nhau", tức người chấm không hội tụ ngay ở kịch bản.
- **Sổ lỗi cũng bị tách nhánh.** `docs/error-log.md` ở HEAD có 86 dòng, đánh số tới 85, trùng số 36 hai lần (dòng 41-42). Dòng 86 và 87 chỉ có trên nhánh E005 (`leatherjacket/docs/error-log.md` dòng 92-93). Bản tổng kết trích "sổ lỗi 86, 87" và ghi "87 dòng" như thể đã ở repo. Các dòng 71, 72, 73, 81 thiếu cột trạng thái.
- **Hạn xóa 12 giờ đã bị rút ngắn vì ổ đầy.** E003 `log.md` dòng 497: MrBeast hạ `purge_at` 13:22 → 08:59 "vì ổ Data dưới 20 GB chặn render E004". Đây là bằng chứng ổ đã làm dừng một làn, và luật 12 giờ bị bẻ.
- **Sổ đăng không được ghi.** E002 đã đăng (E002 `log.md` dòng 512 có videoId) nhưng `status.yaml` ghi `published: ''`. Thumbnail giai đoạn 3 làm lại sau chưa tới 24 giờ, trong khi skill `dang-tai` dòng 20 quy định 48 giờ, và chạy 3 vòng, "vượt luật 2 vòng".

## 2. Mức chặn lạc quan hoặc bi quan

| Nhóm | Bản tổng kết | Em đánh giá | Bằng chứng |
|---|---|---|---|
| G5 | Trần 6 "bị vượt ở E005" | Quá nhẹ: vượt ở cả E003 (11) và E004 (9) | `status.py:176-177` chỉ in "lưu ý", không chặn. Mức "Còn hở" đúng, mô tả sai |
| G10 | "Không có ngưỡng ổ chặn render"; "E002/E003 quá hạn chưa xóa" | Sai dữ kiện cả hai | Ngưỡng có: `config.yaml v4.heavy.disk_free_min_gb: 20`, `rz.py:778`, và đã chặn thật (E003 log dòng 497). Chỗ hở thật là `wait_max_min: 60` rồi vẫn chạy. `status.yaml` E002 và E003 đều có `purged:` (03:07 và 09:00 ngày 07/12) |
| G3 | Gốc là luật Sếp "hiệu lực ngay" | Lệch nguyên nhân | E005: 23 lần nâng core, khoảng 12 lần là sửa lỗi công cụ (id cảnh, khóa chấm, dò viền, frame-check…), khoảng 10 lần là luật Sếp. Một nửa thuộc G4 |
| G1 | Tự rà là lý do E004 còn 2/8 trượt lượt đầu | Suy diễn từ một điểm dữ liệu | Sổ lỗi 83 chỉ ghi worker trích khung cho ch00. E005 có cổng `frame-check` (79 lượt) vẫn trượt 11/11 |
| G2 | E005 "phát hiện muộn" | Không đúng với E005 | Sàn hạ lần đầu lúc 14:10 ngày 06/12, 3,5 giờ sau khi mở tập, ở bước bảng phủ. Việc gán 153 lượt lint và 32,4 giờ cho G2 là chưa tách nhiễu |
| G8 | "Đã chặn" | Chấp nhận | `test_prune_exact.py`, `test_review_lock.py` có thật. Số sổ lỗi trích sai: ghi đè giọng là dòng 40, không phải 41 |
| G7 | "vidIQ 94 → CTR thấp" | Chưa đủ làm bằng chứng | Một điểm dữ liệu, đo chưa tới 24 giờ sau đăng |

Các chốt chặn em đã kiểm là có thật: `candidates.py`, `pack.py`, `roles.py`, `runner.py`, `facts_xcheck.py`, `frame_check.py`, `scene_ids.py`, `core/runner_perms.yaml`, `core/lexicon-heard.yaml`, `policy.yaml phu-khong-tu-lieu-hop-phap`, `new_episode.py` nhìn worktree, phụ lục H của sổ tay. `core/tests` có 29 file, không phải 30.

## 3. Số liệu

**Khớp khi đếm lại:**
- Lượt chấm chương 46/32/32/29/41 (tổng 180), 46 chương, trượt lượt đầu 36.
- `plan_lint` 461 lượt, 234 trượt.
- Ảnh ghép, lượt Neon High, phút Gemini, ngoại lệ 3/10/4/6/1.
- Gỡ cờ 28/18/11/9/13 (tổng 79).
- `upgrade-core` E004 18, E005 23.
- Đồng hồ 16,8/27,9/14,8/23,7/32,4 giờ; độ dài video; sàn tư liệu.
- Commit main 34/151/32; dòng `decisions.md` 11/38/4.

**Sai hoặc lệch:**
- **`upgrade-core` E003 là 11, không phải 14.** Các dòng sự kiện trong `log.md`: 15, 27, 28, 29, 102, 103, 106, 322, 338, 401, 429. Chuỗi "upgrade-core" xuất hiện 16 lần, nhưng 5 lần là nhắc trong câu khác.
- **Sàn E005 hạ 3 lần, không phải 2:** 65% (06/12 14:10), 60% (06/12 23:08), 55% (07/12 06:38).
- **79 gỡ cờ không phải 79 lần chờ người.** Một số là máy tự áp bảng soạn sẵn (E003 log dòng 56, 72, 319; E005 dòng 88).
- **"Làm thật" E004/E005 chụp sớm hơn mức ghi "70-90%".** `metrics_E005.yaml` mới có 22/41 lượt chương, 12/36 lượt ảnh ghép, 107/153 lint. Vậy cận dưới "8,7 giờ" của đường cơ sở lấy từ một tập dở dang; chỉ E003 (668 phút) là số đủ.
- **57% token:** 253/431 là 58,7%. Bảng 1.2 cộng ra 447 triệu, không phải 431.
- **Mâu thuẫn nội bộ ở dòng 191:** "token Opus −20 đến −60 triệu so với v5 chưa có A", trong khi v5 cả tập chỉ 27-65 triệu và bảng 5.1 ghi 30-50 triệu.
- **Sản lượng tự mâu thuẫn:** đồng hồ 12-18 giờ/tập trên 3 làn tương đương 4-6 tập/ngày, nhưng kết luận ghi 1,5. Dữ liệu đo được 2,2/24 giờ, nhưng bảng ghi "khoảng 1 tập/ngày".
- **"Tập chuẩn 22-26 phút" suy từ tập ngắn hơn:** 4/5 tập dài 15,4-17,8 phút, không có hệ số quy đổi.
- **Điểm bản cuối chọn lượt cuối:** E003 có 91,0 rồi 89,7; E002 có 86 (trượt), 89,7, 89,0.

## 4. Mâu thuẫn tài liệu

M1-M6 đều đúng:
- M1: `dung-tap/SKILL.md:25` ghi ≤ 6 chữ, `card-rules.md:63` ghi 10.
- M2: `AGENTS.md:26`.
- M3: `dung-tap/SKILL.md:53`.
- M4: `decisions.md:327`.
- M5: `decisions.md:329` và 335.
- M6: `pipeline.md` mục 2 so với 12.1.

Còn sót:
- `san-xuat-tap/SKILL.md:67` và `:70` ("Sonnet chạy vòng chương (v4)", giao kho "Sonnet 5.5 (v4)") và mô tả skill `giao-kho` dòng 3 không ghi phạm vi E004-E005. Cùng loại với M3.
- `pipeline.md:278` ước v4 đọc 120-220 triệu token, đứng cạnh v5 27-65 triệu, không ghi là đã bị thay.
- `AGENTS.md` mục "Đang chờ" ghi thư viện nhạc "đang 9 bài"; bản tổng kết ghi 17 bài.
- `AGENTS.md` "Ai điều phối": dòng "Sếp chọn thumbnail, MrBeast trình Sếp" đứng ngay trên dòng v5.4 "không chờ Sếp chọn".
- `dung-tap/SKILL.md:56` ghi "tối đa 2 vòng sửa mỗi chương", dòng 58 ghi sàn 80, cùng chỗ với ngưỡng lượt đầu 85. Dễ đọc lệch.
- Sổ lỗi trùng số 36 và thiếu dòng 86-87 trên nhánh này.

## 5. Đề xuất

- **A2 (tự rà thành cổng): đúng hướng, lợi ích tính quá cao, thiết kế yếu.**
  - E004 chỉ trượt 2/8 lượt đầu mà vẫn 29 lượt cho 8 chương (3,6 lượt/chương), vì chấm lại bản đã ĐẠT và sau nâng core. Mục tiêu "3,9 → ≤ 2,2" không đạt được chỉ bằng tự rà.
  - Cổng do chính Opus ghi ĐẠT là tự chấm, trái "người làm không tự chấm".
  - "Bớt 20-40 triệu token" tính trên đường cơ sở v3 và chưa trừ chi phí Opus xem khung cả chương.
  - Sửa: GPT 6.2 sol soi tờ khung render kèm câu lời; máy chỉ kiểm tờ đã được mở. Ước lại còn bớt khoảng 8-12 lượt.
- **Thiếu một mục A:** `gemini_run.py` từ chối chấm lại `in_sha` đã ĐẠT (trừ `--full` có lý do), và `carry` mặc định sau nâng core. Hai việc này nhắm thẳng vào 52 lượt chấm sau ĐẠT ở mục 1, trong đó 17 lượt chấm lại đúng bản cũ là thừa hoàn toàn.
- **A4 (trần 3 lần nâng core):** trùng một phần `pipeline.md` V14(b). Trần 3 không thực tế khi E005 có khoảng 12 lần nâng vì lỗi công cụ. Nên phụ thuộc A3 và đếm riêng "lỗi chặn" với "cải tiến".
- **A8 (trần 60 credit vidIQ):** xếp sai nhóm và hạ chất lượng. `AGENTS.md` ghi "chi tiêu không giới hạn" (Sếp giao), điểm vidIQ là điều kiện giao kho thumbnail. Nên chuyển sang B hoặc bỏ trần. Thứ tự cổng trùng V6; vòng CTR ngày 7/28 đã có trong `dang-tai`.
- **A9 (ngưỡng ổ):** ngược thứ tự và trùng một phần. Ổ đang còn 22 GB (số của bản tổng kết), ngưỡng chặn 30 GB sẽ dừng mọi render ngay. Sửa: dưới 30 GB thì tự chạy `--purge-due`; dưới 20 GB thì chặn cứng, bỏ "chờ 60 phút rồi vẫn chạy".
- **A11 (tải trước cả lô):** mâu thuẫn với G10 khi ổ còn 22 GB. Chỉ làm sau B1.
- **A1 (đo tư liệu trước khi trình đề):** hợp lý nhưng chưa tính chi phí (16 đề/tuần), và trùng một phần `topic-compass.md:72`. Lỗ của E005 là thiếu hình đúng nghĩa theo câu, đếm giây theo nguồn không dự báo được. Nên ghi rõ là ước thô.
- **A6:** thiếu token/hạn mức của người điều phối Gemini và Codex trong v5.
- **A10:** trùng sổ lỗi 34 và 71, chỉ còn thiếu phần máy. Đúng nhóm A.
- **B3:** "duyệt đề + tiêu đề cùng lúc" đã là V4; chỉ "≥ 8 đề" (K4) là mới.
- **B5:** nạp credit vidIQ đã giao MrBeast ("hết credit báo MrBeast"). Thuộc A, trừ khi việc thanh toán cần Sếp.
- **B2:** nói "bớt phần lớn 14-23 lần" là quá, thực tế khoảng một nửa.
- **B4:** đúng nhóm, nhưng cần nêu đánh đổi: Sếp đã tự hạ sàn E005 3 lần, và đề kiểu Apollo là đề có sóng.
- A3, A5, A7, B1, B6: đúng, xếp nhóm đúng.

Ước tính 6,5-9 giờ mỗi tập chưa đủ cơ sở vì ba lý do: đường cơ sở dùng số dở dang, tập mẫu ngắn hơn tập chuẩn, và A2 bị tính quá. Em ước A2 cộng chặn chấm lại cộng A4 thực tế bớt khoảng 1-2 giờ.

## 6. Lỗi và cách sửa

**Nặng**
1. Bỏ sót nhóm "chấm lại chương đã ĐẠT" (52/180 lượt). Sửa: thêm nhóm, tách bảng "lượt tới ĐẠT đầu" và "lượt sau ĐẠT", thêm mục A chặn chấm lại.
2. A2 tính lợi ích sai và là cổng tự chấm. Sửa: thiết kế lại như mục 5, ước lại.
3. G10 sai dữ kiện (ngưỡng ổ, media quá hạn) và A9 ngược thứ tự. Sửa: viết lại theo `config v4.heavy`, E003 log dòng 497 và `purged:`.
4. Trích sổ lỗi 86/87 không có ở HEAD. Sửa: ghi rõ nhánh nguồn, đưa sổ lỗi vào G13 và A7.
5. Mâu thuẫn ước tính token (dòng 191 so bảng 5.1) và sản lượng (1,5 so 4-6 so 2,2 đo được). Sửa: tính lại một phép tính làn nhất quán, theo `pipeline-v4-proposal` mục 3.2.
6. Đường cơ sở dùng số dở dang và tập 15-17 phút. Sửa: chạy lại `status.py metrics` cho E004 và E005 sau kho, quy đổi theo phút video.

**Vừa**
7. `upgrade-core` E003 ghi 14, đếm được 11; sàn E005 ghi 2 lần, thực 3. Sửa số.
8. G3 gán sai nguyên nhân. Sửa: tách bảng nâng core theo "luật Sếp / luật MrBeast / lỗi công cụ" cho từng tập.
9. G5: trần bị vượt từ E003, không riêng E005; gỡ cờ gồm cả máy tự áp bảng. Sửa mô tả, tách hai loại.
10. Thiếu nhóm vòng kịch bản và bảng phủ. Sửa: thêm nhóm, đề xuất tối thiểu là ghi lý do trượt của cổng `coverage` theo loại.
11. A8 xếp sai nhóm; A11 mâu thuẫn ổ; B5 xếp sai nhóm; A4 và B3 trùng V14 và V4. Sửa như mục 5.
12. G1 và G2 suy diễn nhân quả từ một điểm dữ liệu. Sửa: ghi là giả thuyết, đặt chỉ tiêu đo ở E006.

**Nhẹ**
13. Sổ lỗi 41 phải là 40; 30 file test phải là 29; 57% phải là 58,7%; bảng 1.2 cộng 447 thay vì 431.
14. Mâu thuẫn tài liệu sót 5-6 chỗ (mục 4). Sửa: thêm vào A5.
15. "Điểm bản cuối tăng" không đơn điệu và chọn lượt cuối. Sửa: ghi mọi lượt.
16. Kết luận từ CTR dưới 24 giờ và E002 chưa ghi `published`. Sửa: ghi chú giới hạn, thêm việc ghi sổ đăng.
