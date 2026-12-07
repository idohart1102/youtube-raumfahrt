# Audit trước E006 (lần 2), 2026-12-07

Nhiệm vụ MrBeast giao (task_c1400d1b3f86): rà để lỗi cũ không quay lại ở E006. Gồm ma trận sổ lỗi, ma trận luật Sếp, luật cũ còn sót, chạy thử trọn luồng v5 trên tập giả, tài nguyên và chấm độc lập.

Trong lúc làm có thêm 3 việc giao giữa chừng:
- 2 lỗi từ bản sửa E005 (sửa sau giao kho; sổ lỗi trùng số giữa nhánh).
- Luật thẻ thông tin Sếp chốt 2026-12-07.

**Chấm độc lập: không qua Fable theo quyết định của Sếp** (MrBeast báo 2026-12-08: bỏ bước Fable 5.2). Kết luận đợt audit không dựa vào điểm Fable. Ba vòng đã chạy trước quyết định (72, 87, 83) chỉ ghi ở mục 8 để tham khảo, cùng các điểm đã sửa và các điểm còn lại.

Gốc so sánh: origin/main `d150fc4`. `research/retro-e001-e005.md` chỉ dùng để đối chiếu.

## Bảng tóm tắt

| Mức | Cả sổ lỗi (90 dòng), trước | Cả sổ lỗi, sau | Lỗi cơ học (77 dòng), trước | Lỗi cơ học, sau |
|---|---|---|---|---|
| **A**: Máy chặn + có test hành vi | 42 | **65** | 41 | **64** |
| **A-**: Máy chặn + test canh mã (dò chữ trong mã, không tái hiện lỗi) | 0 | 10 | 0 | 10 |
| **B**: Máy chặn, chưa test (hoặc test không đúng ca) | 34 | 2 | 33 | 1 |
| **C**: Chỉ là chữ | 12 | 12 | 1 | 1 |
| **D**: Không có | 2 | 1 | 2 | 1 |

Chạy thử E990 (mục 4) tìm thêm **26 lỗi mới, ghi sổ lỗi 90-115**, đều đã xử lý trong đợt này:
- 21 dòng máy chặn + test hành vi (A);
- 2 dòng máy cảnh báo + test (94 bản lược cũ, 103 nhãn bị che), vì luật cho phép không chặn;
- 3 dòng chỉ là chữ (104, 108, 112): tờ luật người soi và lệnh trong skill.

Phân loại dòng sổ lỗi:
- 77 dòng **cơ học** (M): máy kiểm được.
- 6 dòng **phán đoán người chấm** (J).
- 7 dòng **bài học / quy trình** (L).

Mục tiêu "mọi lỗi cơ học lên Máy chặn + có test": 74/77 đã có máy chặn và test, trong đó 64 có test tái hiện lỗi thật. Còn thiếu:
- **10 dòng A-** (2, 4, 7, 14, 20, 21, 23, 36, 46, 51): máy chặn có thật, nhưng test chỉ dò chữ trong mã. Chúng giữ đúng chỗ chặn không bị xóa, nhưng không chứng minh hành vi. Fable 5.2 vòng 1 chỉ ra điểm này; em tách mức A- thay vì gộp vào A.
- **3** (SFX to): `mix_audio` có công thức SFX đã hạ, nhưng test chỉ canh mức nhạc, chưa có ca SFX.
- **61** (đo lường): mở một phần, không chặn tập.
- **67** (quyền worker ở worktree): chờ Sếp quyết K5.

Đợt này thêm:
- **Test**: 33 file test, tất cả ĐẠT. Thêm 3 file: `test_regress_audit.py` 91 ca, `test_regress_audit2.py` 47 ca, `test_infocards.py` 40 ca.
- **Máy chặn mới**:
  - xoay vòng đóng gói (`sigs.pack_rotation`);
  - chữ thumbnail tối đa 6 từ ở `thumb-offer`;
  - từ E006: `speaker_checked`, thẻ chép lời, tên chương vắt điểm cắt là lỗi;
  - O-Ton thiếu phụ đề tiếng Đức là lỗi;
  - `hook.yaml` đúng 8-12 ứng viên từ E006;
  - `doctor` bắt tên script không có file và thư mục tạm rò;
  - `errlog.py` chặn trùng số sổ lỗi giữa nhánh (khóa Gặp ở + Lỗi);
  - sửa sau giao kho không dựng lại cả tập (`render --restore-chunks`, `voice --redo-sentence`);
  - thẻ thông tin (luật mới), gồm ảnh ghép cho GPT vẽ thẻ và thanh.

Cách xếp mức:
- "Máy chặn" nghĩa là script dừng hoặc `plan_lint`/cổng báo lỗi chặn; cảnh báo không tính là chặn.
- "Test hành vi" nghĩa là ca trong `core/tests` dựng lại đúng tình huống lỗi rồi kiểm máy bắt được.
- Bảng chi tiết ở mục 1.

## 1. Ma trận sổ lỗi (dòng 1-89 và 36b; dòng 90-115 mới từ chạy thử E990)

Cột "Loại": M = lỗi cơ học, J = phán đoán người chấm, L = bài học / quy trình. Mức A- = máy chặn, test canh mã. Tên test:
- "regress Lxx" = `core/tests/test_regress_audit.py`;
- "regress2 Lxx" = `test_regress_audit2.py`.

