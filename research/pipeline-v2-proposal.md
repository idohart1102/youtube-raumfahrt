# Phương án luồng sản xuất v2 cho Raumzeugen (bản trình duyệt)
Người viết: Opus 5.5 (worker phân tích), 2026-12-05. Căn cứ: nhật ký và sổ cổng của E001 (`episodes/E001_apollo8-weihnachten/`), một phần E002, `docs/pipeline.md`, `docs/error-log.md`, `docs/decisions.md`, `docs/topic-compass.md`, hiến pháp, skill và `core/`.
Trạng thái: **đề xuất, chưa áp**. Lúc viết không sửa `core/`, `AGENTS.md`, `docs/pipeline.md`, skill hay luật. QC độc lập bằng Fable 5.2: `research/pipeline-v2-qc-r1.md`, `research/pipeline-v2-qc-r2.md` (và r3 nếu chạy). Mục 5 cuối file ghi góp ý đã nhận và góp ý bị bác.

---

## Tóm tắt 1 trang cho Sếp

**Tập 1 mất bao lâu, vì sao chậm**
- Từ lúc mở tập tới lúc lên Drive: **17 giờ 25 phút** (02:02 → 19:27 ngày 05/12). Tìm tư liệu và viết kịch bản chỉ mất khoảng 1 giờ 25 phút.
- Thời gian mất chủ yếu ở 3 chỗ (có phần chồng nhau):
  1. **Chấm từng chương: khoảng 8 giờ 40 phút.** 10/10 chương trượt ngay lượt đầu. Trung bình mỗi chương chấm 4-5 lượt; chương 8 chấm **13 lượt** (khoảng 4 giờ) vì không có ảnh hợp lệ của Margaret Hamilton. Người chấm còn **không hội tụ**: mỗi lượt lại tìm ra lỗi mới ở chỗ chưa sửa (chương 8 điểm lên xuống 68-83 suốt 13 lượt).
  2. **Phát âm tên riêng**: 11 lượt nghe giọng, tạo giọng 33.800 ký tự trong khi kịch bản khoảng 13.700 (gấp 2,5 lần). Sai ở Houston, Lovell, MIT.
  3. **Chờ người quyết: khoảng 6 giờ**, gần hết nằm ở 2 lần dừng (4 giờ lúc ban đêm trước khi MrBeast nhận điều phối, và 1 giờ 36 phút). Máy gỡ cờ dừng 28 lần, nhưng 22 lần là áp ngay quyết định có sẵn (dưới 1 phút); số lần thật sự phải chờ người là khoảng 6-8, gồm 2 lần Sếp ghi ngoại lệ.
- Bỏ nhãn "Symbolbild" (như Sếp đã chốt) gỡ được khoảng 1/5 dòng lỗi chương, phần lớn là lỗi nhẹ, nhưng **chỉ khoảng 1/20 lỗi nặng**. Lỗi nặng thật là **hình không khớp lời** (sai người, sai sứ mệnh, sai thời điểm); trước đây gắn nhãn là chữa xong, nay phải đổi đoạn tư liệu. Vì vậy chọn hình đúng ngay từ đầu càng quan trọng.

**Đề xuất chính (5 việc)**
1. **Sếp duyệt đề và tiêu đề cùng một lúc, theo lô nhỏ**: hai lần mỗi tuần, mỗi lần 5-6 đề, mỗi đề kèm 3 tiêu đề; cần Sếp duyệt **ít nhất 7 đề mỗi tuần** (cộng 2 dự phòng) để đủ 1 tập/ngày. Có thêm "làn nhanh" cho đề đang nóng (1 đề, Sếp duyệt trong ngày). Đây là **chỗ duy nhất trong sản xuất cần Sếp**.
2. **Làm trước 2-3 tập**: tìm tư liệu, viết kịch bản, tạo giọng. Ngay bước tư liệu phải kiểm có hình thật của nhân vật và sự kiện chính; thiếu thì sửa kịch bản lúc đó, không đợi tới lúc dựng.
3. **Thử phát âm tên lạ trước khi tạo giọng cả tập** (mỗi tên một câu ngắn, nghe mù). Người chấm chương nhận danh sách tên đã duyệt, không được chê lại cách đọc đó.
4. **Cho máy bắt lỗi vặt trước người chấm** (cảnh quá ngắn hoặc quá dài, mặt bị cắt, khung cháy, cảnh trùng giữa các bản sao phim). **Lượt chấm lại tập trung vào lỗi cũ và các cảnh vừa sửa** (lỗi nặng mới ở đâu vẫn phải báo), để vòng chấm hội tụ.
5. **Bảng quyết định soạn sẵn** cho các lần dừng: chuyện nhỏ thì làm theo bảng MrBeast đã duyệt, chỉ hỏi khi lỗi nặng lặp lại. Mục tiêu: lần phải chờ người từ khoảng 6-8 xuống 1-2 mỗi tập.

**Dự kiến** (ước tính, phải đo lại ở E003-E005)
| | Tập 1 (đo thật) | Luồng mới (ước tính) |
|---|---|---|
| Từ khi có đề + tiêu đề tới Drive, tập 17-20 phút | 17,4 giờ | khoảng 9-13,5 giờ (phần dựng sau khi có giọng 6-8 giờ) |
| Như trên, tập 22-26 phút (mức chuẩn) | chưa có | khoảng 11-16 giờ (phần dựng 7,7-9,7 giờ) |
| Lần phải chờ người quyết | khoảng 6-8 (28 lần gỡ cờ) | 1-2 |
| Lượt chấm chương | 46 | 20-28 |
| Ký tự giọng đã tạo / ký tự kịch bản | 2,5 lần | ≤ 1,3 lần |
| Nhịp sản xuất | 1 tập trong 17 giờ | nhắm 1 tập/ngày (làm trước 2-3 tập nên các tập chồng nhau); 2 tập/ngày chỉ khi đo được ở E003-E005 |

**Rủi ro lớn nhất và cách chặn**
- **Mục tiêu kiếm tiền tính theo từng kênh.** Nếu chia 1 tập/ngày cho 2-3 kênh thì mỗi kênh chỉ có 20-30 video trong 2 tháng. Em đề xuất **2 tháng đầu dồn hết vào kênh Raumzeugen** (MrBeast quyết). Ngưỡng khó là **1.000 người đăng ký**: với tỉ lệ của kênh mẫu (0,8 người đăng ký trên 1.000 lượt xem) cần khoảng 1,2 triệu lượt xem; kể cả nâng lên 2-3 người/1.000 lượt vẫn cần 330-500 nghìn lượt. 4.000 giờ xem dễ hơn (ước khoảng 30-40 nghìn lượt xem, giả định chưa có số thật).
- **YouTube coi là "nội dung hàng loạt" (inauthentic content)** khi đăng mỗi ngày với giọng tổng hợp: giữ tư liệu thật làm hình chính, mỗi tập một câu chuyện và cấu trúc riêng, máy so độ giống giữa các kịch bản, không có đoạn mở đầu giống hệt nhau.
- **Bỏ nhãn Symbolbild mà người xem hiểu nhầm hình**: mặc định chọn hình đúng vật, đúng năm; lời đọc không gán ngày cho hình chỉ minh họa; sửa luôn câu trong mô tả kênh đang hứa "Symbolbilder im Bild" (hình minh họa được ghi ngay trên hình).

**Sếp cần quyết**
1. Duyệt đề + tiêu đề theo lô, 2 lần/tuần (mỗi lần 5-6 đề, cần duyệt ≥ 7 đề/tuần), có làn nhanh cho đề nóng: đồng ý không?
2. Việc đăng vẫn do Sếp: 1 tập/ngày nghĩa là khoảng 60 lần đăng trong 2 tháng, cộng gửi số Analytics sau 48 giờ. Sếp giữ việc này hay giao cho người khác? Mốc bắt đầu tính 2 tháng là ngày đăng tập đầu; trước đó còn chờ logo, banner và thư viện nhạc (`docs/decisions.md` mục Đang chờ).

Các việc khác trong phương án (bỏ nhãn trên hình, dồn sản lượng vào một kênh, Shorts) do MrBeast quyết theo quyền Sếp đã giao.

---

## 1. Rà soát E001

