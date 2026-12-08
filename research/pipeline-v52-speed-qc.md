# QC phương án tối ưu tốc độ v5.2 (2 vòng, Opus 5.5) và Phương án v5.2 Final

- Ngày: 2026-12-09. Người QC: Opus 5.5 (worker độc lập, task_b3e5cd708ad1). Chỉ nghiên cứu, không sửa `core/`, `docs/`, `.agents/`.
- Nguồn đo (dữ liệu thật, không ước miệng):
  - E006: `razorbill/episodes/E006_gemini6-7/` (`log.md` 303 dòng sự kiện, `status.yaml metrics`, `qa/gates.jsonl`, mtime `build/chunks/`).
  - E007: `e007-raumzeugen/episodes/E007_parmitano-eva23/` (như trên; **chưa xong**: lúc 01:33 ngày 09/12 ch03, ch05 còn trượt chấm chương).
  - `core/config.yaml` (v4.heavy, roles_v5, pack_max_tokens, caps), `docs/pipeline.md` mục 11-14, `docs/decisions.md` (2026-12-07/08), `core/scripts/{voice,deliver,heavy,ledger_main,gemini_run}.py`, `git log` main 07-09/12.
- Cách đo: ghép mốc giờ của `log.md` + `qa/gates.jsonl`, tìm khoảng lặng ≥ 25 phút, đối chiếu với commit main cùng giờ để biết tập đang chờ gì.

---

## 0. Thời gian thật E006 và E007 (đo từ log)

### 0.1 Bảng giai đoạn (phút, giờ đồng hồ thật)

| Giai đoạn | E006 (Gemini 6/7, 18,8 phút, 8 chương, 164 cảnh) | E007 (Parmitano, 22,1 phút, 11 chương, 239 cảnh) |
|---|---|---|
| Chờ Sếp duyệt đề/tiêu đề (ngoài sản xuất) | 344 (01:28 → 07:12) | 0 (mở 10:55 sau duyệt) |
| Tư liệu + brief + facts + phiếu lời hứa | 155 (07:13 → 09:48; 2 lượt fact-check) | 30 (10:55 → 11:25) |
| Kịch bản + bảng phủ + cổng kịch bản lượt 1 | 77 (09:48 → 11:05) | 154 (11:22 → 13:56; coverage 27 SAI lượt 1) |
| **Chết: GPT/Codex hỏng → chờ ngoại lệ Sếp + chuyển 9router** | **300** (11:05 → 16:05; việc thật chỉ ~15 phút sửa kịch bản lúc 14:08) | (đã chuyển sang wrapper Neon bằng ngoại lệ Sếp 11:35, không chết) |
| Thử tên + giọng (đến cổng giọng ĐẠT) | 57 (16:20 → 17:17; 6 lượt thử tên, 4 lượt giọng) | 58 (14:10 → 15:08; 4 lượt thử tên, 6 lượt giọng) |
| Kế hoạch cảnh (song song theo chương) + sửa gộp | 93 (16:54 → 18:27; 8 phiên song song + Opus sửa gộp 35 phút) | **25** (15:08 → 15:33; 11 phiên song song) |
| Vòng ảnh AI (asset) | ~63 (17:57 → 18:29 và 20:41 → 21:12; 12 lượt, 11 trượt) | 44 (15:41 → 16:25; 13 lượt) |
| **Chết: chờ phân vai v5.1 (commit a30682c 20:36) rồi upgrade-core** | **128** (18:29 → 20:37) | **179** (17:42 → 20:41) |
| Soi ảnh ghép (sheet) | 58 (21:12 → 22:10; 30 → 8 → 3 → 0 sửa) | 118 (16:25 → 17:42 và 20:41 → 21:22; 142 → 100 → 66 → 20 → 8 → … → 0) |
| Render lượt đầu (từ mtime chunk) | ~32 (22:15 → 22:47) | ~50 (21:25 → 22:14) |
| Render + chấm chương đến hết vòng | 170 (22:14 → 01:04) | ≥ 251 (21:24 → 01:33+, **chưa xong**) |
| Thumbnail | 28, **song song** (16:24 → 16:52) | 73, **trên đường găng** (23:01 → 00:14, vì chờ luật v5.8 nâng lúc 22:58) |
| Bản cuối + chốt | 25 (01:04 → 01:29) | chưa tới |
| **Tổng từ lúc duyệt tới chốt** | **1.097 phút = 18,3 giờ** | **≥ 880 phút = 14,7 giờ, chưa xong** (dự ~16 giờ) |
| Trong đó chết rõ ràng (chờ luật/hạ tầng) | **428 phút = 39%** | **≥ 179 phút = 20%** (+ 3 lần upgrade-core giữa vòng chấm chương) |