| Số | Loại | Trước | Sau | Chốt chặn | Test hồi quy |
|---|---|---|---|---|---|
| 1 | M | B | A | plan_lint.oton_checks: thiếu speaker_checked là lỗi từ E006 | regress L1 (hành vi) |
| 2 | M | B | A- | prep_assets blackdetect/freezedetect → asset_flags; GPT soi ảnh ghép | regress L2 |
| 3 | M | B | B | mix_audio công thức SFX đã hạ (cấu hình) | — (L3/L4 chỉ canh mức nhạc, chưa có ca SFX) |
| 4 | M | B | A- | mix_audio nhạc -18 dB dưới giọng, chỉ nâng khi giọng nghỉ | regress L3/L4 |
| 5 | M | B | A | contact_sheet.frame_times: khung sát đầu và sát cuối mỗi cảnh | regress2 L5 |
| 6 | M | B | A | plan_lint.card_checks: thẻ chép lời (lỗi từ E006), đè tiếng gốc, ngân sách, khoảng cách | regress2 L6 |
| 7 | M | B | A- | voice --audition + cổng qc-lexicon trước khi tạo giọng cả tập | regress L46 |
| 8 | M | A | A | prep_assets.cropdetect | test_crop_wide |
| 9 | M | B | A | voice.merge_nums | regress L9 |
| 10 | M | B | A | timeline.align_script (chữ gốc, mốc Whisper) | regress L10 |
| 11 | M | A | A | stand_in + coverage/plan_lint (đứng thay không gán ngày) | test_archive_floor, test_labels |
| 12 | M | B | A | plan_lint.card_checks: tên chương vắt qua điểm cắt là lỗi từ E006 (trước: cảnh báo) | regress L12 (hành vi) |
| 13 | M | A | A | bỏ "Foto:", credit_problem | test_v3_0a, regress L29 |
| 14 | M | B | A- | footage.py add bắt buộc --url, giấy phép | regress L14 |
| 15 | J | C | C | brief người soi hình (luật sa bàn không nhãn) | — |
| 16 | M | A | A | images.yaml origin, images_origin | test_image_origin |
| 17 | M | A | A | gate_log in_sha, sigs.current | test_retro_a, regress L17 |
| 18 | M | B | A | status override: NO_OVERRIDE cho cổng Neon High | regress L18 |
| 19 | M | A | A | rz.guard dừng khi can_sep | test_v3_0a, regress L19 |
| 20 | M | B | A- | render: clip trên đĩa cũ hơn cuts.json thì dừng | regress L20 |
| 21 | M | B | A- | voice đòi cổng script; render đòi plan-lint | regress L21 |
| 22 | M | B | A | sigs.chapter_sig chỉ băm lát âm thanh của chương | regress2 L22 |
| 23 | M | B | A- | render.sheet_gate từng cảnh | regress L23 |
| 24 | M | B | A | băm cảnh theo mốc tương đối rel(s, f0) | regress2 L24 (plan_chunks, hành vi) |
| 25 | M | B | A | rz.allowed_by: người không phải người chấm ghi ĐẠT bị bỏ | regress L25 |
| 26 | M | B | A | gemini_run qc-final: parts.json phải khớp final.mp4 | regress L26 |
| 27 | M | B | A | render.concat -use_editlist 0 + adelay | regress2 L27 (concat thật, hành vi) |
| 28 | M | A | A | mốc bám lưới khung (timeline.grid) | test_v4, regress L24/L28 |
| 29 | M | A | A | plan_lint.credit_problem (QUELLEN, Foto:, credit) | test_v3_0a, regress L29 |
| 30 | M | B | A | new_episode.kho_add ghi nhóm độ dài | regress L30 |
| 31 | M | B | A | không script nào dùng drawtext | regress L31 |
| 32 | M | B | A | footage.fetch User-Agent + thử lại 429/5xx + .part | regress L32, audit-429 |
| 33 | M | A | A | cropdetect mọi khung, no_crop/crop tay | test_crop_wide |
| 34 | J | C | C | sổ tay giọng: phiên âm tránh ei/th/aw; nghe thử | — (một phần do audition) |
| 35 | M | A | A | như 33 | test_crop_wide |
| 36 | M | B | A- | mix_audio -t/-fs, không -stream_loop -1 | regress L36 |
| 36b | M | A | A | credit_problem (QUELLEN) | test_v3_0a, regress L29 |
| 37 | J | C | C | lexicon viết tắt; audition | — |
| 38 | J | C | C | candidates.py (từ E006) bắt chọn từ khung thật; người chọn | — (G1) |
| 39 | M | A | A | coverage: câu nêu người/nơi phải có hình đúng | test_v4, test_v5 |
| 40 | M | B | A | voice.backup_before_redo | regress L40 |
| 41 | M | A | A | plan_lint lặp ảnh (dHash) | test_dhash_mask, test_clip_speed |
| 42 | L | C | C | bài học E001 (luật cũ) | — |
| 43 | J | C | C | sổ tay A.8; người chấm vs-reference | — |
| 44 | J | C | C | người chấm đọc nhầm | — |
| 45 | M | A | A | sàn tư liệu theo đoạn 6 phút, ảnh tĩnh lặp | test_floor, test_archive_floor |
| 46 | M | B | A- | voice chặn khi còn tên chưa nghe đạt | regress L46 |
| 47 | M | B | A | card_checks (thẻ/tên chương), pace_checks, checks dHash, prep_assets hai đầu clip | regress2 L47, R-PACE, test_dhash_mask |
| 48 | M | B | A | gpt_review.do_sheet bỏ khóa manifest đã xóa | test_scene_ids ca 4 |
| 49 | M | B | A | contact_sheet.tail_black | regress L49 |
| 50 | M | A | A | shots.py danh mục cảnh nhiều khung | test_v3_0a |
| 51 | M | B | A- | render .sync.mp4 -shortest | regress L51 |
| 52 | M | A | A | rz.gate_state xét mọi lượt | test_retro_a, test_v3_0a |
| 53 | L | C | C | la bàn đề: 5-8 cảnh then chốt có nguồn hình | — (G2) |
| 54 | M | B | A | logo chỉ vào băm tên file, không vào chữ ký chương | regress2 L54 (plan_chunks, hành vi) |
| 55 | M | A | A | gpt_review reuse xác nhận reuse_ok | test_clip_speed, test_v3_0a |
| 56 | M | B | A | contact_sheet vẽ chú thích, thẻ thông tin, thanh chương như bản render | regress L56 (hành vi) |
| 57 | M | A | A | core_ver + guard (luật cứng 16) | test_v3_0a, test_retro_a |
| 58 | M | A | A | coverage --review do GPT chấm | test_v4, test_review_lock |
| 59 | M | B | A | status.override_sep ghi đúng người quyết, chép nguyên kết luận cổng | regress2 L59 |
| 60 | M | A | A | trần vòng, chạm trần chặn | test_retro_a A15 |
| 61 | M | C | C | cost_unit, tts_ledger, metrics (mở một phần) | — |
| 62 | L | C | C | sổ tay B.2 SFX (bài học) | — |
| 63 | M | A | A | carry --mode code | test_chapter_carry |
| 64 | L | C | C | bài học vùng màn hình kết | — |
| 65 | M | A | A | doctor role_misses | test_v4 |
| 66 | M | A | A | doctor retired_hits (v4.retired) | test_v4 |
| 67 | M | D | D | quyền worker ở worktree (chờ K5 Sếp) | — |
| 68 | M | A | A | carry --mode overlay | test_carry_overlay |
| 69 | M | A | A | câu dặn GPT thumb: chữ hook hợp lệ | test_gpt_thumb_rule |
| 70 | M | A | A | contact_sheet vẽ logo | test_contact_sheet_logo |
| 71 | J | B | B | audition thử chữ gốc trước (chặn một phần) | — |
| 72 | M | A | A | contact_sheet --stale bỏ cảnh có ngoại lệ | test_scene_ids |
| 73 | M | A | A | cropdetect khung ≥ 1,7 | test_crop_wide |
| 74 | M | A | A | scene_ids id ổn định | test_scene_ids |
| 75 | M | A | A | như 72 (core) | test_scene_ids |
| 76 | M | A | A | cropdetect | test_crop_wide |
| 77 | M | A | A | rz.active_reviews khóa dọn khi đang chấm | test_review_lock |
| 78 | M | A | A | scene_ids nháp edl | test_scene_id_draft |
| 79 | M | A | A | tiền kiểm ảnh ghép | test_sheet_preflight, test_contact_sheet_logo |
| 80 | M | A | A | images.yaml origin | test_image_origin, test_cutout |
| 81 | J | A | A | candidates.py: chọn từ trang khung thật (E006) | test_v5 |
| 82 | M | A | A | cropdetect | test_crop_wide |
| 83 | M | A | A | frame_check trước qc-chapter | test_frame_check |
| 84 | M | A | A | frame_check ngưỡng đen | test_frame_check |
| 85 | M | A | A | motion_auto theo băm | test_motion_auto |
| 86 | L | C | C | Opus tự rà cả chương trước mỗi lượt chấm (quy trình) | — (đo ở E006) |
| 87 | M | A | A | prune khớp đúng tên | test_prune_exact |
| 88 | M | A | A | facts_xcheck single_source + brief | regress L88, test_v5 |
| 89 | M | D | A | render --restore-chunks, voice --redo-sentence, errlog/ledger_main đánh số lại | regress POST1-10, ERR1-6 |
| 90 | M | — (mới) | A | footage.fetch thử lại 429 | sổ lỗi 48 |
| 91 | M | — (mới) | A | rz.probe | regress |
| 92 | M | — (mới) | A | facts_xcheck in_sha | regress2, test_v5 6b |
| 93 | M | — (mới) | A | facts_nghi ô bỏ | | test_v5 6c |
| 94 | M | — (mới) | A~ (cảnh báo) | rz.vi_stale ở signoff | regress2 |
| 95 | M | — (mới) | A | SIGTERM → SystemExit | regress2 |
| 96 | M | — (mới) | A | rz.past_4b | test_retro_a A4 |
| 97 | M | — (mới) | A | voice.num_word, names.heard | regress2 |
| 98 | M | — (mới) | A | coverage.refresh_lines | regress2 |
| 99 | M | — (mới) | A | undef_names + doctor --strict | test |
| 100 | M | — (mới) | A | shots group, within | test |
| 101 | M | — (mới) | A | khung YAML không {} | test |
| 102 | M | — (mới) | A | plan_lint.layer_unit_checks | test |
| 103 | M | — (mới) | A~ (cảnh báo) | plan_lint.label_under_subject | test |
| 104 | M | — (mới) | C | review-brief Soi hình 14 | — |
| 105 | M | — (mới) | A | contact_sheet.cover | test |
| 106 | M | — (mới) | A | timeline.words_in | regress2 |
| 107 | M | — (mới) | A | gemini_run.stage_media nhánh thumb | regress2 |
| 108 | M | — (mới) | C | skill tao-thumbnail | — |
| 109 | M | — (mới) | A | gen_images.mark_origin | regress2 |
| 110 | M | — (mới) | A | shots.shot_root + checks.look_alike | regress2 |
| 111 | M | — (mới) | A | plan_lint.drawn_text_facts | regress2 |
| 112 | M | — (mới) | C | review-brief Soi hình 15 | — |
| 113 | M | — (mới) | A | render.final_unchanged | regress2 |
| 114 | M | — (mới) | A | sigs.pa_name trong deliver.thumb_plan | test_thumb_vidiq_name, test_thumb_choice |
| 115 | M | — (mới) | A | render_thumb t/trim_bars/crop | regress2 |

