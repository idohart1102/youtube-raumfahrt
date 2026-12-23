# 8. niche Raumfahrt: kênh YouTube tiếng Đức kể chuyện có thật của các sứ mệnh vũ trụ
`AGENTS.md` là bản duy nhất; `CLAUDE.md` chỉ chứa `@AGENTS.md`. "Sếp" là người dùng. Tên kênh: **Raumzeugen** (chốt 2026-12-04). File này giữ thứ mọi phiên cần; chi tiết ở file được trỏ.

## Nhiệm vụ
- Video dài 16:9, faceless, tiếng Đức, khán giả DACH; **12-16 phút từ E014** (Sếp chốt 2026-12-23); E013 trở về trước giữ 15-30, chuẩn 22-26; không kể chậm để kéo dài (hiến pháp Điều 7).
- Mục tiêu ≥ 2 tập/ngày (cần phần cứng, `docs/pipeline.md` mục 6). Tập xong vào kho Drive kèm gói đăng; Sếp chọn lịch đăng.
- 2-3 kênh, mỗi kênh một bộ áo (`docs/bo-ao.md`), MrBeast chốt kênh đích lúc chọn đề; metadata để `[KANAL]`; mỗi video một kênh (Điều 7a, `docs/kho.md`).
- Thứ bậc: hiến pháp `docs/channel-dna.md` > `title-thumbnail-rules.md`, `card-rules.md` > sổ tay `craft-playbook.md` (làm khác phải có bằng chứng hoặc khai thí nghiệm). Đề theo `topic-compass.md`; agent không tự chốt đề.
- Mỗi tập một chuyện có thật của ngành vũ trụ (suýt hỏng, thảm họa, tàu thăm dò, con người, chuyện lạ quỹ đạo, cuộc đua vũ trụ).
- Kênh tham chiếu Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A, `reference-dna.md`): **không chép** lời, tiêu đề, hình, thumbnail, tên kênh, bảng màu, khuôn câu (sổ tay A.1); **không làm lại** đề họ đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện Skylab, SpaceX 2008) trừ khi có móc tin mới và góc khác hẳn.
- Không sửa repo niche khác.

## Ngôn ngữ
- Với Sếp và MrBeast: tiếng Việt, ngắn; từ Đức kèm nghĩa Việt.
- Nội dung video: tiếng Đức tự nhiên. Mỗi kịch bản có `script.vi.md`, không chặn.

