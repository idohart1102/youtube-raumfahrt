---
name: san-xuat-tap
description: Điều phối sản xuất một tập Raumzeugen từ khi Sếp duyệt đề (qua MrBeast) tới khi vào kho trên Drive, theo bộ máy bản 4 (docs/pipeline.md). Dùng khi bắt đầu tập mới, khi hỏi "tập E00x đang ở đâu", khi chạy tiếp một tập, hoặc khi gối đầu nhiều tập để đạt khoảng 1 tập/ngày. Gọi các skill con theo bước.
---

# Điều phối một tập (Opus 5.5 giữ vai điều phối)
**Người điều phối là MrBeast** (bot quản lý studio trong Orca, Sếp giao 2026-12-05). Agent dừng ở cổng nào thì báo MrBeast. Chỉ **chủ đề** và **tiêu đề** chờ Sếp duyệt, qua MrBeast; **thumbnail Sếp chọn** 1 trong 2 phương án trên item của tập (luật v5.0 mục 3.5, Sếp chốt 2026-12-06; không chặn tập, chỉ chặn phần thumbnail vào kho). Mọi việc khác (kênh đích, `can_sep`, sửa luật, commit, push) MrBeast quyết. Chi tiêu không giới hạn. Đăng vẫn do Sếp.
Luật: hiến pháp `docs/channel-dna.md` → luật chuyên đề → sổ tay `docs/craft-playbook.md` → `docs/pipeline.md`. Lệnh chạy bằng `.venv/bin/python core/scripts/<script>.py`.

## Luồng v3 (từ E003; `docs/pipeline.md` mục 10, `research/pipeline-v3-proposal.md`)
- **Một tập một nhánh** `ep/E00x-slug` tạo từ origin/main; `new_episode.py` ghi `core_ver` và từ chối khi `core/` có thay đổi chưa commit. Không gộp main vào nhánh tập giữa chừng; cần thì MrBeast duyệt `status.py upgrade-core <mã> --reason "MrBeast quyết ..."`. Từ điển phát âm là dữ liệu dùng chung, sửa giữa tập được.
- **Cổng chặn sớm**: B3 lập `hook.yaml` (8-12 ứng viên hình mở) → `gpt_review.py hook`; B4 `coverage.py` theo câu (câu nêu nơi/người/sự việc cụ thể không dùng hình đứng thay; gán minh họa 4 cách; sàn tư liệu dự kiến 75% cả tập và 6 phút đầu; sa bàn trước 2:00; đoạn đầu gán hình mở top 3) trước cổng kịch bản; C1 `plan_lint` (sàn 75/75/70, cắt trong giây 3-5, không cảnh dưới 3 s, khối minh họa ≤ 30 s, không chữ nguồn trên hình, trần `reuse_ok` 3 có GPT xác nhận `gpt_review.py reuse`).
- **Chương** qua bằng lượt có phạm vi phải có lượt xác nhận toàn chương (`gemini_run.py --full`, 0 lỗi nặng, ≥ 85); trượt chỉ vì điểm thì bảng `chuong-xac-nhan-diem`.
- **Trần cả tập**: quá 6 lần gỡ cờ/ngoại lệ là "tập có vấn đề": chỉ MrBeast gỡ (`--reason "MrBeast quyết ..."`), ghi sổ lỗi. Ngoại lệ cổng Neon do MrBeast quyết ghi `status.py override --by mrbeast`.
- **Không màn hình QUELLEN, không chữ nguồn trên hình**; logo R góc phải trên là bước cố định (`LogoBug`).

## Trước mỗi phiên
1. `status.py list`: xem các tập đang làm, cờ dừng `can_sep`, cổng còn thiếu. Tập có `can_sep: true`: chạy `status.py policy <mã>`; mục nào của bảng soạn sẵn (`core/policy.yaml`) áp được thì làm theo và `status.py resume <mã> --policy <mục> --reason …`; không áp được thì báo MrBeast, không tự chạy tiếp.
2. `deliver.py --purge-due`: xóa media trên máy của các tập đã giao quá 12 giờ.
3. Gối đầu: tập N ở bước 4-6, tập N+1 ở bước 2-3, tập N+2 ở bước 1. Máy chỉ render một tập một lúc; tải tư liệu chạy nền.