### 1.1 Dòng thời gian
Nguồn: `qa/gates.jsonl` (208 dòng), `qa/gemini_runs.jsonl`, `log.md`. Giờ máy ngày 2026-12-05.
| Bước | Từ | Đến | Thời gian | Vòng / lượt | Ghi chú |
|---|---|---|---|---|---|
| 1. Chọn đề | 04/12 | 05/12 02:02 | không đo (3 bản nháp, 3 vòng Gemini ở `research/qc-de-tap1-2026-12-04/`) | | E002 đo được 45 phút (`E002/status.yaml`) |
| 2a-3. Tư liệu, phiếu lời hứa, số liệu, facts, kịch bản | 02:02 | 03:26 | **84 phút** | promise 1 (ĐẠT 94); script-machine 5 (2 trượt); facts 2; script 3 (2 trượt) | Nhanh nhất cả luồng. Tư liệu 323 phút thô, khoảng 140 phút dùng được |
| 4a. Giọng | 03:37 | 08:06 | 4 giờ 29 phút (thực làm ~30 phút, **chờ 4 giờ**) | voice 5 lượt (4 trượt) | Dừng 03:49 → 07:50, ban đêm, trước khi MrBeast nhận điều phối (10:51) |
| 4b-4d. Kế hoạch cảnh, ảnh ghép, Pha 2 (lượt đầu) | 08:07 | 09:05 | ~60 phút | sheet vòng 1 trượt **73/159 cảnh (46%)**, vòng 2 trượt 28/156 | Cả ngày có 24 lượt sheet, 43 lượt plan-lint |
| 5. Thumbnail, metadata (song song) | 08:28 | 09:13 | ~45 phút | thumbnail 3, vidIQ 3, GPT 3 | Không nghẽn |
| 4e. Chấm từng chương | 09:13 | 17:54 | **8 giờ 41 phút** | **46 lượt Neon High**; 10/10 chương trượt lượt đầu; ch08 13, ch03 6, ch01 5 | Bên trong có: sửa giọng 11:33-13:22 (gồm 96 phút chờ), chuỗi ch08 ~4 giờ gồm chạy lại cổng kịch bản 5 lượt (lượt 4-8) và giọng 3 lượt |
| 6a-6c. Bản cuối, gói đăng, chốt | 18:08 | 18:58 | ~50 phút | final trượt 84,3; vs-reference trượt 67,3; package 2 | Qua bằng **ngoại lệ Sếp quyết** (ch08, final) và ngoại lệ Opus ghi theo lời Sếp (vs-reference) |
| 6d. Giao kho | 18:58 | 19:27 | ~30 phút | | Tải lên Drive |
| **Tổng** | 02:02 | 19:27 | **17 giờ 25 phút** | 208 dòng cổng, 83 lượt KHÔNG ĐẠT | |

Số tổng hợp khác:
- `gemini_runs.jsonl`: 82 lần gọi Gemini (67 Neon High), **306 phút** máy chấm; riêng chấm chương 166 phút (trung bình 3,6 phút/lượt). `status.yaml` ghi `gemini_calls: 86` (đếm cả lượt lỗi/thử lại; không khớp tuyệt đối với file chạy).
- `gpt_review.jsonl`: 122 bản ghi (102 trang ảnh ghép, 12 ảnh AI, 8 thumbnail); `status.yaml` ghi `gpt_calls: 33` (theo lượt chạy).
- vidIQ: 3 lượt chấm thumbnail trong `gates.jsonl`; `status.yaml` lại ghi `vidiq_calls: 0` (bộ đếm không được cập nhật).
- TTS 33.772 ký tự (cộng các dòng "giọng: … ký tự" trong `log.md`); lượt đầu 13.717 ký tự.
- `tokens_claude` và `time_min` **trống**. Không có số tiền thật cho khoản nào.
- Kết quả: 155 cảnh (128 clip, 23 ảnh tĩnh, 3 sa bàn, 1 màn đen), video 79,6%, 17:49 phút, bản cuối 84,3. Sếp xem: đạt.

### 1.2 Lỗi trong các lượt chấm chương (cách đếm)
Đếm mọi dòng bảng lỗi có cột mức "nặng"/"nhẹ" trong 46 file `qa/qc-chapter_*.md` (không gộp lỗi trùng giữa các lượt):
- **409 dòng lỗi, 67 dòng nặng.**
- Dòng có chữ "Symbolbild": 68/409 (17%), đa số là lỗi nhẹ. (Nhãn thời điểm kiểu "Foto: November 1968" đề xuất **giữ**, xem 1A, nên không tính vào phần mất đi.)
- Dòng **nặng** có chữ Symbolbild: 25/67. Đọc từng dòng (Fable vòng 2, em đọc lại xác nhận): chỉ **3 dòng thuần "thiếu nhãn"** (`qc-chapter_ch01_v1.md` mốc 01:00, 01:11, 01:29). 22 dòng còn lại là **hình không khớp lời** (Apollo 7 chiếu Saturn V của Apollo 8; gọi tên Joe Laitin chiếu nhân viên phòng điều khiển; thẻ Hamilton trên ảnh bàn phím), nhãn chỉ là một cách chữa được nhắc kèm.
- Vậy bỏ nhãn gỡ khoảng 1/5 dòng lỗi (đa số nhẹ) nhưng **chỉ khoảng 3-6/67 lỗi nặng**. Lượt đầu vẫn còn khoảng **21 lỗi nặng trên 10 chương**, chủ yếu hình không khớp lời, lặp tư liệu, thiếu hình nhân vật, khung cháy, mặt bị cắt. Bỏ nhãn còn làm mất cách sửa rẻ: hình sai năm trước đây gắn nhãn là xong, nay phải đổi đoạn.
- Lỗi nặng về phát âm: 3 dòng (Houston ch01 v2, MIT ch08 v5, Lauren ch08 v10).
- Điểm không hội tụ: ch08 71 → 73 → 68 → 71 → 81 → 80 → 81 → 69 → 75 → 74 → 83 → 79 → 80; ch03 66 → 76 → 74 → 69 → 74 → 88. Mỗi lượt người chấm mới nhìn lại toàn chương và tìm lỗi mới.

### 1.3 Điểm nghẽn lớn nhất, xếp theo thời gian mất
Các dòng có chồng nhau: dòng 2 và phần chờ của dòng 4 nằm bên trong dòng 1.
| # | Điểm nghẽn | Thời gian mất | Nguyên nhân gốc |
|---|---|---|---|
| 1 | **Vòng chấm chương** | 8 giờ 41 phút, 46 lượt (gồm dòng 2) | Gửi chấm khi còn lỗi máy bắt được; hình chọn sai từ đầu; người chấm không hội tụ (lỗi nặng mới sinh ra ở chính cảnh vừa thay, ví dụ ch03 mốc 01:40 và 01:53 trượt ở lượt 3, 4, 5 với ba hình khác nhau). Ngưỡng 85 chỉ gây 2/37 lượt trượt (0 lỗi nặng: ch01 lượt 3, ch07 lượt 3); 35 lượt còn lại trượt vì lỗi nặng |
| 2 | **Chương 8 thiếu hình nhân vật chính** | ~4 giờ, 13 lượt, kịch bản 5 lượt, giọng 3 lượt | Bước tư liệu không kiểm hình Hamilton trước khi viết (sổ lỗi 39) |
| 3 | **Chờ người quyết** | ~5,9 giờ: 240 + 96 phút ở 2 lần dừng (03:49 → 07:50, 11:42 → 13:18) và ~19 phút ở 2 lần Sếp ghi ngoại lệ; 26 lần gỡ cờ còn lại cộng ~19 phút (22 lần dưới 1 phút, là áp quyết định có sẵn) | Lần dừng dài nhất đã hết từ khi MrBeast nhận điều phối. Bảng soạn sẵn chủ yếu **giảm số lần phải chờ người** (khoảng 6-8 → 1-2) và tiết kiệm thêm khoảng 0,5-1,5 giờ |
| 4 | **Phát âm tên riêng** | ~2 giờ làm, 11 lượt nghe, TTS gấp 2,5 lần | Từ điển chưa nghe thử trước; sửa theo cụm làm các đoạn lệch nhau (sổ lỗi 34, 37); hai cổng cùng model chấm lệch nhau (cổng giọng cho qua, chấm chương chê MIT) |
| 5 | **Ảnh ghép trượt nhiều ở vòng 1** | 73/159 cảnh; 24 lượt sheet cả ngày | Nhãn và chọn đoạn sai ngày, sai vật; Opus chọn từ ảnh ghép thô 15 giây/ô, không có danh mục cảnh ghi ngày, vật, chất lượng. Bỏ nhãn chỉ gỡ phần nhãn; phần chọn sai vẫn còn |
| 6 | **Lặp tư liệu, ảnh tĩnh dồn ở đầu tập** | 2 lỗi nặng ở bản cuối, 34,5% ảnh tĩnh ở 6 phút đầu | Máy đã có kiểm clip chồng nhau trong cùng nguồn (`plan_lint.py`) và, từ commit 27d3a09, ảnh lặp + tỉ lệ video theo 6 phút. **Còn hở**: cùng một cuộn phim có nhiều bản sao (F01, F02, F03) nên máy không thấy trùng |
| 7 | **Lỗi hình máy bắt được nhưng người chấm phải bắt** | gộp trong dòng 1 | Chưa có kiểm máy cho mặt người bị cắt, khung cháy/mờ ở điểm cắt, cảnh < 1,5 giây, cảnh tư liệu dài trên 12 giây (`review-brief.md:79`) |
| 8 | **Lỗi công cụ** (drawtext, User-Agent, dò viền, mix.wav 24,6 GB đầy ổ) | ~1 giờ | Sổ lỗi 31-36; còn mở: 14, 30-35, và mục 36 thứ hai (QUELLEN in hai lần) |
| 9 | **Không đo** thời gian, token, tiền | gián tiếp | `time_min`, `tokens_claude` trống; bộ đếm `vidiq_calls` sai |