## 1b. Ma trận nhóm G1-G17 (nhóm của retro E001-E005, đánh giá lại sau đợt này)

| Nhóm | Loại | Trước | Sau | Chốt chặn | Test / chỗ đo |
|---|---|---|---|---|---|
| G1 Hình sai nghĩa / thời điểm | J (phần máy: M) | B | A (phần máy) | `contact_sheet` 3-4 khung/cảnh hai phía điểm cắt; `coverage.py` theo câu + GPT soi; `frame_check`; `candidates.py`. Chọn đúng nghĩa vẫn do GPT 6.2 sol | regress2 L5, test_frame_check, test_sheet_preflight; tỉ lệ cảnh trượt lượt đầu đo ở E006 |
| G2 Đề thiếu hình đúng nghĩa | L | C | C | `topic-compass` 5-8 cảnh then chốt kèm nguồn hình, `coverage.py` | Không máy hóa được ở bước chọn đề; đo ở E006 (số lượt bảng phủ, sàn) |
| G3 Luật Sếp / core vào giữa tập | M | B | A | `rz.guard` + `core_ver`, `status.py upgrade-core` cần lý do; luật mới ghi "áp từ tập nào" (thẻ thông tin: `infocards.from: 6`) | test_v3_0a, regress L19, test_infocards (cards6) |
| G4 Lỗi công cụ lộ trên tập thật | M | B | A | 33 file test; `doctor --strict`; chạy thử E990 (mục 4) | run_all 33/33 |
| G5 Vòng chấm không hội tụ | M | B | A | `status.py resume` chặn từ lần gỡ thứ 7; `sheet_rounds`; caps chương | test_v4 (unflag) |
| G6 Phát âm tên | J | B | B | `voice --audition`: tên Anh/Mỹ thử chữ gốc trước; qc-lexicon (Neon High nghe) | regress L46; số lượt thử tên đo ở E006 |
| G7 Thumbnail làm lại; vòng sau đăng | M | B | B | `thumb-offer`: 2 phương án, ≤ 6 từ, `--bien1/--bien2` xoay vòng, tên file vidIQ + nghĩa | R-THUMB1-3, ROT0-8. **Hở**: luật v5.5 "sửa sau đăng ≥ 48 giờ, tối đa 2 vòng" chưa có máy (chỉ ở skill `dang-tai`) |
| G8 Dọn xóa nhầm / ghi đè | M | A | A | `prune.py` khớp đúng tên, khóa khi đang chấm; `voice --redo-sentence` sao lưu đoạn cũ | test_prune_exact, test_review_lock, POST |
| G9 Quyền worker bị chặn | M | D | D | `rz.HUB` tự suy; `doctor` báo worktree thiếu nối tắt; `runner_perms` | Chờ K5 (Sếp) |
| G10 Ổ / RAM chặn làn | M | B | B | `heavy.py`; `doctor` báo ổ < 30 GB và thư mục tạm `rz-*` > 1 GB (mới); `restore-chunks` kiểm ổ trống | Không có ca test riêng cho `tmp_leak` |
| G11 Đo lường, sổ đăng | M | C | C | `metrics --save` (một phần) | Sổ lỗi 61 mở |
| G12 Tài liệu lệch nhau | M | B | A | `doctor` `retired_hits` + `script_refs` (mới) | test_v4, regress DOC1-2 |
| G13 Sổ chung tách theo nhánh | M | B | A | `errlog.py check/next` (mới), `ledger_main` tự đánh số lại; `pack_rows` đọc cả origin/main | regress ERR1-6, ROT0-8, test_retro_a A7 |
| G14 Thư viện nhạc mỏng | — | D | D | Cần tài khoản Google có kênh YouTube | Chờ Sếp |
| G15 Chấm lại chương sau ĐẠT | M | B | A | `carry --mode code/overlay`; chữ ký chương theo lát âm thanh | test_carry_overlay, test_chapter_carry, regress2 L22 |
| G16 Vòng kịch bản + bảng phủ | L | C | C | `coverage.py` máy + GPT; chạy thử E990 vấp đúng chỗ này (mục 4) | Đo ở E006 |
| G17 Người chấm dao động | J | C | C | `in_sha` khóa bản; lượt xác nhận toàn chương | Đo ở E006 |

## 2. Ma trận luật Sếp → máy kiểm

