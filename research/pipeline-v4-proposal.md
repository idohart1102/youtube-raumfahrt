# Phương án luồng sản xuất v4 cho Raumzeugen (bản trình MrBeast)
Người viết: Opus 5.5 (worker rà soát, effort High), 2026-12-06. Trạng thái: **Fable 5.2 vòng 2 DUYỆT 82/100 (có điều kiện); đã áp đợt 4A** (mục 5, 8). V1 lên main riêng trước (commit 09e35ac). Trong lúc rà soát không đụng các worker đang làm E002-E005 (chỉ đọc).
Mục tiêu Sếp đặt (thứ tự khi đánh đổi: **chất lượng > thời gian > token**): luồng trôi, ít điểm chờ người, ít vòng chấm lại, hết xung đột luật/skill/script; **tối thiểu 2 tập/ngày**; tối ưu thời gian và token mà không giảm chất lượng.

**Căn cứ đã đọc**: `AGENTS.md`; `docs/` (channel-dna 5.2, pipeline mục 0-10, craft-playbook, title-thumbnail-rules v5.0, card-rules, decisions, qc-checklist, review-brief, error-log #1-#64, footage-sources, kho, visual-policy, music-library); 12 skill `.agents/skills/*`; `core/scripts/*` (đọc kỹ `status.py`, `gemini_run.py`, `render.py`, `render_chunks.mjs`, `coverage.py`, `rz.py`, `script_check.py`), `core/config.yaml`, `core/policy.yaml`, `core/templates/briefs/vs-reference-prompt.md`; `research/pipeline-v2-*.md`, `pipeline-v3-*.md` (đề xuất + 7 phiếu QC Fable). **Số liệu thật** (chỉ đọc, từ worktree của từng tập): `status.py metrics` E001, E002 (pollock), E003 (wahoo), E004 (tuna), E005 (leatherjacket); `log.md`, `qa/gates.jsonl`, `qa/gemini_runs.jsonl`, `qa/qc-chapter_*_v1.md`, `qa/qc-thumbnail_v*.md` (E005), `qa/vs-reference_v2.md` (E002); nhật ký phiên Claude `~/.claude/projects/*Raumfahrt*/*.jsonl` (đếm lượt và token); `git log origin/main`; đo máy (`vm_stat`, `sysctl vm.swapusage`, `df`, `ps`, `du`).

---

## Tóm tắt cho MrBeast (1 trang)

**Hiện trạng đo được**
| | E001 (v1/v2) | E002 (v2) | E003 (v3, đang làm) | E004 / E005 (v3, đang làm) |
|---|---|---|---|---|
| Đồng hồ mở → kho | 17 giờ 25 | 9 giờ 44 (17 phút video) | 1 giờ 51 từ mở tập tới thử tên (tư liệu, facts, kịch bản, bảng phủ, cổng kịch bản) | ~1 giờ 20-1 giờ 30 tới lúc đo |
| Lượt chấm chương / trượt lượt đầu | 46 / 10 của 10 | 32 / 8 của 8 | chưa tới | chưa tới |
| Gỡ cờ dừng | 28 | 18 (metrics), 14 (cap_bonus) | 0 | 0 / 1 |
| Lượt Claude (Opus), đọc ngữ cảnh | — (lẫn phiên dựng hệ thống) | **mở tập → giao kho lần 1: 684 lượt, 356 triệu token** (trung bình ~520 nghìn mỗi lượt); sau đó dựng lại có logo + làm lại thumbnail thêm 414 lượt, 132 triệu | 196 lượt, 58 triệu (2 giờ) | 258 lượt, 101 triệu / 260 lượt, 95 triệu (~80 phút, chưa tới giọng) |
| Neon High | 67 lượt | 47 lượt; chương 32 × 3,3 phút = 107 phút | thử tên 5 lượt, trượt 5/5 | 0 |

**Tám nút thắt chính (mục 1 có bằng chứng)**
1. **Ngữ cảnh Claude phình**: một phiên Opus chạy xuyên nhiều bước; phiên mới bắt đầu ở 81-87 nghìn token, lên 530-600 nghìn ở lượt cuối (E003-E005). Đây là chỗ tốn token lớn nhất.
2. **Chấm chương làm lại**: 18/18 chương của E001-E002 trượt lượt đầu (57-80 điểm). Nguyên nhân chủ yếu là hình không khớp lời, rác ở đầu clip, cảnh chớp. **Lỗi máy mới tìm ra (V1)**: từ commit 7553b95 (0A, 2026-12-06 khoảng 02:40), `gemini_run.py` dòng 53, 58 thiếu dấu phẩy nên người chấm chương và bản cuối **không nhận `review-brief.md` lẫn `visual-policy.md`** (lời nhắc ghi "(CHƯA CÓ)"). Lỗi này dính 3 lượt chương và lượt bản cuối 89,7 của E002 (10:02-10:48), và mọi tập sau nếu không sửa. Nó **không** giải thích 18/18 chương trượt (phần lớn lượt đó chạy trước lỗi; brief `qc-chapter.md` vẫn mang luật Symbolbild và nhịp cảnh), nhưng làm việc 4 của v3 (GPT và Neon dùng chung chính sách hình) chưa có hiệu lực.
3. **Luật và `core/` đổi liên tục**: ngày 2026-12-06 có 38 commit chạm luật, skill hoặc `core/` trên main (27 chạm `core/`). E003-E005 phải `upgrade-core` 5 lần trong 1,5 giờ đầu.
4. **Chờ người theo từng tập**: tiêu đề E003, E004 duyệt sau khi mở tập ~43 phút. Phiếu đề theo lô (Sếp duyệt v2: 5-6 đề mỗi lô, 2 lô/tuần) chưa được dùng; nhịp lô hiện tại cũng chỉ cấp 10-12 đề/tuần, dưới 14 tập/tuần.
5. **Thumbnail làm lại nhiều**: E005 có 14 lượt cổng, 11 trượt (Carbon 3/3 với 70-74 điểm, GPT 3/3, vidIQ 5/8), dọn 30 nháp. Lý do Carbon trượt là những điểm kiểm được trước: chữ lặp từ của tiêu đề, con số không có trong 60 giây đầu, chủ thể không chiếm 45-55%, ảnh nền sai thời điểm. E004 có 8 nháp bị loại, 3 nháp chỉ vì luật xoay vòng.
6. **Vòng máy rẻ nhưng nhiều**: bảng phủ E003 25 lượt máy + 7 lượt GPT (mỗi lượt GPT soi lại 70 mốc, ~7-9 phút); E004 21 lượt máy; thử tên E003 trượt 5/5 lượt Neon High (78 → 35 điểm); kế hoạch cảnh E002 82 lượt `plan-lint` (36 trượt) và 22 lượt ảnh ghép (20 trượt).
7. **Máy**: RAM 16 GB đang dùng 13,7 GB, swap 3,6/5,1 GB khi **chưa render**; 8-10 tiến trình `claude` (3,1 GB) và 28-29 tiến trình `codex` (2,2 GB), gồm cả dự án khác. Ổ còn **27 GB**; một tập dùng 4-15 GB; E001 vẫn chiếm 14 GB ở thư mục repo chính (`IDOHART UNIVERSE/.../episodes/E001_*`) vì lịch xóa hoãn tới 12-12.
8. **Xung đột chữ** giữa skill, tài liệu và máy (13 chỗ, mục 1.3), cộng một xung đột mới sinh khi chạy song song (luật xoay vòng thumbnail, X10).

**Luồng v4: 16 thay đổi (V1-V15 và V5b), không đổi luật nào Sếp đã chốt** (mục 2)
- **Token**: mỗi bước một phiên mới, có tờ bàn giao; chỉ đọc đúng mục luật cần; Sonnet 5.5 chạy vòng máy tầng C; Opus giữ 7 khâu cốt lõi và đọc phiếu chấm gốc khi sửa.
- **Thời gian**: dùng đúng phiếu đề theo lô (nhịp lô hiện hành; tăng số đề mỗi lô là kiến nghị K4); thumbnail làm sớm, ngay sau bảng phủ ĐẠT, nên Sếp chọn trong lúc dựng; chấm chương song song (≤ 3); lượt chấm độc lập chạy song song; bảng phủ chấm lại có phạm vi; thumbnail kiểm theo checklist của Carbon trước khi tới Carbon; luật mới lên main theo đợt (2 lần/ngày) trừ luật Sếp chốt có hiệu lực ngay.
- **Máy**: hàng đợi việc nặng chung (`heavy.py`); `doctor.py` khám máy, bảng làn, chữ luật cũ, vai Gemini; nén nguồn > 1,5 GB; xóa media đúng hạn.
- **Chất lượng (tăng)**: V1; cổng kịch bản chấm thêm 6 tiêu chí kênh mẫu; SFX < 1 điểm/phút thành lỗi từ E006; signoff **chặn** khi ảnh nền thumbnail không còn trong video.

**Ước tính trước → sau** (tập chuẩn 22-26 phút; mục 3)
| | Trước | v4 (ước, phải đo lại) |
|---|---|---|
| Làm thật mỗi tập | v3 ước 12,9-16,9 giờ (chưa tập v3 nào qua tầng C) | **9-12 giờ** |
| Đồng hồ mở → kho | E002 9 giờ 44 (tập 17 phút) | khoảng 14-24 giờ (một làn làm liền một tập là 9-14 giờ; khi 3 làn chia nhau nhiều tập, mỗi tập 20-30 giờ đồng hồ ở u 35-45%; sản lượng tính theo làn, mục 3.2) |
| Token Claude đọc ngữ cảnh mỗi tập | E002 tới giao kho lần 1: 356 triệu (684 lượt) | **120-220 triệu** (800-1.100 lượt, ngữ cảnh trung bình 150-200 nghìn): **−40-65%** |
| Lượt Neon High | E002: 47 | 30-40 |
| Sản lượng, M2 16 GB dùng chung như hôm nay | ~1 tập/ngày | **~1 tập/ngày** (0,7-1,2: chỉ 1 làn chạy êm khi có render) |
| Sản lượng, M2 16 GB dành riêng Raumfahrt | — | chạm **2 tập/ngày theo tính toán nhưng không dư** (RAM đỉnh ~15,9/16 GB) |
| Sản lượng, máy 32-48 GB + SSD 2 TB, dành riêng | — | **2-2,5 tập/ngày**, có dư |

**Kết luận phần cứng** (mục 3.2, 4): CPU của M2 đủ (việc nặng 2 tập ≈ 5 giờ máy/ngày nếu xếp hàng). RAM là chỗ nghẽn: 3 làn agent + MrBeast + render + chỗ đệm file cần ~15,9 GB, bằng trần 16 GB, và hôm nay dự án khác đã chiếm ~3 GB. Ổ: 4-5 tập dở cần 20-75 GB, còn 27 GB. **Bắt buộc SSD rời 2 TB. Để chắc 2 tập/ngày: máy dành riêng cho Raumfahrt, RAM tối thiểu 32 GB, khuyên 48 GB.** Đây là kiến nghị K1 cần Sếp quyết.

---

## 1. Hiện trạng và nút thắt (có số liệu)

### 1.1 Bản đồ luồng hiện tại (v3, từ E003)
`quet-song` → Sếp duyệt chủ đề → `new_episode` → `tu-lieu` (2a) → `dong-goi` gđ 1 (tiêu đề `dat-tieu-de`, ý thumbnail) → Sếp duyệt tiêu đề → `viet-kich-ban` (raw, brief, facts + fact-check, kịch bản, script_check, hook.yaml + GPT xếp hạng, bảng phủ theo câu + GPT, qc-script Neon High) → `giong` (thử tên, TTS, Whisper, qc-voice) → `dung-tap` (Pha 1 Opus `edl.json` + minh họa, plan_lint, prep_assets, ảnh ghép + GPT, Pha 2, trộn âm, render theo chương, qc-chapter Neon High) → `qc-tap` (thumbnail 2 phương án + Carbon/GPT/vidIQ, metadata + meta_check + qc-package, ghép bản cuối, qc-final, vs-reference, chốt mắt, Điều 9, signoff) → `giao-kho` → Sếp chọn thumbnail → `dang-tai`.

Điểm chờ người: (1) Sếp duyệt chủ đề, (2) Sếp duyệt tiêu đề, (3) Sếp chọn thumbnail (không chặn tập), (4) MrBeast: `can_sep` ngoài bảng soạn sẵn, `upgrade-core`, ngoại lệ, đổi luật. Gối đầu theo `pipeline.md` 6.5: 1 tập/ngày, 3 tập lệch bước.

### 1.2 Nút thắt và bằng chứng
| # | Nút thắt | Bằng chứng | Hệ quả |
|---|---|---|---|
| N1 | Ngữ cảnh Claude phình | Nhật ký phiên pollock (E002): mở tập → giao kho lần 1 (00:57) 684 lượt Opus, đọc ngữ cảnh 356 triệu; cả phiên 1.141-1.169 lượt, ~490 triệu. wahoo (E003, 2 giờ): 196 lượt, 58 triệu. tuna (E004): 258 lượt, 101 triệu. leatherjacket (E005, 81 phút, chưa tới giọng): 260 lượt, 95 triệu. Ngữ cảnh 81-87 nghìn lúc mở phiên, 530-600 nghìn ở lượt cuối. `tokens_claude` trống ở mọi `status.yaml` | Token mỗi tập gấp 2-3 lần mức cần; lượt chậm khi ngữ cảnh lớn; dễ chạm hạn mức gói khi chạy 3-4 làn |
| N2 | Chấm chương trượt lượt đầu 100% | E001 10/10, E002 8/8 (57-80 điểm). Phiếu `qc-chapter_ch0*_v1.md` của E002: lỗi nặng chủ yếu là hình không khớp lời (ch00, ch01, ch03, ch05, ch07), sai vật/sai thời đại (ch02 `US ARMY`, ch07 mô phỏng hiện đại cho năm 1967), cảnh chớp ~1 giây, rác đầu clip. Neon High 3,3-3,6 phút mỗi lượt, E002 tốn 107 phút | Vòng render, sửa, chấm lại; tầng C dài. Danh mục cảnh và bảng phủ theo câu của v3 nhắm đúng chỗ này nhưng chưa có tập v3 nào qua tầng C để đo |
| N2b | **Lỗi máy V1** | `core/scripts/gemini_run.py:53`, `:58` (trước khi sửa): `'docs/review-brief.md' 'docs/visual-policy.md'` không có dấu phẩy; `inline()` dòng 163-165 ghi "(CHƯA CÓ)". Từ commit 7553b95 (02:40 ngày 12-06). E002: 3 lượt chương và lượt bản cuối (10:02-10:48) chấm khi thiếu hai tài liệu. Sổ lỗi 64 (end screen trống bị chê "khung đen") cùng khung giờ | Người chấm chương/bản cuối thiếu "20 lỗi vặt", tên đã duyệt cách đọc, chính sách hình chung với GPT. Lỗi có ở origin/main và mọi worktree tập: E003-E005 sẽ dính khi tới chấm chương nếu không `upgrade-core` |
| N3 | Luật/`core/` đổi giữa tập | `git log origin/main --since 2026-12-06`: 38 commit chạm `docs/`, `AGENTS.md`, `core/`, skill; 27 chạm `core/`. `log.md`: E003 1 lần `upgrade-core`, E004 2 lần, E005 2 lần (luật thumbnail v4.9 lúc 10:36, v5.0 lúc 11:24). Trong ngày có 4 luật **Sếp chốt trực tiếp** (logo liên tục, nhịp cảnh, thumbnail v5.0, sàn 75%) | Mỗi lần: merge, `upgrade-core`, đọc lại luật, MrBeast trả lời; có nguy cơ chạy lẫn luật (sổ lỗi 57) |
| N4 | Chờ duyệt tiêu đề theo từng tập | E003: mở 10:02, duyệt tiêu đề 10:45 (cờ `--title-approved` lúc mở là nhầm, MrBeast sửa 10:20); E004: mở 10:22, duyệt 11:05. Phiếu đề theo lô (`decisions.md:198`, `quet-song`): 5-6 đề mỗi lô, 2 lô/tuần, ≥ 7 đề/tuần, chưa được dùng | 40-45 phút chờ mỗi tập; nhịp lô hiện hành cấp 10-12 đề/tuần < 14 |
| N5 | Thumbnail làm lại nhiều | E005: `thumbnail-vidiq` 8/5 trượt, `thumbnail-gpt` 3/3, Carbon 3/3 (70-74 điểm; lý do: chữ `ALARM` lặp tiêu đề, số `27 Sekunden` không có trong 60 giây đầu, chủ thể không rõ, ảnh nền sai thời điểm: `qc-thumbnail_v1-3.md`), 1 lần gỡ cờ, dọn 30 nháp. E004: 8 nháp loại, 3 vì "biến thể A bị chặn (E005 đã chốt A, luật 3.4)". E002: Carbon 6 lượt × 5,1 phút | 30-60 phút mỗi tập; tập song song chặn biến thể của nhau |
| N6 | Bảng phủ, thử tên, kế hoạch cảnh: nhiều vòng | E003 bảng phủ: 25 lượt máy, 7 lượt GPT (15 → 6 → … → 1 SAI, mỗi lượt soi lại 70-71 mốc, ~7-9 phút), 2 ngoại lệ cho dòng không có tư liệu hợp pháp. E004: 21 lượt máy, 4/4 GPT trượt. E003 thử tên: 5/5 lượt trượt (78, 45, 40, 20, 35). E002: `plan-lint` 82 lượt (36 trượt), ảnh ghép 22 lượt (20 trượt) | ~50 phút GPT bảng phủ mỗi tập; vòng máy rẻ nhưng mỗi vòng là một lượt Opus sửa trong ngữ cảnh lớn |
| N7 | Máy và ổ | swap 3,57/5,12 GB; RSS 13,7 GB (claude 8-10 tiến trình 3,1 GB, codex 28-29 tiến trình 2,2 GB, Chrome 1,3 GB, Orca 1,0 GB, hệ thống + app khác 4,8 GB); tải 7,4-9,5 trên 8 nhân. `df`: 27 GB trống/228 GB. `du`: E001 14 GB ở repo chính (media 11 GB), E002 3,7 GB (pollock), E003 4,4 GB (mới tới giọng), E005 2,6 GB; cache Hugging Face 7,1 GB; `node_modules` repo chính 1,4 GB; leatherjacket có `.venv` + `node_modules` riêng 1,35 GB. Render: 2,5 giây máy mỗi giây video ở 1080p khi máy rảnh (chạy thử 2026-12-05) + 1,8 giây mỗi cảnh ngắn: tập 25 phút ~71 phút, cộng sửa cảnh ~85-95 phút | 2 việc nặng cùng lúc thì swap; ổ không chứa nổi 4-5 tập dở |
| N8 | Vai chết, chữ cũ | Pha 2 "Neon Med `builder-p2`": 0 lượt ở E001, E002 (`gemini_runs.jsonl`), thực tế Opus sửa. Giao kho ghi "GPT 6.2 sol Low" nhưng do agent Claude chạy | Tài liệu không khớp thực tế |

### 1.3 Xung đột giữa luật, skill, script
| # | Chỗ lệch | Bên đúng (luật hiện hành) | Hệ quả |
|---|---|---|---|
| X1 | `san-xuat-tap/SKILL.md:12`: "plan_lint (… cắt trong giây 3-5, không cảnh dưới 3 s …)" | AGENTS luật cứng 1, `config.yaml pace`, decisions 2026-12-06: chuyển cảnh đầu giây 5-8, cấm cảnh < 1 s, ≤ 3 cảnh < 2 s liền | Agent đọc skill điều phối sẽ dựng nhịp sai rồi bị lint bắt |
| X2 | `pipeline.md:76` (bước 2a): "Đủ khoảng 80% video" | 75% (hiến pháp Điều 3, AGENTS) | Đánh giá đủ/thiếu tư liệu sai |
| X3 | `viet-kich-ban/SKILL.md:20`: "`script_check.py` vẫn đòi câu cũ … Opus ghi ngoại lệ `script-machine`" | `script_check.py:126-134`: từ E002 máy **cấm** câu báo AI | Ngoại lệ thừa |
| X4 | `viet-kich-ban` 5b: bảng phủ "theo đoạn", 3 loại | `coverage.py` v3: theo câu, loại `minh họa`, khối `## Thực thể`, sàn dự kiến, sa bàn trước 2:00, hình mở | E003 lượt máy 1: 18 lỗi |
| X5 | `tu-lieu/SKILL.md:12`: "`--credit`, `--archive` … màn hình nguồn cuối video" | Luật cứng 14: không màn QUELLEN; hai ô dùng cho mô tả | Hiểu nhầm còn màn nguồn |
| X6 | `pipeline.md` mục 2, 3 (4d), 7 và `dung-tap` Pha 2: "Neon Med sửa gộp" | Thực tế Opus sửa | Vai chết |
| X7 | `pipeline.md:124` (5.4) và `san-xuat-tap`: "khóa code trong tập … cửa sổ sau signoff tập N" | Luật cứng 16 (`core_ver` theo tập) | Khi 3-4 tập gối nhau, "cửa sổ" không bao giờ có; hai luật cùng tồn tại |
| X8 | `pipeline.md` 6.5, mô tả `san-xuat-tap`, AGENTS "nhắm khoảng 1 tập/ngày" | Sếp đặt 2026-12-06: tối thiểu 2 tập/ngày (mục tiêu; đạt được phụ thuộc phần cứng, K1) | Lịch gối đầu sai |
| X9 | Nhịp lô hiện hành (≥ 7 đề/tuần) | 2 tập/ngày cần ≥ 14 đề/tuần | Thiếu đề → **K4** (không tự đổi) |
| X10 | `title-thumbnail-rules.md:332` (3.4): không cùng biến thể ở 2 tập liền nhau, theo phương án Sếp chọn; `dong-goi`: thứ tự chốt tiêu đề | Kho để Sếp chọn lịch đăng nên thứ tự làm ≠ thứ tự đăng; khi chạy song song, tập trước thường chưa có lựa chọn của Sếp; duyệt lô chốt nhiều tiêu đề cùng lúc | Nháp bị chặn (E004). v4 có **cách chạy tạm không đổi luật** (V5b); đổi luật là **K2** |
| X11 | `qc-tap` bước 1: thumbnail ở bước 5 sau dựng; `dong-goi` gđ 1 "chỉ cần ý" | Thực tế E004, E005 làm đủ 2 phương án và `thumb-offer` ở bước 2-3 | Hai cách làm song song |
| X12 | `gemini_run.py:53,58` thiếu dấu phẩy (V1) | `pipeline.md` mục 10: `visual-policy.md` vào tài liệu qc-chapter/qc-final | Luật v3 không tới người chấm |
| X13 | Hoãn xóa media E001/E002 tới 2026-12-12 (decisions 2026-12-06) | Luật cứng 13 + 12 giờ sau giao kho; nghiệm thu 0A xong (18/18 trên bản chép) | 14 GB ổ bị giữ → **M1** |

---

## 2. Luồng v4

### 2.1 Nguyên tắc
1. **Giữ nguyên mọi luật Sếp đã chốt**: duyệt chủ đề + tiêu đề (theo lô); đúng 2 phương án thumbnail, Sếp chọn; không nhãn/câu báo AI trên video; không Symbolbild; logo R liên tục; nhịp cảnh; tư liệu thật ≥ 75% cả tập và 6 phút đầu; file Drive theo tiêu đề; dọn ngay media bị loại; nguồn hợp pháp; hiến pháp. Giữ mọi cổng hiện có, kể cả 4 cổng Neon High. v4 chỉ đổi **thứ tự, song song, ai chạy, ngữ cảnh**, sửa lỗi máy và thêm kiểm tra.
2. **Rẻ và chắc trước, đắt sau**: máy → checklist → model rẻ → model đắt; chỉ đưa ứng viên cuối cho cổng đắt.
3. **Một phiên một bước**: ngữ cảnh mang qua bước bằng file (tờ bàn giao), không bằng lịch sử chat.
4. **Máy nặng xếp hàng, agent chạy song song**: model trên mây chạy song song được, CPU/RAM máy thì không.

### 2.2 Mười sáu thay đổi
| Mã | Thay đổi | Gỡ nút thắt | Tiết kiệm ước | Chất lượng |
|---|---|---|---|---|
| **V1** | **Sửa thiếu dấu phẩy** `gemini_run.py:53,58` (đã sửa trên nhánh rà soát, sổ lỗi 65) + `doctor.py` kiểm mọi file trong `ROLES` có thật | N2b, X12 | ít lượt chương trượt vì chấm lệch luật (chưa ước được, đo E003-E005) | **tăng**: người chấm chương/bản cuối nhận tờ luật + chính sách hình chung |
| **V2** | **Một phiên một bước** + tờ bàn giao `HANDOFF.md` của tập (mỗi bước ghi: xong gì, file nào, việc dở, quyết định). Phiên mới chỉ đọc `AGENTS.md` (tự nạp), skill của bước, `HANDOFF.md`, `log.md` của tập và **đúng mục luật** skill trỏ tới (vd `title-thumbnail-rules.md` mục 3.1-3.5 thay vì cả 47 KB). 8 phiên: (1) tư liệu, (2) đóng gói gđ 1 + kịch bản + bảng phủ, (3) thumbnail sớm, (4) giọng, (5) Pha 1 + minh họa, (6) máy + ảnh ghép + Pha 2, (7) vòng chương, (8) bản cuối + chốt + kho. Chỉ chuyển phiên **khi bước hiện tại xong và đã ghi bàn giao** | N1 | token −40-65% (mục 3.3) | không đổi; ít quên luật do ngữ cảnh dài |
| **V3** | **Sonnet 5.5 chạy vòng máy** tầng C: render chương, gửi Neon High, ghi `qa/fixlist_chNN.md` là **mục lục trỏ tới dòng của phiếu chấm gốc** (không chép lại, không tóm tắt mức lỗi), giao kho. Sonnet không sửa cảnh, không ghi ngoại lệ, không chốt. Pha 2 do Opus, **đọc phiếu chấm gốc** (đúng thực tế). Opus giữ 7 khâu | N1, N8, X6 | Opus −30-40% lượt ở tầng C | không đổi (người sửa Opus, người chấm Neon High, phiếu gốc không qua trung gian) |
| **V4** | **Dùng đúng phiếu đề theo lô hiện hành** (Sếp duyệt v2: 2 lô/tuần, 5-6 đề, mỗi đề top 3 tiêu đề `dat-tieu-de`; Sếp duyệt đề + tiêu đề cùng lúc). Tập mở từ đề đã có tiêu đề duyệt thì không có bước chờ tiêu đề. **Làn nhanh** (sóng nóng) và lúc lô hết đề: giữ cách hiện hành, mở tập với `title_pending`, chỉ làm tư liệu + facts tới khi Sếp duyệt tiêu đề. Số đề mỗi lô để đủ 14 tập/tuần là **K4** | N4 | 40-45 phút chờ mỗi tập mở từ lô | không đổi; Sếp vẫn duyệt từng đề, từng tiêu đề |
| **V5** | **Thumbnail sớm (gđ 1b)**: làm 2 phương án ngay khi cổng bảng phủ ĐẠT; ảnh nền từ mốc tư liệu đã gán trong `coverage.md`; có `goi-dang/metadata.md` nháp (Titel đã duyệt + câu đầu Beschreibung) trước khi gửi Carbon (Carbon đọc file này). Trình Sếp ngay, Sếp chọn trong lúc dựng. **Signoff chặn** (từ E006) khi nguồn ảnh nền của phương án đã trình không còn trong `edl.json`; chữ/số trên thumbnail Opus đối chiếu với bản cuối ở bước chốt mắt (Điều 9 dòng 7). Phải đổi thì làm lại phương án đó, qua lại đủ cổng và trình Sếp lại (ước < 1/5 tập; mỗi lần thêm một lượt chờ Sếp) | N5, X11 | bỏ 30-60 phút ở đuôi tập; thumbnail không còn chặn giao kho | không đổi: đủ cổng v5.0; lời hứa thumbnail được kiểm bằng máy + Điều 9 |
| **V5b** | **Xoay vòng biến thể khi chạy song song, không đổi luật 3.4**: thứ tự "tập liền nhau" = thứ tự chốt tiêu đề (trong một lô: thứ tự trong phiếu lô). Khi tập trước chưa có lựa chọn của Sếp, **cả 2 phương án** của tập sau tránh **mọi** biến thể tập trước đã trình (tập trước trình 2 biến thể thì tập sau dùng biến thể còn lại, 2 phương án khác nhau ở chủ thể hoặc cảm xúc, đúng 3.5). Phiếu lô ghi biến thể dự kiến cho từng tập | X10 | bớt nháp bị chặn kiểu E004 | không đổi; đúng 3.4 với mọi lựa chọn của Sếp |
| **V6** | **Thứ tự cổng thumbnail**: máy (`render_thumb` + `-check.jpg`; `check_title.py --thumb` bắt chữ lặp tiêu đề) → Opus đối chiếu **bảng bước 5 của `tao-thumbnail`**, thêm 2 dòng Carbon hay chê ở E005 (dòng 13: số trên ảnh có trong 60 giây đầu; dòng 14: ảnh nền đúng thời điểm và sự vật) → vidIQ ≥ 80 → GPT → **Carbon chỉ cho 2 phương án cuối** | N5 | Carbon 1-2 lượt thay vì 3-6 (chưa chắc: E005 qua vidIQ 81-89 mà Carbon vẫn trượt 3/3, nên lợi chính đến từ bước tự kiểm) | không đổi (cùng bộ cổng v5.0) |
| **V7** | **Chấm chương song song** (≤ 3 lượt Neon High cùng lúc); chương render xong là gửi chấm. Cần khóa ghi `status.yaml`/`gates.jsonl` (V12); tập trên `core_ver` cũ chấm tuần tự | N2 | vòng chương ~107 → ~45 phút đồng hồ (E002) | không đổi |
| **V8** | **Lượt chấm độc lập chạy song song**: fact-check ∥ qc-promise; GPT hook/bảng phủ chạy nền khi Opus viết tiếp; qc-package ∥ qc-final ∥ vs-reference | — | 15-25 phút đồng hồ mỗi tập | không đổi |
| **V9** | **Bảng phủ chấm lại có phạm vi**: lưu kết quả theo dòng (đoạn, mốc, loại, mã băm lời); lượt sau chỉ gửi GPT dòng mới hoặc đã đổi; dòng không đổi giữ kết luận cũ, **kể cả SAI** (không chấm lại cùng bản để chọn kết quả, sổ lỗi 28). `--full` soi lại cả bảng | N6 | ~50 → ~20 phút GPT mỗi tập | không đổi |
| **V10** | **Lối thoát soạn sẵn cho bảng phủ** (`policy.yaml` mục `phu-khong-tu-lieu-hop-phap`, MrBeast duyệt): câu khẳng định cụ thể không có tư liệu hợp pháp thì đổi sang `minh họa` (4 cách) hoặc viết lại câu; không ghi ngoại lệ | N6 | bớt 1-2 ngoại lệ mỗi tập | **tăng**: đúng luật minh họa Sếp chốt |
| **V11** | **Cổng kịch bản chấm thêm 6 tiêu chí kênh mẫu** (mục mới trong `review-brief.md` "Kịch bản", đã vào lời nhắc qc-script). Nguồn từng tiêu chí: (1) mở giữa cảnh, câu hỏi lớn ≤ 60 giây (`core/templates/briefs/vs-reference-prompt.md:4`); (2) thang câu hỏi, cú rẽ đều (`:5`); (3) giọng điều tra quanh nhân chứng, tiếng gốc/tài liệu gốc ở mỗi phần ba (`:6`; sổ lỗi 43); (4) một nhân vật làm sợi chỉ cảm xúc (E002 `vs-reference_v2.md` đoạn 2, mục "Điểm chạm cảm xúc con người"); (5) chạm DACH trong 3 phút đầu khi có chất liệu thật (cùng phiếu, mục 4); (6) không kể liệt kê biên niên ở giữa (cùng phiếu, đoạn 3 "liệt kê tuần tự 4 vụ thử"). Tiêu chí âm thanh (`:8`) không chấm được trên chữ → **SFX dưới 1 điểm/phút là lỗi** `plan_lint` từ E006 (sổ tay B.2: 1,5-3) | điểm so kênh mẫu thấp (E001 67,3; E002 73,3; các đoạn vs-reference v2: 77/68) | bắt lỗi trước khi tạo giọng | **tăng** (gần mẫu thắng) |
| **V12** | **Hàng đợi máy nặng toàn máy** `core/scripts/heavy.py run -- <lệnh>`: khóa chung `~/.raumzeugen/heavy.lock` cho mọi worktree; trước khi chạy chờ RAM trống/swap/ổ đạt ngưỡng (`config v4.heavy`), chờ quá 60 phút thì chạy kèm cảnh báo. `render.py`, `voice.py` (Whisper), `contact_sheet.py` (chụp minh họa) tự lấy khóa từ bản `core/` mới. Remotion 3 luồng ban ngày, 4 ban đêm trên máy 16 GB (bằng mức RAM đã tính ở mục 3.2; không vào mã băm cảnh). Khóa ghi theo tập cho `rz.set_status`/`gate_log`; ghi `status.yaml` kiểu nguyên tử | N7 | hết swap do 2 việc nặng cùng lúc | không đổi |
| **V13** | **`doctor.py`**: (a) máy: RAM, swap, ổ, số tiến trình claude/codex/agy, hàng đợi nặng; (b) **bảng làn**: mọi tập trên mọi worktree (bước suy từ sổ cổng vì ô `step` hay bị cũ, `can_sep`, `core_ver`, hạn xóa media); (c) **lint chữ luật cũ** (`config.yaml v4.retired`); (d) vai Gemini trỏ file có thật. Chạy đầu mỗi phiên điều phối và trong kiểm thử khô | X1-X9, N7 | phát hiện xung đột trước khi thành việc thừa | không đổi |
| **V14** | **Phát hành luật theo đợt**: (a) **luật Sếp chốt trực tiếp: hiệu lực ngay** như hiện nay, MrBeast ghi ở `decisions.md` tập nào áp và cho `upgrade-core` tập chưa qua bước liên quan; (b) mọi thay đổi khác (luật MrBeast, skill, `core/`) gộp vào main 2 đợt/ngày (12:30 và 21:00); tập mở sau đợt lấy bản mới; tập đang chạy chỉ `upgrade-core` khi chưa vào 4b và MrBeast cho; lỗi máy chặn tập thì MrBeast cho đợt khẩn | N3 | bớt phần lớn `upgrade-core` không do Sếp | không đổi |

| **V15** | **Worktree không cần tiền tố lệnh** (MrBeast giao thêm 2026-12-06): `rz.HUB` tự suy ra thư mục IDOHART UNIVERSE từ thư mục `.git` chung của repo chính; `RZ_HUB` chỉ còn để ghi đè. Lệnh `.venv/bin/python core/scripts/...` không còn tiền tố `RZ_HUB=...` nên khớp mẫu quyền. `doctor.py` báo worktree đang làm tập mà thiếu nối tắt `.venv`/`node_modules`. Quyền dùng chung cho mọi worktree: **K5** | quyền ở worktree con | bớt lần worker bị chặn quyền khi gỡ cờ MrBeast đã duyệt | không đổi |

**Sửa chữ xung đột** X1-X8, X11, X12 làm cùng đợt áp (mục 5). X9 → K4, X10 → V5b (tạm) + K2, X13 → M1.

### 2.3 Luồng một tập theo v4 (tập chuẩn 22-26 phút; giờ là ước làm thật)
| Phiên | Bước | Người làm / chấm | Song song với | Giờ ước |
|---|---|---|---|---|
| P0 | (lô, 2 lần/tuần) `quet-song`, `dat-tieu-de` top 3 mỗi đề → Sếp duyệt đề + tiêu đề; phiếu lô ghi biến thể thumbnail dự kiến (V5b) | Neon Med, Sonnet vidIQ, Opus lọc / Sếp | — | theo lô |
| P1 | `new_episode` (đề từ lô: có tiêu đề) → `tu-lieu` (scout, tải, nén nguồn > 1,5 GB qua `heavy.py`, danh mục cảnh `shots.py`) | Neon Low, máy, Opus xem | tập khác | 45-60 phút |
| P2 | `dong-goi` gđ 1 (phiếu lời hứa) → raw, brief, facts (fact-check ∥ qc-promise) → kịch bản + `script.vi.md` → script_check → hook.yaml + GPT → bảng phủ + GPT có phạm vi → qc-script (Neon High, thêm 6 tiêu chí kênh mẫu) | Opus; Carbon, Neon Med, GPT, Neon High | GPT nền | 1,5-2,2 giờ |
| P3 | **Thumbnail sớm**: `metadata.md` nháp → 2 phương án theo thứ tự cổng V6 → `thumb-offer` → MrBeast trình Sếp | Opus, Sonnet vidIQ, GPT, Carbon | P4 | 30-45 phút |
| P4 | Thử tên → giọng (TTS, Whisper qua `heavy.py`) → qc-voice | máy, Neon High | P3 | 30-45 phút (E003 thử tên 5 lượt: theo dõi) |
| P5 | Pha 1 `edl.json` + minh họa (Opus viết code minh họa) → plan_lint (SFX là lỗi từ E006) → `gpt_review reuse` | Opus | — | 2,2-3,2 giờ (minh họa 1,5-2,5 giờ) |
| P6 | prep_assets, ảnh ghép, GPT sheet → Pha 2 (Opus sửa gộp theo phiếu gốc) → trộn âm | máy, GPT; Opus | — | 40-60 phút |
| P7 | Render chương qua hàng đợi nặng (nền) → chấm chương **song song ≤ 3** → `fixlist` → Opus sửa → chấm có phạm vi → xác nhận toàn chương | Sonnet chạy, Neon High chấm, Opus sửa | render chương sau | 1,5-2,2 giờ đồng hồ (render 85-95 phút chồng lên) |
| P8 | metadata + meta_check → bản cuối (ghép từ cache) → qc-final ∥ qc-package ∥ vs-reference (khi bắt buộc) → chốt mắt (đối chiếu thumbnail), Điều 9, signoff (chặn nguồn thumbnail lạc) → `deliver.py` | Opus, Neon High, Neon Med; Sonnet giao kho | — | 50-70 phút |
| **Cộng** | | | | **làm thật 9-12 giờ** (cộng P1-P8: 8,5-12,3 giờ) |

### 2.4 Phân vai model v4
| Vai | v3 | v4 | Lý do |
|---|---|---|---|
| 7 khâu cốt lõi | Opus 5.5 | **Opus 5.5** (giữ) | Chất lượng |
| Chạy vòng máy tầng C, giao kho | Opus (thực tế) / ghi "GPT Low" | **Sonnet 5.5** | Việc máy móc; ngữ cảnh nhỏ; không chấm, không sửa |
| Pha 2 sửa gộp | ghi "Neon Med" (0 lượt) | **Opus** (đúng thực tế) | Sửa cảnh cần phán đoán |
| vidIQ | Sonnet | Sonnet (giữ) | vidIQ chỉ nối Claude |
| 4 cổng tiếng Đức | Neon High | **Neon High** (giữ, AGENTS) | Luật |
| Soi hình | GPT 6.2 sol | GPT 6.2 sol (giữ) | Sếp chốt |
| Chấm thumbnail | Carbon Med (mọi nháp) | Carbon Med **chỉ 2 phương án cuối** | Cùng cổng, ít lượt |
| facts, promise, package | Neon Med | Neon Med (giữ, chạy song song) | |
| QC phương án quy trình | Fable 5.2 | Fable 5.2 (giữ) | Người chấm độc lập |
| Ảnh minh họa/asset | 9router | 9router (giữ) | |

Không đổi người chấm sang Claude: luật "chấm sản phẩm Claude làm thì không dùng Claude" giữ nguyên.

---

## 3. Ước lượng trước → sau

### 3.1 Thời gian mỗi tập (làm thật)
| Tầng | v3 ước (tập 22-26 phút, bản v3 mục 3.1 × 1,3) | v4 ước | Căn cứ |
|---|---|---|---|
| B: tư liệu → giọng | 4,7-5,5 giờ | 2,8-3,8 giờ | E003 đo 1 giờ 51 tới thử tên (có 43 phút chờ tiêu đề, V4 bỏ khi tập mở từ lô); giọng 30-45 phút |
| Thumbnail | trong tầng C, 30-60 phút + đuôi | 30-45 phút, **song song** giọng | E004 dựng 2 phương án trong ~7 phút khi đã có nháp; E005 36 phút với 11 lượt trượt |
| C: dựng → kho | 8,2-11,4 giờ | 5,5-7,5 giờ | minh họa giữ 1,5-2,5 giờ; chương song song (E002 107 phút Neon → ~45 phút đồng hồ); bỏ đuôi thumbnail; package ∥ final |
| **Tổng** | **12,9-16,9 giờ** | **9-12 giờ** | Chưa có tập v3 nào qua tầng C: số tầng C phải đo ở E003 |

### 3.2 Sản lượng mỗi ngày (phép tính)
**Việc nặng của máy mỗi tập 22-26 phút**: render 85-95 phút; cắt clip, ảnh ghép, chụp minh họa ~20 phút; Whisper giọng ~5 phút; Whisper danh mục cảnh 10-20 phút; nén nguồn lớn 10-20 phút; ghép bản cuối + 480p 5-8 phút. Cộng **2,3-2,8 giờ CPU bão hòa**. 2 tập/ngày là 4,6-5,6 giờ (20-23% một ngày), 2,5 tập là 5,8-7 giờ. **CPU của M2 đủ** khi việc nặng xếp hàng (V12).

**Số làn agent cần**: mỗi tập W = 9-12 giờ làm thật. Tỉ lệ làm thật/đồng hồ u đo trên **mọi sự kiện có giờ của tập** (sổ cổng + nhật ký, kể cả việc sau giao kho như dựng lại có logo), không phải khoảng mở tập → kho: E001 551/1.807 phút = 30%, E002 423/1.240 = 34% (luồng cũ, nhiều chờ người); v4 bớt chờ nên lấy u = 35-45%. Một làn cho 24 × u = 8,4-10,8 giờ làm mỗi ngày. Tập/ngày = L × 24 × u / W.
| Làn L | Tập/ngày (u 35%, W 12 giờ) | Tập/ngày (u 45%, W 9 giờ) |
|---|---|---|
| 2 | 1,4 | 2,4 |
| 3 | 2,1 | 3,6 |
| 4 | 2,8 | 4,8 |
→ **2 tập/ngày cần 3 làn** ở trường hợp xấu.

**RAM theo số làn** (đo hôm nay): phần cố định F = hệ thống + app khác 4,8 + Orca 1,0 + Chrome người dùng 1,3 = 7,1 GB; MrBeast 0,4 GB; mỗi làn lúc đỉnh 0,95 GB (claude 0,4 + agy 0,25 + codex 0,3); một việc nặng 3,5 GB (Remotion 4 luồng + ffmpeg; Whisper ~2,5 GB); chỗ đệm file cho đọc/ghi video ≥ 2 GB.
| Làn | Cần (GB) | M2 16 GB dành riêng | M2 16 GB dùng chung (dự án khác ~3 GB) | 32 GB | 48 GB |
|---|---|---|---|---|---|
| 2 | 7,1 + 0,4 + 1,9 + 3,5 + 2 = 14,9 | được | **không** (17,9) | dư | dư |
| 3 | 15,85 | sát trần, không dư | không | dư | dư |
| 4 | 16,8 | không | không | dư | dư |
| 5 | 17,75 | không | không | dư (~14 GB) | dư, đủ 2 việc nặng song song |

**Kết luận sản lượng**:
- **M2 dùng chung như hôm nay** (dự án khác ~3 GB): 2 làn + render cần 17,9 GB nên chỉ **1 làn** chạy êm khi có render → **khoảng 1 tập/ngày** (1 làn: 0,7-1,2 theo công thức). Chạy được 2 làn khi dừng dự án khác hoặc khi không render, tức là gần trường hợp "dành riêng" dưới đây.
- **M2 dành riêng Raumfahrt, 3 làn, hàng đợi nặng, SSD**: 2,1-3,6 tập/ngày theo tính toán, nhưng RAM đỉnh 15,85/16 GB, **không dư**: một app mở thêm là swap. Có thể chạm 2 tập/ngày, không bảo đảm.
- **Máy 32-48 GB dành riêng + SSD 2 TB**: 4-5 làn, render không phải chờ RAM → **2-2,5 tập/ngày có dư** (giới hạn khi đó là chờ người và hạn mức model).
- **Hạn mức model** (chưa có số hạn mức gói trong repo): 2 tập/ngày ≈ Claude đọc ngữ cảnh 240-440 triệu token + 1,2-1,6 triệu đầu ra; Neon High 60-80 lượt (3-14 phút mỗi lượt); GPT 300-400 bản ghi; vidIQ 20-30 lượt chấm. Đo tuần đầu bằng `status.py metrics`; chạm hạn mức thì giảm làn và báo MrBeast (nằm trong K1).

### 3.3 Token Claude mỗi tập
| | E002 mở tập → giao kho lần 1 (đo) | v4 (ước) |
|---|---|---|
| Lượt Claude | 684 (Opus) | 800-1.100 (Opus ~600-800 + Sonnet ~200-300); nhiều hơn E002 vì v3 thêm danh mục cảnh, bảng phủ theo câu, minh họa, hook |
| Ngữ cảnh trung bình mỗi lượt | ~520 nghìn | 150-200 nghìn (phiên mới mỗi bước bắt đầu ~85 nghìn; đọc đúng mục luật) |
| Token đọc ngữ cảnh | 356 triệu | **120-220 triệu (−40-65%)** |
| Token đầu ra | ~0,6 triệu | 0,6-0,8 triệu |
- Là khoảng ước, **phải đo**: v4 thêm `token_claude` tự động vào `status.py metrics` (đọc nhật ký phiên Claude của worktree tập trong khoảng mở tập → giao kho).

### 3.4 Chất lượng
- Giữ mọi cổng: 4 cổng Neon High, GPT soi hình và bảng phủ, sàn 75/75/70, minh họa, sa bàn trước 2:00, nhịp cảnh, logo, không nhãn AI, không Symbolbild.
- Thêm: người chấm chương/bản cuối nhận đúng tờ luật + chính sách hình (V1); 6 tiêu chí kênh mẫu ở cổng kịch bản và SFX là lỗi (V11); signoff chặn nguồn thumbnail lạc (V5); lối thoát minh họa thay ngoại lệ ở bảng phủ (V10); Opus sửa theo phiếu chấm gốc (V3).
- Chỉ tiêu (đo ở E006-E008): bản cuối lượt 1 ≥ 88, so kênh mẫu ≥ 75, ≥ 50% chương qua lượt đầu, 0 ngoại lệ ở cổng Neon High.

---

## 4. Phần cứng (đề xuất cụ thể)
Giá dưới đây là **giá niêm yết Apple Mỹ lúc ra mắt dòng M4 (2024)**, chỉ để so mức; giá Việt Nam và đời máy đang bán phải kiểm lúc mua.
| Mức | Cấu hình | Vì sao | Giá tham khảo |
|---|---|---|---|
| **Bắt buộc, làm ngay** | **SSD NVMe 2 TB + vỏ USB4/Thunderbolt** (≥ 2.500 MB/s). Chuyển `episodes/*/media`, `build`, `render`, cache Hugging Face, thư viện nhạc sang SSD (biến `RZ_MEDIA` hoặc liên kết thư mục) | Ổ trong còn 27 GB; một tập 4-15 GB; 4-5 tập dở cần 20-75 GB. Render đọc clip ngẫu nhiên nên cần SSD, không dùng HDD | ~200-300 USD |
| **Tối thiểu để chắc 2 tập/ngày** | **Mac mini M4 (10 nhân CPU), 32 GB, 512 GB**, dành riêng Raumfahrt (M2 giữ cho dự án khác) | 5 làn + render + đệm = 17,75 GB (bảng 3.2) | ~1.200 USD |
| **Khuyên** | **Mac mini M4 Pro (12 nhân CPU), 48 GB, 1 TB**, dành riêng Raumfahrt | Đủ 5 làn + 2 việc nặng song song (render + Whisper/nén) khi lên 2,5 tập/ngày; CPU nhiều nhân render nhanh hơn M2 (chưa đo, đo bằng `render.py` trên tập giả trước khi kết luận) | ~2.000 USD |
| Tối ưu trên máy hiện tại (không tốn tiền) | Chỉ 3 làn + MrBeast (khi máy dành riêng; dùng chung thì 1-2 làn); đóng phiên agent rảnh và tiến trình codex dư; hàng đợi nặng (V12); `doctor.py` báo khi RAM trống < 2,5 GB hoặc ổ < 20 GB; Remotion 3 luồng ban ngày, 6 ban đêm; nén nguồn > 1,5 GB (H.264 CRF 18, giữ độ phân giải); dùng chung `.venv`/`node_modules` cho mọi worktree (leatherjacket đang có bản riêng 1,35 GB); xóa media đúng hạn (M1) | Đo hôm nay: swap 3,6 GB khi không render | 0 đồng; dùng chung ~1 tập/ngày; dành riêng (K1) chạm 2 tập/ngày, không dư |

RAM của M2 hàn trên bo, không nâng được. Phương án "giữ M2 + máy dựng thứ hai" cần thêm việc máy (đồng bộ `build/` và chạy render từ xa) nên không khuyên.

---

## 5. Kế hoạch áp
**Phạm vi**: đầy đủ từ **E006**. Tập đang làm (E002-E005) chỉ áp phần từ bước kịch bản tới dựng video, và chỉ cho bước chưa qua. Phần chạm `core/` của tập đang chạy cần `status.py upgrade-core` do **MrBeast quyết** (luật cứng 16). Khi áp, không đụng worker đang dựng: chỉ gửi MrBeast danh sách áp. Đổi phiên (V2) hoặc đổi người chạy (V3) ở tập đang chạy **chỉ ở ranh giới bước**, sau khi bước hiện tại xong và đã ghi bàn giao.

| Tập | Đang ở đâu (đo lại lúc áp, 2026-12-06 ~12:25) | Áp gì (không cần `upgrade-core`) | Cần MrBeast quyết |
|---|---|---|---|
| E002 | đã giao kho; chờ Sếp chọn thumbnail | không áp | — |
| E003 | cổng kịch bản lượt 3 KHÔNG ĐẠT 86 (2 lỗi nặng), `can_sep: true` (quá trần kịch bản), chờ MrBeast; thử tên 5/5 trượt | V2, V3 từ bước tiếp theo (ranh giới bước); V13 (chỉ đọc) | **M3**: `upgrade-core` để nhận V1 (bản sửa một dòng đã lên main riêng), là ngoại lệ có lý do theo luật cứng 16, trước bước chấm chương; V7, V9, khóa nặng tự động MrBeast quyết riêng; **M6**: dùng `heavy.py` của main làm vỏ bọc lệnh nặng |
| E004 | 2 phương án thumbnail đã trình; bảng phủ (máy 23 lượt, GPT 6/6 trượt), kịch bản chưa qua cổng | như E003; V11 **dưới dạng Opus tự kiểm 6 tiêu chí** trước qc-script (không đổi cổng của `core_ver` cũ); V5 **Opus kiểm tay** nguồn ảnh nền thumbnail với `edl.json` ở bước chốt mắt (skill `qc-tap` bước 5) | như E003 |
| E005 | kịch bản nháp; thumbnail 2 phương án đã qua vidIQ; bảng phủ chưa chạy | như E004 | như E003 |
| E006+ | — | tất cả V1-V15, V5b | — |

**Đợt áp 4A** (một nhánh, đẩy lên main sau khi Fable DUYỆT):
1. Tài liệu: `docs/pipeline.md` mục 11 "Luồng v4", sửa X1, X2, X6, X7, X8 trong mục 2, 3, 5, 6; `AGENTS.md` (mục tiêu sản lượng tối thiểu 2 tập/ngày **kèm điều kiện phần cứng K1**, trỏ mục 11, trạng thái); `docs/review-brief.md` mục "Kịch bản" thêm 6 tiêu chí kênh mẫu có nguồn; `docs/error-log.md` #65 (đã ghi cùng V1). `docs/decisions.md` chỉ ghi khi MrBeast duyệt v4.
2. Skill: `san-xuat-tap` (làn, phiên mỗi bước, `doctor.py`, `heavy.py`, phát hành luật; sửa X1, X7, X8), `dung-tap` (Pha 2 Opus theo phiếu gốc, Sonnet vòng chương, chấm song song), `viet-kich-ban` (X3, X4, V11 tự kiểm), `tu-lieu` (X5, nén nguồn), `giong` (Whisper qua hàng đợi), `qc-tap` (song song V8, thumbnail đã làm sớm), `dong-goi` + `tao-thumbnail` (gđ 1b sau bảng phủ, `metadata.md` nháp, thứ tự cổng V6, xoay vòng V5b), `quet-song` (phiếu lô ghi biến thể dự kiến; giữ nhịp lô hiện hành tới khi Sếp quyết K4), `giao-kho` (Sonnet).
3. Máy (`core/`): `gemini_run.py` V1 (đã sửa); `rz.py` khóa ghi theo tập, ghi `status.yaml` nguyên tử, `heavy_slot()`, `machine_state()`, `render_concurrency()`, `v4()`; `heavy.py`, `doctor.py` mới; `coverage.py` chấm có phạm vi (V9); `plan_lint.py` SFX là lỗi từ `v4.from`; `status.py` signoff chặn nguồn thumbnail lạc (từ `v4.from`), `metrics` đếm token Claude; `render.py`, `voice.py`, `contact_sheet.py` lấy khóa nặng; `policy.yaml` mục `phu-khong-tu-lieu-hop-phap` (để MrBeast duyệt khi duyệt v4); `config.yaml` khối `v4` (`from: 6`, ngưỡng RAM/ổ, luồng Remotion, `retired`).
4. Kiểm thử khô: `core/tests/test_v4.py` trên tập giả trong thư mục tạm (không đụng `episodes/` thật, không gọi model): vai Gemini đủ file; khóa ghi (3 tiến trình ghi cùng lúc); hàng đợi nặng (2 tiến trình tranh khóa); bảng phủ có phạm vi (GPT giả); SFX lỗi/cảnh báo theo `from`; signoff chặn nguồn thumbnail lạc; `doctor.py --strict` chạy trọn, 0 chữ luật cũ; luồng Remotion không vào mã băm cảnh. Chạy lại `test_thumb_choice.py`, `test_chapter_carry.py`. Ghi kết quả vào mục 8.
5. Commit + push main. Báo MrBeast: bảng áp cho E003-E005 và các mục M.

---

## 6. Rủi ro
| Rủi ro | Cách giảm |
|---|---|
| Phiên mới mỗi bước làm mất ngữ cảnh (quyết định nhỏ không ghi) | `HANDOFF.md` mẫu cố định + `log.md`; chỉ chuyển ở ranh giới bước; MrBeast kiểm 2 tập đầu |
| Thumbnail sớm dùng ảnh nền của cảnh sau bị bỏ | Signoff chặn (V5); làm lại phương án đó, qua đủ cổng, trình Sếp lại (ước < 1/5 tập; thêm một lượt chờ Sếp) |
| Chấm song song làm hỏng sổ cổng | Khóa ghi (V12); kiểm thử 3 tiến trình; tập trên `core_ver` cũ chấm tuần tự |
| Sonnet làm rơi hoặc nhẹ đi lỗi | `fixlist` chỉ là mục lục trỏ dòng phiếu gốc; Opus sửa theo phiếu gốc; `status.py override` chỉ Opus/MrBeast (giữ) |
| 6 tiêu chí kênh mẫu làm cổng kịch bản trượt nhiều hơn | Chỉ chấm trên chữ, sửa rẻ; trần vẫn 3; đo E006-E008, quá 2 lượt trung bình thì MrBeast quyết hạ thành "nhận xét" |
| `heavy.py` để việc nặng chờ lâu | Ưu tiên tập gần kho; `doctor.py` hiện hàng đợi; render đêm |
| Ước tính tầng C và token chưa có số v3 thật | Không cam kết 2 tập/ngày trước khi đo E003-E005 tầng C và có phần cứng; báo sản lượng thật mỗi tuần |
| Hạn mức gói model khi chạy 3-5 làn | Đo tuần đầu; giảm làn khi chạm; báo MrBeast |

---

## 7. Kiến nghị cần Sếp quyết (không áp)
| # | Kiến nghị | Lý do, số liệu |
|---|---|---|
| **K1** | **Phần cứng và máy riêng**: (1) mua SSD NVMe rời 2 TB (bắt buộc, ~200-300 USD); (2) để chắc 2 tập/ngày: một máy **dành riêng Raumfahrt**, tối thiểu Mac mini M4 32 GB (~1.200 USD), khuyên M4 Pro 48 GB/1 TB (~2.000 USD); M2 giữ cho dự án khác. Nếu chưa mua: cho phép M2 chỉ chạy Raumfahrt (dừng dự án khác trên máy) thì chạm được ~2 tập/ngày nhưng không dư; nếu vẫn dùng chung thì khoảng 1 tập/ngày. (3) Hạn mức gói model đủ cho 2 tập/ngày (mục 3.2) | Mục 3.2, 4: RAM 13,7/16 GB + swap 3,6 GB khi chưa render; 3 làn + render cần 15,85 GB; ổ 27 GB trống |
| **K2** | **Luật xoay vòng biến thể thumbnail (3.4)**: đề xuất xét "2 tập liền nhau" **theo thứ tự đăng** (kiểm ở `dang-tai` khi Sếp chọn tập đăng tiếp); lúc làm chỉ cần 2 phương án khác hướng như 3.5 | Thứ tự làm ≠ thứ tự đăng (kho, Sếp chọn lịch) nên luật hiện hành không bảo đảm điều nó muốn; cách chạy tạm V5b đúng luật nhưng bó hẹp lựa chọn (tập trước trình 2 biến thể thì tập sau chỉ còn 1 biến thể) |
| **K3** | **Thư viện nhạc**: cấp tài khoản Google có kênh YouTube để mở rộng lên 40-60 bài | Đang 9 bài; E002 dùng lại 7 bài của E001; 2 tập/ngày là 14 tập/tuần (`decisions.md` Đang chờ) |
| **K4** | **Nhịp phiếu đề theo lô**: tăng lên ≥ 8 đề mỗi lô (≥ 16 đề/tuần cho 14 tập + dự phòng), 2 ngày cố định mỗi tuần | Nhịp lô hiện hành (Sếp duyệt v2: 5-6 đề, ≥ 7 đề/tuần) cấp 10-12 đề/tuần < 14; duyệt lẻ mỗi tập chờ ~43 phút (E003, E004) |
| **K5** | **Quyền dùng chung cho mọi worktree** (MrBeast giao thêm): hiện `.claude/settings.local.json` (cho phép `status.py resume`, sửa `AGENTS.md`, `docs/`, skill) chỉ có ở thư mục repo chính và bị gitignore, nên worker ở worktree con (`orca/workspaces/8. niche Raumfahrt/*`) bị bộ lọc quyền chặn khi gỡ cờ dù MrBeast đã duyệt. Đề xuất: đưa các quyền này vào `.claude/settings.json` có commit (mọi worktree nhận khi gộp main). Bỏ hai dòng `Write(...)` vì không có tác dụng (Claude Code báo "Use Edit(...) instead"). Em không tự ghi file quyền. Lệnh cho Sếp chạy (một lần, ở máy):<br>`cd "/Users/admin/IDOHART UNIVERSE/projects/youtube/8. niche Raumfahrt"`<br>`git pull`<br>`printf '%s\n' '{' '  "permissions": {' '    "allow": [' '      "Bash(.venv/bin/python core/scripts/status.py resume:*)",' '      "Edit(/AGENTS.md)",' '      "Edit(/docs/**)",' '      "Edit(/.agents/skills/**)"' '    ]' '  }' '}' > .claude/settings.json`<br>`git add .claude/settings.json && git commit -m "Quyền dùng chung cho mọi worktree (K5 luồng v4)" && git push`<br>Sau đó mỗi worktree gộp main là có quyền; lệnh không cần tiền tố `RZ_HUB=...` nhờ V15 | Worker ở worktree con bị chặn khi `status.py resume` (MrBeast báo 2026-12-06); lệnh có tiền tố `RZ_HUB=...` không khớp mẫu `Bash(.venv/bin/python …:*)`; Claude Code cảnh báo hai luật `Write(...)` không khớp (thấy ở mọi lượt `claude -p` trong lần rà soát này) |

**Thuộc quyền MrBeast (để MrBeast quyết khi duyệt v4)**: (M1) xóa ngay media E001 trên máy (14 GB, repo chính) thay cho hạn 2026-12-12; giữ E002 tới khi Sếp chọn thumbnail E002; (M2) phát hành luật 2 đợt/ngày cho thay đổi không do Sếp chốt (V14b); (M3) `upgrade-core` cho E003-E005 trước 4e để nhận V1 (và V7, V9, V10, khóa nặng); (M4) thêm mục `phu-khong-tu-lieu-hop-phap` vào `policy.yaml` (V10); (M5) `rclone` client_id riêng (đang chờ; giao kho 2 tập/ngày phụ thuộc vào nó); (M6) cho E003-E005 dùng `heavy.py` của main làm vỏ bọc lệnh nặng khi chưa `upgrade-core` (khóa chỉ có tác dụng khi mọi làn cùng dùng).

---

## 8. Sửa sau QC và kết quả kiểm thử

### Vòng 1 (Fable 5.2: 0 nặng, 8 vừa, 7 nhẹ; 73/100, PHẢI SỬA) — `research/pipeline-v4-qc-r1.md`
| Mã | Đã sửa |
|---|---|
| V4-01 | Mốc E002 đổi thành mở tập → giao kho lần 1: 684 lượt, 356 triệu; ước v4 800-1.100 lượt, 120-220 triệu (−40-65%), ghi là khoảng, chờ đo (tóm tắt, mục 3.3) |
| V4-02 | Mục 3.2 có phép tính làn (công thức, bảng làn × tập/ngày) và RAM theo số làn; mục 4 có cấu hình cụ thể (32 GB tối thiểu, 48 GB khuyên), giá tham khảo có ghi nguồn giá; bỏ phương án máy dựng thứ hai |
| V4-03 | "Máy riêng" chuyển vào K1; thêm dòng hạn mức model (mục 3.2, K1, rủi ro) |
| V4-04 | V4 giữ nhịp lô hiện hành; số đề mỗi lô chỉ ở K4; viết rõ làn nhanh (mở với `title_pending`, chỉ làm tư liệu + facts) |
| V4-05 | Thêm V5b: cách chạy xoay vòng tạm, đúng 3.4 với mọi lựa chọn của Sếp, không đổi luật |
| V4-06 | V5: signoff **chặn** (từ E006); chữ/số đối chiếu ở chốt mắt (Điều 9 dòng 7); `metadata.md` nháp trước Carbon; lượt trình Sếp lại ghi vào rủi ro |
| V4-07 | V14: làn "Sếp chốt, hiệu lực ngay"; 2 đợt/ngày chỉ cho phần còn lại |
| V4-08 | Mục 5: đổi phiên/người chạy chỉ ở ranh giới bước; `heavy.py` cho tập cũ là M6 |
| V4-09 | Câu hệ quả V1 sửa (chỉ dính 3 lượt chương + bản cuối E002; không giải thích 18/18) |
| V4-10 | V6: Opus tự kiểm đúng checklist Carbon trước vidIQ; hạ mức tiết kiệm, ghi E005 |
| V4-11 | K5 → M1; M1 xóa E001 trước, giữ E002 tới khi Sếp chọn thumbnail |
| V4-12 | AGENTS ghi "mục tiêu tối thiểu 2 tập/ngày, kèm điều kiện phần cứng K1" |
| V4-13 | V3: `fixlist` là mục lục trỏ dòng phiếu gốc; Opus sửa theo phiếu gốc |
| V4-14 | V11: dẫn nguồn từng tiêu chí (`vs-reference-prompt.md:4-6`, phiếu `vs-reference_v2` E002) |
| V4-15 | N6 mới: bảng phủ 25/21 lượt máy, thử tên 5/5 trượt, plan-lint 82/36, ảnh ghép 22/20 |
| V1 | Đã sửa dấu phẩy và ghi sổ lỗi 65 trên nhánh rà soát (commit 6853ca5); đẩy lên main cùng đợt áp |

### Vòng 2 (Fable 5.2: 0 nặng, 2 vừa, 8 nhẹ; **82/100, DUYỆT** có điều kiện) — `research/pipeline-v4-qc-r2.md`
| Mã | Đã sửa |
|---|---|
| V4-16 | Bản sửa V1 lên main riêng ngay sau vòng 2 (commit 09e35ac, gồm cả đề xuất và 2 phiếu QC; không kèm phần máy khác). M3 chỉ còn là `upgrade-core` để nhận V1 |
| V4-17 | Mức M2 dùng chung sửa thành khoảng 1 tập/ngày (1 làn khi có render) ở tóm tắt, mục 3.2, mục 4, K1, `docs/pipeline.md` mục 11, `AGENTS.md` |
| V4-18 | Ghi rõ u đo trên mọi sự kiện có giờ của tập; đồng hồ mỗi tập ghi 14-24 giờ khi chia làn; sản lượng tính theo làn |
| V4-19 | V6 dẫn đúng bảng bước 5 của `tao-thumbnail`, thêm dòng 13 (số trong 60 giây đầu) và 14 (ảnh nền đúng thời điểm); `check_title.py --thumb` vào thứ tự cổng của skill |
| V4-20 | Bỏ tên `title_pending`; skill tả đúng cách đang làm (mở khi mới duyệt chủ đề, chỉ tư liệu + facts tới khi duyệt tiêu đề) |
| V4-21 | Một mốc: `upgrade-core` khi chưa vào 4b; nhận V1 trước chấm chương là ngoại lệ có lý do (luật cứng 16), ghi ở V14 và M3 |
| V4-22 | Bảng áp: E004, E005 Opus kiểm tay nguồn ảnh nền với `edl.json` ở chốt mắt; skill `qc-tap` bước 5 có dòng này |
| V4-23 | V5b: giữ chỗ biến thể trong `research/so-dong-goi.md` ngay khi bắt đầu phiên thumbnail; đổi thì ghi lại trước khi dựng |
| V4-24 | Bảng áp đo lại lúc áp (E003 đang `can_sep` ở cổng kịch bản); `doctor.py` suy bước từ sổ cổng |
| V4-25 | Đếm lại thay đổi (16 gồm V5b và V15); Remotion ban đêm 4 luồng trên máy 16 GB; `pipeline.md` dòng phân vai, 4d, 6d và bảng lệnh đổi sang Opus (Pha 2) và Sonnet (giao kho) |
| V15, K5 | MrBeast giao thêm sau vòng 2 (quyền ở worktree con): V15 tự suy `HUB`, K5 kèm lệnh cho Sếp. **Chưa qua Fable** (Fable kết luận không cần vòng 3; phần này nhỏ, có kiểm thử) |

### Kết quả kiểm thử khô (đợt 4A, 2026-12-06)
- `core/tests/test_v4.py`: **16/16 ĐẠT** (tập giả E906-E908 trong thư mục tạm, không gọi model): vai Gemini đủ file (qc-chapter, qc-final có `review-brief.md` + `visual-policy.md`); 3 tiến trình ghi song song đủ 75 dòng sổ cổng, số lượt liền, `status.yaml` không mất khóa; hàng đợi nặng cho 2 việc chạy lần lượt và trả khóa; bảng phủ có phạm vi (lượt 1 gửi 3 dòng, lượt 2 không gửi dòng nào và SAI cũ vẫn SAI, đổi lời một đoạn chỉ gửi đoạn đó, `--full` gửi cả bảng); SFX là lỗi từ E006; cảnh báo/chặn nguồn thumbnail; `doctor.py --strict` mã thoát 0; số luồng Remotion không vào mã băm cảnh.
- `core/tests/test_thumb_choice.py`: **19/19 ĐẠT** (không đổi so với trước).
- `doctor.py --strict` trên repo: 0 chữ luật cũ, 0 vai Gemini trỏ file không có; bảng làn đọc đúng E001-E005 trên 13 worktree.
- Biên dịch toàn bộ `core/scripts/*.py`; `status.py metrics` chạy trên bản chép E002 (thư mục tạm) và trên E003 (chỉ đọc) có thêm `token_claude` (E003: 226 lượt, 78 triệu token đọc ngữ cảnh tới lúc đo).
- Không chạy: `test_chapter_carry.py` (chạy trên E002 thật ở worktree khác, có thể để lại file khóa trong thư mục tập; không đụng worktree đang làm theo ràng buộc), `test_v3_0a.py` (gọi GPT thật). Hai test này không chạm phần v4 đổi, trừ khóa ghi trong `rz.set_status`/`gate_log` đã có ca riêng ở `test_v4.py`.