### 1.4 Lỗi lặp lại (từ 2 lần trở lên)
- Thiếu hoặc lệch nhãn Symbolbild: ảnh ghép, 6/10 chương, bản cuối. Hết khi bỏ nhãn.
- Tên tiếng Anh đọc sai hoặc không đều: Houston (3 vòng sửa), Lovell, Slayton, Laitin/Leyton, MIT, Genesis.
- Lặp ảnh và clip: LM-3 ba lần, ảnh tổ bay hai lần, sa bàn hai lần, cùng đoạn Mặt Trăng ở hai bản sao phim.
- Điểm vào clip trúng khung mờ hoặc cháy (ch01 00:51; bản cuối 3:02, 3:19).
- Tên chương đè nhãn hoặc thẻ.
- Sửa ở chương sau kéo theo sửa kịch bản, giọng, trộn âm (chuỗi ch08).

### 1.5 Chất lượng còn yếu (so với kênh mẫu)
Không gọi thêm vidIQ (không tốn credit); dùng số ở `docs/reference-dna.md`, `docs/niche-brief.md`.
- **6 phút đầu yếu**: kể biên niên, tiếng gốc đầu tiên tới chương 3; ảnh tĩnh ~35% đoạn 0-6 phút (vs-reference 67,3; sổ lỗi 41, 43). Video thắng của kênh mẫu ("Spinne ins All", 679k) giữ người xem bằng nhân vật và tiếng gốc sớm. Đây là chỗ ảnh hưởng thẳng tới tỉ lệ giữ chân. Luật đã ghi (pipeline 6.10); máy đo tỉ lệ video theo 6 phút đã có; kiểm "tiếng gốc trong 6 phút đầu" chưa có.
- **Câu báo AI 01:01-01:25** làm chùng nhịp ngay sau đoạn mở. Đã bỏ từ E002.
- **Đúng thời đại**: không còn lỗi sai thời đại lớn. Điểm mạnh so với kênh bị chê "hình máy tính".
- **Thumbnail**: vidIQ 81-82, sát ngưỡng 80.
- **Chuyển đổi đăng ký**: kênh mẫu 985 sub trên 1.184.189 view (0,83/1.000), view dựa vào một hit rồi nguội. Đây là rủi ro lớn nhất với mục tiêu 2 tháng, lớn hơn chất lượng dựng.

---

## 2. Luồng mới đề xuất (bộ máy bản 5)

### 2.1 Nguyên tắc
1. **Giữ nguyên luật nội dung**: hiến pháp; Neon High giữ 4 cổng tiếng Đức; Opus giữ 7 khâu; người làm không tự chấm; không render lại cả tập; chỉ người chấm được phép ghi ĐẠT; Opus không ghi ngoại lệ ở cổng Neon High.
2. **Sửa lỗi ở bước rẻ nhất**: thiếu hình thì sửa ở kịch bản; tên đọc sai thì sửa trước khi tạo giọng; lỗi máy bắt được thì máy bắt trước người chấm.
3. **Người chấm chỉ chấm cái máy không chấm được**, và lượt chấm lại phải hội tụ.
4. **Làm trước 2-3 tập ở đầu luồng, làm từng tập ở cuối luồng.**
5. **Mọi lần dừng có phương án soạn sẵn**, MrBeast duyệt bảng một lần.
6. **Dọn ở mọi bước** (luật cứng 13) và xóa media 12 giờ sau giao kho: giữ nguyên.

### 2.2 Ba tầng chạy song song
```
Tầng A (2 lần/tuần + làn nhanh)  Quét sóng + vidIQ ──> Phiếu 5-6 đề, mỗi đề 3 tiêu đề ──> Sếp duyệt (≥ 7 đề/tuần)
Tầng B (2-3 tập đi trước)        Kiểm hình chính ──> facts ──> nháp kịch bản ──> bảng phủ (GPT soi) ──> cổng kịch bản ──> thử tên ──> giọng
Tầng C (từng tập)                Kế hoạch cảnh ──> máy (cắt, kiểm, ảnh ghép) ──> render chương ──> chấm chương ──> bản cuối ──> kho
```
- Tầng B giữ sẵn 2-3 tập "đã có giọng" chờ tầng C, không hơn (đề không quá cũ, ổ không quá đầy).
- Tầng C: **tuần tự từng tập** (Pha 1 của tập sau bắt đầu khi tập trước đã chốt). Máy render một tập một lúc. Song song nằm ở tầng B (tập sau làm tư liệu, kịch bản, giọng trong khi tập trước dựng). Cách này giữ được cửa sổ sửa code giữa hai tập ở tầng C.

### 2.3 Từng bước
| # | Bước | Làm | Chấm | Song song | Dọn (luật 13) | Thay đổi so với bản 4 |
|---|---|---|---|---|---|---|
| A1 | Quét sóng, kéo vidIQ, lọc đề | Neon Med quét; Sonnet vidIQ; **Opus lọc** | — | 2 lần/tuần; làn nhanh khi có sóng tin tức | — | Từ "mỗi tập" thành lô nhỏ; giữ ưu tiên sóng ≤ 3 ngày (`topic-compass.md` mục 2) |
| A2 | **Phiếu đề**: 5-6 đề; mỗi đề: sóng, số vidIQ, nhóm độ dài, **3 tiêu đề tiếng Đức kèm nghĩa tiếng Việt và điểm vidIQ**, tiêu đề đề xuất, kiểm nhanh tư liệu (có video thật của nhân vật/sự kiện chính chưa) | **Opus** (gộp đóng gói giai đoạn 1) | Neon Med chấm phiếu lời hứa | | — | Gộp duyệt đề và tiêu đề thành 1 lần; không trình đề thiếu hình chính |
| A3 | **Sếp duyệt** đề + tiêu đề; MrBeast chốt kênh đích | Sếp (qua MrBeast) | — | | — | Chỗ duy nhất trong sản xuất cần Sếp |
| B1 | Tư liệu, giấy phép; **kiểm hình nhân vật và sự kiện chính** | Neon Low tìm; máy tải (nền); Opus xem | Opus xem (như bản 4) | mỗi tập một phiên | `prune.auto` sau `footage.py`; nguồn loại giữ dòng `rejected:` | Thêm kiểm hình nhân vật chính (sổ lỗi 39) |
| B2 | Số liệu, brief, facts | Carbon Med; **Opus** brief | Neon Med facts | song song theo tập | — | Giữ |
| B3 | Nháp kịch bản Đức + bản lược Việt | **Opus** | máy A.9 | | — | A.9 thêm: tiếng gốc trong 6 phút đầu (kiểm ở kịch bản, trước khi tạo giọng); so độ giống với kịch bản các tập trong kho (đợt 1) |
| B4 | **Bảng phủ tư liệu theo đoạn lời** (như `E002/footage-coverage.md`) | Opus lập | **GPT 6.2 sol** soi (đoạn nào chưa có hình đúng vật, đúng thời điểm) | | — | Mới thành bước có người chấm. Đoạn THIẾU phải được rút hoặc đổi trước cổng kịch bản. Đoạn chỉ có hình minh họa thì lời không được gán ngày cụ thể cho hình |
| B5 | Cổng kịch bản | — | **Neon High** | | — | Giữ |
| B6 | **Thử tên** | máy lấy tên riêng, viết tắt, số lạ chưa ở trạng thái "đã nghe đạt" → 1 câu thử mỗi tên | **Neon High** nghe mù | gộp các tập đang ở tầng B | `prune.auto` xóa clip thử sau khi chốt | Biến cách làm tay của E002 (commit 606433a, d0025d8; giọng ĐẠT ở lượt 2) thành bước máy |
| B7 | Giọng cả tập | máy (TTS, Whisper so chữ) | **Neon High** cổng giọng | | `prune.auto` cuối `voice.py` | Sửa tên chỉ bằng mục từ điển chung, tạo lại mọi đoạn có tên đó một lượt |
| C1 | Kế hoạch cảnh (Pha 1) | **Opus** | máy lớp chặn 1 (mở rộng) | 1 tập/lúc | — | `plan_lint` thêm: cảnh < 1,5 giây, cảnh dài > 12 giây, tên chương đè thẻ; đổi luật "khác năm thì phải có nhãn" thành "khác năm thì phải khai `illustration: true` kèm lý do" (luật đúng thời đại vẫn có lớp máy); trùng giữa các bản sao phim ở đợt 2 |
| C2 | Máy: cắt clip, ảnh AI (nếu cần), **kiểm hình bằng máy** | máy | máy | | `prune.auto` cuối `prep_assets.py` | Mới: dò khung cháy/mờ/đen ở đầu và cuối clip, tự dời điểm vào; dò mặt người trên ảnh tĩnh để không cắt đầu |
| C3 | Ảnh ghép | máy | **GPT 6.2 sol** | | | Bỏ kiểm nhãn Symbolbild; với cảnh `illustration: true`, GPT phán "có gây hiểu nhầm với câu lời không"; giữ kiểm sai thời đại, sai vật rõ ràng, rác, logo, watermark |
| C4 | Pha 2 sửa gộp | Neon Med; Opus khi cần | lại C3 | | `prune.auto` | Giữ |
| C5 | Trộn âm, render chương | máy | — | render chạy nền | `prune.auto` cuối `render.py` | Giữ |
| C6 | Chấm chương | — | **Neon High**; tối đa 3 phiên cùng lúc | | bản sao gửi chấm trong `qa/runs/` | Lượt đầu chấm cả chương, ĐẠT khi ≥ 85 và 0 lỗi nặng (như cũ). **Lượt chấm lại có phạm vi**: người chấm nhận danh sách lỗi lượt trước + cảnh đã đổi (và cảnh kề) + từ điển "đã nghe đạt"; xem cả chương nhưng chỉ báo lỗi cũ còn hay hết, lỗi ở cảnh đã đổi, và **mọi lỗi nặng mới ở bất kỳ đâu**. Lỗi nhẹ mới ở cảnh không đổi được hoãn (ghi sổ, không sửa). Trước lượt chấm lại, **GPT 6.2 sol soi lại riêng các cảnh vừa thay** (ảnh ghép). ĐẠT khi mọi lỗi nặng cũ đã hết, không có lỗi nặng mới, điểm ≥ 80 và số lỗi nhẹ hoãn ≤ 3/chương. Máy đếm "lỗi nặng phát hiện muộn" mỗi tập |
| C7 | Thumbnail, metadata | **Opus** | GPT soi; Carbon chấm; vidIQ ≥ 80 | song song C5-C6 | | 2-3 bố cục theo bộ áo, luân phiên |
| C8 | Ghép bản cuối, duyệt bản cuối | máy | **Neon High** (3 đoạn) | | | Giữ |
| C9 | So kênh mẫu | — | Neon High | E002, E003; rồi mỗi 5 tập | | Giữ |
| C10 | Opus chốt, Điều 9 | **Opus** | Neon Med gói đăng | | | Giữ (3 tập đầu chặt hơn) |
| C11 | Giao kho | GPT 6.2 sol Low / máy | — | tải nền | `deliver.py --purge-due` sau 12 giờ | Giữ |
| C12 | Sau đăng | Sonnet vidIQ; Neon Med | — | | | Cần Sếp gửi số Analytics 48 giờ, 7 ngày, 28 ngày; kết quả đổ về `research/so-dong-goi.md` cho phiếu đề sau |