`status.yaml metrics` E006 tự đo: `tong_phut 1438`, `lam_that_phut 471`, `cho_phut 970`, 4 lần nâng core (2 trước, 2 sau render). E007: `cap_bonus` voice 3, sheet 4, thumbnail 1, chapter 1 (9 lần MrBeast gỡ cờ), `first_pass_sheet_fail 0,597`, `time_min` rỗng và `step: 4b-ke-hoach` sai thực tế (lỗi ghi số, mục B9).

### 0.2 Số lượt lặp (nguồn `gates.jsonl`)

| Cổng | E006 | E007 |
|---|---|---|
| Chấm chương lượt đầu trượt | 5/8 | **9/11** (6 chương có 3-4 lỗi nặng) |
| Soi ảnh ghép lượt 1: cảnh phải sửa | 30 (18%) | **142 (60%)** |
| Asset AI | 12 lượt, 11 trượt | 13 lượt |
| plan_lint | 52 lượt, 34 trượt | (người chạy máy) |
| Thumbnail vidIQ/GPT/Carbon | 3 vòng | 4 vòng, vượt trần (2 lần MrBeast duyệt thêm) |
| Nâng core giữa tập | 4 (`sep` ×3, `chan` ×1) | 4 (`sep` ×4) |

### 0.3 Nguyên nhân lỗi chương E007 (đọc phiếu `qc-chapter_ch03/04/05`)
Gần như toàn bộ lỗi nặng là **"hình không khớp lời"** chứ không phải lỗi kỹ thuật: ảnh đứng thay khác sự kiện/khác năm (Soyuz thay Nauka, đầu máy kéo tên lửa ở Baikonur giữa đoạn tiếng gốc Parmitano), cảnh EVA nắng gắt khi lời kể bóng tối sau 13:09 UTC, ảnh Parmitano chụp selfie đúng câu "người không nhìn thấy gì", sa bàn đặt nước sai chỗ, phụ đề tiếng gốc gán nhầm người nói (Cassidy/Parmitano), tiếng gốc cắt cụt "Terminate". Log `rà nguyên nhân` (21:07) tự ghi: *"kế hoạch cảnh ban đầu ưu tiên ghép ảnh sẵn thay vì tải ảnh NASA PD đúng sự kiện và trang báo cáo NASA MIB 2014 gốc"*. E007 có `video_ratio 0,208`, `still_ratio 0,558`: đề ít video thật, kế hoạch lấp bằng ảnh đứng thay. Soi ảnh ghép (GPT) cho qua nhiều cảnh mà Neon High ở chấm chương đánh nặng → **hai người chấm khác tiêu chí, sửa hai lần**.

---

## 1. VÒNG QC 1: phản biện 5 mục nháp v5.2

### Mục 1. Đóng băng core khi tập đã vào bước dựng
- **Đúng hướng, nhưng bắt sai chỗ và ước sai cơ chế.**
  - Bản thân lệnh upgrade-core tốn vài phút. Thứ tốn thật là **tập dừng chờ luật mới được làm xong**: E006 chờ 128 phút, E007 chờ 179 phút cho v5.1; E007 thumbnail bị đẩy ra sau render vì chờ v5.8 (73 phút trên đường găng). Đóng băng mà tập vẫn "đợi luật mới cho chắc" thì không tiết kiệm gì.
  - Thời gian chết lớn nhất (300 phút E006) xảy ra **ở bước kịch bản, trước bước dựng**, do hạ tầng chấm (Codex/GPT 6.2 sol) hỏng, phải chờ Sếp cho ngoại lệ rồi chờ main chuyển sang 9router. Mục 1 không chạm vào ca này.
- **Xung đột luật**: luật cứng 17 hiện cho phép Sếp "ghi rõ áp cho tập X". Cả 8 lần nâng core của E006/E007 đều thuộc loại `sep` (Sếp ghi rõ) hoặc `chan`. Muốn cấm cứng sau bước dựng thì **phải Sếp tự cam kết** không áp luật mới vào tập đang dựng; máy hay MrBeast không tự đặt được.
- Kết luận vòng 1: **Sửa**. Giữ đóng băng, mở rộng thành "tập đang chạy không bao giờ chờ luật mới", và thêm đường lui hạ tầng tự động (xem F1, F2).