## Bộ máy sản xuất
- Chi tiết: `docs/pipeline.md` (mục 0 ai quyết, 3 luồng, 6 vận hành, 7 lệnh; phân vai 12, 18, 19; chuẩn core 20-22). Skill `san-xuat-tap` điều phối: `quet-song` → `tu-lieu` → `dong-goi` → `viet-kich-ban` → `giong` → `dung-tap` → `dong-goi` → `qc-tap` → `giao-kho` → `dang-tai`. Tiêu đề chỉ theo `dat-tieu-de`, thumbnail chỉ theo `tao-thumbnail`.
- Lõi `core/` và skill `.agents/skills/` là bản đồng bộ từ engine dùng chung `/Users/admin/IDOHART UNIVERSE/platform/space-studio-core` (`studio-profile.yaml` `core_repo`; `core/scripts/core_sync.py --from <đường dẫn đó> --to <tag> --target .`, kiểm SHA bằng `core/.core-manifest.json`). Không sửa tay; sửa ở space-studio-core rồi sync.
- Script: `.venv/bin/python core/scripts/<x>.py`; dựng `core/remotion/`; cấu hình `core/config.yaml`; tập ở `episodes/<E0xx_slug>/`.
- **11 vai sáng tạo Opus 5.5 Medium** (v5.3 từ E010, v5.4 từ E011): `loc-de`, `brief`, `viet-kich-ban`, `sua-kich-ban`, `bang-phu`, `ke-hoach-chuong`, `minh-hoa`, `sua-noi-dung`, `thumbnail`, `dong-goi`, `chot`. Điều phối: worker Antigravity Neon Medium, **cấm phiên dài Claude điều phối cả tập**. Người chạy máy: Neon Medium → `cx/gpt-6.2-sol` → Sonnet 5.5 Medium.
- **Chấm**: Neon High chỉ chấm `qc-script`, `qc-voice`, `qc-final` (người duyệt tiếng Đức duy nhất); `qc-chapter` Neon Medium tự nâng High (v1.6.0). GPT 6.2 sol (9router) soi hình; Carbon chấm thumbnail; Sonnet kéo vidIQ; ảnh AI `cx/gpt-image-2.6-sunburst`; bản dịch Việt Neon Low. Người làm không tự chấm; cổng ghi `qa/gates.jsonl` qua script; chỉ Opus ghi ngoại lệ.
- **≤ 35 lượt/phiên, ≤ 2 chương/phiên** (`pack.py` chặn). Lỗi cơ học: **cấm gọi Opus**, chạy `plan_lint.py --auto-fix` rồi mới Neon Medium.
- **Chạm `weekly limit` Claude: TUYỆT ĐỐI không tự đổi model**; dừng ở checkpoint (`HANDOFF.md` + giờ reset), báo Sếp (mã thoát 75).
- **Cổng Sếp** (từ E011, qua MrBeast, trước khi viết kịch bản): (1) chủ đề; (2) đồng thời tiêu đề (DE + VI, 45-70 ký tự) và hook text thumbnail (2 dòng IN HOA trắng/vàng), lưu `promise.md`. Từ E011 Bước 2 duyệt thêm khuôn thumbnail T1–T5 (T5 cần `portrait_approved`). Thumbnail đúng 2 phương án theo **Standard v2.1** (từ E011: 5 khuôn T1–T5, mặc định 0 mũi tên, PA1 khác khuôn PA2; vidIQ ≥ 80 tốt, 70–79 đạt, 65–69 chỉ đạt khi hook Sếp chốt + đã tối ưu ≥ 1 vòng, < 65 trượt; E009–E010 giữ chuẩn bố cục E008), PA1 dùng đúng hook đã chốt, giao kho cả 2, Sếp chọn khi đăng. MrBeast quyết mọi việc khác (kênh đích, `can_sep`, luật, commit, push). Dừng cổng hay hết credit: báo MrBeast, không chờ Sếp. Đăng do Sếp.
- Số, ngày, lời trích có nguồn trong `facts.md`. Giọng Konrad (`voice-konrad.md`) qua `platform/tts`, **không thêm API key**. **Không bao giờ render lại cả tập.** Kho phải có bản dịch Việt (`deliver.py` chặn); dọn media theo luật cứng 13 (mốc xoá 12 giờ sau giao kho: skill `giao-kho`). Đăng riêng tư chờ Content ID.