### 2.4 Cổng QC: giữ, gộp, bỏ
| Cổng | Quyết định | Lý do |
|---|---|---|
| promise (Neon Med) | **Gộp** vào phiếu đề A2 | Chấm 1 lần cho cả phiếu |
| facts, script-machine, script (Neon High) | Giữ | Rẻ, bắt lỗi sớm |
| bảng phủ (GPT 6.2 sol) | **Thêm** | Chặn kiểu lỗi chương 8 (~4 giờ) |
| thử tên (Neon High) | **Thêm** | Chặn vòng sửa phát âm |
| voice-machine, voice | Giữ | |
| plan-lint | Giữ, mở rộng | Chuyển lỗi người chấm sang máy |
| asset, sheet (GPT 6.2 sol) | Giữ, bỏ phần nhãn | |
| chapter (Neon High) | Giữ; **đổi cách chấm lại** (có phạm vi) | Điểm nghẽn số 1 |
| thumbnail-gpt, thumbnail, thumbnail-vidiq, meta, package | Giữ | Không nghẽn |
| final (Neon High) | Giữ | Luật bắt buộc |
| vs-reference | Giữ theo lịch | |

**Về ngưỡng ĐẠT của chương** (MrBeast quyết, ghi `core/config.yaml`): hiện chương ĐẠT khi ≥ 85 điểm và 0 lỗi nặng; ch01 lượt 3 được 81 điểm, 0 lỗi nặng vẫn trượt. Đề xuất: lượt đầu giữ 85; lượt chấm lại có phạm vi ĐẠT theo luật ở C6 (hết lỗi nặng cũ, không có lỗi nặng mới). Bản cuối vẫn chấm toàn tập, giữ 85. Lưu ý: 9 chương ĐẠT của E001 đều 86-91 mà bản cuối chỉ 84,3, nên cho chương qua ở 80 có thể kéo bản cuối xuống. Theo dõi ở E003-E005 cả "lỗi nặng phát hiện muộn" lẫn điểm bản cuối lượt 1; nếu bản cuối lượt 1 dưới 85 thì siết sàn lại 85.

### 2.5 Bảng quyết định soạn sẵn khi dừng
MrBeast duyệt một lần (lưu `core/policy.yaml`, dẫn trong `docs/pipeline.md`). Agent áp bảng bằng `status.py resume --policy <mục>`, ghi `log.md` "áp bảng mục X". Bảng chỉ cho **thêm lượt chấm** hoặc **chọn lối thoát**; không ai ngoài người chấm ghi ĐẠT; Opus vẫn không ghi ngoại lệ ở 4 cổng Neon High (sổ lỗi 18).
| Tình huống | Cách xử soạn sẵn |
|---|---|
| Chương quá trần, lượt có phạm vi còn dưới sàn 80 điểm hoặc quá trần lỗi nhẹ hoãn | Sửa gộp 1 lần, thêm 1 lượt chấm có phạm vi, không hỏi |
| Chương quá trần, lỗi nặng do thiếu tư liệu hợp lệ | Lối thoát cố định: rút đoạn lời đó (kịch bản → giọng 1 đoạn → trộn → chấm có phạm vi); không tìm thêm hình quá 30 phút |
| Chương quá trần, lỗi nặng mới (khác lượt trước) | Thêm 1 lượt; lần thứ hai thì hỏi MrBeast |
| Cùng một lỗi nặng lặp 2 lượt sau khi đã sửa | Hỏi MrBeast |
| Giọng: lỗi phát âm một tên | Sửa mục từ điển chung, tạo lại mọi đoạn có tên đó, thêm 1 lượt, không hỏi |
| Giọng: lỗi ngẫu nhiên (âm rác, vỡ tiếng) | Tạo lại đoạn đó tối đa 3 lần, không hỏi (trước khi tạo lại chép bản cũ, sổ lỗi 40) |
| Ảnh ghép: cảnh trượt 2 lượt | Đổi đoạn tư liệu khác hoặc bỏ cảnh, không hỏi |
| Neon High lỗi kỹ thuật 2 lần | Hỏi MrBeast (luật cũ) |
| Bản cuối dưới 85 hoặc còn lỗi nặng sau trần | Hỏi MrBeast (luật cũ) |

### 2.6 Tự động hóa thành script
| Việc | Script | Hiện tại |
|---|---|---|
| Tự tính thời gian từng bước, số lượt, số lần dừng, ký tự TTS, lượt model, quy ra tiền | `status.py metrics` (đọc `gates.jsonl`, `gemini_runs.jsonl`, `gpt_review.jsonl`, `log.md`) | Ghi tay, đang trống; bộ đếm vidIQ sai |
| Áp bảng soạn sẵn | `status.py resume --policy` | Hỏi người từng lần |
| Lượt chấm chương có phạm vi | `gemini_run.py --role qc-chapter --scope prev` (đưa lỗi cũ, cảnh đã đổi, từ điển đã duyệt); luật ĐẠT riêng cho lượt có phạm vi trong `config.yaml` | Chấm lại toàn chương, ĐẠT chỉ khi ≥ 85 |
| Chấm chương song song (≤ 3) | `gemini_run.py --role qc-chapter --chapters ch01,ch02,ch03 --parallel 3` | Lần lượt (tiết kiệm ít: phần máy chấm tổng 166 phút) |
| Thử tên | `voice.py --audition`, trạng thái từng mục trong `core/lexicon.yaml` | Làm tay (E002) |
| Trùng giữa các bản sao phim | `plan_lint.py` + mã băm hình ảnh (perceptual hash) mỗi giây của nguồn | Chỉ kiểm trong cùng file nguồn |
| Cảnh < 1,5 giây, cảnh dài > 12 giây, tên chương đè thẻ; `illustration: true` thay nhãn | `plan_lint.py` | Người chấm bắt; máy đòi nhãn Symbolbild |
| Khung cháy/mờ/đen ở đầu cuối clip; mặt người trên ảnh tĩnh | `prep_assets.py` | Người chấm bắt |
| So độ giống kịch bản với các tập trong kho | `script_check.py --vs-kho` | Chưa có (tư liệu trùng giữa tập đã có cảnh báo qua `docs/footage-used.tsv`) |
| Tiếng gốc trong 6 phút đầu | `script_check.py` (A.9) | Chưa có |
| Thư viện cảnh dùng chung (đợt 2) | `shots.py` | Chưa có |