### Mục 2. Gộp `ke-hoach-chuong` thành 3 phiên; tự `--soften`; trần 8-10 asset AI
- **2a. Gộp 3 phiên: bỏ.**
  - Dữ liệu ngược với giả định: E007 chạy **11 phiên song song mất 25 phút**; E006 8 phiên ~58 phút. Song song theo chương đã là cách nhanh nhất; gộp lại thì mỗi phiên dài gấp 3-4 lần, tổng thời gian tăng.
  - **Vượt `pack_max_tokens = 60.000`**: gói từng chương E006 từ 9,7k đến **36,7k** (ch05), E007 từ 10,6k đến 26,3k token. 3-4 chương mỗi gói ra 60-100k, phải cắt ứng viên, chất lượng chọn cảnh giảm đúng ở chỗ đang yếu (khớp lời).
  - Lợi thật của việc gộp là nhìn được lặp ảnh giữa các chương. Cái đó đã có `plan_lint` (lặp, A-B-A) và bước sửa gộp, không cần gộp phiên.
- **2b. Tự chạy `check_cutout --soften` sau `gen_images`: giữ, tác động nhỏ.** Log cho thấy `--soften` đã chạy (17:56, 20:55, 21:00), mỗi lần vài giây. Tự động hóa chỉ bớt một lượt người chạy máy quên, cỡ 5-10 phút mỗi tập.
- **2c. Trần 8-10 asset AI/tập: bỏ ở dạng này.**
  - Xung đột luật Sếp chốt 2026-12-07: nền sa bàn **luôn do 9router tạo**, chủ thể không có ảnh thật/3D NASA thì 9router tạo. Với đề ít tư liệu (E007 video 20,8%, tiền lệ E005 sàn 55%), số asset cần cho phần minh họa ≤ 25% có thể vượt 10. Trần cứng sẽ đẩy kế hoạch về **ảnh đứng thay**, đúng nguyên nhân lỗi chương số 1 của E007.
  - Thứ tốn ở asset là **số lượt sửa prompt cho 1 asset** (E006: M12, M35, M46 mỗi cái 5-8 lượt), không phải số asset. Thay bằng trần lượt cho từng asset (F5).

### Mục 3. Quét tên riêng vào `--audition` 1 lần, lưu `core/lexicon.yaml`; `caps.voice 2 → 3`
- **3a. "Quét 1 lần trước TTS": đã có.** `voice.py --audition` (từ E003) đã lấy `terms.txt`, khóa từ điển, viết tắt, chữ trộn số, thử mù bằng Neon High, ghi `core/lexicon-heard.yaml`. E006 thử 45 tên ở lượt 1, E007 thử 81 tên. Đề xuất này không mới.
- **Lỗ thật mà nháp bỏ sót: từ điển học được không về main.** Do luật cứng 16, mỗi tập sửa `core/lexicon.yaml` và `core/lexicon-heard.yaml` **trong worktree của tập**: main có 97/111 dòng, razorbill (E006) 109/158, e007 135/170. `ledger_main.py` không đẩy hai file này lên main, nên E008 học lại từ đầu những tên như "Gemini" (/dʒ/), "ISS", "ESA-*", "Houston". Đây là chỗ lợi thật của mục 3 (F6).
- **3b. `caps.voice 3`: giữ, tác động nhỏ.** Bốn lần gỡ cờ giọng (E006 17:06, 17:12; E007 14:52, 15:00, 15:04) đều được MrBeast trả lời trong 0-5 phút. Nâng trần bớt việc cho MrBeast, gần như không bớt giờ. Kèm điều kiện: lượt 3 chỉ tự chạy khi số lỗi nặng giảm so với lượt trước.