## Các bước và skill
| Bước | Việc | Skill | Model | Cổng (ghi ở qa/gates.jsonl) |
|---|---|---|---|---|
| 1 | Quét sóng, xếp hạng 3-5 đề → **Sếp duyệt chủ đề** (qua MrBeast), MrBeast chốt kênh đích | `quet-song` | Neon Med quét, Sonnet kéo vidIQ, Opus lọc | Sếp (qua MrBeast) |
| 1→2 | Mở tập: `new_episode.py --slug … --topic … --length-group … --skin <bộ áo của kênh đích>` | | máy | |
| 2a | Kiểm kê, tải tư liệu, giấy phép | `tu-lieu` | Neon Low, Codex/máy | Opus xem |
| 2b | Phiếu lời hứa (góc, tiêu đề dự kiến, ý thumbnail); tiêu đề làm theo `dat-tieu-de`, **chờ Sếp duyệt qua MrBeast** trước khi chốt | `dong-goi` gđ 1 + `dat-tieu-de` + `tao-thumbnail` (ý) | Opus; Neon Med chấm | `promise` |
| 3 | Số liệu thô, brief, `facts.md`, kịch bản Đức + bản lược Việt | `viet-kich-ban` | Carbon Med, Opus; Neon High chấm | `facts`, `script-machine`, `coverage-machine`, `coverage` (bảng phủ tư liệu, từ E003), `script` (≤ 3 lượt chấm) |
| 4a | Giọng Konrad, máy so Whisper, Neon High nghe | `giong` | máy, Neon High | `lexicon` (thử tên, từ E003), `voice-machine`, `voice` (≤ 2 lượt chấm) |
| 4b-4e | Kế hoạch cảnh, ảnh AI, ảnh ghép, sửa Pha 2, trộn âm, nháp theo chương | `dung-tap` | Opus Pha 1; GPT 6.2 sol soi; Neon Med Pha 2; Neon High chương | `plan-lint`, `asset`, `sheet` (mỗi cảnh ≤ 2 lượt trượt), `audio-master`, `chapter:chNN` (≤ 3 lượt mỗi chương) |
| 5 | Thumbnail thật (đúng 2 phương án), metadata; tiêu đề cuối phải là tiêu đề Sếp đã duyệt (đổi thì gửi duyệt lại); `status.py thumb-offer` → MrBeast hỏi Sếp trên item của tập (không chờ) → `status.py thumb-choice` | `dong-goi` gđ 2 + `tao-thumbnail` | Opus; GPT 6.2 sol soi; Carbon chấm; vidIQ chấm bắt buộc (Sonnet); **Sếp chọn** | `thumbnail-gpt`, `thumbnail` (≤ 3), `thumbnail-vidiq` (≥ 80), `meta`; lựa chọn của Sếp (`qa/thumb_choice.json`) chặn phần thumbnail vào kho |
| 6a-6c | Ghép bản cuối, Neon High duyệt, so kênh mẫu, Opus chốt | `qc-tap` | máy, Neon High, Opus | `render-check`, `final` (≤ 3 lượt), `package`, `vs-reference` (3 tập đầu của kênh) |
| 6d | Giao kho Drive, ghi sổ, hẹn dọn máy; thumbnail chỉ giao khi Sếp đã chọn (`deliver.py thumb` nếu Sếp chọn sau) | `giao-kho` | GPT 6.2 sol Low | signoff Opus; `thumb_choice` cho phần thumbnail |
| 7 | Sếp đăng; số liệu ngày 7, 28; bài học | `dang-tai` | Sếp, Sonnet (vidIQ), Neon Med | |