### 2.7 Làm sẵn và dùng lại
- **Làm trước**: phiếu đề (A), tư liệu + kịch bản + giọng của 2-3 tập (B), thử tên gộp.
- **Thư viện cảnh (đợt 2)**: cuộn phim Apollo, Gemini, phòng điều khiển, phóng tàu dùng cho nhiều tập được cắt cảnh và mô tả (ngày, vật, chất lượng, mặt người) **một lần** bằng GPT 6.2 sol. Quy chế:
  - Chỉ mục (văn bản) trong repo; media ở Drive, tải về thư mục tập khi dùng. Bản trên máy nằm trong thư mục tập nên vẫn theo luật 13 và xóa 12 giờ sau giao kho. Bản gốc trên Drive là thư viện chung, không thuộc diện xóa (như thư viện nhạc chung).
  - Cảnh báo trùng giữa các tập **giữ không giới hạn thời gian** như `plan_lint.py` hiện có; muốn dùng lại phải ghi lý do.
- **Thư viện nhạc chung** (đã có); ghi `music-used.tsv` để không lặp một bài ở hai tập liền nhau.
- **Từ điển phát âm "đã nghe đạt"** tích lũy qua các tập.
- **Mẫu cố định** (theo bộ áo): thẻ tên chương, thẻ tên người, màn hình nguồn, vùng màn hình kết 18 giây (đã có).
  - **Không** có đoạn mở đầu cố định có lời hay hình giống nhau (rủi ro "nội dung hàng loạt"). Mở bằng cảnh của chính chuyện đó; chỉ giữ một tiếng nhạc nhận diện ≤ 2 giây.
  - Thumbnail: 2-3 bố cục theo bộ áo, luân phiên; hình luôn là tư liệu thật của tập.
  - Tiêu đề: khuôn K1-K10; máy chặn dùng một khuôn quá 2 lần trong 5 tập liền.
- **Loạt chủ đề** (để giữ người xem ở lại kênh): được làm 2-3 tập liền một mảng (ví dụ Apollo), nhưng mỗi tập phải có câu chuyện, cuộn phim chính và cú lật khác nhau; máy cảnh báo trùng tư liệu giữa tập giữ nguyên.

### 2.8 Chỗ cần Sếp
- **Trong sản xuất**: chỉ **duyệt phiếu đề** (đề + tiêu đề), 2 lần/tuần, mỗi lần 5-6 đề (cần duyệt ≥ 7 đề/tuần), cộng làn nhanh khi có đề nóng. Đề bị bác giữ trong danh sách chờ tối đa 2 tuần. Tiêu đề chỉ gửi lại khi phải đổi so với bản đã duyệt.
- **Ngoài sản xuất (không đổi, nhưng ghi rõ tải lượng)**: đăng video (khoảng 60 lần trong 2 tháng nếu đạt 1 tập/ngày), gửi số Analytics sau 48 giờ, 7 ngày, 28 ngày. Nếu Sếp không giữ được nhịp này thì đây là chỗ nghẽn thật của mục tiêu 2 tháng.
- Mọi việc khác MrBeast và bảng soạn sẵn xử lý.

---

## 3. Dự kiến

### 3.1 Thời gian một tập (từ khi duyệt đề + tiêu đề tới Drive), ước tính
| Bước | E001 (đo) | Mới, tập 17-20 phút | Mới, tập 22-26 phút | Căn cứ |
|---|---|---|---|---|
| Tư liệu, facts, kịch bản, bảng phủ (tầng B) | 84 phút | 2-4,5 giờ | 2,5-5 giờ | E002: tư liệu 25, kịch bản 95 phút, cổng kịch bản cần 5 lượt; từ đề (14:00) tới giọng ĐẠT 19:49 mất 5 giờ 49 phút, có lẫn thời gian đổi luật báo AI giữa chừng. Ghi khoảng rộng tới khi E003 đo. Phần này làm trước nên không nằm trên đường găng của nhịp 1 tập/ngày |
| Thử tên + giọng | 4,5 giờ (4 giờ chờ) | 45-60 phút | 1-1,2 giờ | E002 giọng ĐẠT ở lượt 2 |
| Kế hoạch cảnh, máy, ảnh ghép, Pha 2 | ~1 giờ lượt đầu + nhiều lượt rải | 1,5-2 giờ | 2-2,5 giờ | Ít cảnh trượt hơn nhờ bỏ nhãn và kiểm máy |
| Render chương + chấm chương | 8 giờ 41 phút | 3,5-5 giờ | 4,5-6 giờ | E001: 521 phút / 46 lượt = 11,3 phút/lượt (9,2 nếu trừ 96 phút chờ), trong đó máy chấm chỉ 3,6 phút, còn lại là sửa giữa các lượt. 20-28 lượt × ~9 phút ≈ 3-4,2 giờ, cộng render ~45 phút (pipeline 7: ~2,5 giây máy/giây video). Chấm song song chỉ nén phần 3,6 phút |
| Bản cuối, gói, chốt, giao kho | ~1,3 giờ | ~1 giờ | ~1,2 giờ | Tải Drive chạy nền |
| **Tổng** | **17,4 giờ** | **~8,75-13,5 giờ** | **~11,2-15,9 giờ** | |
| Phần sau khi giọng ĐẠT (tầng C) | ~11 giờ | ~6-8 giờ | ~7,7-9,7 giờ | |

Ghi chú: phần giảm chủ yếu đến từ (1) bảng phủ và kiểm hình chính trước kịch bản (chặn kiểu chương 8, ~4 giờ), (2) kiểm máy trước người chấm, (3) GPT soi lại riêng cảnh vừa thay trước khi chấm lại chương (lỗi nặng lượt sau phần lớn sinh ở cảnh vừa thay), (4) bớt chờ người. Luật ĐẠT có phạm vi chỉ tiết kiệm khoảng 2/46 lượt trên số E001. Bỏ nhãn chỉ góp phần nhỏ (mục 1.2). Vì tầng B làm trước nên các tập chồng nhau: 1 tập/ngày cần tầng C ≤ ~10 giờ/tập, không cần tổng ≤ 24 giờ tính riêng.

Chưa đo trên tập nào theo luồng mới. `status.py metrics` (đợt 1) đo lại ở E003-E005; sau đó mới chốt con số.

### 3.2 Số tập/ngày
- Giới hạn cứng: máy render một tập một lúc (~45-75 phút/tập), tải Drive (~30 phút), quota Neon High (ước 30-40 lượt/tập theo luồng mới; E001 dùng 67), và thời gian Opus cho 7 khâu.
- Tầng B làm trước nên tầng C mất ~6-9,7 giờ/tập: **nhắm 1 tập/ngày** là hợp lý sau đợt 1 (tầng C của tập N chạy song song tầng B của tập N+1, N+2); **2 tập/ngày chỉ xét** khi E003-E005 đo được tầng C ≤ 5 giờ/tập (tầng C tuần tự nên hai tập phải lọt trong khoảng 10-12 giờ) và Neon High không bị giới hạn lượt. Không đề xuất quá 2 tập/ngày.

### 3.3 Chi phí mỗi tập (đơn vị dùng; repo chưa có giá tiền)
| Khoản | E001 | Mục tiêu | Ghi chú |
|---|---|---|---|
| TTS (ElevenLabs qua `platform/tts`) | 33.772 ký tự | ≤ 1,3 lần kịch bản: ~18.000 (17-20 phút), ~26.000 (22-26 phút) | E001 ~770 ký tự/phút thành phẩm |
| Gemini (agy) | 82 lần, 306 phút; 67 Neon High | ~40-50 lần; ~30-40 Neon High | Giảm chủ yếu ở chấm chương |
| GPT 6.2 sol (codex) | 122 bản ghi | ~60-80 bản ghi (thêm bảng phủ, bớt ảnh ghép trượt) | |
| Ảnh AI (9router) | 12 ảnh (dùng 2-3) | 0-6 | Chỉ khi thiếu tư liệu |
| vidIQ | 3 lượt thumbnail | 3 lượt + ~1-2 lượt/đề ở phiếu | |
| Claude (Opus, Sonnet) | không đo | đo `tokens_claude` | |
Đợt 1 thêm giá đơn vị vào `core/config.yaml` để `status.py metrics` quy ra tiền, báo MrBeast mỗi tập.