### Mục 4. Thumbnail + metadata + bản dịch song song sau `voice`; tắt A14 mỗi tập
- **4a. Song song: giữ có sửa.**
  - E006 **đã làm** thumbnail song song (16:24-16:52, trước cả cổng giọng), nên không có lợi thêm. E007 mất 73 phút trên đường găng chỉ vì chờ luật v5.8; theo mục 1 sửa thì ca này tự hết.
  - Kiểm điều kiện đầu vào: thumbnail cần tiêu đề duyệt và ảnh nguồn (có từ bước tư liệu). Metadata cần mốc chương, lấy được từ giọng. Nhưng **bản dịch VI cần chữ trên hình, thẻ, chú thích, mà những thứ này chỉ có sau khi `edl.json` chốt** (`ban_dich.py` đọc `edl.json infocard`, `chapter_bars`). Mô tả và chương phải đối chiếu **thời lượng render cuối** (E006 `render-check 1127 s` so `est 18,8`). Vì vậy: thumbnail và nháp metadata chạy sau giọng; bản dịch và metadata chốt chạy sau khi các chương ĐẠT; `meta_check` chạy lại sau `render-check`.
  - `thumb_source_block` vẫn áp: ảnh nền thumbnail phải còn trong `edl.json`, nên khi đổi cảnh cần kiểm lại.
- **4b. Tắt A14: không có gì để tắt.** `docs/pipeline.md` mục 11 điểm 10 ghi A14 là **"đo ở E006, một lần"**. E007 không có `judge_variance.jsonl`. Phần tốn ở E006 là ~5 lượt Neon High chạy song song, ≈ 2 phút đồng hồ. "Đo định kỳ 5 tập/lần" là đổi quyết định tổng kết (MrBeast quyết), không làm nhanh hơn. Ghi nhận thêm: lượt đo ch01 ra 76 KHÔNG ĐẠT trong khi lượt cổng ra 87 ĐẠT. Người chấm dao động ±11 điểm, nên càng không nên bỏ đo.

### Mục 5. Dọn media + worktree ngay sau Drive khớp MD5; chạy 2 tập lệch pha
- **5a. Dọn ngay, bỏ điều kiện ổ: bỏ.**
  - Ổ hiện còn **19 GB trống / 228 GB**, trong khi worktree E006 + E007 chỉ chiếm **7,7 GB** (5,0 + 2,7). Ổ đầy là do thứ khác trên máy dùng chung (169 GB đã dùng), dọn sớm 2 tập này không giải quyết được.
  - B7 (Sếp duyệt 2026-12-08) đã cho xóa sớm khi Drive khớp md5 và ổ < 30 GB. Bỏ điều kiện ổ là **đổi luật Sếp**.
  - Rủi ro kiểu E005 LM-3 (sửa sau giao kho): `render --restore-chunks` dựng lại cache từ `final.mp4`, nhưng nguồn gốc (`media/raw`, clip, asset) đã mất thì không thay được cảnh lỗi, phải tải lại cả loạt.
  - Không có bằng chứng dọn sớm làm nhanh hơn, trừ khi đụng chặn cứng A9 (sự cố 23:39 ngày 08/12 đã xử lý bằng hạ ngưỡng 10 GB).
- **5b. Chạy lệch pha: giữ, tác động lớn.** Render và chấm chương của hai tập trùng nhau gần hết (E006 22:14 → 01:04, E007 21:24 → 01:33). Hàng đợi nặng xếp nối tiếp (chunk E006 bắt đầu 22:15, đúng lúc E007 vừa render xong lượt đầu lúc 22:14), và swap 4 GB đã treo `heavy_slot` của E006 tới khi nâng lên 8 GB lúc 00:00. Lệch pha khoảng 5-6 giờ đưa việc nặng của tập này vào lúc tập kia làm việc nhẹ (nghiên cứu, kịch bản, chỉ gọi API).

