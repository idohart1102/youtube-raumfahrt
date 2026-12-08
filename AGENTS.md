# 8. niche Raumfahrt: kênh YouTube tiếng Đức kể chuyện có thật của các sứ mệnh vũ trụ
`AGENTS.md` là bản duy nhất. `CLAUDE.md` chỉ chứa dòng `@AGENTS.md`. "Sếp" là người dùng. "Raumfahrt" (ngành vũ trụ) là tên tạm của dự án. Tên kênh: **Raumzeugen** (chốt 2026-12-04).

## Nhiệm vụ
- Sản xuất video dài 16:9, faceless (kênh không lộ mặt), tiếng Đức, cho khán giả Đức, Áo, Thụy Sĩ.
  - Độ dài 15-30 phút, mức chuẩn khoảng 22-26 phút. Chất liệu của chuyện quyết định độ dài; không kể chậm để kéo dài (hiến pháp Điều 7).
  - Sản lượng: mục tiêu **tối thiểu 2 tập/ngày** (Sếp đặt 2026-12-06); đạt chắc khi có phần cứng (`research/pipeline-v4-proposal.md` mục 3.2, 4, kiến nghị K1); Mac mini M2 16 GB dùng chung hiện tại khoảng 1 tập/ngày. Tập xong vào **kho** trên Drive kèm gói đăng; Sếp lấy từ kho và chọn lịch đăng.
  - Ngách có 2-3 kênh, **mỗi kênh một bộ áo riêng** (`docs/bo-ao.md`). Kênh đích MrBeast chốt lúc chọn đề. Metadata trong kho để chỗ `[KANAL]`; mỗi video chỉ đăng trên một kênh (hiến pháp Điều 7a, sổ kho `docs/kho.md`).
- **Hiến pháp kênh** là `docs/channel-dna.md`. Mọi việc tuân theo hiến pháp. Bên dưới hiến pháp có:
  - Luật chuyên đề (phụ lục hiến pháp): `title-thumbnail-rules.md`, `card-rules.md`.
  - Sổ tay tay nghề `docs/craft-playbook.md` (kèm danh mục kho tư liệu `footage-sources.md`): mặc định; làm khác thì phải có bằng chứng, hoặc khai báo thí nghiệm (hiến pháp Điều 6).
  - La bàn đề tài `docs/topic-compass.md`: tìm sóng, xếp hạng đề xuất. Agent không tự chốt đề: đề do Sếp duyệt qua MrBeast.
- Mỗi tập kể một chuyện có thật của ngành vũ trụ: sứ mệnh suýt hỏng, thảm họa, tàu thăm dò, con người, chuyện lạ trên quỹ đạo, cuộc đua vũ trụ.
- Ngách Sếp chốt ngày 2026-12-03 từ `projects/youtube/00. Dữ liệu - Nghiên cứu chung` (hồ sơ `niches/de-raumfahrt-geschichte.md`, 80/100). Bằng chứng: `docs/niche-brief.md`.
- Kênh tham chiếu để học công thức: Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A), hồ sơ `docs/reference-dna.md`.
  - **Không chép** lời, tiêu đề, hình, thumbnail, tên kênh, bảng màu của họ, kể cả khuôn câu đặc trưng (danh sách ở `docs/craft-playbook.md` A.1).
  - **Chuẩn tay nghề kịch bản**: video nhiều view nhất của họ, "Spinne ins All" (con nhện lên vũ trụ, 679k view), ghép với khung lớn của các video dài thắng (Challenger 32 phút, Apollo 40 phút). Học tay nghề, không học câu chữ. Áp dụng ở `docs/craft-playbook.md` A.
  - **Không làm lại** các đề họ đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện trên Skylab, SpaceX suýt phá sản năm 2008), trừ khi có móc tin tức mới và góc khác hẳn.
- Không sửa repo niche khác.

## Ngôn ngữ
- Trao đổi, báo cáo với Sếp và MrBeast: tiếng Việt, ngắn gọn. Từ tiếng Đức luôn kèm nghĩa tiếng Việt.
- Nội dung video (kịch bản, tiêu đề, mô tả, thẻ trên hình): tiếng Đức tự nhiên. Mỗi kịch bản có bản lược tiếng Việt (`script.vi.md`) cho Sếp đọc, không chặn tiến độ.