## Luật cứng
Giữ nguyên số luật (nhiều file trỏ theo số). Ngoại lệ tập cũ ở file trỏ.
1. **Video trước, ảnh sau**: tư liệu thật ≥ ~75% cả tập và 6 phút đầu, ≥ ~70% mỗi đoạn 6 phút sau, minh họa liền ≤ 30 s (từ E003); đề dưới 75% thì Sếp duyệt sàn riêng cùng đề (`phieu_de.py`); có sa bàn chiều sâu trước 2:00; cấm cảnh < 1 s, ≤ 3 cảnh < 2 s liền (trừ `montage_ok`); câu cụ thể thiếu tư liệu đúng thì minh họa, không hình đứng thay. → hiến pháp Điều 3.3, `visual-policy.md`, sổ tay B.1, B.4.
2. **Chỉ nguồn hợp pháp** (PD, NARA đọc "Use Restriction"; CC BY/BY-SA ghi tên), giấy phép từng nguồn. → `footage-sources.md`.
3. **Đúng thời đại** (không ISS trong cảnh năm cũ); hình đứng thay **không nhãn "Symbolbild"** hay nhãn nào, khai `stand_in`, lời không khẳng định. → hiến pháp Điều 3.4.
4. **Thẻ theo `card-rules.md`**: mặc định không thẻ; không nhãn loại hình; FALSCH/X đỏ ≤ 1/tập; trần 4 lớp chữ/phút; chữ đè vật là lỗi nặng; tên/số có trong `facts.md`. → mục 6-8.
5. **Đề có người chết**: tôn trọng, không phô cảnh, không phát âm thanh lúc tổ bay tử nạn.
6. **Đề dính Quốc xã** (V2, Peenemünde, von Braun): kể kèm phê phán.
7. **Không giật tít sai sự thật.**
8. **Mỗi tập khác tập trước** ở câu chuyện, cú lật, đồ họa.
9. **GitHub chỉ chứa hệ thống, cấu hình, tài liệu**; media ở máy hoặc Drive.
10. **Đổi `channel-dna.md`, `card-rules.md`, `title-thumbnail-rules.md`, `decisions.md` phải hỏi MrBeast.** Agent không tự đổi.
11. **Dữ kiện có nguồn, không chép đối thủ**; kịch bản qua sổ tay A.1 trước TTS.
12. **Minh bạch AI**: từ E002 video **không có câu hay nhãn nào báo AI** (kể cả "KI-Illustration"); chỉ ghi ở mô tả, bật nhãn nội dung tổng hợp khi đăng; thumbnail không nhãn.
13. **Dọn ngay đồ bị loại** khi bản thay đã ĐẠT và không còn trong danh sách cảnh: `prune.py <mã>` rồi `--apply`; ghi `log.md` trước (file, link hoặc prompt + model, lý do); giữ dòng `rejected:`/`deleted:`; không xóa cache cảnh ĐẠT, file tập khác, thư viện nhạc; nháp thumbnail chỉ dọn sau `thumb-offer`. → pipeline mục 6.9, `title-thumbnail-rules.md` 3.5.
14. **Không chữ nguồn, credit, giấy phép trên hình** (từ E003), không màn hình QUELLEN, không "Foto:"; nguồn đòi ghi công trên hình thì không dùng.
15. **Logo R** 3 màu, góc phải trên, đậm 80%, từ E002, hiện suốt video, không ident, thumbnail không logo. Không đề xuất bỏ hay đổi.
16. **Một tập một bản `core/`** (`core_ver`, nhánh `ep/E0xx-slug`); không sửa `core/` giữa chừng trừ `status.py upgrade-core` có lý do; luật mới ghi rõ áp từ tập nào.
17. **Luật mới áp từ tập mở sau; tập đang chạy không chờ luật**, trừ lỗi chặn `--kind chan`; từ E008 `--kind sep` sau `4b` cần cụm "chấp nhận dừng tập". → pipeline mục 15.
18. **Phân vai cố định, ≤ 35 lượt/phiên, cấm Opus sửa lỗi cơ học** (v5.3 từ E010+). → pipeline mục 18-19.
19. **TUYỆT ĐỐI KHÔNG DÙNG SVG TRONG VIDEO** (từ E011+, không sửa E010 trở về trước): 0 thẻ `<svg>`, bỏ `illus_method: "a"`; vật thể minh họa là PNG nền trong, #1 **3D Technical Studio Model** qua 9router (rim-light `#8fd3ff`), #2 ảnh thật NASA/ESA xóa nền; nền do 9router; quá trần 2 lượt thì sang ảnh thật PD/CC/Wikimedia hoặc ảnh thật NASA/ESA xóa nền, cấm nền đen + vòng tròn trống; ảnh AI là cách cuối, bám ảnh thật và `facts.md`, không tính sàn 75%. SVG/hình tròn/hộp phẳng là LỖI NẶNG ở mọi cổng. → sổ tay B.4-B.5, `visual-policy.md`.
20. **Không nhắc tên kênh trong lời đọc** (chỉ "diesen Kanal"; v1.6.1, từ E013). → sổ tay A.12.

## Tài liệu: làm bước nào, mở file đó
- Chọn đề: `topic-compass.md`, `reference-dna.md`, `topic-backlog.md`, skill `quet-song`.
- Tiêu đề, thumbnail: `dat-tieu-de`, `tao-thumbnail`, `title-thumbnail-rules.md` (v6.1) + toàn văn Standard v2.1 ở `core/rules/title-thumbnail-rules.md`, `research/thu-vien-mau-*.md`.
- Kịch bản: sổ tay A (A.4 hook H1-H6, A.12 CTA v6.0, A.13 kể chuyện v1.5; từ E013), `qc-checklist.md`.
- Tư liệu: `footage-sources.md`. Giọng: `voice-konrad.md`, `core/lexicon.yaml`.
- Dựng, thẻ: sổ tay B, `visual-policy.md`, `card-rules.md`, `bo-ao.md`, `music-library.md`.
- Chấm: `review-brief.md`, `qc-checklist.md`. Kho, đăng: sổ tay C-D, `kho.md`, `channel-page.md`.
- Lỗi, lịch sử: `error-log.md`, `decisions.md`; vì sao chọn ngách: `niche-brief.md`.

## Trạng thái
- Tập đã giao: `docs/kho.md`. Lịch sử theo ngày: `docs/decisions.md`.
- Chuẩn mới nhất: độ dài 12-16 phút (E014+); v5.4 (E011+); core v1.7.0 (phân tầng Neon v1.6.0); thumbnail v2.1 (E011+); kể chuyện v1.5, CTA v6.0, v1.6.1, hook v1.7 (thử 3 tập) từ E013.
- Đang chờ: thư viện nhạc (cần tài khoản có kênh YouTube; 18/40-60 bài), banner, tên và bộ áo kênh 2-3, rclone client_id riêng, Shorts; K1-K5 chờ Sếp.