### Nút thắt lớn mà nháp bỏ sót (xếp theo phút mất)
1. **N1. Thời gian chết do đổi luật hoặc hạ tầng giữa tập**: 428 phút E006, ≥ 179 phút E007, tức 20-39% giờ đồng hồ. Gồm chờ ngoại lệ khi GPT/Codex hỏng, chờ v5.1, chờ v5.8, chờ nâng swap, chờ hạ A9.
2. **N2. Kế hoạch cảnh "không khớp lời" ở đề ít tư liệu**: E007 sheet lượt 1 phải sửa 60% cảnh, 9/11 chương trượt lượt đầu, 3-4 vòng mỗi chương. Ước 150-200 phút lặp. Gốc ở **bước tư liệu**: không đi săn ảnh NASA PD đúng sự kiện và trang báo cáo gốc trước khi lập kế hoạch. E007 chỉ đi săn sau khi trượt (21:07).
3. **N3. Hai người chấm khác tiêu chí**: GPT soi ảnh ghép cho qua, Neon High chấm chương đánh nặng ở cùng loại lỗi (khớp lời, đúng thời điểm trong ngày, người nói tiếng gốc). Mỗi lỗi lọt qua sheet tốn một vòng render + nghe cả chương (~10-15 phút).
4. **N4. Phụ đề tiếng gốc gán người nói và điểm cắt**: lỗi máy bắt được (Whisper và tách người nói) nhưng đang để Neon High bắt ở chấm chương.
5. **N5. Vòng asset AI không có trần lượt mỗi asset**: E006 12 lượt, E007 13 lượt.
6. **N6. Từ điển phát âm không về main** (mục 3 ở trên).
7. **N7. Số đo tập sai**: E007 `step` và `time_min` không phản ánh thực tế. Không đo đúng thì không chứng minh được v5.2 nhanh hơn.
8. **Rủi ro mới chưa đo: v5.1 chuyển `ke-hoach-chuong` sang Neon Medium từ E008.** Cả E006 và E007 đều lập kế hoạch bằng Opus High (log ghi rõ). Chất lượng lượt đầu của Neon Medium chưa có số, có thể làm N2 nặng thêm.

---

## 2. VÒNG QC 2: Phương án Tối ưu Nhất (v5.2 Final)

### 2.1 Danh sách hạng mục (xếp theo tác động lớn → nhỏ)