### 3.4 Rủi ro và cách chặn
| Rủi ro | Mức | Cách chặn |
|---|---|---|
| **Mục tiêu kiếm tiền không đạt vì chia kênh hoặc thiếu sub** | Cao | Xem 3.5 |
| **YouTube "inauthentic content"** khi 1 tập/ngày, giọng tổng hợp | Cao | Mỗi tập câu chuyện, cú lật, cấu trúc riêng (luật 8); máy so độ giống kịch bản; cảnh báo trùng tư liệu giữa tập không giới hạn thời gian; không đoạn mở cố định có lời; luân phiên bố cục thumbnail và khuôn tiêu đề; mô tả có dòng minh bạch AI; bật nhãn nội dung tổng hợp khi cần |
| **YouTube "reused content" (nội dung dùng lại) khi xét kiếm tiền**: kênh dùng ≥ 80% phim NASA, dù hợp pháp vẫn có thể bị từ chối (`footage-sources.md:58`) | Cao | Luật sẵn có `craft-playbook.md:539`: lời kể phân tích liên tục, sa bàn/đồ họa/phụ đề tự làm, tư liệu không chạy quá 20 giây không lời; thêm vào `plan_lint.py` (đợt 1) đo đoạn tư liệu không lời > 20 giây và tỉ lệ thời lượng có lời hoặc đồ họa riêng |
| **Bỏ nhãn Symbolbild làm người xem hiểu nhầm** | Trung bình | Chọn hình đúng vật, đúng năm là mặc định; lời không gán ngày cho hình minh họa; mô tả có dòng chung "Einige Aufnahmen dienen der Illustration" (Một số cảnh chỉ để minh họa); người soi hình vẫn chặn hình sai vật rõ ràng (ví dụ tách tầng Apollo 6 khi kể Apollo 8) và vật hiện đại trong cảnh cũ; **sửa mô tả kênh** đang hứa "Symbolbilder im Bild" |
| **Bản quyền / Content ID** đánh nhầm tư liệu NASA PD | Trung bình | Giữ bằng chứng giấy phép `media/licenses/`; đăng riêng tư chờ kiểm (sổ tay C.2); không dùng re-upload, kênh TV, Periscope |
| Lượt chấm có phạm vi bỏ sót lỗi mới | Trung bình | Phạm vi vẫn gồm mọi cảnh đã đổi và cảnh kề; lỗi sai thời đại/vật và luật cứng luôn được báo; bản cuối vẫn chấm toàn tập |
| Neon High hết lượt khi chạy song song | Trung bình | Tối đa 3 phiên; đo lượt/tập; trần lượt theo ngày trong `config.yaml` |
| Đề làm trước bị cũ sóng | Trung bình | Chỉ làm trước 2-3 tập; phiếu 5-6 đề 2 lần/tuần, đề bị bác chờ tối đa 2 tuần; làn nhanh cho sóng tin tức |
| Ổ đầy khi nhiều tập đi trước | Trung bình | `prune.auto` ở mọi bước; tối đa 3 tập ở tầng B; `mix_audio.py` đã có trần dung lượng (sổ lỗi 36) |
| Bảng soạn sẵn cho qua lỗi thật | Trung bình | Chỉ thêm lượt hoặc lối thoát, không ghi ĐẠT; lỗi nặng lặp 2 lượt vẫn hỏi MrBeast |
| Nhiều phiên cùng sửa `core/` | Trung bình | Giữ khóa code trong tập (pipeline 5.4) |

### 3.5 Mục tiêu bật kiếm tiền (tính theo từng kênh)
- Ngưỡng 1.000 sub và 4.000 giờ xem trong 12 tháng tính **theo từng kênh**. Hiến pháp Điều 7a cho 2-3 kênh, mỗi video một kênh. Chia 1 tập/ngày cho 2-3 kênh thì mỗi kênh chỉ 20-30 video trong 2 tháng.
- **Đề xuất (MrBeast quyết)**: 2 tháng đầu dồn toàn bộ sản lượng vào Raumzeugen; mở kênh 2 sau khi Raumzeugen bật kiếm tiền hoặc có số ngày 28 của 10 tập.
- Mốc "2 tháng" ở đây là **đủ ngưỡng**; sau đó YouTube còn xét duyệt (thời gian xét chưa có số chắc, cần tra lại khi tới lúc), và phải qua được xét "reused content" (3.4).
- Kênh mẫu đạt 985 sub sau 36 ngày, 7 video, **nhờ một video bùng**. Nói thẳng: 1.000 sub trong 2 tháng gần như cần ít nhất một video bùng. Đặt mốc kiểm ngày 14 và ngày 30 sau tập đầu để MrBeast chỉnh hướng đề.
- **Giờ xem**: 4.000 giờ = 240.000 phút. Giả định thời lượng xem trung bình 6-8 phút (chưa có video nào đăng để đo) thì cần khoảng 30-40 nghìn lượt xem video dài.
- **Sub mới là chỗ khó**: ở 0,8 sub/1.000 view (kênh mẫu) cần ~1,2 triệu view; ở 2-3 sub/1.000 view vẫn cần 330-500 nghìn view, gấp khoảng 10 lần lượng view cho giờ xem. Đòn bẩy (giả định, kiểm bằng số ngày 7 của 5 tập đầu):
  1. Loạt chủ đề liền nhau và danh sách phát theo loạt.
  2. Màn hình kết trỏ tập kế trong loạt; bình luận ghim hẹn tập sau.
  3. Một câu mời theo dõi tự nhiên ở cuối, gắn với tập sau (không dùng khuôn câu đối thủ).
  4. Shorts cắt từ video dài (cảnh mạnh có tiếng gốc): kéo sub, không cộng giờ xem. MrBeast quyết; làm ở đợt 3.

---

## 4. Danh sách thay đổi để áp sau khi duyệt

### Đợt 1: áp trước khi làm E003
Làm trong cửa sổ sửa code sau khi E002 được chốt (pipeline 5.4). Worker E002 đang bỏ thẻ Symbolbild ở `core/`: kiểm phần đã làm trước, không làm trùng.

**1A. Bỏ nhãn Symbolbild: đủ mọi chỗ** (MrBeast duyệt sửa luật, luật cứng 10)
| File | Sửa gì |
|---|---|
| `docs/channel-dna.md` Điều 3 mục 3 (dòng 28), mục 4 (dòng 29); Điều 9 câu 4 (dòng 98) | Bỏ nhãn "Symbolbild". Thay bằng: hình đúng vật, đúng năm là mặc định; lời không gán ngày cho hình minh họa; mô tả có dòng chung về hình minh họa; vẫn cấm hình sai vật rõ ràng và vật hiện đại trong cảnh cũ |
| `AGENTS.md` luật cứng 3 | Như trên |
| `docs/decisions.md` dòng 175 | Thay bằng quyết định mới (Sếp chốt bỏ thẻ, ngày, phạm vi từ tập nào) |
| `docs/card-rules.md` dòng 22, 49 | Bỏ "Symbolbild" khỏi danh sách và bỏ dòng "giữ chữ nhỏ Symbolbild" |
| `docs/title-thumbnail-rules.md` dòng 283, 367 | Bỏ chỗ nhắc Symbolbild |
| `docs/channel-page.md` dòng 29, 50 | **Sửa câu hứa với người xem**: bỏ "Symbolbilder im Bild"; ghi kiểu "Illustrationen und KI-Einsatz werden in der Videobeschreibung angegeben" (hình minh họa và việc dùng AI ghi trong mô tả video) |
| `docs/pipeline.md` dòng 95 (mục nhãn trên hình), `docs/bo-ao.md` dòng 10, `docs/craft-playbook.md` dòng 247, 255 | Bỏ nhãn Symbolbild |
| `docs/review-brief.md` (gồm lỗi vặt 13 dòng 75), `docs/qc-checklist.md` dòng 38, 49 ("nhãn đúng luật") | Bỏ mục kiểm nhãn Symbolbild; ghi rõ nhãn thời điểm vẫn giữ |
| `docs/pipeline.md` dòng 56, 83, 102-103 | Bỏ chỗ nhắc kiểm nhãn Symbolbild |
| **Quyết định nhãn thời điểm** (MrBeast chốt theo ý Sếp) | Đề xuất **giữ** nhãn thời điểm/nguồn nhỏ ("Foto: November 1968") ở `card-rules.md:22`, `plan_lint.py:89` (`caption`), `craft-playbook.md:247`: là thông tin, không phải nhãn minh họa, và giúp chặn hiểu nhầm. Nếu Sếp muốn bỏ cả loại này thì thêm các file trên vào danh sách bỏ |
| `core/scripts/contact_sheet.py` dòng 118, `timeline.py`, `gpt_review.py`, `core/remotion/`, `.claude/skills/dong-goi/scripts/render_thumb.py` dòng 15 | Bỏ vẽ và kiểm nhãn (worker E002) |
| `core/scripts/plan_lint.py` dòng 89-90 | Không bỏ trắng: đổi thành "tư liệu khác năm sự kiện thì phải khai `illustration: true` kèm lý do" (giữ lớp máy cho luật đúng thời đại) |
| `core/templates/briefs/qc-chapter.md` dòng 8, `builder-p2.md` dòng 3; lời nhắc GPT ảnh ghép | Bỏ đòi nhãn; thêm: cảnh `illustration: true` có gây hiểu nhầm với câu lời không; lời có gán ngày cho hình minh họa không |
| `core/templates/episode/footage.yaml` dòng 2 | Bỏ hướng dẫn gắn Symbolbild |
| `.claude/skills/dung-tap/SKILL.md` dòng 16, `dong-goi/SKILL.md` dòng 58 | Bỏ nhãn; thêm `illustration: true` |
| `docs/error-log.md` dòng 48 (bài học "nhãn Symbolbild nhất quán") | Ghi chú: thay bằng luật `illustration: true` |
| `episodes/E002_*/footage-coverage.md`, `footage-plan.md` | Gỡ kế hoạch gắn Symbolbild (worker E002, nếu chưa) |
| Mẫu mô tả video (sổ tay C) | Thêm dòng chung về hình minh họa |