| Luật (nguồn) | Máy kiểm | Test | Mức |
|---|---|---|---|
| Logo R 80%, hiện liên tục từ giây đầu tới cuối, góc phải trên, thumbnail không logo (AGENTS luật cứng 15) | `skins.ts` logo 0,80; `logo.plan`; `contact_sheet` vẽ logo; GPT soi | regress R-LOGO1-3, test_contact_sheet_logo | A |
| Không nhãn AI, không Symbolbild, không câu báo AI trong lời (luật cứng 3, 12) | `plan_lint` TYPE_WORD, nhãn `ki`/`symbolbild` lỗi từ E002; `script_check` câu báo AI | test_labels, regress R-AI, R-AI2 | A |
| Tên chương không "Kapitel" / số | `plan_lint.CH_NUM` (trong `card_checks`) | regress R-KAP, regress2 L47 | A |
| Chú thích hình khó hiểu ≤ 10 chữ, góc dưới trái, không trong 8 s đầu, ≤ 3/phút, cách 10 s (card-rules 6.7) | `plan_lint.caption_checks` | test_captions | A |
| Nhịp: cấm cảnh < 1 s; ≤ 3 cảnh < 2 s liền; chuyển cảnh đầu giây 5-8 | `plan_lint.pace_checks` | regress R-PACE1-6 | A |
| Sàn tư liệu thật 75% cả tập và 6 phút đầu, 70% mỗi đoạn sau | `plan_lint` sàn theo đoạn, `coverage` | test_floor, test_archive_floor | A |
| Sa bàn / minh họa có chiều sâu 6-15 s trước 2:00 | `plan_lint.depth_check` | regress R-DEPTH1-3 | A |
| Không chữ nguồn / credit / giấy phép trên hình (luật cứng 14) | `plan_lint.credit_problem` trên mọi chữ (chú thích, thẻ, thẻ thông tin, thanh chương, tiếng gốc, sa bàn) | test_v3_0a, regress L29/R14, test_infocards | A |
| Phụ đề tiếng gốc (O-Ton luôn có phụ đề tiếng Đức; người nói vô danh ghi vai trò + nguồn + năm) | `plan_lint`: ô `sub` rỗng là lỗi (mới); M1b vai trò | regress R-OTON, test_captions | A |
| Mô tả không link; ≥ 3 từ khóa × 3 lần; từ khóa chính trong 150 ký tự đầu | `meta_check.py` | test_meta_desc | A |
| Thumbnail ≤ 6 từ, đúng 2 phương án, tên file có điểm vidIQ + nghĩa tiếng Việt | `status.py thumb-offer` (≤ 6 từ mới), `deliver.py` tên v5.3 | regress R-THUMB1-3, test_thumb_choice, test_thumb_vidiq_name | A |
| Xoay vòng khuôn tiêu đề / biến thể thumbnail (title-thumbnail-rules) | `sigs.pack_rotation` chặn qc-promise, thumb-offer, signoff (mới) | regress ROT0-8 | A |
| Tên file bản cuối = tiêu đề | `deliver.title_of` | regress R-FILE | A |
| Bản dịch tiếng Việt `.md` trong kho (từ 2026-12-07 thêm phần thẻ thông tin) | `deliver.py` chặn khi thiếu; `ban_dich.py` có mục thẻ | test_ban_dich, regress R-DICH, test_infocards | A |
| Luật dọn media (xóa đồ loại đã có bản thay, ghi log trước, không xóa cache đạt / tập khác / nhạc chung) | `prune.py` (khớp đúng tên, khóa khi đang chấm), `deliver.py --purge-due` | test_prune_exact, test_review_lock | A |
| **Thẻ thông tin** (Sếp chốt 2026-12-07, từ E006): 3 loại, ≤ 10 chữ, góc dưới trái, 3-4 s, trần 4 lớp chữ/phút chung chú thích, được trong 8 s đầu nhưng không trên cảnh mở, không thẻ nhân vật khi phụ đề hiện tên, không loại hình/AI/credit, tên/số có trong `facts.md`, mỗi chương có thanh dòng thời gian | `plan_lint.infocard_checks`; bộ dựng `cards6` (`DocCaption`, `ChapterBar`); `gemini_run.infocard_block` cho qc-chapter, qc-final | test_infocards (40 ca) | A |
| "Mã kỹ thuật phải kèm chữ giải thích" (nêu trong việc giao) | **Không tìm thấy luật này** trong AGENTS, hiến pháp, card-rules, title-thumbnail-rules, decisions | — | Chờ Sếp (mục 6) |

## 3. Luật cũ và chỗ mâu thuẫn đã sửa

Chỗ đã sửa:
- **`render.py`** nhắc tới `build_episode.py`, file không có. Đã sửa. `doctor.script_refs` giờ bắt mọi tên `.py` được nhắc mà không có file, trong AGENTS, config, runner_perms, docs, skill, brief và script.
- **`gpt_review.py` hook**: thông báo nói 8-12 ứng viên nhưng code nhận 3-14. Từ E006 là đúng 8-12.
- **`plan_lint`** cảnh báo `speaker_checked`. Từ E006 là lỗi (sổ lỗi 1 từng lọt vì cảnh báo bị bỏ qua).
- **`voice.py --check-only`** đặt lại `step` về 4a dù tập đã đi xa hơn. Đã giữ nguyên `step`.
- **Sổ lỗi**:
  - dòng 71 trỏ tới "dòng 90" không có. Đã trỏ về retro A10.
  - dòng 88 bị trùng số giữa nhánh E005 và main. Đánh lại thành 89 (mục 5b).
- **Luật thẻ thông tin** thay một phần luật cũ:
  - card-rules 6.4 "nhãn thời gian/địa điểm chỉ ở lần đầu" nay chỉ áp E002-E005;
  - 6.7 "không trong 8 s đầu" chỉ còn cho chú thích hình khó hiểu.
  - Đã ghi chú chuyển tiếp ở hai mục đó.
- **`doctor`**:
  - `retired_hits` = 0;
  - `script_refs` = 0;
  - sổ lỗi trùng số = 0;
  - `--strict` sạch.

## 4. Chạy thử trọn luồng v5 (tập giả E990, thư mục tạm)

Tập giả **E990 „Apollo 11: Alarm 1202“** (probe, 95,5 s, 3 chương, 16 cảnh):
- Chạy trong worktree tạm (`scratchpad/rz-dry`, nhánh `tmp/dry-e990`), qua mọi bước tới `deliver.py --dry-run` và `ledger_main` chạy thử. Không đẩy Drive, không push, không ghi gì vào `episodes/` thật.
- Tư liệu NASA phạm vi công cộng, lấy lại link của E003/E005. Ảnh I09 dùng bản của E005, chỉ đọc.
- Người chấm thật (Neon Medium, Neon High, GPT 6.2 sol, vidIQ), không giả lượt chấm. Vai người chạy máy do em (Opus) làm, khai `--runner gemini-4-neon-medium` trong `log.md`.
- Mỗi lần sửa `core/` là một commit có test trên nhánh audit, rồi gộp vào tập thử bằng `status.py upgrade-core --kind chan` (luật cứng 16 chặn đúng khi em thử chép thẳng file).

### 4.1 Chỗ vấp đã sửa (sổ lỗi 90-115)