| # | Hạng mục | So với nháp | Tiết kiệm ước (phút/tập, có căn cứ) | Ai duyệt |
|---|---|---|---|---|
| **F1** | **"Tập đang chạy không chờ luật"**: từ lúc mở tập tới lúc giao kho, mọi luật/core mới chỉ áp tập mở sau. Ngoại lệ duy nhất là lỗi chặn (`--kind chan`: API chết, ổ < 10 GB, swap treo), có số sổ lỗi. Không gỡ cờ "để chờ luật mới". `upgrade-core --kind sep` sau bước 4b bị máy từ chối, trừ khi lý do chép lời Sếp có cụm "chấp nhận dừng tập". | Sửa mục 1 (mở rộng từ "bước dựng" ra cả tập) | 130-300 (E006 128 + một phần 300; E007 179 + 73 thumbnail) | **Sếp** (thu hẹp quyền "ghi rõ áp cho tập" ở luật 17) |
| **F2** | **Đường lui hạ tầng có sẵn, không chờ người**: duyệt trước một chuỗi dự phòng cho vai soi hình/kiểm chéo khi `cx/gpt-6.2-sol` lỗi 2 lần: Codex → 9router → Neon High (như ngoại lệ E007 11:35). Người chấm giọng/chương giữ nguyên. `roles.py` tự chuyển và ghi `log.md`; MrBeast chỉ đọc báo cáo. | Bổ sung mới | 0-300 (E006 mất 300 phút cho đúng ca này; tần suất chưa rõ) | **Sếp** (ngoại lệ đứng sẵn cho Điều 8 / phân vai) |
| **F3** | **Săn tư liệu đúng sự kiện trước khi lập kế hoạch**: ở bước `tu-lieu`, với mỗi đoạn của `coverage.md` loại "đúng" mà chỉ có ảnh, bắt buộc tra kho ảnh NASA theo ngày/sứ mệnh (số S-/ISS0xx-E-), trang báo cáo gốc (MIB, PAO), và đánh dấu `time_of_day`/`event_date` cho từng ảnh. `coverage.py` cảnh báo khi ảnh `stand_in` > 15% thời lượng một chương. | Bổ sung mới | 60-150 ở đề ít tư liệu (E007 sheet 142 → 0 mất ~118 phút + vòng chương) | MrBeast (sổ tay B, skill `tu-lieu`) |
| **F4** | **Đồng bộ tiêu chí sheet với chấm chương**: tờ luật soi ảnh ghép của GPT dùng đúng mục 13 "Khớp lời" của `review-brief.md`, kèm câu lời của cảnh (đã có trong ảnh ghép) và 3 câu hỏi bắt buộc cho cảnh `stand_in`/ảnh tĩnh: đúng vật? đúng thời điểm (ngày/đêm, trong/ngoài trạm)? đúng sắc thái? `plan_lint` thêm: cảnh `stand_in` không được nằm ở câu có tên riêng hoặc mốc giờ. Máy bắt tiếng gốc: đổi người nói trong phụ đề phải khớp `oton.yaml speakers`, điểm cắt không cắt giữa từ (Whisper). | Bổ sung mới | 60-120 (bớt 1-2 vòng chấm chương ở 5-9 chương) | MrBeast (`review-brief`, `plan_lint`) |
| **F5** | **Chạy 2 tập lệch pha 5-6 giờ**: tập B chỉ vào render khi tập A đã qua chấm chương. Điều phối xếp theo `heavy.py status`. | Giữ mục 5b | 30-60 giờ chờ hàng đợi/swap; tăng sản lượng ngày, không rút một tập | MrBeast |
| **F6** | **Trần lượt mỗi asset AI = 2**: trượt lần 2 thì đổi cách theo B.5, gồm (a) vẽ bằng code/Remotion, (b) ảnh thật cắt nền, hoặc bỏ cảnh minh họa và dùng tư liệu. Không đặt trần số asset. Tự chạy `check_cutout --soften` ngay sau `gen_images`. | Sửa mục 2b + 2c | 20-40 | MrBeast (sổ tay B.5) |
| **F7** | **Từ điển phát âm về main sau mỗi tập**: `ledger_main.py <mã> --push` đẩy thêm `core/lexicon.yaml` và `core/lexicon-heard.yaml` (gộp theo khóa, không ghi đè). Tập mới mở từ origin/main nhận ngay, đúng luật 16 vì là tập sau. `caps.voice 3`, lượt 3 chỉ tự chạy khi lỗi nặng giảm. | Sửa mục 3 | 15-25 (bớt 2-3 lượt thử tên/giọng × ~5 phút) | MrBeast |
| **F8** | **Thumbnail + nháp metadata chạy song song ngay sau cổng giọng**. Bản dịch VI và metadata chốt chạy sau khi mọi chương ĐẠT, song song với ghép bản cuối; `meta_check` sau `render-check`. | Sửa mục 4a | 0-75 (0 với kiểu E006, 73 với kiểu E007 nếu chưa có F1) | MrBeast |
| **F9** | **Đo đúng để chứng minh**: `status.py metrics` lấy `step` và `time_min` từ cổng thật. Thêm `chet_phut` tách theo lý do (chờ luật, chờ người, chờ hàng đợi nặng). `heavy_slot` ghi phút chờ vào `log.md`. | Bổ sung mới | 0 (điều kiện để đo v5.2) | MrBeast |
| **F10** | **Thử Neon Medium lập kế hoạch ở E008 có lưới an toàn**: E008 ghi riêng `first_pass_sheet_fail` và tỉ lệ chương trượt lượt đầu. Nếu sheet lượt 1 > 35% hoặc > 50% chương trượt lượt đầu thì báo MrBeast cân nhắc trả `ke-hoach-chuong` về Opus Medium từ E009 (cần Sếp vì v5.1 là Sếp chốt). | Bổ sung mới (rủi ro v5.1) | Phòng mất 100-200 | MrBeast đo, Sếp quyết nếu đổi |
| — | Gộp `ke-hoach-chuong` 3 phiên | **Bỏ** (chậm hơn, vượt 60k token) | Âm | — |
| — | Trần 8-10 asset AI/tập | **Bỏ** (xung đột luật sa bàn 07/12, đẩy về ảnh đứng thay) | Âm về chất lượng | — |
| — | Tắt A14 mỗi tập | **Bỏ** (A14 vốn chỉ đo 1 lần ở E006) | 0 | — |
| — | Dọn media ngay, bỏ điều kiện ổ < 30 GB | **Bỏ** (đổi B7 của Sếp, không giải quyết ổ, rủi ro sửa sau kho) | 0 | — |
| — | Dọn worktree tập đã giao | **Giữ dạng nhẹ**: xóa worktree khi tập đã `published` hoặc quá 72 giờ sau giao và Drive khớp md5. Giữ nhánh `ep/` trên git. | 0 (vệ sinh) | MrBeast |
| — | Đóng băng core | **Giữ, gộp vào F1** | — | — |

### 2.2 Bảng thời gian dự kiến (phút, tính từ lúc Sếp duyệt đề và tiêu đề)