**1B. Luồng và quyền** (MrBeast duyệt)
| File | Sửa gì |
|---|---|
| `docs/pipeline.md` mục 0, 3, 6; `core/policy.yaml` (mới) | Phiếu đề 2 lần/tuần + làn nhanh; bảng soạn sẵn mục 2.5; ba tầng A-B-C |
| `docs/topic-compass.md` "Khi nào chạy la bàn" | Lô 5-6 đề, 2 lần/tuần (duyệt ≥ 7 đề/tuần), làn nhanh; vẫn giữ 3-5 phương án tiêu đề cho đề được chọn nếu Sếp muốn xem thêm |
| `.claude/skills/quet-song`, `dong-goi`, `san-xuat-tap` | Phiếu đề kèm 3 tiêu đề; lưu `title_approved` khi mở tập (như E002) |
| `.claude/skills/tu-lieu`, `viet-kich-ban` | Kiểm hình nhân vật/sự kiện chính ở B1; bảng phủ (B4) do GPT soi trước cổng kịch bản |
| `.claude/skills/giong` | Thử tên trước khi tạo giọng cả tập |
| `.claude/skills/dung-tap` | Lượt chấm chương có phạm vi; áp bảng soạn sẵn |
| `docs/pipeline.md` mục 5.4 (khóa code trong tập) | Giữ cửa sổ cũ (sau khi tập N chốt, trước khi tập N+1 vào Pha 1). Tầng C tuần tự nên cửa sổ này mở mỗi ngày; tầng B không bị ảnh hưởng |
| `docs/review-brief.md` (vai qc-chapter) | Nhận từ điển "đã nghe đạt", không chê lại cách đọc đã duyệt; luật lượt chấm lại có phạm vi |

**1C. Script** (không đụng luật)
| File | Sửa gì |
|---|---|
| `core/scripts/status.py` | `metrics` (tự điền `time_min`, lượt, lần dừng, ký tự TTS, lượt model, tiền; sửa bộ đếm vidIQ và `tts_chars` (E002 ghi 1.256 ký tự cho tập 17,2 phút đã có giọng: tính lại từ `log.md`)); `resume --policy` |
| `core/config.yaml` | Giá đơn vị; trần song song Neon High (3); `pass.chapter_min` giữ 85 cho lượt đầu; luật ĐẠT lượt có phạm vi (hết lỗi nặng, ≥ 80, ≤ 3 lỗi nhẹ hoãn) |
| `core/scripts/gemini_run.py` | `qc-chapter --scope prev`; `--parallel` |
| `core/scripts/voice.py`, `core/lexicon.yaml` | `--audition`; trạng thái mục từ điển |
| `core/scripts/plan_lint.py` | Cảnh < 1,5 giây; cảnh dài > 12 giây; tên chương đè thẻ; đoạn tư liệu không lời > 20 giây (reused content) |
| `core/scripts/script_check.py` | Tiếng gốc trong 6 phút đầu; so độ giống kịch bản với các tập trong kho (chốt chặn cho rủi ro "nội dung hàng loạt", nên đưa lên đợt 1) |
| Sổ lỗi mở 14, 30-35, 36 (thứ hai) | `new_episode.py` cột nhóm độ dài; `footage.py` bỏ drawtext, thêm User-Agent; `prep_assets.py` cờ `no_crop`, ngưỡng cropdetect; `timeline.py` bỏ QUELLEN thừa; luật trang hồ sơ nguồn (14); đánh lại số trùng mục 36 |

### Nghiệm thu đợt 1 (trước khi chạy E003)
Đợt 1 đổi cả cách ghi ĐẠT của cổng chương, vùng từng có lỗ hổng tự cho qua (sổ lỗi 17, 18, 25). Tiền lệ: commit 27d3a09 thử luật mới trên bản chép E001.
- Chạy lại trên bản chép E001 và tập giả E900:
  - Lượt có phạm vi **không** ghi ĐẠT khi còn lỗi nặng cũ, có lỗi nặng mới, dưới 80 điểm hoặc quá 3 lỗi nhẹ hoãn.
  - `resume --policy` **không** gỡ cờ ở các tình huống bảng ghi "hỏi MrBeast".
  - `illustration: true` thiếu lý do thì `plan_lint` báo lỗi; cảnh khác năm không khai thì báo lỗi.
  - `--audition` lấy đủ tên lạ của E001 (Houston, Lovell, Slayton, MIT, Genesis).
  - `status.py metrics` trên E001 ra đúng các số ở mục 1.1.
- Ước công: khoảng 1-1,5 ngày làm (script và thử) cộng nửa ngày sửa luật và skill. Nằm trong 2 tháng, nên làm trong lúc E003 ở tầng B.

### Đợt 2: trong lúc làm E003-E005
| # | File | Sửa gì |
|---|---|---|
| 2.1 | `core/scripts/prep_assets.py` | Dò khung cháy/mờ/đen ở đầu cuối clip, tự dời điểm vào; dò mặt người trên ảnh tĩnh |
| 2.2 | `core/scripts/plan_lint.py`, `footage.py` | Mã băm hình ảnh mỗi giây của nguồn để bắt trùng giữa các bản sao phim |
| 2.3 | `core/scripts/shots.py` (mới), `docs/footage-sources.md` | Thư viện cảnh dùng chung theo quy chế mục 2.7 |
| 2.4 | `core/scripts/script_check.py` | (Đã đưa lên đợt 1) Tinh chỉnh ngưỡng so độ giống theo số đo E003-E005 |
| 2.5 | `core/remotion/` thumbnail; `meta_check.py` | 2-3 bố cục thumbnail theo bộ áo; chặn một khuôn tiêu đề quá 2 lần trong 5 tập |
| 2.6 | `docs/pipeline.md` mục 8 | Bản nâng cấp sau E003 dựa trên `status.py metrics` của E002-E003; xem số "lỗi nặng phát hiện muộn" để giữ hoặc siết luật chấm có phạm vi |

Đợt 2 sửa `core/` theo cửa sổ mới ở 1B (mốc dừng tầng C mỗi ngày), không sửa giữa lúc một tập đang dựng.

### Đợt 3: sau số liệu đăng của 5-7 tập đầu (MrBeast quyết)
| # | Việc |
|---|---|
| 3.1 | Shorts cắt từ video dài (skill mới; luật mới nếu cần) |
| 3.2 | Loạt chủ đề, danh sách phát, màn hình kết trỏ tập kế |
| 3.3 | Thử A/B tiêu đề/thumbnail theo CTR 48 giờ (skill `dong-goi` giai đoạn 3) |
| 3.4 | Nới "3 tập đầu kiểm chặt" nếu E002-E003 sạch |
| 3.5 | Mở kênh 2 theo mục 3.5 |

---

## 5. Sửa sau QC