## Luật điều phối
- **Người làm không tự chấm.** Mọi lượt chấm là phiên mới qua `gemini_run.py` hoặc `gpt_review.py`, ghi kết quả có mã băm vào `qa/gates.jsonl`. Không sửa tay sổ cổng.
- **Ngoại lệ chỉ Opus ghi**, kèm lý do cụ thể: `status.py override <mã> --gate … --reason …`. Ảnh nghi bị chấm nhầm thì ghi vào `qa/asset_override.md`, có h0 của cảnh.
- **Trần vòng** (config.yaml `caps`, đếm theo lượt chấm; ảnh ghép đếm theo từng cảnh): quá trần thì máy tự đặt `can_sep: true` và mọi script dừng.
  - **Bảng quyết định soạn sẵn** (bộ máy bản 5, `core/policy.yaml`, MrBeast duyệt một lần): lỗi nhẹ chương, lỗi nặng mới, lối thoát thiếu tư liệu, sửa tên trong từ điển, lỗi giọng ngẫu nhiên, cảnh ảnh ghép trượt 2 lượt. Máy kiểm điều kiện và số lần áp mỗi cổng; bảng chỉ thêm lượt chấm hoặc chọn lối thoát, không ghi ĐẠT.
  - Ngoài bảng (lỗi nặng lặp lại sau 2 lượt sửa, Neon High lỗi kỹ thuật, bản cuối, kịch bản quá trần, hết lần áp): báo MrBeast gồm cổng nào, lỗi lặp lại là gì, đề xuất cách gỡ. MrBeast cho chạy tiếp thì `status.py resume <mã> --reason …`, cổng đó được thêm 1 lượt.
- **Dự phòng model**:
  - Bước làm (viết, dựng, đóng gói): model lỗi thì gọi Sonnet đúng vai, ghi lý do vào `log.md`.
  - Bước chấm sản phẩm do Claude làm: không dùng Claude thay. Thử lại; vẫn lỗi thì dùng model khác họ Claude cùng loại việc (hình: GPT 6.2 sol; vai Neon Med: `gemini_run.py --fallback` dùng Gemini 4 Carbon), ghi lý do.
  - 4 cổng Neon High (kịch bản, giọng, chương, bản cuối): lỗi 2 lần thì `can_sep`, báo MrBeast, không đổi model.
- **Hết credit** (vidIQ, TTS, ảnh AI) ở bất kỳ bước nào: báo MrBeast nạp thêm (chi tiêu không giới hạn, 2026-12-05).
- **Khóa code trong tập** (từ E003 thay bằng `core_ver` theo tập, luật cứng 16): Chỉ sửa `core/` trong **cửa sổ sửa code**: ngay sau khi tập N được Opus chốt (`status.py signoff`) và trước khi tập kế tiếp vào Pha 1 (bước 4b). Tập đang ở bước 1-4a không bị ảnh hưởng. Mọi cache băm theo code, nên tập dựng sau đó tự render lại đúng phần bị ảnh hưởng. Lỗi phát hiện giữa chừng thì ghi vào `docs/error-log.md` và chờ cửa sổ kế tiếp.
- **Không bao giờ render lại cả tập.** Sửa cảnh nào chỉ render lại cảnh đó. Phải kiểm lại cả tập khi đổi lời, đổi giọng, sửa code chung, hoặc sửa từ 1/3 số cảnh trở lên.
- **3 tập đầu kiểm chặt hơn**: Opus chốt mắt đủ ảnh ghép của mọi chương; so kênh mẫu ở cả 3 tập.
- **Báo MrBeast**: khi có đề để Sếp duyệt; khi tới lúc chốt tiêu đề (theo `dat-tieu-de` mục 5: bảng video mẫu, top 3 tiếng Đức kèm nghĩa tiếng Việt, điểm vidIQ, lý do, ghi chú độ chính xác, phương án khuyên); khi tập vào kho (link Drive, thời lượng, điểm bản cuối, bản lược tiếng Việt); khi `can_sep` hoặc cổng Neon High lỗi; khi hết credit; khi thiếu thứ chỉ Sếp làm được (nhạc Audio Library, rclone). Báo ngắn, tiếng Việt.
- **Đo mỗi tập**: `status.yaml` ghi thời gian, số vòng, chi phí. Ghi tay `tokens_claude` và `time_min` từng bước vào `status.yaml`. Bản nâng cấp sau tập 1, 3, rồi mỗi 5 tập (`docs/pipeline.md` mục 8).