| Bước | E006 thật | E007 thật | v5.2 Final (đề đủ tư liệu kiểu E006) | v5.2 Final (đề ít tư liệu kiểu E007) | Căn cứ |
|---|---|---|---|---|---|
| Tư liệu + brief + facts + lời hứa | 155 | 30 | 90-150 | 120-180 (+F3 săn ảnh đúng sự kiện) | E006 2 lượt fact-check; F3 dời công từ sau ra trước |
| Kịch bản + bảng phủ + cổng | 77 | 154 | 80-110 | 110-150 | Không đổi luồng |
| Chết vì hạ tầng/luật | 428 | ≥ 179 | 0-30 | 0-30 | F1 + F2; còn lại là lỗi chặn thật |
| Thử tên + giọng | 57 | 58 | 35-45 | 40-50 | F7 |
| Kế hoạch cảnh song song + sửa gộp | 93 | 25 | 40-70 | 40-70 | Neon Medium chưa có số (F10) |
| Asset AI | ~63 | 44 | 25-40 | 25-40 | F6 |
| Soi ảnh ghép | 58 | 118 | 40-55 | 50-80 | F3 + F4 |
| Render + chấm chương (tới hết vòng) | 170 | ≥ 251 | 110-150 | 150-200 | F4 bớt 1-2 vòng; render lượt đầu 30-50 phút giữ nguyên |
| Thumbnail | 28 (song song) | 73 (đường găng) | 0 trên đường găng | 0 trên đường găng | F8 |
| Bản cuối + chốt + giao | 25 | — | 30-40 | 30-40 | Gồm bản dịch, meta chốt |
| **Tổng** | **1.097 (18,3 giờ)** | **≥ 880 (≥ 14,7 giờ, chưa xong)** | **≈ 450-690 (7,5-11,5 giờ)** | **≈ 565-840 (9,5-14 giờ)** | |

Nói thẳng:
- Phần lớn mức giảm (E006 −7 giờ) đến từ **bỏ thời gian chết** (F1, F2), không đến từ chạy nhanh hơn. Các cải tiến làm việc (F3-F8) gộp lại chỉ bớt khoảng 2-4 giờ.
- Đề ít tư liệu vẫn sẽ ≥ 9,5 giờ. Muốn nhanh hơn phải lọc ngay ở bước chọn đề, tức phiếu đề có sàn tư liệu đề nghị (đã có).
- **2 tập/ngày** chỉ đạt khi: (1) chạy lệch pha (F5), (2) mỗi tập ≤ 11 giờ và không có thời gian chết, (3) duyệt đề/tiêu đề có sẵn hàng chờ (E006 chờ 344 phút để duyệt). Trên Mac mini 16 GB dùng chung, mức đáng tin là **1,5 tập/ngày**. 2 tập/ngày chắc chắn vẫn cần phần cứng (K1 trong `research/pipeline-v4-proposal.md`).

### 2.3 Rủi ro chất lượng và chốt chặn

| Rủi ro | Hạng mục | Chốt chặn |
|---|---|---|
| Tập chạy theo luật cũ trong khi luật mới tốt hơn | F1 | Luật mới áp từ tập mở sau (đã là luật 17). Tập nhận lỗi chặn qua `--kind chan`. Báo cáo tập ghi "luật chưa áp" để Sếp biết. |
| Người chấm dự phòng (Neon High) dễ tính hơn GPT ở soi hình | F2 | Chỉ dùng khi GPT lỗi 2 lần. Đánh dấu `fallback: true` trong `gates.jsonl`. Ở bản cuối, Neon High xem lại những cảnh đã duyệt bằng người dự phòng. |
| F3 làm bước tư liệu dài thêm | F3 | Chỉ bắt với đoạn "đúng" chỉ có ảnh. Trần 45 phút. Còn thiếu thì ghi `stand_in` có lý do, hoặc đổi sang minh họa. |
| F4 làm sheet chặt hơn, thêm vòng sheet | F4 | Vòng sheet rẻ (~5-12 phút) so với một vòng render + nghe chương (~10-15 phút mỗi chương). Giữ `caps.sheet 2`. |
| Trần 2 lượt asset làm minh họa xấu đi | F6 | Cách thay là vẽ code/Remotion hoặc ảnh thật cắt nền, đều đã có trong B.5. GPT vẫn soi "đúng chi tiết". |
| Lexicon gộp lên main đè cách đọc đúng của tập khác | F7 | Gộp theo khóa. Trùng khóa khác giá trị thì không gộp và báo MrBeast. `lexicon-heard` giữ mã băm cách đọc. |
| Bản dịch/metadata lệch bản cuối | F8 | Bản dịch và meta chốt chạy sau khi chương ĐẠT. `deliver.py` đã chặn khi thiếu bản dịch. `meta_check` sau `render-check`. |
| Neon Medium lập kế hoạch kém hơn Opus | F10 | Ngưỡng báo ở E008 (sheet lượt 1 > 35%, chương trượt lượt đầu > 50%). |
| Hai tập lệch pha mà điều phối quên | F5 | `doctor.py` cảnh báo khi 2 tập cùng ở bước 4c-4e. |