| Sổ lỗi | Bước | Vấp | Sửa (commit) | Test |
|---|---|---|---|---|
| 90 | tu-lieu | Wikimedia 429 khi tải liền nhiều file; file dở để lại rác | thử lại có giãn cách, ghi `.part` (6ef6fb4) | sổ lỗi 48 |
| 91 | mở tập | Tập 1 phút bị luật 15-30 phút chặn | `rz.probe` chỉ nới luật đo theo độ dài (6ef6fb4) | regress |
| 92 | facts | GPT xong trước Neon, gộp phiếu Neon của bản facts cũ | chỉ gộp phiếu đúng `in_sha` (3e5cb94) | regress2, test_v5 6b |
| 93 | facts | `facts_nghi.md` lệch cột | ô bỏ `\|` (694b7a6) | test_v5 6c |
| 94 | kịch bản | `script.vi.md` tóm bản cũ, ghi sai vị trí Garman | `rz.vi_stale`: cảnh báo ở signoff (luật: bản lược không chặn) (a6360af) | regress2; signoff E990 báo đúng |
| 95 | mọi cổng | kill `gemini_run` để lại `agy`/`codex` mồ côi | SIGTERM → SystemExit (4c629d5) | regress2 có đối chứng |
| 96 | nâng core | `upgrade-core --kind cai-tien` bị từ chối từ bước 2 | `rz.past_4b` xét cảnh thật (155d3fc) | test_retro_a A4 |
| 97 | giọng | so giọng chặn nhầm số viết bằng chữ và tên đã nghe đạt | `voice.num_word`, `names.heard()` (bc0bc62) | regress2 |
| 98 | coverage | cột lời `coverage.md` không theo kịch bản mới | `coverage.refresh_lines` (00a06dd) | regress2 |
| 99 | plan_lint | `plan_lint` chết trên tập thật (NameError) | sửa; `undef_names.py` + `doctor --strict` (c4bbc78) | test |
| 100 | danh mục cảnh | mép mảnh ~8 s bị coi là điểm cắt thật | `group`, `within` nối mảnh (3cd756c) | test |
| 101 | tu-lieu | khung YAML kết bằng `{}`, thêm mục là hỏng | bỏ `{}` (1e9ac47) | test |
| 102 | minh họa | lớp PNG ghi pixel thay phân số: khung xám | `layer_unit_checks` (feb914a) | test |
| 103 | minh họa | nhãn SVG bị lớp chủ thể che | `label_under_subject` cảnh báo (d394e92) | test |
| 104 | ảnh ghép | GPT tưởng thanh chương là nhãn sót | review-brief Soi hình 14 (7c9bf6e) | — (chữ) |
| 105 | ảnh ghép | ảnh tĩnh dán contain có dải đen, GPT báo lỗi không có thật | `contact_sheet.cover` (850bb53) | test |
| 106 | ảnh ghép | mốc từ làm tròn ms: chữ „Steve“ của cảnh sau lọt vào lời s014, GPT đòi ảnh Bales | `timeline.words_in` dung sai (94af315) | regress2 |
| 107 | thumbnail | người chấm thumbnail không nhận ảnh (vòng chép nằm nhầm nhánh `lexicon` từ bộ máy bản 5) | nhánh `thumb`; test mọi loại media có nhánh (54c7585) | regress2 |
| 108 | thumbnail | lệnh `check_title.py` trong skill thiếu đường dẫn và `--anchor` | sửa skill (54c7585) | — (chữ) |
| 109 | ảnh AI | `gen_images` không khai `origin`/`tool`, `meta_check` cảnh báo | `mark_origin` (25cc75d) | regress2 |
| 110 | chương | hai mảnh của cùng một cú máy đứng yên (s018/s011) cắt cách 11 s, máy và GPT đều lọt, Neon High bắt | `shot_root` + `look_alike` (trung vị dHash ≤ 32) (f9aeebc, 201b022) | regress2; trên E990 bắt đúng s018/s011, không báo nhầm phim hạ cánh F03 (≥ 53) |
| 111 | chương | số „1201“ vẽ trên minh họa không có trong facts.md | `drawn_text_facts`, chặn từ E006 (f9aeebc) | regress2 |
| 112 | chương | ảnh DSKY khoang chỉ huy dưới thẻ „Eagle · Programmalarm 1202“; GPT cho ĐẠT, Neon High bắt | review-brief Soi hình 15 „đúng tàu, đúng khoang“ | — (chữ, không máy hóa được) |
| 113 | sửa sau giao kho | `--restore-chunks` rồi `--final` ra file khác vài byte, cổng final mất ĐẠT oan | `render.final_unchanged` (9667528) | regress2; trên E990: khôi phục 16/16, giữ bản cuối, final vẫn ĐẠT |
| 114 | giao kho | phương án 1 lên kho tên `PA2c-…`, phương án 2 tên `PA1d-…` | số PA theo thứ tự trình (b97f2e0, 525f716) | test_thumb_vidiq_name, test_thumb_choice |
| 115 | thumbnail | `render_thumb` không cắt/zoom, không lấy khung video: file trung gian ngoài `nhap.yaml` | `t`, `trim_bars`, `crop` (a8998a9) | regress2 |

### 4.2 Kết quả các cổng trên E990 (người chấm thật)

| Cổng | Các lượt | Ghi chú |
|---|---|---|
| Lời hứa (Neon Medium) | KĐ 58 → Đ 90 → Đ 92 | |
| Dữ kiện (Neon Medium + GPT) | 72 → 85 → 65 → 92 → 82 → **95** | Lượt 3 bắt đúng 2 lỗi em cài khi sửa (tên huân chương F09, URL không tồn tại). GPT bắt thêm mốc ALSJ 2026 khác bản 2018. |
| Bảng phủ theo câu | máy KĐ 3 lượt → Đ; GPT KĐ → Đ → Đ → KĐ → KĐ, rồi ngoại lệ Opus | Xem 4.3 (D10). |
| Kịch bản (Neon High) | KĐ 68 → Đ 79 → Đ 77 | 4 lỗi nặng lượt 1: câu hỏi chương 1, vai GUIDO, cơ chế câu kết, mốc „sieben Minuten“. |
| Giọng | máy 98,6 KĐ → 100; Neon High **98** lượt 1; từ điển 100 | |
| Ảnh ghép (GPT) | 7 lượt chạy; 2 cảnh chạm trần 2 lượt; `can_sep` bật ở s012 và được gỡ đúng thủ tục | s014 trượt vì lỗi 106 (máy), không phải lỗi hình. |
| Ảnh AI | ai01 ĐẠT sau 1 lần làm lại; ai02 trượt 3 lần → thay bằng ảnh thật cắt nền I14 theo thứ tự luật sa bàn | |
| Chương (Neon High) | ch01 **94**, ch03 **98** lượt 1; ch02 KĐ 73 → Đ 89 (phạm vi) → Đ 90 (toàn chương) | ch02 bắt 106, 110, 111, 112. |
| Bản cuối (Neon High) | **ĐẠT 92 lượt 1** | |
| Gói đăng / metadata | `meta_check` KĐ 2 lần (thiếu tag, thiếu lần từ khóa) → Đ; qc-package **92** lượt 1 | |
| Thumbnail | vidIQ: 69, 56 → 87, 85 → 28, 81, 48; GPT Đ 2 lượt; người chấm thumbnail KĐ 72 → KĐ 68 → ngoại lệ Opus | Xem 4.3 và mục 6 điểm 7. |
| Thẻ thông tin (trên dữ liệu thật) | `plan_lint` bắt: thẻ tràn cảnh, thẻ đè tên chương, tên không có trong facts, thẻ nhân vật thiếu tuổi (cảnh báo). Bản render: thẻ, thanh chương, logo R không chồng nhau | Neon High chương 2 góp ý: thẻ tàu lặp thông tin đã biết; thanh „Houston → Mission Control“ hai đầu cùng một nơi. Đã đổi thành „Alarm 1202 → Go“. |
| Giao kho (chạy thử) | `deliver.py --dry-run` chặn đúng 2 lần: bản dịch cũ hơn bản sửa ch02; thiếu số đo tập. Sau đó ĐẠT, 9 file đúng tên | |