## Bộ máy sản xuất
- **Luồng, phân vai model, cổng, lệnh chạy**: `docs/pipeline.md` (bộ máy bản 4 cộng tầng thực thi; đợt 1 bản 5 ở mục 9; **luồng v3 ở mục 10**, áp từ E003; **luồng v4 ở mục 11** (E004-E005: một phiên một bước, Sonnet chạy vòng máy, thumbnail sớm, chấm chương song song, hàng đợi việc nặng `heavy.py`, khám máy `doctor.py`; từ E006 phần người chạy máy được thay bằng phân vai v5 ở mục 12, phần còn lại giữ). **Skill điều phối: `san-xuat-tap`**. Skill từng bước:
  - `quet-song` → `tu-lieu` → `dong-goi` (giai đoạn 1) → `viet-kich-ban` → `giong` → `dung-tap` → `dong-goi` (giai đoạn 2) → `qc-tap` → `giao-kho` → `dang-tai`.
  - **Tiêu đề**: skill `dat-tieu-de` là chỗ duy nhất quy định cách đặt và chọn (Sếp duyệt 2026-12-06): kiểm credit vidIQ → nhánh A (vidIQ, video dài cùng ngách, tiếng Đức, ≥ 100.000 view, chấm `vidiq_score_title`, top 3 ≥ 85) hoặc nhánh B khi thiếu credit (yt-dlp + thư viện mẫu `research/thu-vien-mau-tieu-de.md`, tự chấm theo luật, chấm bù vidIQ trước khi chốt) → trình top 3. `quet-song` và `dong-goi` gọi nó.
  - **Thumbnail**: skill `tao-thumbnail` là chỗ duy nhất quy định cách làm và chọn (2026-12-06), cùng phương pháp `dat-tieu-de`: kiểm credit → nhánh A (thumbnail mẫu ≥ 100.000 view, dùng chung danh sách video của `dat-tieu-de`, chấm `vidiq_score_thumbnail` kèm tiêu đề đã duyệt) hoặc nhánh B (yt-dlp + `research/thu-vien-mau-thumbnail.md`, chấm bù trước khi chốt) → **đúng 2 phương án** (1 = bản MrBeast khuyên, 2 = khác hướng rõ về chủ thể, bố cục hoặc cảm xúc; từ E006 **ảnh ghép layer AI** nền / chủ thể / không khí / hình mờ qua `thumb_layers.py`, plan từ video viral vidIQ, QC tối đa 2 lượt, **PA1 vidIQ ≥ 80, PA2 ≥ 70 khi khác hướng rõ**; luật v5.7 mục 3.6, Sếp duyệt 2026-12-08) → **đối chiếu nguyên tắc kênh** cho cả 2 (nguyên tắc kênh đứng trên mẫu ngoài; trượt là loại dù điểm cao) → `thumb-offer`, **giao kho cả 2**, Sếp chọn khi đăng (luật v5.4 mục 3.5, Sếp chốt 2026-12-06). `dong-goi` và `qc-tap` gọi nó.
  - Script ở `core/scripts/`, chạy bằng `.venv/bin/python`. Bộ mẫu dựng dùng chung ở `core/remotion/`. Cấu hình ở `core/config.yaml`. Mỗi tập là một thư mục `episodes/<E001_slug>/`.
- **Opus 5.5 giữ 7 khâu cốt lõi**: lọc đề, đóng gói giai đoạn 1, brief, kịch bản, kế hoạch cảnh, thumbnail và metadata, chốt cuối.
  - **Gemini 4 Neon High** giữ 4 cổng tiếng Đức: kịch bản, giọng, nháp từng chương, bản cuối.
  - **GPT 6.2 sol** (gọi qua **9router** `cx/gpt-6.2-sol`, cấu hình tại `core/config.yaml`) soi toàn bộ hình. **Sonnet** kéo số vidIQ.
  - Người làm không tự chấm. Kết quả chấm ghi vào `qa/gates.jsonl` qua script; chỉ Opus ghi ngoại lệ, kèm lý do.
- **Phân vai model v5.1** (Sếp chốt v5 2026-12-07, **v5.1 Cách A 2026-12-08**, **áp từ E006**; E004, E005 giữ cách cũ tới khi xong; `docs/pipeline.md` mục 12, `research/model-roles-v5.md` mục 11, `core/config.yaml roles_v5`): **toàn bộ 9 phiên Opus 5.5 hạ về mức `medium`** (không còn vai Opus `high`: `loc-de`, `dong-goi`, `brief`, `viet-kich-ban`, `sua-kich-ban`, `bang-phu`, `minh-hoa`, `thumbnail`, `chot`); 2 vai tốn token nhất (**`ke-hoach-chuong`** chọn cảnh theo chương và **`sua-noi-dung`** sửa cảnh lỗi nội dung theo phiếu) chuyển sang **`gemini-4-neon-medium`** (sạch Điều 8: Neon Medium làm ≠ `cx/gpt-6.2-sol` soi ảnh ghép ≠ Neon High chấm chương/bản cuối); **cấm gọi Opus sửa lỗi cơ học `plan_lint`** (100% do người chạy máy `gemini-4-neon-medium` xử lý); **điều phối tập = Gemini 4 Neon Medium (mặc định) hoặc Sonnet 5.5 Medium** (Gemini hết hạn mức/hỏng 2 lần/bước cần vidIQ), không quyết nội dung; người chạy máy Neon Medium → 9router `cx/gpt-6.2-sol` Medium → Sonnet 5.5 Medium, luôn khác model với người chấm của bước; Neon High chỉ chấm; GPT 6.2 sol (9router `cx/gpt-6.2-sol`) soi hình ở Medium; **tạo ảnh AI = 9router `cx/gpt-image-2.6-sunburst`** (Opus viết ý đồ/prompt, người chạy máy gọi, GPT soi), chỉ ở chỗ luật đã cho ảnh 9router, không tính vào sàn 75%.
- **Ai điều phối, Sếp ở đâu** (`docs/pipeline.md` mục 0; Sếp giao 2026-12-05):
  - **MrBeast** (bot quản lý studio trong Orca) điều phối Raumfahrt thay Sếp. Mọi việc đi qua MrBeast; Sếp không mở phiên trực tiếp.
  - Sếp chỉ duyệt **chủ đề** và **tiêu đề** từng video; **thumbnail** Sếp chọn 1 trong 2 phương án **khi đăng** (luật v5.4 dòng dưới, máy không chờ). Agent gửi phương án đề/tiêu đề cho MrBeast, MrBeast trình Sếp. Không chốt chủ đề hay tiêu đề khi chưa có duyệt.
  - **Thumbnail** (luật v5.4, Sếp chốt 2026-12-06): vẫn đúng 2 phương án (1 = khuyên, 2 = khác hướng), nhưng **không chờ Sếp chọn**: `status.py thumb-offer` đủ 2 phương án đạt cổng, có điểm vidIQ trong tên là `deliver.py` giao kho cả 2 (`<mã>_thumb_PA<n>-<mô tả>-vidiq<điểm>-vi-<nghĩa không dấu>.jpg`); MrBeast báo 2 phương án trong báo cáo tập; **Sếp tự chọn khi đăng**. Sếp có chọn thì ghi `status.py thumb-choice` (không bắt buộc, máy tôn trọng).
  - MrBeast quyết thay Sếp mọi việc khác: kênh đích, cờ dừng `can_sep`, sửa luật, hiến pháp, `docs/decisions.md`, commit, push.
  - Agent dừng ở cổng nào (cờ `can_sep`, cổng Neon High lỗi, thiếu thứ chỉ Sếp làm được) thì báo MrBeast.
  - Chi tiêu không giới hạn (TTS, ảnh AI, vidIQ). Hết credit thì báo MrBeast, không dừng chờ Sếp.
  - Đăng video vẫn do Sếp.
  - Phiếu lời hứa và bản lược tiếng Việt gửi kèm báo cáo, không chặn.
- **Đề xuất đề**: theo `docs/topic-compass.md`.
  - Quét sóng mới nhất (1 ngày → 3 ngày → 1 tuần → 2 tuần → 1 tháng), cả trong ngách lẫn ngách lân cận.
  - Mỗi đề xếp hạng bắt buộc có số vidIQ (Sonnet kéo, vì vidIQ chỉ nối vào Claude). Gửi MrBeast 3-5 đề để trình Sếp duyệt, mỗi đề giải thích rõ sóng đang bám.
  - **Hết credit vidIQ** ở bất kỳ bước nào: báo MrBeast nạp thêm.
- **Kịch bản**: Claude, theo `docs/craft-playbook.md` A.
  - Mọi con số, ngày tháng, lời trích có nguồn trong `episodes/<mã>/facts.md`.
  - Máy kiểm A.9 (`script_check.py`) trước khi người chấm đọc.
- **Tư liệu**: video tư liệu là ưu tiên số 1 (`docs/footage-sources.md`). Khai từng nguồn kèm giấy phép trong `footage.yaml` (`footage.py add`).
- **Giọng**: Konrad (`vYm4B0DErmDBF04R0grX`), `eleven_multilingual_v2`, stability 0,45, similarity 0,8, style 0,15, speed 1,0 (`docs/voice-konrad.md`).
  - Gọi qua `platform/tts`. Không thêm API key vào dự án.
  - Từ điển phát âm: `core/lexicon.yaml`. Mốc từng từ bằng mlx-whisper tại máy.
- **Minh họa** (phần tối đa khoảng 25% không phải tư liệu thật; Sếp chốt 2026-12-06, từ E003): 4 cách, chọn theo cảnh và ghi lý do trong `edl.json` (`illus_method`, `illus_reason`): (a) dựng bằng code/Remotion, (b) ảnh thật hợp pháp tách nền + chuyển động, (c) asset PNG qua 9router + chuyển động, (d) 3D. Hình rõ là minh họa/sa bàn, không giả ảnh hay phim thật. Opus viết code minh họa mỗi tập trong khâu kế hoạch cảnh. Ảnh thật tách nền ghi nguồn + giấy phép, asset 9router ghi prompt + model trong `images.yaml` và `log.md`. Máy chặn minh họa giống tập cũ.
  - **Luật dựng sa bàn** (Sếp chốt 2026-12-06; E003 cảnh sửa mới, E004 cảnh còn soi/sửa, E005 trở đi từ đầu; `craft-playbook.md` B.5): asset PNG nền trong, Remotion chỉ lo chuyển động (camera, mũi tên, quỹ đạo, nhãn); thứ tự asset: ảnh thật cắt nền → mô hình 3D NASA → 9router (nền/background luôn do 9router tạo: trời sao, địa hình, bề mặt, Trái Đất, ánh sáng; chủ thể không tìm được ảnh thật/3D NASA thì 9router tạo, kể cả tàu/thiết bị có tên, bắt buộc kèm ảnh/bản vẽ tham chiếu trong prompt và qua soi "đúng chi tiết" ĐẠT; Sếp chốt 2026-12-07, từ E006 từ đầu, E005 chỉ cảnh còn đang làm/sửa); kiểm mép cắt `check_cutout.py`; lớp phủ đồng bộ màu + hạt; lớp nền `role: "bg"` dưới nhãn/đường bay; asset đạt vào kho asset chung của niche kèm nguồn + giấy phép; ảnh CC cắt/chỉnh ghi "bearbeitet"; sàn tư liệu giữ định nghĩa của core; asset 9router không là tư liệu thật.
- **Ảnh AI**: chỉ khi không tìm được tư liệu thật và minh họa không đủ, nằm trong phần tối đa khoảng 25% không phải tư liệu thật.
  - Phải bám ảnh tham chiếu thật và `facts.md` (Sếp chốt 2026-12-05). Gọi qua 9router (`gen_images.py`).
  - Từ E002: **không có nhãn nào báo AI trên hình** (kể cả "KI-Illustration") và lời đọc không nhắc ảnh AI (Sếp chốt 2026-12-05, từ E002; E001 giữ nguyên). Thumbnail không nhãn. Luôn ghi trong mô tả video; ảnh AI trông như thật về người hoặc sự kiện có thật thì bật nhãn nội dung tổng hợp của YouTube khi đăng.
- **Dựng**: phong cách B (`craft-playbook.md` B.1-B.3), bộ mẫu `core/remotion/`. Màu và font theo bộ áo của kênh (bộ áo raumzeugen: IBM Plex và Barlow Condensed, OFL).
  - Hình render theo cảnh có cache, âm thanh trộn liền cả tập. Không bao giờ render lại cả tập.
  - **Logo R 3 màu góc phải trên, đậm 80%** (Sếp đổi từ 85% ngày 2026-12-06), mọi tập từ E002 (Sếp chốt 2026-12-06): bật mặc định (`core/scripts/logo.py`, bộ áo `skins.ts` ô `logo`), tắt bằng `status.yaml logo: false`; hiện liên tục từ giây đầu tới giây cuối, không ẩn ở đâu (Sếp sửa 2026-12-06); E001 không logo, E002 bản kho theo luật cũ. Thumbnail không logo.
- **Duyệt bản cuối**: Gemini 4 Neon High xem và nghe bản 480p cắt 3 đoạn, mỗi đoạn kèm toàn bộ kịch bản (`gemini_run.py --role qc-final`). Đây là người duyệt tiếng Đức duy nhất (không có người bản ngữ).
- **Kho**:
  - **Bản dịch tiếng Việt** (Sếp chốt 2026-12-07, mọi tập): mỗi thư mục tập trên kho có `<Tiêu đề chính> - ban dich tieng Viet.md` (tiêu đề, chữ 2 thumbnail, mô tả + chương + tag, lời đọc theo chương kèm mốc, tiếng gốc, chú thích và chữ trên hình; Đức trước, Việt ngay dưới). Opus dịch (`ban_dich.py`); thiếu file là chưa đủ kho, `deliver.py` không giao.
  - `deliver.py` đưa gói đăng lên Drive `Youtube/10 Raumfahrt (Raumzeugen)/Kho`, ghi `docs/kho.md`.
  - Media trên máy xóa sau 12 giờ (`deliver.py --purge-due`). Được xóa sớm hơn khi video đã lên Drive, đối chiếu md5 xong và ổ trống dưới 30 GB (Sếp duyệt 2026-12-08, B7; `deliver.early_ok`, `doctor` tự dọn). Sau khi dọn mà ổ vẫn dưới 10 GB thì hàng đợi nặng chặn cứng (A9, `rz.disk_block`; Sếp chốt 2026-12-08 hạ từ 20 GB xuống 10 GB, áp ngay cho cả E006 và E007).
- **Khi đăng** (người đăng làm, lúc lấy từ kho; skill `dang-tai`):
  - Gắn phần riêng của kênh. Kênh phải khớp bộ áo.
  - Cài đặt theo `craft-playbook.md` C.2. Đăng riêng tư chờ kiểm Content ID rồi mới công khai.
  - Impressum do Sếp xử lý ở cấp tài khoản.

## Luật cứng
1. **Video trước, ảnh sau.**
   - Tư liệu thật chiếm ít nhất khoảng 75% thời lượng hình, cả tập và 6 phút đầu; mỗi đoạn 6 phút sau từ khoảng 70%; khối minh họa liền tối đa 30 giây (Sếp chốt 2026-12-06, từ E003; E001-E002 luật 80% cũ). Tư liệu thật = video + ảnh chụp / trang tài liệu gốc đúng sự kiện có chuyển động camera; sa bàn, minh họa, ảnh 9router, thẻ chữ, ảnh đứng yên, ảnh đứng thay không cộng (Sếp chốt 2026-12-06, mọi tập đang làm; `rz.archive_still_problem`, video thuần in riêng).
   - Đề có sàn tư liệu thật ước dưới 75%: phiếu đề ghi kèm mức sàn đề nghị (cả tập, 6 phút đầu, mỗi đoạn 6 phút sau; tiền lệ E005 55%, mỗi đoạn ≥ 50%), Sếp duyệt một lần cùng đề (Sếp duyệt 2026-12-08). Thiếu thì máy chặn: `phieu_de.py check` trước khi trình, `new_episode.py --phieu --de` không mở tập và ghi sàn đã duyệt vào `status.yaml floor_override`.
   - Mỗi tập có ít nhất 1 cảnh sa bàn hoặc minh họa có chiều sâu (6-15 giây) trước 2:00 (từ E002 bản dựng lại); `plan_lint` kiểm.
   - Mở đầu và nhịp cảnh (Sếp chốt 2026-12-06, từ E002 bản dựng lại; thay luật "5 giây đầu, cắt giây 3-5, không cảnh dưới 3 giây"): cảnh mở là hình ấn tượng nhất, có tính hook nhất của tập (GPT 6.2 sol xếp hạng ứng viên ở `hook.yaml`, cảnh mở là hạng 1), lần chuyển cảnh đầu nằm trong giây 5-8; cấm cảnh dưới 1 giây; không quá 3 cảnh dưới 2 giây liền nhau, trừ đoạn dựng nhanh có chủ ý khai `montage_ok: "<lý do>"`. `plan_lint` bắt cả ba.
   - Câu kể nơi, người, sự việc cụ thể mà không có tư liệu đúng thì dùng minh họa, không dùng hình đứng thay (bảng phủ tư liệu theo câu, `coverage.py`).
   - Một video gốc được cắt thành nhiều cảnh. Mỗi đoạn chỉ dùng một lần, trừ khi thật cần.
2. **Chỉ nguồn hợp pháp**: phạm vi công cộng (NASA; Cục Lưu trữ Mỹ NARA thì đọc "Use Restriction" từng hồ sơ) hoặc giấy phép cho phép (CC BY/BY-SA có ghi tên). Ghi giấy phép từng nguồn trong bảng nguồn của tập. Không dùng tư liệu chưa rõ bản quyền.
3. **Đúng thời đại.**
   - Hình phải khớp năm và sự vật được nhắc.
   - Hình đứng thay (đúng loại, khác vật hoặc khác năm): **không có nhãn "Symbolbild" hay nhãn ảnh minh họa nào trên hình** (Sếp chốt 2026-12-05 sau khi xem E001; E001 giữ bản cũ). Khai nội bộ trường `stand_in` trong `edl.json`; lời đoạn đó không khẳng định hình là chính sự kiện; ghi tính chất ảnh trong nhật ký tập và mô tả khi cần.
   - Không để thiết bị hiện đại (ví dụ ISS) lọt vào cảnh của năm cũ.
4. **Thẻ trên hình theo `docs/card-rules.md`**: mặc định không đặt thẻ. Có ngân sách và giới hạn mật độ theo độ dài video. Thẻ không chép lại lời đọc. Nhãn kiểu phim tài liệu (Sếp chốt 2026-12-06, hiệu lực ngay; card-rules mục 6): nhãn chỉ ghi người/nơi/thời điểm, chỉ lần đầu, không giải thích loại hình ("Fernsehbild"…), hình đứng thay không nhãn; dấu FALSCH / X đỏ tối đa 1 mỗi tập. Từ E003 (Sếp chốt 2026-12-06; card-rules mục 6.6-6.7): chú thích hình khó hiểu một dòng ngắn kiểu phim tài liệu (trường `caption`, tối đa 3 mỗi phút, không 2 trong 10 s, không trong 8 s đầu; hình đứng thay chỉ mô tả đúng cái trong hình); người nói không rõ tên ghi vai trò + nguồn + năm („Sprecher, US-Militärfilm · 1962“), dòng tên to rõ trên điện thoại. **Thẻ thông tin** (Sếp chốt 2026-12-07, phương án A+B, áp từ E006; E001-E005 không dựng lại; card-rules mục 7): thẻ nhân vật (tên · vai trò, tuổi), thẻ mốc (ngày · giờ · nơi, mỗi mốc 1 lần), thẻ tàu/thiết bị (tên · 1 con số); cảnh quan trọng được có thẻ khi mang thông tin mới; mỗi chương từ chương 1 có thanh dòng thời gian chạy; thẻ ≤ 10 chữ, góc dưới trái, 3-4 s, cùng kiểu chữ chú thích; trần 4 lớp chữ mỗi phút tính chung thẻ + chú thích (thanh không tính); được có thẻ trong 8 s đầu nhưng chỉ từ giây 5-8, cảnh mở sạch (Sếp duyệt toàn bộ cách hiểu a-f 2026-12-08); không đè phụ đề tiếng gốc, không thẻ nhân vật khi phụ đề đang hiện tên người nói; tên/ngày/số phải có trong `facts.md`; bản dịch tiếng Việt có phần thẻ (`edl.json infocard`, `chapter_bars`; `plan_lint.infocard_checks`).
5. **Đề tài có người chết** kể tôn trọng, không phô cảnh. Không phát âm thanh ghi lại lúc tổ bay tử nạn (hiến pháp Điều 3 mục 5).
6. **Đề tài dính Quốc xã** (V2, Peenemünde, von Braun) phải kể kèm phê phán.
7. **Không giật tít sai sự thật** kiểu "NASA BESTÄTIGT: Signal…". Tiêu đề phải đúng với nội dung.
8. **Mỗi tập khác tập trước** ở câu chuyện, cú lật và đồ họa (chính sách inauthentic content, tức nội dung không chân thực, của YouTube).
9. **GitHub chỉ chứa hệ thống, cấu hình, tài liệu.** Media, tư liệu tải về và thành phẩm để ở máy hoặc trên Drive (đã gitignore).
10. **Đổi `docs/channel-dna.md`, `docs/card-rules.md`, `docs/title-thumbnail-rules.md` hoặc quyết định trong `docs/decisions.md` phải hỏi MrBeast** (MrBeast quyết thay Sếp từ 2026-12-05). Agent không tự đổi.
11. **Dữ kiện có nguồn, không chép đối thủ.** Mọi lời trích có nguồn trong `facts.md`. Không chép câu và khuôn câu đặc trưng của đối thủ (hiến pháp Điều 3 mục 1 và 8). Kịch bản qua bước kiểm ở `craft-playbook.md` A.1 trước khi chạy TTS.
12. **Minh bạch về AI**: từ E002, nội dung video (lời đọc, chữ trên hình, nhãn trên hình) **không có bất kỳ câu hay nhãn nào báo AI**, kể cả câu báo ảnh AI và nhãn "KI-Illustration" (Sếp chốt 2026-12-05; E001 giữ nguyên). Việc dùng AI (giọng, ảnh) chỉ ghi ở dòng minh bạch trong mô tả video; ô nhãn nội dung tổng hợp của YouTube khi đăng vẫn bật theo chính sách. Thumbnail không nhãn (hiến pháp Điều 3 mục 9).
13. **Dọn ngay đồ bị loại** (Sếp duyệt 2026-12-05), để không tràn ổ:
   - Video, ảnh, âm thanh bị cổng kiểm loại, **đã có bản thay ĐẠT** và không còn trong danh sách cảnh (`edl.json`), `footage.yaml` (đang dùng), `oton.yaml`, `images.yaml` của tập thì xóa ngay ở bước đó, bằng `core/scripts/prune.py <mã>` (chạy thử trước, `--apply` mới xóa).
   - Trước khi xóa ghi vào nhật ký tập `episodes/<mã>/log.md`: tên file, nguồn hoặc link gốc, lý do loại (máy tự ghi). Trong `footage.yaml`, `images.yaml`, nguồn bị loại **giữ dòng "đã loại"**: ô `rejected:` (lý do) và `deleted:` (ngày), để không tải lại.
   - Không xóa: cache dựng của cảnh đã ĐẠT hoặc đang dùng, file tập khác đang dùng, thư viện nhạc chung, thứ ngoài thư mục tập. Luật xóa media 12 giờ sau giao kho (`deliver.py --purge-due`) giữ nguyên.
   - Đồ minh họa bị loại (ảnh tách nền, vật thể 9router, bản render cảnh minh họa trượt) theo cùng luật; ghi link gốc hoặc prompt + model trước khi xóa.
   - **Nháp thumbnail** (MrBeast chốt 2026-12-06; Sếp chốt thêm 2026-12-06, luật v5.0): ảnh trong `goi-dang/thumb-nhap/` có ô `rejected:` ở `thumb-nhap/nhap.yaml` (kèm `nguon:`), ảnh mẫu tải về `research/thumb-mau/` bị `prune.py` xóa **ngay khi đã `thumb-offer` đủ 2 phương án đạt cổng, có điểm vidIQ trong tên** (luật v5.4, không chờ Sếp chọn); 2 bản đã trình không bị xóa, trừ **phương án Sếp không chọn** khi Sếp có ghi lựa chọn; ghi `log.md` trước, dòng `nhap.yaml` / `qa/thumb_choice.json` giữ với `deleted:`. Chưa `thumb-offer` thì `prune.py` không xóa gì của thumbnail.
14. **Không chữ nguồn, credit, giấy phép trên hình** (Sếp chốt 2026-12-06, từ E003): nguồn + giấy phép chỉ ở `footage.yaml`, `images.yaml`, `oton.yaml`, `log.md` và mô tả video; không màn hình QUELLEN; chú thích thời điểm không có tiền tố "Foto:"; nguồn đòi ghi công trên hình thì không dùng. `plan_lint` quét chữ trên hình theo mẫu credit.
15. **Logo chữ R** bản 3 màu, góc phải trên, đậm 80% (Sếp đổi từ 85% ngày 2026-12-06), mọi tập từ E002, không ident, thumbnail không logo (Sếp chốt 2026-12-06): bước cố định của khâu dựng, ô của bộ áo, vẽ bằng `LogoBug` trong cảnh (ngoài chữ ký cổng chương). Không đề xuất bỏ hay đổi.
16. **Một tập chạy trên một bản `core/`** (MrBeast chốt 2026-12-06, từ E003): mở tập ghi `core_ver`; không sửa `core/` hay gộp main vào nhánh tập giữa chừng, trừ `status.py upgrade-core` có lý do; mỗi tập một nhánh `ep/E00x-slug` từ origin/main; luật mới ghi rõ "áp từ tập nào".
17. **Luật Sếp chốt mới mặc định áp từ tập mở sau — tập đang chạy không chờ luật** (Sếp duyệt 2026-12-08; thu hẹp theo F1 v5.2 ngày 2026-12-09, áp từ E008): từ lúc mở tập tới giao kho, luật/core mới chỉ áp cho tập mở sau; ngoại lệ duy nhất là lỗi chặn (`--kind chan`). `status.py upgrade-core --kind sep` từ chối khi lý do không chép lời Sếp ghi rõ áp cho đúng mã tập, và từ E008 chặn cứng sau bước `4b` trừ khi lý do có cụm `"chấp nhận dừng tập"`.
18. **Cấm gọi Opus sửa lỗi cơ học `plan_lint`** (phân vai v5.1, Sếp chốt 2026-12-08): 100% lỗi `plan_lint` do người chạy máy (`gemini-4-neon-medium`) xử lý. Toàn bộ 9 phiên Opus 5.5 ở mức `medium` (không còn Opus `high`); `ke-hoach-chuong` và `sua-noi-dung` chạy bằng `gemini-4-neon-medium`.

## Tài liệu
- **Luật**:
  - `docs/channel-dna.md`: **hiến pháp kênh** (bản 5.6, 2026-12-08: thumbnail không phô chết chóc, tiêu đề xung đột bằng chi tiết, gói sau đăng; 4.10 thêm logo R, 5.1 logo hiện liên tục, 5.3 logo 80% và nhãn kiểu phim tài liệu, 5.4 chú thích hình khó hiểu và vai trò người nói vô danh từ E003, 5.5 tư liệu thật tính cả ảnh chụp / trang tài liệu gốc có chuyển động camera). Căn cứ ở `research/niche-dna-2026-12-04/`.
  - `docs/title-thumbnail-rules.md`: tiêu đề và thumbnail (v5.8: luật dữ liệu R1-R14, thumbnail mục 3.7 từ E007, tiêu đề 2.1 điểm 14-15 từ E008, đổi thumbnail theo CTR từng nguồn mục 2.3, Sếp duyệt 2026-12-08; v5.7: thumbnail ghép layer AI từ E006, PA2 ≥ 70 khi khác hướng rõ, Sếp duyệt 2026-12-08; v5.5: sửa thumbnail sau đăng ≥ 48 giờ, tối đa 2 vòng, MrBeast chốt 2026-12-07; v5.4, Sếp duyệt 2026-12-05; v4.6-v4.9 MrBeast chốt; v5.0 Sếp chốt 2026-12-06: 2 phương án thumbnail; v5.4 Sếp chốt 2026-12-06: giao kho cả 2, Sếp chọn khi đăng; v5.2 Sếp chốt 2026-12-06: phép thử 1 giây, chữ ≤ 6 từ, từ khóa chủ đề được trùng tiêu đề, bỏ ô ngày giờ Mono). Nghiên cứu: `research/thumbnail-ctr-proposal.md`. Dữ liệu ở `research/packaging-2026-12-04/`.
  - `docs/card-rules.md`: thẻ trên hình.
- **Tay nghề và hướng đề**:
  - `docs/craft-playbook.md`: sổ tay kịch bản, hình, âm thanh, đóng gói, vận hành, đo lường.
  - `docs/footage-sources.md`: kho tư liệu hợp pháp.
  - `docs/topic-compass.md`: la bàn đề tài. `docs/topic-backlog.md`: 100 đề tham khảo, không phải đề đã chốt.
  - `docs/reference-dna.md`: công thức kênh tham chiếu.
- **Vận hành**:
  - `docs/pipeline.md`: bộ máy và tầng thực thi.
  - `docs/review-brief.md`: tờ luật 1 trang cho người chấm, có 20 lỗi vặt.
  - `docs/qc-checklist.md`: thang điểm từng cổng.
  - `docs/error-log.md`: sổ lỗi.
  - `docs/voice-konrad.md`: thông số giọng.
  - `docs/bo-ao.md`: bộ áo theo kênh.
  - `docs/music-library.md`: thư viện nhạc.
- **Kho và kênh**:
  - `docs/kho.md`: sổ kho. `docs/footage-used.tsv`: đoạn tư liệu đã dùng, máy tự ghi.
  - `docs/channel-page.md`: tên, mô tả, từ khóa kênh. `research/so-dong-goi.md`: sổ đóng gói. `research/thu-vien-mau-tieu-de.md`: thư viện mẫu tiêu đề dùng chung (skill `dat-tieu-de`). `research/thu-vien-mau-thumbnail.md`: thư viện mẫu thumbnail (skill `tao-thumbnail`).
  - `docs/decisions.md`: quyết định đã chốt và đang chờ.
  - `docs/niche-brief.md`: vì sao chọn ngách.

## Trạng thái
- 2026-12-03: khung dự án; chọn ngách.
- 2026-12-04:
  - Hiến pháp, sổ tay, la bàn, luật tiêu đề và thumbnail.
  - Bộ máy bản 4.
  - Bản thử Laika (7,0/10) và Apollo 13 (phong cách B 8,5/10).
- 2026-12-05:
  - Tầng thực thi đủ (bộ mẫu dựng, script, skill, tài liệu QC), chạy thử trọn đường ống trên tập giả.
  - Giọng Konrad chốt lại sau nghe mù. Thư mục Drive kho đã tạo.
  - Sếp giao MrBeast điều phối; Sếp chỉ duyệt chủ đề và tiêu đề.
  - E001 (Apollo 8, đêm Giáng sinh) và E002 (Starfish Prime) vào kho.
- 2026-12-06: Sếp và MrBeast duyệt luồng v3 (`research/pipeline-v3-proposal.md`, Fable 5.2 DUYỆT 80/100): danh mục cảnh, bảng phủ theo câu, minh họa 4 cách, sàn tư liệu 75%, sa bàn trước 2:00, không chữ nguồn trên hình, logo R, đóng băng `core/` theo tập. Áp từ E003 (`docs/pipeline.md` mục 10).
- 2026-12-06: Sếp chốt trực tiếp: mỗi tập đúng 2 phương án thumbnail, Sếp chọn trên item của tập; phần thumbnail chưa giao kho tới khi Sếp chọn (luật tiêu đề/thumbnail v5.0 mục 3.5, hiến pháp 5.2; máy `status.py thumb-offer/thumb-choice`, `deliver.py thumb`). Đã thay bằng v5.4 (không chờ Sếp chọn, giao kho cả 2), xem dòng dưới.
- 2026-12-06: luồng v4 (`research/pipeline-v4-proposal.md`, Fable 5.2 vòng 2 DUYỆT 82/100): áp đợt 4A (`docs/pipeline.md` mục 11); sửa lỗi người chấm chương/bản cuối không nhận tờ luật (sổ lỗi 65). Kiến nghị K1-K5 chờ Sếp quyết.
- 2026-12-06: Sếp chốt trực tiếp: thẻ chương trên hình chỉ ghi tên chương, không "KAPITEL" hay số chương (hiệu lực ngay; E003-E005 nhận qua `status.py upgrade-core`).
- 2026-12-06: Sếp chốt trực tiếp (hiệu lực ngay): logo đậm 0,80; bỏ nhãn giải thích loại hình và nhãn trên hình đứng thay; dấu FALSCH / X đỏ tối đa 1 mỗi tập; nhãn Mono chỉ lần đầu (`plan_lint` bắt; E002 dựng lại và E003-E005 nhận qua `status.py upgrade-core`).
- 2026-12-06: Sếp chốt trực tiếp (áp từ E003; E001, E002 giữ nguyên): chú thích hình khó hiểu kiểu phim tài liệu (tối đa 3 mỗi phút) và vai trò + nguồn + năm cho người nói không rõ tên, dòng tên to rõ (`plan_lint.caption_checks`, M1b; bộ dựng `labels3`; brief qc-chapter, qc-final).
- 2026-12-06: Sếp chốt trực tiếp (hiệu lực ngay, mọi tập từ E002): mô tả video không có link nào (nguồn ghi bằng chữ), ≥ 3 từ khóa chính mỗi từ ≥ 3 lần, từ khóa chính nhất trong 150 ký tự đầu (sổ tay C.1 mục 11-12; `meta_check.py`).
- 2026-12-06: Sếp chốt trực tiếp (hiệu lực ngay, mọi tập): luật thumbnail v5.2: phép thử 1 giây (che tiêu đề vẫn biết chủ đề, chủ thể nhận ra ngay), chữ tối đa 6 từ, được dùng từ khóa chủ đề dù tiêu đề đã có, bỏ ô ngày giờ Mono (`research/thumbnail-ctr-proposal.md`; máy `check_title.py --topic`, `render_thumb.py`). E002 có 2 phương án mới theo luật này (MrBeast xếp cả 2 biến thể C).
- 2026-12-06: Sếp chốt trực tiếp (hiệu lực ngay; E003 chỉ cảnh phải sửa mới, E004 cảnh còn soi/sửa, E005 trở đi từ đầu; E001-E002 giữ nguyên): **luật dựng sa bàn / minh họa** (`craft-playbook.md` B.5): asset PNG nền trong + Remotion lo chuyển động, thứ tự ảnh thật cắt nền → mô hình 3D NASA → 9router (chỉ vật chung chung), kiểm mép cắt tự động (`check_cutout.py`, `prep_assets.py` chặn từ E005), lớp phủ đồng bộ màu + hạt (`unify`), lớp PNG nền dưới SVG (`role: "bg"`), kho asset chung (`paths.asset_library`), soi ảnh ghép thêm "đúng chi tiết" và "đồng bộ"; phần bộ mẫu chọn bật `[optin]` không đổi băm cảnh đã đạt. Tập nhận qua `status.py upgrade-core`.
- 2026-12-06: Sếp chốt trực tiếp (hiệu lực ngay, thay một phần v5.0): luật thumbnail v5.4: vẫn đúng 2 phương án, **không chờ Sếp chọn**, giao kho cả 2 với tên v5.3, Sếp tự chọn khi đăng; nháp bị loại dọn ngay khi đã `thumb-offer` đủ cổng; Sếp có ghi lựa chọn thì máy vẫn tôn trọng (`sigs.thumb_offer_ready`, `deliver.py`, `prune.py`, `status.py`). Tập đang làm nhận qua `status.py upgrade-core`.
- 2026-12-06: Sếp chốt (mọi tập đang làm và về sau): sàn tư liệu thật tính cả ảnh chụp / trang tài liệu gốc đúng sự kiện có chuyển động camera (`plan_lint`, `coverage`, `status.yaml real_ratio`; trường `edl.json archival`; sổ tay B.1, B.5 mục 8).
- 2026-12-07: Sếp chốt phân vai model v5 (điều phối Neon Medium hoặc Sonnet 5.5 Medium; vai tạo ảnh AI 9router `gpt-image-2.6 sunburst`; mức effort theo hạng mục), áp từ E006 (`docs/pipeline.md` mục 12, `docs/decisions.md`).
- 2026-12-07: Sếp chốt luật sa bàn / minh họa mới (thay giới hạn 9router 2026-12-06; từ E006 từ đầu, E005 chỉ cảnh còn đang làm/sửa): nền luôn 9router; chủ thể ảnh thật cắt nền → 3D NASA → 9router, kể cả vật có tên nếu có ảnh/bản vẽ ref trong prompt + soi "đúng chi tiết" ĐẠT (`craft-playbook.md` B.5 mục 3; `check_cutout.py lib-add --named --refs --review-ok`).
- 2026-12-07: Sếp chốt: output mỗi tập có bản dịch tiếng Việt `.md` trong thư mục tập ở kho Drive (`ban_dich.py`, `deliver.py` chặn khi thiếu); E001-E004 đã bổ sung.
- 2026-12-07: Sếp chốt thẻ thông tin trên hình (phương án A+B, trần 4 lớp chữ/phút, có thẻ trong 8 s đầu), áp từ E006 (`docs/card-rules.md` mục 7, `config.yaml infocards`, `plan_lint.infocard_checks`, bộ dựng `cards6`).
- 2026-12-08: Sếp duyệt bản rà soát lần 2 trước E006 (`research/audit-truoc-e006.md`, không qua Fable): luật mới mặc định áp từ tập mở sau (luật cứng 17); đề ước tư liệu thật < 75% trình kèm sàn đề nghị (`phieu_de.py`); xóa media sớm hơn 12 giờ khi Drive đã đối chiếu md5 và ổ < 30 GB, ổ < 20 GB chặn cứng việc nặng (sau hạ xuống 10 GB); luật thẻ thông tin a-f chốt (thẻ trong 8 s đầu chỉ từ giây 5-8, cảnh mở sạch).
- 2026-12-08: Sếp duyệt thumbnail ghép layer AI (nền / chủ thể / không khí-ánh sáng / hình mờ, layer AI qua 9router; bên trái tối + hình mờ nhoè sau chữ, gradient mượt; plan từ video viral vidIQ; QC tối đa 2 lượt; chủ thể ưu tiên ảnh thật NASA tách nền, không mặt người AI, không vẽ cảnh chưa từng xảy ra, máy kiểm tương phản vùng chữ; PA1 vidIQ ≥ 80, PA2 ≥ 70 khi khác hướng rõ), áp từ E006, E001-E005 giữ nguyên trừ tập CTR thấp (`title-thumbnail-rules.md` v5.7 mục 3.6, `thumb_layers.py`, `config.yaml thumb_layers`); làm thử E002 ở thư mục nháp, kho Drive giữ nguyên.
- 2026-12-08: Sếp chốt phân vai model v5.1 (Cách A, áp từ E006): hạ toàn bộ 9 phiên Opus 5.5 về mức `medium` (không còn Opus `high`); chuyển `ke-hoach-chuong` và `sua-noi-dung` sang `gemini-4-neon-medium` (sạch Điều 8); bổ sung luật cứng cấm gọi Opus sửa lỗi cơ học `plan_lint` (100% người chạy máy xử lý) (`core/config.yaml roles_v5`, `roles.py`, `pack.py`, `docs/pipeline.md` mục 12, `docs/decisions.md`).
- 2026-12-08: Sếp duyệt hết bộ luật dữ liệu tiêu đề/thumbnail R1-R14 (`research/thumb-title-rules-2026-12-08/report.md`): thumbnail khuyên 2-4 từ, không tông sốc/chết chóc, ưu tiên điều lạ có thật, một chủ thể, mặt người chỉ khi là chuyện, ≤ 1 con số, kiểm đa thiết bị (từ E007); tiêu đề xung đột bằng chi tiết, đề chết chóc bão hòa cần góc mới (từ E008); đổi thumbnail theo CTR từng nguồn, Test & Compare khi ≥ 3.000 lượt 48 giờ (áp ngay; E003 chờ số theo nguồn, không làm lại); kịch bản 1 câu mời đăng ký sau điểm giải tỏa, câu hỏi cuối, 8-10 s cuối là cầu nối không lời chào, nghe mù "độ thật"; kho thêm bình luận ghim, end screen, danh sách phát (từ E008). Hiến pháp 5.6, `title-thumbnail-rules.md` v5.8, sổ tay 1.27 A.12/C.5, `pipeline.md` mục 14, `config.yaml pack_v58`.
- 2026-12-08: Sếp chốt hạ ngưỡng dừng / chặn cứng ổ đĩa cho việc nặng (A9, `rz.disk_block`, `v4.heavy.disk_free_min_gb`) từ 20 GB xuống **10 GB** (giữ nguyên cảnh báo và xóa media sớm < 30 GB), áp ngay cho cả E006 và E007 (`docs/decisions.md`, `docs/pipeline.md`, `core/config.yaml`, `core/scripts/rz.py`, `core/scripts/doctor.py`, skill `giao-kho`).
- 2026-12-09: Sếp duyệt toàn bộ phương án tối ưu tốc độ + QC **v5.2 Final (F1–F10)** (`research/pipeline-v52-speed-qc.md`, áp từ **E008+**, không đụng E006/E007): F1 tập đang chạy không chờ luật (chặn `upgrade-core --kind sep` sau `4b` trừ khi có cụm `"chấp nhận dừng tập"`), F2 tự động dự phòng `cx/gpt-6.2-sol` → `gemini-4-neon-high` khi lỗi 2 lần (ngoại lệ đứng sẵn Điều 8, ghi `fallback: true`), F3 săn ảnh NASA PD đúng sự kiện + cảnh báo `stand_in` > 15%/chương, F4 đồng bộ 3 câu hỏi mục 13 ảnh ghép + `plan_lint` chặn `stand_in` ở câu tên riêng/mốc giờ + kiểm người nói và cắt giữa từ Whisper ở tiếng gốc, F5 chạy lệch pha 5–6 giờ (`doctor.py` cảnh báo 2 tập cùng bước `4c–4e`), F6 trần 2 lượt/asset AI + tự `--soften`, F7 `ledger_main` gộp đẩy `lexicon.yaml`/`lexicon-heard.yaml` về `main` + `caps.voice: 3` có điều kiện giảm lỗi nặng, F8 thumbnail + nháp metadata song song sau giọng, F9 sửa `metrics` (`step`/`time_min`/`chet_phut`) + `heavy_slot` ghi phút chờ, F10 lưới an toàn E008 cho `ke-hoach-chuong` bằng Neon Medium (`docs/pipeline.md` mục 15, `docs/decisions.md`, `core/config.yaml v52`).
- Đang chờ (chi tiết ở `docs/decisions.md`):
  - Thư viện nhạc (Chrome cần một tài khoản có kênh YouTube, kênh nào cũng được).
  - Banner; tên và bộ áo của kênh 2-3. Thư viện nhạc mở rộng (18 bài trong thư viện, đếm 2026-12-07; mục tiêu 40-60). (Logo R chốt 2026-12-06, đã gắn vào video từ E002.)
  - Shorts: chưa làm.