### Vòng 1 (Fable 5.2: 4 nặng, 8 vừa, 9 nhẹ) — `research/pipeline-v2-qc-r1.md`
Em đếm lại các số Fable nêu bằng script (409 dòng lỗi, 68 Symbolbild, 67 nặng, 25 nặng có Symbolbild, lượt đầu 24/11): khớp. Lần đếm đầu của em chỉ đọc một kiểu bảng nên thiếu dòng.
| Mục | Nhận / bác | Đã sửa |
|---|---|---|
| N1 tỉ lệ lỗi Symbolbild | Nhận | Mục 1.2 ghi cách đếm và số mới; tóm tắt sửa "1/5 dòng lỗi, hơn 1/3 lỗi nặng"; lượt chấm chương ước lại 20-28 |
| N2 lỗi nhẹ không có ai ghi ĐẠT | Nhận | Bỏ "không chấm lại"; thay bằng lượt chấm lại có phạm vi do Neon High chấm (C6); giữ ngưỡng 85, nêu phương án hạ 80 cho MrBeast (2.4) |
| N3 sót file luật và câu hứa trên trang kênh | Nhận | Đợt 1A liệt kê đủ file và dòng, gồm `channel-page.md` |
| N4 bỏ sót chia kênh, thiếu căn cứ | Nhận | Mục 3.5 viết lại theo từng kênh; đề xuất dồn vào Raumzeugen; tính view cần cho sub; ghi rõ giả định |
| V1 cộng trùng thời gian chờ | Nhận | Mục 1.3 ghi chồng nhau; bảng soạn sẵn chỉ tiết kiệm 0,5-1,5 giờ |
| V2 người chấm không hội tụ | Nhận | Mục 1.2 thêm chuỗi điểm; C6 lượt chấm có phạm vi; song song ghi rõ tiết kiệm ít |
| V3 khẳng định quá mức | Nhận | Bỏ "chắc chắn"; ước theo hai nhóm độ dài; cộng lại các dòng cho khớp tổng |
| V4 lô tuần trái la bàn | Nhận | Lô 3-4 đề, 2 lần/tuần, làn nhanh; 3 tiêu đề/đề |
| V5 bảng phủ sai thứ tự, tự chấm | Nhận | Tách B1 (kiểm hình chính) và B4 (bảng phủ sau nháp, GPT soi) |
| V6 thiếu luật 13, 12 giờ, quy chế thư viện | Nhận | Thêm cột dọn ở 2.3; quy chế thư viện cảnh 2.7; giữ cảnh báo trùng không giới hạn thời gian |
| V7 phân quyền | Nhận một phần | Bỏ câu hỏi nhãn (Sếp đã chốt); Shorts và chia kênh chuyển sang MrBeast; thêm tải lượng đăng và Analytics của Sếp. Giữ 2 câu hỏi cho Sếp (phiếu đề, việc đăng) vì đều chạm quyền của Sếp |
| V8 luật phát âm không gỡ được | Nhận | Người chấm chương nhận từ điển "đã nghe đạt" (C6, 1B) |
| L1-L9 | Nhận cả 9 | Sửa số thời gian (84 phút, 8 giờ 41), kịch bản 5 lượt, 155 cảnh gồm 1 màn đen, ghi đúng nguồn bộ đếm, 43 lượt là cả ngày, lỗi mở 14/30-35/36, ngưỡng 12 giây, dẫn E002 làm bằng chứng thử tên, ghi kiểm trùng tư liệu đã có |

### Vòng 2 (Fable 5.2: 1 nặng, 5 vừa, 8 nhẹ) — `research/pipeline-v2-qc-r2.md`
| Mục | Nhận / bác | Đã sửa |
|---|---|---|
| N1 "bỏ nhãn gỡ hơn 1/3 lỗi nặng" sai | Nhận (em đọc lại 25 dòng nặng có chữ Symbolbild: chỉ 3 dòng thuần thiếu nhãn, còn lại là hình không khớp lời) | Tóm tắt và mục 1.2 sửa: bỏ nhãn gỡ ~1/5 dòng lỗi (đa số nhẹ), chỉ ~3-6/67 lỗi nặng; lượt đầu còn ~21 lỗi nặng; ghi rõ phần giảm đến từ bảng phủ, kiểm máy, chấm có phạm vi |
| V1 chấm có phạm vi chưa có luật ĐẠT, bỏ lọt lỗi nặng | Nhận | C6: lượt có phạm vi vẫn báo mọi lỗi nặng mới ở bất kỳ đâu, chỉ hoãn lỗi nhẹ mới ở cảnh không đổi; ĐẠT khi hết lỗi nặng cũ và không có lỗi nặng mới; máy đếm "lỗi nặng phát hiện muộn" |
| V2 ước chấm chương lạc quan | Nhận | 3,5-5 giờ (17-20 phút), 4,5-6 giờ (22-26 phút), có phép tính 11,3 phút/lượt; tổng 9-11,5 và 11-14 giờ |
| V3 sót file máy đòi nhãn, bỏ trắng luật máy sai năm | Nhận | 1A thêm brief qc-chapter, builder-p2, mẫu footage.yaml, skill dung-tap, dong-goi, render_thumb.py, error-log; luật máy đổi thành `illustration: true` kèm lý do, GPT phán gây hiểu nhầm; B4/C3 kiểm "lời gán ngày" |
| V4 gối đầu mâu thuẫn khóa code | Nhận | 1B thêm định nghĩa lại cửa sổ sửa code (mốc dừng tầng C mỗi ngày); đợt 2 theo cửa sổ đó |
| V5 "28 lần hỏi" không phải 28 lần chờ | Nhận | Tách: 28 lần gỡ cờ (22 lần dưới 1 phút) và ~6-8 lần thật sự chờ người (gồm 2 ngoại lệ Sếp); mục tiêu 1-2 |
| L1 chờ 5,9 giờ, 26 lần còn ~19 phút | Nhận | Mục 1.3 |
| L2 ngưỡng 12 giây là "cảnh tư liệu dài" | Nhận | Ghi đúng theo `review-brief.md:79` |
| L3 tiếng gốc 6 phút đầu kiểm ở đâu | Nhận | Đặt ở `script_check.py` (trước giọng) |
| L4 TTS 26 phút | Nhận | ~26.000 ký tự |
| L5 lỗi nặng phát âm 3 dòng | Nhận | Mục 1.2 |
| L6 so độ giống kịch bản để đợt 2 | Nhận | Đưa lên đợt 1 |
| L7 mốc 2 tháng, việc chờ chặn đăng | Nhận | Câu hỏi 2 cho Sếp ghi mốc và các việc chờ |
| L8 dẫn r3 chưa có | Nhận | Sửa dòng dẫn |

### Vòng 3 (Fable 5.2: 0 nặng, 6 vừa, 7 nhẹ) — `research/pipeline-v2-qc-r3.md`
Đạt điều kiện dừng (không còn lỗi nặng, hết 3 vòng). Các góp ý vừa và nhẹ đã sửa như sau, không chạy thêm vòng QC.
| Mục | Nhận / bác | Đã sửa |
|---|---|---|
| V1 lượng đề không đủ 1 tập/ngày | Nhận | Phiếu 5-6 đề, 2 lần/tuần, cần duyệt ≥ 7 đề/tuần; đề bị bác chờ tối đa 2 tuần |
| V2 cửa sổ sửa code không mở | Nhận | Tầng C tuần tự từng tập; song song chỉ ở tầng B; giữ cửa sổ cũ |
| V3 chấm có phạm vi không làm hội tụ | Nhận | Sửa nguyên nhân (35/37 lượt trượt vì lỗi nặng; lỗi mới sinh ở cảnh vừa thay); thêm GPT soi lại cảnh vừa thay; sàn 80 điểm, ≤ 3 lỗi nhẹ hoãn; theo dõi điểm bản cuối lượt 1 |
| V4 nhãn thời điểm còn hay bỏ | Nhận | Đề xuất giữ nhãn thời điểm (MrBeast chốt); bỏ con số 81 dòng; 1A ghi rõ file |
| V5 thiếu reused content và thời gian xét duyệt | Nhận | Thêm dòng rủi ro, luật máy > 20 giây không lời; mốc 2 tháng là "đủ ngưỡng" |
| V6 không có nghiệm thu đợt 1 | Nhận | Thêm mục nghiệm thu và ước công |
| L1 ngoại lệ thứ ba | Nhận | Mục 1.1 |
| L2 ảnh AI dùng 2-3 | Nhận | Mục 3.3 |
| L3 tầng B 3-6 giờ | Nhận | Khoảng 2-4,5 / 2,5-5 giờ, ghi rõ không nằm trên đường găng |
| L4 dòng bảng soạn sẵn không còn khớp | Nhận | Sửa theo sàn điểm và trần lỗi nhẹ hoãn |
| L5 bộ đếm tts_chars E002 hỏng | Nhận | Thêm vào `status.py metrics` |
| L6 qc-checklist, pipeline còn nhắc nhãn | Nhận | 1A ghi đúng dòng |
| L7 cần video bùng, mốc ngày 14/30 | Nhận | Mục 3.5 |