### 4.3 Ghi lại, chưa sửa (nhỏ hoặc cần quyết)

- **D9 nhiễu dò cảnh**: F05 0:00-5:00 ra 106 cảnh, nhiều mảnh 0,03-0,1 s ở đoạn lia nhanh. Trước em ghi là nhiễu nhỏ, nhưng nó làm kiểm lặp góc máy lọt (sổ lỗi 110). Đã chặn bằng `shot_root` + `look_alike`; bản thân bộ dò chưa gộp mảnh quá ngắn.
- **D10 bảng phủ tính theo đoạn, luật lại tính theo câu**: GPT so một chân dung với cả 7 câu của đoạn. Mỗi dòng bảng phủ chỉ có một loại hình, không trộn tư liệu và minh họa được. Trên E990 phải ghi ngoại lệ Opus. Cần thiết kế lại bảng phủ theo câu; đo lại ở E006.
- **Mô tả danh mục sai ở khung tối** (F03 802): mô tả máy sinh cho khung tối không đúng nội dung.
- **`prune` ghi `deleted:` vào `images.yaml`** làm mất ĐẠT của `plan_lint` (chạy lại rẻ, không sai kết quả).
- **Người chấm dao động** (G17): GPT cho s008 ĐẠT lượt 1, trượt lượt 2 trên cùng bản; GPT cũng bỏ lọt ảnh sai tàu (112).
- **`--redo-sentence`** phải qua lại cổng kịch bản và GPT soi lại bảng phủ (tốn lượt); độ dài lệch 12 ms (trong dung sai).
- **`status.py show`** ghi „thẻ 0“ vì chưa đếm thẻ thông tin; chỉ là số hiển thị.
- **Thumbnail**: vidIQ chấm cao bản có mặt người (81-87) và thấp bản vật/dữ liệu (28-69); người chấm thumbnail lại đòi phương án 2 khác hướng rõ. Cả hai luật cùng đúng mà khó thỏa cùng lúc với tư liệu Apollo. Em ghi ngoại lệ Opus trên tập giả để chạy tiếp; trình Sếp ở mục 6 điểm 7.
- **Tiền E990**: khoảng 40 credit vidIQ, 27 lượt Gemini, 21 lượt GPT, 5 ảnh 9router, 1.175 ký tự TTS.

## 5. Tài nguyên

- **Ổ**: lúc bắt đầu còn 16 GB trống. Sau khi dọn thư mục tạm rò `rz-*` (~4 GB) và log thì còn 25 GB, vẫn dưới ngưỡng cảnh báo 30 GB của `doctor`.
  - `restore-chunks` cần thêm khoảng dung lượng `final.mp4` + 2 GB.
  - Giữ bản chương đã render sau giao kho tốn khoảng 1-2 GB mỗi tập. Em không chọn cách này; cách đã làm (mục 5a) tách lại từ `final.mp4` nên không tốn ổ thường trực.
- **RAM**: còn khoảng 5,9 GB; swap 2,7/4 GB; 20-24 tiến trình codex chạy cùng lúc. Một lượt GPT soi bảng phủ mất 10+ phút.
- **Hàng đợi việc nặng** (`heavy.py`): không kẹt.
- **vidIQ**: lúc bắt đầu 204 credit, chỉ phần mua thêm; chạy thử E990 dùng khoảng 40 (8 lần chấm thumbnail). Còn khoảng 164. Phần cấp lại là 0 tới 2026-12-19, nên nhánh A (khoảng 30-60 credit mỗi tập) chỉ đủ 3-5 tập: **báo MrBeast nạp thêm** trước khi chạy 2 tập/ngày.
- **Gemini**: `agy` và `codex` đều trả lời. Không có lệnh xem hạn mức Gemini, nên hết hạn mức chỉ biết khi gọi lỗi (đã có đường lui Sonnet theo v5).
- **`runner_perms`**: mọi lệnh v5 người chạy máy cần đều có. Thêm `errlog.py` vào quyền đọc. `ledger_main.py` cố ý không có vì người commit chạy.
- **Wikimedia**: trả HTTP 429 và chặn IP khi tải nhiều. `footage.py fetch` đã thử lại kèm thời gian chờ (`6ef6fb4`).

### 5a. Sửa sau giao kho (lỗi E005 thứ nhất, MrBeast giao thêm)

Vấn đề: `deliver.py` đã xóa cache cảnh lúc giao kho, nên muốn sửa một câu của E005 thì phải ghép tay bản cuối từ bản cũ cộng chương dựng mới.

Cách làm, không tốn ổ thường trực:
- **`render --final`** ghi `render/final_chunks.json` (khung đầu/cuối từng cảnh, băm `final.mp4`).
- **`render.py --restore-chunks`**:
  - tải `final.mp4` từ kho nếu máy không còn;
  - kiểm băm và ổ trống;
  - tách lại đúng các cảnh cache bằng bộ tách `segment` của ffmpeg, theo số khung, không cắt theo giây (cắt theo giây làm mất khung đầu);
  - đếm khung từng đoạn rồi trả về tên cache.
  - Tập cũ chưa có tệp khung (E005) thì dùng `--assume-unchanged`.
- **Thử trên bản sao E005 thật**: 219/221 cảnh khôi phục trong 12,5 s. Hai cảnh bỏ qua đúng dự kiến: cảnh em cố ý đổi và cảnh cuối (`final.mp4` thiếu 2 khung).
  - Sau đó chỉ dựng lại cảnh đổi và ghép bản cuối từ cache, không dựng lại cả tập.
- **`voice.py --redo-sentence`**: lệnh chuẩn tạo lại giọng đúng một câu.
  - Đoạn chỉ được khác đúng một câu.
  - Chỉ gọi TTS câu mới, cắt lặng, rồi ghép vào khe của câu cũ, giữ nguyên độ dài đoạn (lệch ≤ 0,06 s, tăng tốc tối đa 6%, không vừa thì dừng).
  - Đoạn cũ được sao lưu; mốc từng từ chạy lại; có ghi sổ TTS và `log.md`.
- **Skill `dang-tai`** có mục "Sửa sau giao kho" 5 bước.
- **Test**: regress POST1-10.

### 5b. Sổ lỗi trùng số giữa nhánh (lỗi E005 thứ hai)