### 2.4 Xung đột luật cần Sếp duyệt ngoại lệ hoặc sửa luật
1. **F1 thu hẹp luật cứng 17**: Sếp không "ghi rõ áp cho tập X" sau bước 4b nữa, trừ khi chấp nhận dừng tập. Sếp cam kết, máy chặn.
2. **F2 ngoại lệ đứng sẵn về phân vai (Điều 8 / v5.1)**: chuỗi dự phòng soi hình `cx/gpt-6.2-sol` → Neon High tự kích hoạt, không cần xin từng lần như E007 lúc 11:35.
3. **F10 (chỉ khi số E008 xấu)**: trả `ke-hoach-chuong` về Opus Medium, tức đổi v5.1 Cách A.
4. **Không đề xuất** đổi B7 (dọn sớm), luật sa bàn 2026-12-07 (trần asset) hay A14. Các mục nháp có đụng tới những luật này đều đã bỏ.
- Các hạng mục còn lại (F3-F9, caps, sổ tay, `review-brief`, `plan_lint`) thuộc quyền MrBeast theo AGENTS.md mục "Ai điều phối".

### 2.5 Phạm vi file nếu Sếp gật đầu (áp từ E008, luật 17)
- `core/config.yaml`: khối `v52:` (from: 8, `stand_in_max_ratio_ch 0.15`, `asset_retry_max 2`, `fallback_review` chuỗi model), `caps.voice 3`.
- `core/scripts/status.py`: chặn `upgrade-core --kind sep` sau 4b khi thiếu cụm chấp nhận dừng tập (F1); `metrics` sửa `step`/`time_min`, thêm `chet_phut` theo lý do (F9).
- `core/scripts/roles.py` + `gpt_review.py` + `facts_xcheck.py` + `coverage.py --review`: tự lui sang người chấm dự phòng, ghi `fallback` (F2).
- `core/scripts/coverage.py`, `plan_lint.py`: cảnh báo `stand_in` theo chương; `stand_in` không ở câu có tên/mốc giờ; kiểm người nói và điểm cắt tiếng gốc (F3, F4).
- `core/scripts/gen_images.py` / `prep_assets.py`: tự `--soften`, đếm lượt mỗi asset (F6).
- `core/scripts/ledger_main.py`: đẩy và gộp `lexicon.yaml`, `lexicon-heard.yaml` (F7).
- `core/scripts/rz.py` (`heavy_slot`): ghi phút chờ vào `log.md` (F9). `doctor.py`: cảnh báo 2 tập cùng bước nặng (F5).
- `core/tests/`: test cho từng máy chặn mới.
- `docs/review-brief.md` (soi ảnh ghép dùng mục 13 cho GPT), `docs/craft-playbook.md` B.5 (trần lượt asset) và B.1 (săn ảnh đúng sự kiện), `docs/pipeline.md` mục 15 mới "v5.2", `docs/decisions.md`, `AGENTS.md` trạng thái + luật cứng 17.
- Skill: `san-xuat-tap` (lệch pha, không chờ luật), `tu-lieu` (F3), `dung-tap` (F4, F6), `giong` (F7), `qc-tap` (F8), `giao-kho` (F7).
- Không đụng: `docs/channel-dna.md`, `docs/card-rules.md`, `docs/title-thumbnail-rules.md`.

### 2.6 Cách nghiệm thu v5.2 (đo ở E008-E009)
- `chet_phut` ≤ 30. Tổng từ lúc duyệt ≤ 11,5 giờ (đề đủ tư liệu) hoặc ≤ 14 giờ (đề ít tư liệu).
- `first_pass_sheet_fail` ≤ 25%, chương trượt lượt đầu ≤ 50%, `final_score` ≥ 85 (không đổi ngưỡng chất lượng).
- Không giảm `real_ratio` dưới sàn. Không tăng `still_ratio` vì cắt asset.
