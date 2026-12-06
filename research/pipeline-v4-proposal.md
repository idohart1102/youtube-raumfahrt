# Phương án luồng sản xuất v4 cho Raumzeugen (bản trình MrBeast)
Người viết: Opus 5.5 (worker rà soát, effort High), 2026-12-06. Trạng thái: **đề xuất, chưa áp**. Trong lúc rà soát không sửa `core/`, luật, skill, và không đụng các worker đang làm E002-E005 (chỉ đọc).
Mục tiêu Sếp đặt (thứ tự khi đánh đổi: **chất lượng > thời gian > token**): luồng trôi, ít điểm chờ người, ít vòng chấm lại, hết xung đột luật/skill/script; **tối thiểu 2 tập/ngày**; tối ưu thời gian và token mà không giảm chất lượng.

**Căn cứ đã đọc**: `AGENTS.md`; `docs/` (channel-dna 5.2, pipeline mục 0-10, craft-playbook, title-thumbnail-rules v5.0, card-rules, decisions, qc-checklist, review-brief, error-log #1-#64, footage-sources, kho, visual-policy, music-library); 12 skill `.agents/skills/*`; `core/scripts/*` (đọc kỹ `status.py`, `gemini_run.py`, `render.py`, `render_chunks.mjs`, `coverage.py`, `rz.py`, `script_check.py`), `core/config.yaml`, `core/policy.yaml`; `research/pipeline-v2-*.md`, `pipeline-v3-*.md` (đề xuất + 7 phiếu QC Fable). **Số liệu thật** (chỉ đọc, từ worktree của từng tập): `status.py metrics` E001, E002 (pollock), E003 (wahoo), E004 (tuna), E005 (leatherjacket); `log.md`, `qa/gates.jsonl`, `qa/gemini_runs.jsonl`, `qa/qc-chapter_*_v1.md`, `qa/vs-reference_v2.md`; nhật ký phiên Claude `~/.claude/projects/*Raumfahrt*/*.jsonl` (đếm lượt và token); `git log origin/main`; đo máy (`vm_stat`, `sysctl vm.swapusage`, `df`, `ps`, `du`).

---

## Tóm tắt cho MrBeast (1 trang)

**Hiện trạng đo được**
| | E001 (v1/v2) | E002 (v2) | E003 (v3, đang làm) | E004 / E005 (v3, đang làm) |
|---|---|---|---|---|
| Đồng hồ mở → kho | 17 giờ 25 | 9 giờ 44 (17 phút video) | 1 giờ 51 từ mở tập tới thử tên (tư liệu, facts, kịch bản, bảng phủ, cổng kịch bản) | ~1 giờ 20-1 giờ 30 tới nay |
| Lượt chấm chương / trượt lượt đầu | 46 / 10 của 10 | 32 / 8 của 8 | chưa tới | chưa tới |
| Gỡ cờ dừng | 28 | 18 (metrics), 14 (cap_bonus) | 0 | 0 / 1 |
| Lượt Claude (Opus) | — (lẫn phiên dựng hệ thống) | **1.169 lượt, đọc ngữ cảnh 490 triệu token** (trung bình ~420 nghìn token mỗi lượt), ghi 0,96 triệu | 196 lượt, 58 triệu | 258 / 260 lượt, 101 / 95 triệu |
| Neon High (lượt, phút) | 67 lượt | 47 lượt; chương 32 × 3,3 phút = 107 phút | 2 | 0 |

**Bảy nút thắt chính (mục 1 có bằng chứng)**
1. **Ngữ cảnh Claude phình**: một phiên Opus chạy xuyên nhiều bước, mỗi lượt đọc lại 300-420 nghìn token. Đây là chỗ tốn token lớn nhất, và lượt chậm hơn khi ngữ cảnh lớn.
2. **Chấm chương làm lại**: 18/18 chương của E001-E002 trượt lượt đầu. Nguyên nhân chủ yếu là hình không khớp lời, rác ở đầu clip, cảnh chớp. **Thêm một lỗi máy mới tìm ra**: từ commit 7553b95 (đợt 0A), `gemini_run.py` dòng 53 và 58 thiếu dấu phẩy. Hậu quả là người chấm chương và bản cuối (Neon High) **không nhận được `review-brief.md` lẫn `visual-policy.md`**: lời nhắc chỉ có dòng "`docs/review-brief.mddocs/visual-policy.md (CHƯA CÓ)`". Việc 4 của v3 (GPT và Neon dùng chung một chính sách hình) vì thế chưa có hiệu lực, và sổ lỗi 64 (Neon chê vùng end screen trống là "khung đen") khớp với triệu chứng này.
3. **Luật và `core/` đổi liên tục**: ngày 2026-12-06 có 38 commit chạm luật, skill hoặc `core/` trên main (27 commit chạm `core/`). Ba tập E003-E005 phải `upgrade-core` tổng 6 lần trong 1,5 giờ đầu (luật thumbnail v4.9 rồi v5.0).
4. **Chờ người theo từng tập**: tiêu đề E003, E004 được duyệt sau khi mở tập khoảng 43 phút. Lô duyệt đề + tiêu đề (Sếp duyệt v2 ngày 2026-12-05) chưa được dùng đúng cách.
5. **Thumbnail làm lại nhiều**: E005 có 14 lượt cổng, 11 trượt (Carbon 3/3, GPT 3/3, vidIQ 5/8), dọn 30 nháp. E004 có 8 nháp bị loại, 3 nháp chỉ vì luật xoay vòng (E005 vừa chốt biến thể A). Carbon tốn 5 phút mỗi lượt và đang chấm cả nháp.
6. **Máy**: RAM 16 GB đang dùng 13,7 GB với swap 3,6/5,1 GB khi **chưa render**. Đang chạy 10 tiến trình `claude` (3,1 GB) và 29 tiến trình `codex` (2,2 GB). Ổ còn **27 GB**, trong khi một tập dùng 4-15 GB (E001 vẫn chiếm 14 GB vì lịch xóa hoãn tới 12-12). Hai việc nặng chạy cùng lúc thì swap, và render bị ngắt vì thiếu RAM (`render_chunks.mjs` đã phải ghi file tạm để chống trường hợp này).
7. **Xung đột chữ** giữa skill, tài liệu và máy (13 chỗ, mục 1.3). Có 2 chỗ gây việc thừa: skill điều phối còn ghi luật nhịp cảnh cũ, và skill kịch bản còn bảo ghi ngoại lệ cho một kiểm tra đã sửa.

**Luồng v4: 14 thay đổi, không đổi luật nào Sếp đã chốt** (mục 2)
- **Token**: mỗi bước chạy một phiên mới, có tờ bàn giao. Chỉ đọc đúng mục luật cần. Sonnet 5.5 chạy vòng máy (render, gửi chấm, gom lỗi); Opus vẫn giữ 7 khâu cốt lõi.
- **Thời gian**: duyệt đề + tiêu đề theo lô thật (≥ 8 đề mỗi lô, 2 lô mỗi tuần). Thumbnail làm sớm, ngay sau khi bảng phủ ĐẠT, nên Sếp chọn trong lúc tập đang dựng. Chấm chương song song (tối đa 3). Các lượt chấm không phụ thuộc nhau chạy song song. Bảng phủ chấm lại có phạm vi. Thứ tự cổng thumbnail rẻ trước, đắt sau. Luật mới chỉ lên main 2 lần mỗi ngày.
- **Máy**: một hàng đợi việc nặng chung cho cả máy (render, Whisper, nén nguồn), chạy qua khóa `heavy.py`. `doctor.py` kiểm RAM, swap, ổ, bảng làn tập trên mọi worktree và chữ luật cũ. Nén nguồn lớn hơn 1,5 GB. Xóa media đúng hạn.
- **Chất lượng (tăng)**: sửa lỗi thiếu dấu phẩy để Neon High nhận đúng tờ luật và chính sách hình. Cổng kịch bản chấm thêm 6 tiêu chí của kênh mẫu (bắt lỗi ở chữ, rẻ hơn bắt ở so kênh mẫu sau khi dựng). SFX dưới 1 điểm/phút thành lỗi máy từ E006. Signoff kiểm nguồn ảnh thumbnail có trong video.

**Ước tính trước → sau** (tập chuẩn 22-26 phút; mục 3)
| | v3 (ước của bản v3) | v4 (ước) |
|---|---|---|
| Làm thật mỗi tập | 12,9-16,9 giờ | **9-12 giờ** |
| Đồng hồ mở → kho | — | ≤ 14 giờ (tập không bị `can_sep`) |
| Token Claude mỗi tập | E002: ~495 triệu (đọc ngữ cảnh) | **100-150 triệu** (−70-80%) |
| Lượt Neon High | E002: 47 | 25-35 |
| Sản lượng trên M2 16 GB hiện tại | ~1 tập/ngày | **~1,5 tập/ngày** (máy dành riêng, theo kỷ luật hàng đợi) |
| Sản lượng sau nâng cấp (SSD 2 TB + máy 48-64 GB) | — | **2-2,5 tập/ngày** |

**Kết luận phần cứng**: Mac mini M2 16 GB **không bảo đảm 2 tập/ngày** với tập 22-26 phút. CPU đủ: việc nặng của 2 tập khoảng 5 giờ máy mỗi ngày nếu chạy lần lượt. RAM và ổ thì không đủ: 3 làn agent cộng render vượt 16 GB, và 4-5 tập dở dang cần 20-75 GB ổ. **Bắt buộc mua SSD rời 2 TB.** Để chắc 2 tập/ngày cần thêm hoặc thay bằng máy 48-64 GB RAM (mục 4). Đây là kiến nghị cần Sếp quyết.

---

## 1. Hiện trạng và nút thắt (có số liệu)

### 1.1 Bản đồ luồng hiện tại (v3, từ E003)
`quet-song` → Sếp duyệt chủ đề → `new_episode` → `tu-lieu` (2a) → `dong-goi` gđ 1 (tiêu đề `dat-tieu-de`, ý thumbnail) → Sếp duyệt tiêu đề → `viet-kich-ban` (raw, brief, facts + fact-check, kịch bản, script_check, hook.yaml + GPT xếp hạng, bảng phủ theo câu + GPT, qc-script Neon High) → `giong` (thử tên, TTS, Whisper, qc-voice) → `dung-tap` (Pha 1 Opus `edl.json` + minh họa, plan_lint, prep_assets, ảnh ghép + GPT, Pha 2, trộn âm, render theo chương, qc-chapter Neon High) → `qc-tap` (thumbnail 2 phương án + Carbon/GPT/vidIQ, metadata + meta_check + qc-package, ghép bản cuối, qc-final, vs-reference, chốt mắt, Điều 9, signoff) → `giao-kho` → Sếp chọn thumbnail → `dang-tai`.

Điểm chờ người: (1) Sếp duyệt chủ đề, (2) Sếp duyệt tiêu đề, (3) Sếp chọn thumbnail (không chặn tập), (4) MrBeast: `can_sep` ngoài bảng soạn sẵn, `upgrade-core`, ngoại lệ, đổi luật. Gối đầu theo `pipeline.md` 6.5: 1 tập/ngày, 3 tập lệch bước.

### 1.2 Nút thắt và bằng chứng
| # | Nút thắt | Bằng chứng | Hệ quả |
|---|---|---|---|
| N1 | Ngữ cảnh Claude phình | Nhật ký phiên: pollock (E002) 1.169 lượt Opus, `cache_read` 490 triệu, `cache_creation` 3,8 triệu, đầu ra 0,96 triệu: trung bình ~420 nghìn token ngữ cảnh mỗi lượt. wahoo (E003, 2 giờ): 196 lượt, 58 triệu (~300 nghìn mỗi lượt). tuna (E004): 258 lượt, 101 triệu. leatherjacket (E005): 260 lượt, 95 triệu. `tokens_claude` trong `status.yaml` để trống ở mọi tập. | Token mỗi tập gấp 3-5 lần mức cần; lượt chậm; dễ chạm giới hạn gói khi chạy 3-4 làn |
| N2 | Chấm chương trượt lượt đầu 100% | E001 10/10, E002 8/8 (metrics). Phiếu `qc-chapter_ch0*_v1.md` của E002: lỗi nặng chủ yếu là hình không khớp lời (ch00, ch01, ch03, ch05, ch07), sai vật/sai thời đại (ch02 `US ARMY`, ch07 mô phỏng hiện đại cho năm 1967), cảnh chớp ~1 giây, rác đầu clip. Neon High chương 3,3-3,6 phút mỗi lượt, E002 tốn 107 phút | Vòng render, sửa, chấm lại; tầng C dài |
| N2b | **Lỗi máy: Neon High chương/bản cuối thiếu tờ luật** | `core/scripts/gemini_run.py:53`, `:58`: `'docs/review-brief.md' 'docs/visual-policy.md'` không có dấu phẩy nên Python nối thành một đường dẫn không tồn tại; `inline()` (dòng 163-165) ghi "(CHƯA CÓ)". Có từ commit 7553b95 (0A 0.4). Sổ lỗi 64: Neon chê end screen trống là "khung đen" | Người chấm chương không biết luật kênh (không nhãn Symbolbild, sa bàn không cần nhãn, end screen trống là thiết kế, nhịp cảnh mới, 20 lỗi vặt), chấm lệch với GPT: chính lỗi gốc rễ 5 của v3 |
| N3 | Luật/`core/` đổi giữa tập | `git log origin/main --since 2026-12-06`: 38 commit chạm `docs/`, `AGENTS.md`, `core/`, skill; 27 chạm `core/`. `log.md`: E003 3 dòng `upgrade-core` (1 lần thật), E004 2 lần, E005 2 lần (luật thumbnail v4.9 lúc 10:36, v5.0 lúc 11:24) | Mỗi lần: merge, `upgrade-core`, đọc lại luật; MrBeast phải trả lời; có nguy cơ tập chạy lẫn luật (sổ lỗi 57) |
| N4 | Chờ duyệt tiêu đề theo từng tập | E003: mở 10:02, Sếp duyệt tiêu đề 10:45 (cờ `--title-approved` lúc mở là nhầm, MrBeast sửa 10:20); E004: mở 10:22, duyệt 11:05. Phiếu đề theo lô (v2 phần 3) quy định "Sếp duyệt đề và tiêu đề cùng lúc, ≥ 7 đề/tuần" nhưng chưa chạy | 40-45 phút chờ mỗi tập; 2 tập/ngày cần ≥ 14 đề/tuần |
| N5 | Thumbnail làm lại nhiều | E005 metrics: `thumbnail-vidiq` 8 lượt/5 trượt, `thumbnail-gpt` 3/3, `thumbnail` (Carbon) 3/3, 1 lần gỡ cờ; `log.md` dọn 30 nháp. E004: 8 nháp loại, 3 nháp vì "biến thể A bị chặn (E005 đã chốt A, luật 3.4)". E002: Carbon 6 lượt × 5,1 phút = 30 phút | 30-60 phút mỗi tập; tập song song chặn biến thể của nhau |
| N6 | Bảng phủ chấm lại cả bảng | E003: `coverage` 7 lượt GPT, mỗi lượt soi lại 70-71 mốc (15 → 6 → … → 1 SAI), mỗi lượt ~7-9 phút; dòng còn lại không có tư liệu hợp pháp phải ghi ngoại lệ 2 lần. E004: 4/4 trượt | ~50 phút GPT mỗi tập; ngoại lệ thành thủ tục |
| N7 | Máy và ổ | `vm_stat`/`swapusage`: swap 3,59/5,12 GB; RSS 13,7 GB (claude 10 tiến trình 3,1 GB, codex 29 tiến trình 2,2 GB, Chrome 1,3 GB, Orca 1,0 GB, khác 4,8 GB); tải 7,4-9,5 trên 8 nhân. `df`: 27 GB trống/228 GB. `du`: E001 14 GB (media 11 GB, render 2 GB, build 1,6 GB), E002 3,7 GB, E003 4,4 GB (mới tới bước giọng), E005 2,6 GB; cache HF 7,1 GB; `node_modules` main 1,4 GB; leatherjacket có `.venv` + `node_modules` riêng 1,35 GB. Render: 2,5 giây máy mỗi giây video ở 1080p khi máy rảnh (chạy thử 2026-12-05) cộng 1,8 giây mỗi cảnh ngắn: tập 25 phút ~71 phút, cộng sửa cảnh ~85-95 phút | 2 render, hoặc render cùng Whisper, sẽ swap; ổ không chứa nổi 4-5 tập dở |
| N8 | Vai chết, chữ cũ | Pha 2 "Neon Med `builder-p2`": 0 lượt ở E001 và E002 (`gemini_runs.jsonl`), thực tế Opus sửa. Giao kho ghi "GPT 6.2 sol Low" nhưng do agent Claude chạy | Tài liệu không khớp thực tế; người mới làm theo vai không ai chạy |

### 1.3 Xung đột giữa luật, skill, script
| # | Chỗ lệch | Bên đúng (luật hiện hành) | Hệ quả |
|---|---|---|---|
| X1 | `san-xuat-tap/SKILL.md:12`: "plan_lint (… cắt trong giây 3-5, không cảnh dưới 3 s …)" | AGENTS luật cứng 1, `config.yaml pace`, decisions 2026-12-06: chuyển cảnh đầu giây 5-8, cấm cảnh < 1 s, ≤ 3 cảnh < 2 s liền | Agent đọc skill điều phối sẽ dựng nhịp sai rồi bị lint bắt |
| X2 | `pipeline.md:76` (bước 2a): "Đủ khoảng 80% video" | 75% (hiến pháp Điều 3, AGENTS) | Đánh giá đủ/thiếu tư liệu sai, có thể trả đề oan |
| X3 | `viet-kich-ban/SKILL.md` bước 4: "`script_check.py` vẫn đòi câu cũ … Opus ghi ngoại lệ `script-machine`" | `script_check.py:126-134`: từ E002 máy **cấm** câu báo AI, không đòi | Ngoại lệ thừa (E002 có 3 ngoại lệ script-machine) |
| X4 | `viet-kich-ban` 5b: bảng phủ "theo đoạn", chỉ 3 loại | `coverage.py` v3: theo câu, có loại `minh họa`, khối `## Thực thể`, sàn dự kiến, sa bàn trước 2:00, hình mở | Người viết thiếu bước, máy trượt (E003 coverage-machine lượt 1: 18 lỗi) |
| X5 | `tu-lieu` bước 2: "`--credit`, `--archive` bắt buộc: màn hình nguồn cuối video dựng từ hai ô này" | Luật cứng 14: không màn hình QUELLEN; hai ô dùng cho mô tả video | Hiểu nhầm còn màn nguồn |
| X6 | `pipeline.md` mục 2, 3 (4d), 7 và `dung-tap` Pha 2: "Neon Med sửa gộp" | Thực tế 0 lượt `builder-p2`; Opus sửa | Vai chết |
| X7 | `pipeline.md` 5.4 và `san-xuat-tap`: "khóa code trong tập … chỉ sửa `core/` trong cửa sổ sau signoff tập N" | Luật cứng 16 (`core_ver` theo tập, nhánh riêng) | Khi 3-4 tập chạy gối nhau, "cửa sổ" không bao giờ có: hai luật cùng tồn tại, agent không biết theo luật nào |
| X8 | `pipeline.md` 6.5, mô tả `san-xuat-tap`, AGENTS "nhắm khoảng 1 tập/ngày" | Sếp đặt 2026-12-06: tối thiểu 2 tập/ngày | Lịch gối đầu và số đề mỗi lô sai |
| X9 | `quet-song` / v2: lô "≥ 7 đề/tuần" | 2 tập/ngày cần ≥ 14 tập/tuần | Thiếu đề, quay về duyệt lẻ |
| X10 | `title-thumbnail-rules` 3.4: "không dùng cùng biến thể ở 2 tập liền nhau … tập ngay trước cùng kênh"; `dong-goi`: xếp theo thứ tự chốt tiêu đề | Kho cho Sếp chọn lịch đăng (`AGENTS` Nhiệm vụ) nên thứ tự làm ≠ thứ tự đăng; khi chạy song song, "tập ngay trước" còn chưa chọn thumbnail | Nháp bị chặn oan (E004), luật không bảo đảm được điều nó muốn ở thứ tự đăng → **Kiến nghị K2** (luật Sếp chốt, không tự sửa) |
| X11 | `qc-tap` bước 1: thumbnail làm ở bước 5 sau dựng; `dong-goi` gđ 1 "chỉ cần ý" | Thực tế E004, E005 đã làm đủ 2 phương án và `thumb-offer` ở bước 2-3 | Hai cách làm song song, cổng ghi lẫn |
| X12 | `gemini_run.py:53,58` thiếu dấu phẩy (N2b) | `pipeline.md` mục 10: `visual-policy.md` chèn vào tài liệu qc-chapter/qc-final | Luật v3 không tới người chấm |
| X13 | Hoãn xóa media E001/E002 tới 2026-12-12 (decisions 2026-12-06) | Luật cứng 13 + 12 giờ sau giao kho; nghiệm thu v3 0A đã xong (18/18 trên bản chép) | 14 GB ổ bị giữ trong khi còn 27 GB trống |

---

## 2. Luồng v4

### 2.1 Nguyên tắc
1. **Giữ nguyên mọi luật Sếp đã chốt**: duyệt chủ đề + tiêu đề (theo lô); đúng 2 phương án thumbnail, Sếp chọn; không nhãn/câu báo AI trên video; không Symbolbild; logo R liên tục; nhịp cảnh; tư liệu thật ≥ 75% cả tập và 6 phút đầu; file Drive theo tiêu đề; dọn ngay media bị loại; nguồn hợp pháp; hiến pháp. Mọi cổng hiện có được giữ, kể cả 4 cổng Neon High. v4 chỉ đổi **thứ tự, song song, ai chạy, ngữ cảnh**, sửa lỗi máy, và thêm kiểm tra.
2. **Rẻ và chắc trước, đắt sau**: máy → checklist → model rẻ → model đắt; chỉ đưa ứng viên cuối cho cổng đắt.
3. **Một phiên một bước**: ngữ cảnh mang qua bước bằng file (tờ bàn giao), không bằng lịch sử chat.
4. **Máy nặng xếp hàng, agent chạy song song**: cloud model chạy song song được, CPU/RAM máy thì không.

### 2.2 Mười bốn thay đổi
| Mã | Thay đổi | Gỡ nút thắt | Tiết kiệm ước | Chất lượng |
|---|---|---|---|---|
| **V1** | **Sửa thiếu dấu phẩy** `gemini_run.py:53,58` và thêm máy kiểm mọi file trong `ROLES` có thật (`doctor.py`) | N2b, X12 | ít lượt chương trượt vì chấm lệch luật (ước 1-2 lượt/tập) | **tăng**: người chấm chương/bản cuối nhận tờ luật + chính sách hình chung |
| **V2** | **Một phiên một bước** + tờ bàn giao `HANDOFF.md` của tập (mỗi bước ghi: xong gì, file nào, việc dở, quyết định). Phiên mới chỉ đọc `AGENTS.md` (tự nạp), skill của bước, `HANDOFF.md`, và **đúng mục luật** skill trỏ tới (vd `title-thumbnail-rules.md` mục 3.1-3.5 thay vì cả 47 KB). Bước: (1) tư liệu, (2) đóng gói gđ 1 + kịch bản + bảng phủ, (3) thumbnail sớm, (4) giọng, (5) Pha 1 + minh họa, (6) máy + ảnh ghép + Pha 2, (7) vòng chương, (8) bản cuối + chốt + kho | N1 | token −70-80% (mục 3.3); lượt nhanh hơn | không đổi; ít quên luật do ngữ cảnh dài |
| **V3** | **Sonnet 5.5 chạy vòng máy**: render chương → gửi Neon High → gom lỗi vào `qa/fixlist_chNN.md` → giao kho. Sonnet không sửa cảnh, không ghi ngoại lệ, không chốt. Opus vào khi có danh sách sửa (Pha 2 do Opus làm, khớp thực tế). Opus vẫn giữ 7 khâu | N1, N8, X6 | Opus −30-40% lượt ở tầng C | không đổi (người sửa vẫn là Opus, người chấm vẫn Neon High) |
| **V4** | **Duyệt đề + tiêu đề theo lô thật**: `quet-song` 2 lô/tuần, mỗi lô ≥ 8 đề, mỗi đề kèm top 3 tiêu đề (`dat-tieu-de`). Chỉ mở tập khi đề đã có tiêu đề Sếp duyệt (`new_episode.py --title-approved` bắt buộc từ E006). Giữ làn nhanh cho sóng nóng | N4, X8, X9 | 40-45 phút chờ mỗi tập; MrBeast trình 2 lần/tuần thay vì 2-4 lần/ngày | không đổi; Sếp vẫn duyệt từng đề, từng tiêu đề |
| **V5** | **Thumbnail sớm (gđ 1b)**: làm 2 phương án ngay khi cổng bảng phủ ĐẠT. Ảnh nền lấy từ mốc tư liệu đã gán trong `coverage.md` (đúng tư liệu sẽ dùng). Trình Sếp ngay để Sếp chọn trong lúc dựng. **Signoff kiểm** nguồn ảnh nền thumbnail có trong `edl.json`; cảnh đó bị bỏ thì cảnh báo, Opus thay ảnh nền và trình lại | N5, X11 | bỏ 30-60 phút ở đuôi tập; thumbnail không còn chặn giao kho | không đổi (đủ cổng v5.0); nguồn ảnh vẫn là tư liệu thật của video |
| **V6** | **Thứ tự cổng thumbnail**: máy (`render_thumb` + tờ `-check.jpg`: cỡ, chữ ≥ 110 px, 168×94) → đối chiếu nguyên tắc kênh (Opus, checklist) → vidIQ ≥ 80 (Sonnet) → GPT `thumb` → **Carbon chỉ cho 2 phương án cuối**. Nháp trượt bước trước không được gửi bước sau | N5 | Carbon 1-2 lượt × 5 phút thay vì 3-6; vidIQ ít lượt thừa | không đổi (cùng bộ cổng v5.0) |
| **V7** | **Chấm chương song song** (tối đa 3 lượt Neon High cùng lúc). Chương nào render xong thì gửi chấm ngay, không chờ chương trước. Cần khóa ghi `status.yaml`/`gates.jsonl` (V12) | N2 | vòng chương ~107 → ~45 phút đồng hồ (E002) | không đổi |
| **V8** | **Lượt chấm độc lập chạy song song**: fact-check ∥ qc-promise; GPT hook/coverage chạy nền khi Opus viết tiếp; qc-package ∥ qc-final ∥ vs-reference | — | 15-25 phút đồng hồ mỗi tập | không đổi |
| **V9** | **Bảng phủ chấm lại có phạm vi**: `coverage.py --review` lưu kết quả theo dòng (đoạn, mốc, loại, mã băm lời). Lượt sau chỉ gửi GPT dòng mới hoặc đã đổi; dòng không đổi giữ kết luận cũ, kể cả SAI (không chấm lại cùng bản để chọn kết quả, sổ lỗi 28). `--full` để soi lại cả bảng | N6 | ~50 → ~20 phút GPT mỗi tập | không đổi |
| **V10** | **Lối thoát soạn sẵn cho bảng phủ** (`policy.yaml` mục `phu-khong-tu-lieu-hop-phap`): câu khẳng định cụ thể không có tư liệu hợp pháp thì đổi sang `minh họa` (4 cách) hoặc viết lại câu; không ghi ngoại lệ | N6 | bớt 1-2 ngoại lệ mỗi tập | **tăng**: đúng luật minh họa Sếp chốt, không để hình đứng thay |
| **V11** | **Cổng kịch bản chấm thêm 6 tiêu chí kênh mẫu** (từ `vs-reference`: hook 60 giây, nhân vật làm sợi chỉ cảm xúc, chạm DACH trong 3 phút đầu, tiếng gốc ở mỗi phần ba, không kể liệt kê biên niên, kết). Mục mới trong `review-brief.md` "Kịch bản" (đã vào lời nhắc qc-script). SFX dưới 1 điểm/phút thành **lỗi** `plan_lint` từ E006 (sổ tay B.2: 1,5-3 điểm/phút) | điểm so kênh mẫu thấp (E001 67,3; E002 73,3; vs-reference v2 các đoạn 77/68) | bắt lỗi trước khi tạo giọng (sửa chữ rẻ hơn sửa dựng) | **tăng** (gần mẫu thắng của đối thủ) |
| **V12** | **Hàng đợi máy nặng toàn máy** `core/scripts/heavy.py run -- <lệnh>`: khóa chung `~/.raumzeugen/heavy.lock` cho mọi worktree. Trước khi chạy, kiểm RAM trống, swap, ổ (dưới ngưỡng thì chờ, ghi lý do). `render.py`, `voice.py` (Whisper) tự lấy khóa từ E006. Thêm khóa ghi theo tập cho `rz.set_status`/`gate_log` | N7 | hết swap do 2 việc nặng cùng lúc; render không bị ngắt | không đổi |
| **V13** | **`doctor.py`**: (a) máy: RAM, swap, ổ, số tiến trình claude/codex/agy, cache; (b) **bảng làn**: mọi tập trên mọi worktree (`git worktree list`), bước, `can_sep`, `core_ver`, purge đến hạn; (c) **lint chữ luật cũ** trong `docs/`, `.agents/skills/` (danh sách `config.yaml v4.retired`); (d) `ROLES` của `gemini_run` trỏ tới file có thật. Chạy đầu mỗi phiên điều phối và trong kiểm thử khô | X1-X9, N7 | phát hiện xung đột trước khi thành việc thừa | không đổi |
| **V14** | **Phát hành luật 2 lần/ngày** (12:30 và 21:00, khớp bản 21:00): luật, skill, `core/` gộp vào main theo đợt; tập mở sau đợt lấy bản mới; tập đang chạy chỉ `upgrade-core` khi chưa vào 4b **và** MrBeast cho; khẩn (lỗi máy chặn) thì MrBeast ghi rõ | N3 | bớt 4-6 lần `upgrade-core` mỗi ngày | không đổi |

**Sửa chữ xung đột** X1-X9, X11, X12 làm cùng đợt áp (mục 5). X10 và X13 là kiến nghị (mục 7).

### 2.3 Luồng một tập theo v4 (tập chuẩn 22-26 phút; giờ là ước làm thật)
| Phiên | Bước | Người làm / chấm | Song song với | Giờ ước |
|---|---|---|---|---|
| P0 | (lô) `quet-song`, `dat-tieu-de` top 3 mỗi đề → Sếp duyệt đề + tiêu đề theo lô | Neon Med, Sonnet vidIQ, Opus lọc / Sếp | — | 2 lô/tuần |
| P1 | `new_episode --title-approved` → `tu-lieu` (scout, tải, nén nguồn > 1,5 GB qua `heavy.py`, danh mục cảnh `shots.py`) | Neon Low, máy, Opus xem | tập khác | 45-60 phút |
| P2 | `dong-goi` gđ 1 (phiếu lời hứa; tiêu đề đã duyệt) → raw, brief, facts (fact-check ∥ qc-promise) → kịch bản + `script.vi.md` → script_check → hook.yaml + GPT → bảng phủ + GPT có phạm vi → qc-script (Neon High, thêm 6 tiêu chí kênh mẫu) | Opus; Carbon, Neon Med, GPT, Neon High | GPT nền | 1,5-2,2 giờ |
| P3 | **Thumbnail sớm**: 2 phương án theo thứ tự cổng V6 → `thumb-offer` → MrBeast trình Sếp | Opus, Sonnet vidIQ, GPT, Carbon | P4 | 30-45 phút |
| P4 | Thử tên → giọng (TTS, Whisper qua `heavy.py`) → qc-voice | máy, Neon High | P3 | 30-45 phút |
| P5 | Pha 1 `edl.json` + minh họa (Opus viết code minh họa) → plan_lint (SFX là lỗi từ E006) → `gpt_review reuse` | Opus | — | 2,2-3,2 giờ (gồm minh họa 1,5-2,5 giờ) |
| P6 | prep_assets, ảnh ghép, GPT sheet → Pha 2 (Opus sửa gộp) → trộn âm | máy, GPT; Opus | — | 40-60 phút |
| P7 | Render chương qua `heavy.py` (nền) → chấm chương **song song ≤ 3** → `fixlist` → Opus sửa → chấm có phạm vi → xác nhận toàn chương | Sonnet chạy, Neon High chấm, Opus sửa | render chương sau | 1,5-2,2 giờ đồng hồ (render 85-95 phút chồng lên) |
| P8 | metadata + meta_check → bản cuối (ghép từ cache) → qc-final ∥ qc-package ∥ vs-reference (khi bắt buộc) → chốt mắt, Điều 9, signoff (kiểm nguồn thumbnail) → `deliver.py` | Opus, Neon High, Neon Med; Sonnet giao kho | — | 50-70 phút |
| **Cộng** | | | | **làm thật 9-12 giờ**; đồng hồ ≤ 14 giờ |

### 2.4 Phân vai model v4
| Vai | v3 | v4 | Lý do |
|---|---|---|---|
| 7 khâu cốt lõi | Opus 5.5 | **Opus 5.5** (giữ) | Chất lượng |
| Chạy vòng máy tầng C (render, gửi chấm, gom lỗi), giao kho | Opus (thực tế) / ghi "GPT Low" | **Sonnet 5.5** | Việc máy móc; ngữ cảnh nhỏ; không chấm, không sửa |
| Pha 2 sửa gộp | ghi "Neon Med" (0 lượt) | **Opus** (đúng thực tế) | Sửa cảnh cần phán đoán |
| vidIQ | Sonnet | Sonnet (giữ) | vidIQ chỉ nối Claude |
| 4 cổng tiếng Đức | Neon High | **Neon High** (giữ, AGENTS) | Luật |
| Soi hình | GPT 6.2 sol | GPT 6.2 sol (giữ) | Sếp chốt |
| Chấm thumbnail | Carbon Med (mọi nháp) | Carbon Med **chỉ 2 phương án cuối** | Tiết kiệm, cùng cổng |
| facts, promise, package | Neon Med | Neon Med (giữ, chạy song song) | |
| QC phương án quy trình | Fable 5.2 | Fable 5.2 (giữ) | Người chấm độc lập khác người viết |
| Ảnh minh họa/asset | 9router | 9router (giữ) | |

Không đề xuất đổi người chấm sang Claude: luật "chấm sản phẩm Claude làm thì không dùng Claude" giữ nguyên.

---

## 3. Ước lượng trước → sau

### 3.1 Thời gian mỗi tập (làm thật)
| Tầng | v3 ước (tập 22-26 phút, bản v3 mục 3.1 × 1,3) | v4 ước | Căn cứ |
|---|---|---|---|
| B: tư liệu → giọng | 4,7-5,5 giờ | 2,8-3,8 giờ | E003 đo 1 giờ 51 tới thử tên (có 43 phút chờ tiêu đề, V4 bỏ); giọng 30-45 phút |
| Thumbnail | (trong tầng C, 30-60 phút + đuôi) | 30-45 phút, **song song** giọng | E004 thumbnail 11:31-11:38 sau khi có nháp; E005 36 phút với 11 lượt trượt |
| C: dựng → kho | 8,2-11,4 giờ | 5,5-7,5 giờ | minh họa giữ 1,5-2,5 giờ; chương song song (E002 107 phút Neon → ~45 phút đồng hồ); bỏ đuôi thumbnail; package ∥ final |
| **Tổng** | **12,9-16,9 giờ** | **9-12 giờ** | Chưa có tập v3 nào qua tầng C: số tầng C phải đo lại ở E003 |

### 3.2 Sản lượng mỗi ngày
- **Việc nặng của máy mỗi tập 22-26 phút**: render 85-95 phút; cắt clip, ảnh ghép, chụp minh họa ~20 phút; Whisper giọng ~5 phút; Whisper danh mục cảnh ~10-20 phút; nén nguồn lớn 10-20 phút; ghép bản cuối + 480p ~5-8 phút. Cộng **2,3-2,8 giờ CPU bão hòa**. Hai tập/ngày là 4,6-5,6 giờ, khoảng 20-23% của một ngày. **CPU của M2 đủ** nếu việc nặng chạy lần lượt (V12).
- **Agent**: 2 tập × 9-12 giờ = 18-24 giờ làm mỗi ngày, nên cần **≥ 3 làn tập chạy liên tục** (có khe chờ) cộng MrBeast.
- **RAM khi chạy 3 làn**: 3 phiên Opus/Sonnet (~0,4 GB mỗi phiên) + MrBeast + phiên chấm chạy kèm (agy ~0,23 GB, codex ~0,3 GB) ≈ 3,1 GB; Orca 1,0 GB; Chrome người dùng 1,3 GB; hệ thống và app khác đo được ~4,8 GB. Cộng ≈ 10,2 GB. Thêm render Remotion (Chrome headless 4 luồng + ffmpeg, ước 3-4 GB) hoặc Whisper (~2-3 GB) thì lên **13,5-14,5 GB**, sát 16 GB. Hôm nay máy đã 13,7 GB và swap 3,6 GB khi không render, vì đang chạy 10 phiên claude và 29 tiến trình codex (gồm dự án khác).
- **Ổ**: mỗi tập dở 4-15 GB; 2 tập/ngày với 12 giờ giữ sau kho thì có 4-5 tập trên máy cùng lúc, cần 20-75 GB. Còn 27 GB.
- **Kết luận**:
  - **Máy hiện tại, tối ưu hết mức** (V12, V13, máy chỉ chạy Raumfahrt, ≤ 3 làn, Remotion `concurrency` 3 khi có agent và 6 ban đêm, xóa media đúng hạn, nén nguồn): **~1,5 tập/ngày** với tập 22-26 phút. 2 tập/ngày chỉ được khi nhiều tập thuộc nhóm 15-20 phút (độ dài vẫn theo chất liệu, Điều 7) và render dồn về đêm. Không bền.
  - **Sau SSD 2 TB + máy 48-64 GB** (mục 4): **2-2,5 tập/ngày**, 4-5 làn, render không cần chờ.

### 3.3 Token Claude mỗi tập
| | E002 (đo) | v4 (ước) |
|---|---|---|
| Lượt Opus | 1.169 | 450-650 (Opus) + 150-250 (Sonnet chạy máy) |
| Ngữ cảnh trung bình mỗi lượt | ~420 nghìn | 120-180 nghìn (phiên mới mỗi bước; đọc đúng mục luật) |
| Token đọc ngữ cảnh | ~490 triệu | **~90-140 triệu** |
| Token đầu ra | 0,96 triệu | 0,6-0,8 triệu |
- Ước tính tiết kiệm khoảng 70-80%. **Phải đo lại**: v4 thêm việc ghi `tokens_claude` tự động (`status.py metrics` đọc nhật ký phiên của worktree tập).

### 3.4 Chất lượng
- Giữ mọi cổng: 4 cổng Neon High, GPT soi hình và bảng phủ, sàn 75/75/70, minh họa, sa bàn trước 2:00, nhịp cảnh, logo, không nhãn AI, không Symbolbild.
- Thêm: Neon High chương/bản cuối nhận đúng tờ luật + chính sách hình (V1); 6 tiêu chí kênh mẫu ở cổng kịch bản (V11); SFX thành lỗi (V11); kiểm nguồn thumbnail lúc signoff (V5); lối thoát minh họa thay ngoại lệ ở bảng phủ (V10).
- Chỉ tiêu (đo ở E006-E008): bản cuối lượt 1 ≥ 88, so kênh mẫu ≥ 75, ≥ 50% chương qua lượt đầu, 0 ngoại lệ ở cổng Neon High.

---

## 4. Phần cứng (đề xuất cụ thể)
| Mức | Việc | Lý do, số liệu | Ghi chú giá |
|---|---|---|---|
| **Bắt buộc, làm ngay** | **SSD NVMe rời 2 TB**, vỏ USB4/Thunderbolt (≥ 2.500 MB/s). Chuyển `episodes/*/media`, `build`, `render`, cache Hugging Face, thư viện nhạc sang SSD (biến `RZ_MEDIA` hoặc liên kết thư mục) | Ổ trong còn 27 GB, một tập 4-15 GB, cần 20-75 GB cho 4-5 tập dở. Render đọc clip ngẫu nhiên nên cần SSD nhanh, không dùng HDD | Giá tham khảo, kiểm lúc mua |
| **Khuyên để chắc 2 tập/ngày** | **Phương án A (khuyên)**: thay máy chính bằng Mac mini chip M4 Pro trở lên (hoặc đời mới hơn), **48-64 GB RAM**, ổ trong 1 TB, giữ SSD rời. **Phương án B**: giữ M2 cho agent, thêm Mac mini 32 GB làm máy dựng (render, Whisper, ffmpeg). Phương án B cần thêm một việc máy: đồng bộ thư mục `build/` qua mạng nội bộ và chạy `render.py` từ xa (~1 ngày công) | RAM của M2 hàn trên bo, không nâng được. 3-4 làn agent + render + Whisper cần ~16-20 GB lúc đỉnh. Chip đời mới render nhanh hơn M2 (chưa đo, sẽ đo bằng `render.py` trên tập giả trước khi kết luận) | Phương án A gọn hơn (một máy, không cần đồng bộ); B rẻ hơn |
| Tối ưu trên máy hiện tại (không tốn tiền) | Đóng phiên agent rảnh, chỉ 3 làn + MrBeast; tắt app/tiến trình codex dư; hàng đợi nặng (V12); `doctor.py` chặn việc nặng khi RAM trống < 2,5 GB hoặc ổ < 20 GB; Remotion `concurrency` 3 ban ngày, 6 ban đêm; nén nguồn > 1,5 GB (H.264 CRF 18, giữ độ phân giải); dùng chung `.venv`/`node_modules` cho mọi worktree (leatherjacket đang có bản riêng 1,35 GB); xóa media đúng hạn (kiến nghị K5) | Đo hôm nay: swap 3,6 GB khi không render | 0 đồng; đạt ~1,5 tập/ngày |

---

## 5. Kế hoạch áp
**Phạm vi**: đầy đủ từ **E006**. Tập đang làm (E002-E005) chỉ áp phần từ bước kịch bản tới dựng video, và chỉ cho bước chưa qua. Phần chạm `core/` của tập đang chạy cần `status.py upgrade-core` do **MrBeast quyết** (luật cứng 16). Khi áp, không đụng tới worker đang dựng: chỉ gửi MrBeast danh sách áp.

| Tập | Đang ở đâu (đo 2026-12-06 ~11:55) | Áp gì |
|---|---|---|
| E002 | đã giao kho; chờ Sếp chọn thumbnail | không áp |
| E003 | qua cổng kịch bản, đang thử tên/giọng | V2, V3 (phiên mới, Sonnet chạy máy), V12 (dùng `heavy.py` của main làm vỏ bọc lệnh, không cần `upgrade-core`), V13 (chỉ đọc). **V1 nên `upgrade-core` trước 4e** (sửa thiếu dấu phẩy để Neon High nhận tờ luật): MrBeast quyết. V7 (chấm song song) chỉ sau `upgrade-core` (cần khóa ghi); nếu không thì chấm tuần tự như cũ |
| E004 | đã có thumbnail 2 phương án; kịch bản chưa qua cổng | như E003; thêm V11 (6 tiêu chí kênh mẫu) **dưới dạng tự kiểm của Opus theo skill** trước qc-script (không đổi cổng của `core_ver` cũ); V9/V10 cần `upgrade-core` |
| E005 | kịch bản nháp, bảng phủ chưa chạy; thumbnail A/B | như E004 |
| E006+ | — | tất cả V1-V14 |

**Đợt áp 4A (một nhánh, merge main sau khi Fable DUYỆT)**
1. Tài liệu: `docs/pipeline.md` mục 11 "Luồng v4", sửa X1, X2, X6, X7, X8 trong mục 2, 3, 5, 6; `AGENTS.md` (sản lượng tối thiểu 2 tập/ngày, trỏ mục 11, trạng thái); `docs/review-brief.md` mục "Kịch bản" thêm 6 tiêu chí kênh mẫu; `docs/decisions.md` ghi dòng "v4 MrBeast duyệt" (khi MrBeast duyệt); `docs/error-log.md` #65 (thiếu dấu phẩy).
2. Skill: `san-xuat-tap` (làn, phiên mỗi bước, `doctor.py`, `heavy.py`, phát hành luật, sửa X1, X7, X8), `dung-tap` (Pha 2 Opus, Sonnet vòng chương, chấm song song), `viet-kich-ban` (X3, X4, V11 tự kiểm), `tu-lieu` (X5, nén nguồn), `giong` (Whisper qua `heavy.py`), `qc-tap` (song song V8, thumbnail đã làm sớm), `dong-goi` + `tao-thumbnail` (gđ 1b sau bảng phủ, thứ tự cổng V6), `quet-song` (≥ 8 đề mỗi lô), `giao-kho` (Sonnet).
3. Máy (`core/`): sửa `gemini_run.py:53,58` (V1); `rz.py` khóa ghi theo tập + `heavy_slot()`; `heavy.py` mới; `doctor.py` mới; `coverage.py` chấm có phạm vi (V9); `plan_lint.py` SFX là lỗi từ `v4.from` (V11); `status.py` signoff cảnh báo nguồn thumbnail không có trong `edl.json` (V5), `metrics` tự đếm token Claude; `render.py`, `voice.py` lấy khóa nặng; `policy.yaml` mục `phu-khong-tu-lieu-hop-phap`; `config.yaml` khối `v4` (`from: 6`, ngưỡng RAM/ổ, `retired`).
4. Kiểm thử khô: `core/tests/test_v4.py` trên tập giả trong thư mục tạm (không đụng `episodes/` thật): khóa nặng (2 tiến trình tranh khóa), khóa ghi song song (3 tiến trình ghi `gates.jsonl` + `status.yaml`), `coverage` có phạm vi (cache dòng, không gọi GPT), SFX lỗi/cảnh báo theo `from`, cảnh báo nguồn thumbnail, `doctor.py` chạy trọn, lint chữ cũ = 0 trên repo sau khi sửa, `gemini_run` mọi file trong `ROLES` tồn tại. Chạy lại `test_thumb_choice.py`, `test_chapter_carry.py`. Kết quả ghi vào mục 8 của file này.
5. Commit + push main. Báo MrBeast: danh sách áp cho E003-E005 (bảng trên) và các mục cần MrBeast quyết (mục 7).

---

## 6. Rủi ro
| Rủi ro | Cách giảm |
|---|---|
| Phiên mới mỗi bước làm mất ngữ cảnh (quyết định nhỏ không ghi) | `HANDOFF.md` có mẫu cố định; người bước sau đọc `log.md` của tập; MrBeast kiểm 2 tập đầu |
| Thumbnail sớm dùng ảnh nền của cảnh sau này bị bỏ | Signoff cảnh báo (V5); Opus thay ảnh nền và trình lại (chỉ cần khi cảnh bị bỏ; ước < 1/5 tập) |
| Chấm song song làm hỏng sổ cổng | Khóa ghi (V12); kiểm thử 3 tiến trình ghi cùng lúc; tập trên `core_ver` cũ không chấm song song |
| Sonnet chạy vòng máy rồi tự sửa hoặc tự cho qua | Skill cấm; `status.py override` chỉ Opus/MrBeast (giữ); Sonnet chỉ ghi `fixlist` |
| 6 tiêu chí kênh mẫu làm cổng kịch bản trượt nhiều hơn | Chỉ chấm trên chữ, sửa rẻ; trần vẫn 3; đo E006-E008, quá 2 lượt trung bình thì hạ thành "nhận xét" (MrBeast quyết) |
| `heavy.py` để việc nặng chờ quá lâu | Ưu tiên tập gần kho nhất; `doctor.py` hiện hàng đợi; render đêm |
| Ước tính tầng C chưa có số v3 thật | Không cam kết 2 tập/ngày trước khi đo E003-E005 tầng C và có phần cứng; báo sản lượng thật mỗi tuần |
| Bỏ ngoài tầm (dự án khác cùng máy ăn RAM) | `doctor.py` báo số tiến trình; kiến nghị máy riêng cho Raumfahrt |

---

## 7. Kiến nghị cần Sếp quyết (không áp)
| # | Kiến nghị | Lý do, số liệu |
|---|---|---|
| **K1** | **Phần cứng**: (1) mua SSD NVMe rời 2 TB (bắt buộc); (2) để chắc 2 tập/ngày: phương án A, máy 48-64 GB thay M2; hoặc phương án B, thêm máy dựng 32 GB | Mục 3.2, 4: RAM 13,7/16 GB + swap 3,6 GB khi chưa render; ổ 27 GB trống, một tập 4-15 GB; máy hiện tại tối ưu được ~1,5 tập/ngày |
| **K2** | **Luật xoay vòng biến thể thumbnail (3.4)** khi sản xuất song song và kho cho Sếp chọn lịch đăng: đề xuất xét "2 tập liền nhau" **theo thứ tự đăng** (kiểm ở `dang-tai` lúc Sếp chọn tập đăng tiếp, đề xuất phương án hợp xoay vòng); lúc làm chỉ cần 2 phương án khác biến thể nhau | Thứ tự làm ≠ thứ tự đăng, nên luật hiện tại không bảo đảm được điều nó muốn. E004 có 3 nháp bị chặn vì E005 (làm song song) chốt A trước. Với 4-5 tập song song, tập trước thường chưa có lựa chọn của Sếp |
| **K3** | **Thư viện nhạc**: cấp một tài khoản Google có kênh YouTube để mở rộng lên 40-60 bài | Đang 9 bài; E002 dùng lại 7 bài của E001; 2 tập/ngày là 14 tập/tuần, nhạc sẽ lặp nặng (`decisions.md` Đang chờ) |
| **K4** | **Nhịp duyệt theo lô**: Sếp duyệt 2 lô/tuần, mỗi lô ≥ 8 đề kèm top 3 tiêu đề (≥ 16 đề/tuần cho 14 tập + dự phòng); chọn 2 ngày cố định | Mỗi tập lẻ chờ ~43 phút (E003, E004); 2 tập/ngày mà duyệt lẻ thì MrBeast trình Sếp 2-4 lần/ngày |

**Thuộc quyền MrBeast (ghi để MrBeast quyết khi duyệt v4)**: (M1) xóa ngay media E001 (14 GB) và E002 trên máy vì nghiệm thu v3 đã xong, thay cho hạn 2026-12-12; (M2) phát hành luật 2 lần/ngày (V14); (M3) `upgrade-core` cho E003-E005 trước 4e để nhận V1 (và V7, V9, V10 nếu muốn); (M4) thêm mục `phu-khong-tu-lieu-hop-phap` vào `policy.yaml` (V10); (M5) `rclone` client_id riêng (đang chờ, có thể làm hỏng giao kho khi chạy 2 tập/ngày).

---

## 8. Sửa sau QC và kết quả kiểm thử
(điền sau từng vòng Fable)