- **Đánh lại số**: dòng "cache sau giao kho" của nhánh E005 (32cccf1) đánh lại thành **89** trên main. Dòng 88 của main (luật bản nguồn) giữ nguyên.
- **`core/scripts/errlog.py`**:
  - `next` cho số trống tính trên main, mọi nhánh `ep/*` và mọi worktree;
  - `check` thoát 1 khi một số được dùng cho hai lỗi khác nhau. Khóa nhận diện dòng là cột "Gặp ở", vì các cột trạng thái thay đổi theo thời gian.
- **`ledger_main.py`** tự đánh số lại dòng trùng của nhánh tập khi đưa lên main và ghi việc đánh số vào commit.
- **`doctor --strict`** chặn khi có trùng số.
- Khi nhánh E005 chạy `ledger_main`, dòng 88 cũ của nó sẽ bị bỏ qua vì lỗi đó đã có ở số 89.
- **Test**: regress ERR1-6, test_retro_a A7.
- **Hiện tại**: không trùng số trên 29 nơi; số trống tiếp theo là 116 (sau khi ghi 26 dòng của chạy thử E990).

## 6. Cần Sếp quyết (MrBeast trình)

1. **"Mã kỹ thuật phải kèm chữ giải thích"**: việc giao nêu luật này nhưng em không tìm thấy trong luật đã chốt (AGENTS, hiến pháp, card-rules, title-thumbnail-rules, decisions).
   - Nếu Sếp muốn có, cần nói rõ áp cho đâu: lời đọc ("Alarm 1202" phải kèm câu giải thích), chữ trên hình hay tiêu đề.
   - Máy kiểm được dạng "mã số/chữ-số trong lời hoặc thẻ phải có câu giải thích trong khoảng N giây".
2. **K5, quyền worker ở worktree** (sổ lỗi 67): còn chờ Sếp chạy lệnh đưa quyền dùng chung vào `.claude/settings.json`.
3. **Luật thẻ thông tin, các chỗ máy đang hiểu một cách**. Cập nhật 2026-12-08: MrBeast chốt giữ b, c, d, e, f như máy đang làm. Riêng a đang chờ Sếp; trong lúc chờ, máy giữ cách hiện tại.
   - a) "Thẻ trong hook không che hình ấn tượng nhất": máy cấm thẻ trên **cảnh mở** (hạng 1 `hook.yaml`). Thẻ trong 8 s đầu phải ở cảnh sau lần chuyển cảnh đầu (giây 5-8).
   - b) "Mỗi chương có thanh dòng thời gian": máy bắt buộc từ **chương 1**. Chương 0 (mở đầu, hook) không có thanh; khai thanh cho chương 0 là lỗi để không bị bỏ im lặng.
   - c) Trần 4 lớp chữ/phút tính chung thẻ + chú thích. Chú thích riêng vẫn giữ trần cũ 3/phút. Thẻ thông tin không tính vào ngân sách thẻ lớn (card-rules 2-4).
   - d) Thẻ nhân vật thiếu tuổi lúc đó: máy chỉ **cảnh báo**, không chặn, vì có người không rõ tuổi.
   - e) "Qua cổng kiểm sự thật": máy chặn khi số hay tên trên thẻ/thanh không có trong `facts.md`. Đúng nghĩa thì người chấm qc-chapter/qc-final soi. Cổng facts (Neon High) chạy trước kế hoạch cảnh nên không chấm thẻ trực tiếp.
   - f) Một cảnh không mang cả chú thích và thẻ (cùng góc dưới trái).
4. **Sửa thumbnail sau đăng ≥ 48 giờ, tối đa 2 vòng** (v5.5, MrBeast chốt): chưa có máy chặn vì việc đổi thumbnail làm trên YouTube Studio. Muốn máy chặn thì cần một lệnh ghi lần đổi (ví dụ `deliver.py thumb-swap`); MrBeast quyết có làm không.
5. **Hai luật siết thêm từ E006, MrBeast xác nhận** (em làm trong quyền "không hạ ngưỡng", chỉ nâng cảnh báo thành lỗi):
   - Thẻ lớn chép lại lời đang đọc. AGENTS luật cứng 4 đã cấm; trước đây máy chỉ cảnh báo.
   - Tên chương vắt qua điểm cắt (sổ lỗi 12; trước là cảnh báo).
   - E001-E005 giữ cảnh báo.
6. **Thứ tự xoay vòng đóng gói**: máy xếp theo mã tập, còn luật ghi "thứ tự chốt tiêu đề".
   - Khi gối đầu nhiều tập, hai thứ tự này có thể lệch.
   - Muốn theo ngày chốt thì sổ đóng gói cần cột ngày chốt; MrBeast quyết.

7. **Thumbnail: điểm vidIQ ≥ 80 cho cả 2 phương án và „phương án 2 khác hướng rõ“ khó thỏa cùng lúc** (chạy thử E990):
   - vidIQ chấm cao bản có mặt người hoặc nhóm người (81-87), chấm thấp bản vật/dữ liệu từ tư liệu Apollo (DSKY, máy tính, màn hình quỹ đạo: 28-69).
   - Người chấm thumbnail đòi phương án 2 khác hướng rõ với phương án 1; hai bản người ở Houston bị coi là cùng hướng.
   - Kết quả: sau 7 bản nháp vẫn không có cặp qua cả hai luật; em ghi ngoại lệ Opus trên tập giả. Ở E006, bước này có thể đốt credit vidIQ và lượt chấm rồi dừng ở `can_sep`.
   - Cần Sếp/MrBeast chọn: (a) giữ nguyên, chấp nhận dừng chờ quyết; (b) phương án 2 chỉ cần ≥ 70 vidIQ nếu khác hướng rõ; (c) „khác hướng“ được tính theo cảm xúc/bố cục dù cùng chủ thể người. Em không tự đổi luật (title-thumbnail-rules thuộc luật cứng 10).

### Kết quả (MrBeast quyết 2026-12-08, đã làm; ghi `docs/decisions.md`)
- Mục 1: luật có thật (Sếp chốt 2026-12-07), áp cho tiêu đề và chữ thumbnail. Đã ghi `title-thumbnail-rules` v5.6 (2.1 điểm 6b, 3.1 điểm 3b). Máy `sigs.bare_codes` kiểm ở `meta_check`, `thumb-offer` và `check_title.py`, chặn từ E006.
- Mục 4: không làm máy chặn sửa thumbnail sau đăng; người sửa ghi tay vào `log.md` (ngày đổi, vòng thứ mấy).
- Mục 5: hai luật siết từ E006 được xác nhận; E001-E005 giữ cảnh báo.
- Mục 6: sổ đóng gói có thêm cột "Ngày chốt tiêu đề", E001-E005 đã điền. `sigs.pack_order` xếp theo cột này; thiếu ngày thì so theo mã tập và cảnh báo.
- Mục 3 (luật thẻ thông tin: đã chốt b-f, còn a) và mục 7 (thumbnail): MrBeast đang trình Sếp, chưa đổi gì.
- Phần còn lại ở mục 8 đã làm:
  - lối khai `num_ok` và chuẩn hóa dấu nghìn, mốc giờ cho số vẽ trên minh họa;
  - `mix_audio` dọn ffmpeg con khi bị kill;
  - ngưỡng `look_alike` đưa ra `config.yaml v3.same_shot_dhash`.
  - Cảnh tối không băm được: để E006 đo.

## 7. Chỉ đo được ở E006

- **Tỉ lệ cảnh trượt lượt soi đầu và chương trượt lượt đầu (G1)**. Trước: 26-87% cảnh, 36/46 chương.
- **Số lượt bảng phủ + kịch bản tới ĐẠT (G16)**. Ở E990, bảng phủ lượt 1 trượt 3 SAI vì gán ảnh sai thời điểm/người, đúng kiểu lỗi E003-E005.
- **Thẻ thông tin trên tập thật**:
  - có đọc được ở 480p không;
  - thanh dòng thời gian có gây rối không;
  - người chấm có báo nhầm thẻ trong 8 s đầu là lỗi không (brief đã ghi rõ là hợp lệ).
- **Số lượt thử tên (G6)** và độ dao động người chấm trên cùng bản (G17).
- **Thời gian thật mỗi bước theo v5** (Neon Medium điều phối, Codex/Sonnet chạy máy) và mức tải RAM khi chạy 2 tập song song.
- **`render --restore-chunks` trên tập dài có `final_chunks.json`**: đã chạy trên E990 (16/16 cảnh, bản cuối giữ nguyên, cổng final còn ĐẠT) và trên bản sao E005 (219/221, `--assume-unchanged`). Tập 20+ phút có `final_chunks.json` từ đầu thì chưa có.

## 8. Chấm độc lập (Fable 5.2): đã bỏ theo quyết định của Sếp, ghi để tham khảo

Fable 5.2 chấm độc lập: nhận mã nguồn, sổ lỗi và báo cáo, không nhận kết luận của em.

**Vòng 1: 72/100, SỬA.** Các điểm chính và cách xử lý:
- **Chặn:** khóa sổ lỗi chỉ theo cột "Gặp ở", nên hai lỗi khác nhau cùng "Gặp ở" bị `ledger_main` gộp mất một. Đã sửa: khóa = "Gặp ở" + "Lỗi" (`errlog.SEP`), có test ERR7-9.
- `final_chunks.json` nằm trong `render/`, nên bị dọn media 12 giờ cuốn đi. Đã chuyển vào `qa/`, ghi kèm `core_ver`. `--assume-unchanged` bị từ chối khi có upgrade-core sau lượt chấm final (POST4b).
- `voice.sentences` cắt câu sau ngày ("20. Juli") và sau viết tắt. Đã sửa, có test POST11-12.
- Ảnh ghép cho GPT soi không vẽ thẻ thông tin và thanh chương. Đã sửa: test L56 đo điểm ảnh.
- `plan_lint` không báo thẻ hoặc thanh đã khai mà không vẽ (tập trước E006, chương không vẽ). Đã thêm `infocard_decl_checks`.
- Nhiều test chỉ dò chữ trong mã. Đã đổi sang test hành vi cho L1, L12, L24, L27, L54 và tiếng gốc.
- Card-rules mục 7 có chỗ em tự hiểu. Đã đánh dấu "(cách hiểu tạm)" và đưa vào mục 6.3 cho Sếp.
- Còn lại, nhỏ: điểm tách cảnh khi phục hồi lấy theo kế hoạch hiện tại. Đã ghi chú trong `pipeline.md`.

**Vòng 2: 87/100, DUYỆT.** Các điểm nhỏ còn lại, đã làm hết trừ 2 điểm:
- L27 đo hành vi: mốc hình so với khoảng lặng đầu, dung sai mồi AAC 25 ms.
- Viết tắt không phân biệt hoa thường; không cắt câu sau "die 3.".
- Chữ `qa/final_chunks.json` ở docstring, sổ lỗi 89 và skill `dang-tai`.
- Đầu sổ lỗi ghi rõ không sửa cột "Gặp ở"/"Lỗi" sau khi ghi.
- `upgrade_core.jsonl` đọc bằng json.
- Thanh chương được tính vào mã băm ảnh ghép.
- Chưa làm, nhỏ: phục hồi bản cuối vẫn lấy điểm tách theo kế hoạch hiện tại.
- Đưa Sếp/MrBeast quyết: luật "thẻ chép lời" chặt từ E006 có thể báo nhầm (mục 6.5).

**Vòng 3: 83/100, DUYỆT, không có lỗi chặn.** Vòng này chạy xong trước khi có quyết định của Sếp. Em đã sửa 6 điểm "nên sửa", mỗi điểm có test hành vi:
- `voice.heard_phrases`: tên đã thử đạt khớp nguyên cụm, chỉ tên riêng còn hiệu lực (`names.is_heard`). Trước đó tách thành từng từ nên „ein → kein“ được tính là khớp.
- `voice.num_form`: số thứ tự đọc thành số đếm („dritte“ ↔ „drei“) và sai đuôi biến cách vẫn tính khớp, nhưng vào danh sách nghi nhẹ.
- `timeline.words_in`: dung sai đổi thành nửa khung, vì mốc cảnh làm tròn lên tới 16,7 ms. Hệ quả: tập nhận core này qua `upgrade-core` có thể mất duyệt ảnh ghép ở các cặp cảnh có chữ đổi chỗ. Băm render không đổi.
- `render`:
  - đoạn cảnh của bản cuối bị render lại thì manifest bị đánh dấu `stale`, và `--final` ghép lại;
  - nhánh giữ bản cuối tạo lại 3 đoạn 480p khi `qa/review` đã bị dọn, nên chấm lại qc-final không rơi vào vòng cụt.
- `sigs.pa_name`: chỉ bỏ tiền tố `PA<số>` / `P<số>`. Trước đó tên như `panorama-`, `papier-`, `PAL-` bị nuốt mất phần đầu.
- Sổ kho (`deliver.kho_note`), `thumb-chon.md` và ảnh ghép `thumb-chon.jpg` in tên PA giống trên kho.

Còn lại, chưa làm vì không thêm hạng mục mới:
- `plan_lint` 3c (bắt cảnh trùng):
  - cảnh tối không có băm thì không bắt được;
  - ngưỡng 32 viết cứng trong mã, chưa đưa vào `config.yaml`;
  - danh mục cũ không có `group` có thể nối nhầm hai cảnh gốc có mảnh cùng độ dài;
  - thiếu test ca dương cho đường `group`.
- `drawn_text_facts` chặn nhầm `1:1`, `T-10`, `50 %` và `400.000` khi facts viết `400 000`. Cần lối khai có lý do (`num_ok`) hoặc chuẩn hóa dấu nghìn trước khi minh họa E006 vấp.
- `coverage.refresh_lines` chỉ in ra đoạn đổi chữ, không buộc xét lại.
- `layer_unit_checks` chặn mọi tập v3 khi `upgrade-core`.
- `mix_audio` dùng `Popen` nên tiến trình con không được dọn khi kill.
- Lỗi có sẵn từ trước: `render.py --force` không render lại đoạn đã có file.
- Vài test còn dò chữ trong mã.

**Sếp quyết bỏ bước Fable chấm độc lập (MrBeast báo 2026-12-08).** Không chạy thêm vòng nào. Kết luận đợt audit không dựa vào điểm Fable; ba vòng đã chạy chỉ ghi lại để tham khảo.
