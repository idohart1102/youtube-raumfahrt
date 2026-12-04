# Kế hoạch test phương án dựng: bản thử Apollo 13 (2026-12-04)
Trạng thái: **chờ Sếp duyệt.**
- Phương án gốc: `phuong-an-dung.md`. Nguồn tư liệu: `docs/footage-sources.md` (bản đầy đủ ở `nguon-tu-lieu-hop-phap.md`).
- Sếp đã chốt: nhạc lấy từ **YouTube Audio Library**.

## 0. Có cần nhạc không? Video viral có SFX không?
Nghiên cứu ngày 2026-12-04 trên 10 video cùng ngách:
- 8 video tiếng Đức nhiều view: Gemini 4 Neon nghe toàn bộ tiếng của từng video. Báo cáo ở `am-thanh-viral/`.
- Spinne: đo lại từ dữ liệu tách lớp cũ.
- Vikonus: lấy từ phần mổ video trước.
- Đo bằng số: tách giọng khỏi phần còn lại (rea-video stems) trên mẫu 3 phút ở khoảng 1/3 mỗi video, rồi đo mức to từng giây. Kết quả ở mục 0.2.

### 0.1 Bảng tổng hợp (Gemini nghe)
| Video | View | Kênh | Nhạc (% thời lượng) | Nhạc thấp hơn giọng | Đổi nhạc | SFX/phút | Tiếng gốc (O-Ton) | Giọng |
|---|---|---|---|---|---|---|---|---|
| Spinne ins All | 678k | Sternenakte, faceless | 99% | khoảng 15 dB (đo) | theo hồi | khoảng 1,2 | 0 | TTS |
| Voyager 1, 49 Jahre | 251k | Sternenakte, faceless | 96% | 16 dB | 8 | 1,3 | 0 | TTS |
| Venera 13 | 152k | Tiefe & Ferne, faceless | 94% | 18 dB | 11 | **0** | 18 giây | người thật |
| Perseverance, 7 Minuten | 129k | Tiefe & Ferne, faceless | 90% | 18 dB | 14 | **0** | 48 giây | TTS |
| In 3,5 Tagen zum Mars | 339k | Mars Chroniken | **2%** | | 1 | **0** | 0 | người thật |
| Im Weltraum sterben | 949k | Niklas Kolorz | 96% | 18 dB | 7 | 0,3 | 13 giây | người thật |
| Das Apollo 13 Desaster | 749k | vince | 92% | 15 dB | 16 | **2,2** | **380 giây** | người thật |
| 5 Gründe Mondlandung | 434k | Terra X | 88% | 16 dB | 19 | **3,2** | **280 giây** | người thật |
| Apollo 11 beinahe gescheitert | 224k | NZZ | 86% | 14 dB | 12 | **2,9** | **195 giây** | người thật |
| Proxima b (tiếng Nga) | 759k | Vikonus | khoảng 100% | **8-12 dB** (to) | 9 trong 16 phút | khoảng 0,3 | 0 | người thật |

### 0.2 Đo bằng số (mẫu 3 phút mỗi video)
Cách đo:
- Tách lớp bằng `rea-video stems` (mô hình UVR MDX-Net): một lớp giọng, một lớp còn lại gồm nhạc, SFX và tiếng nền.
- Đo mức to (RMS) từng giây, lấy trung vị chênh lệch ở những giây có cả giọng lẫn nhạc.
- Spinne đo trên toàn video, các video khác đo trên mẫu 3 phút.
- Lớp "còn lại" có cả SFX, tiếng nền và phần giọng lọt sang, nên số đo có thể thấp hơn khoảng cách thật của riêng nhạc.

| Video | Có nhạc (% số giây) | Giọng hơn nhạc (trung vị) | Ghi chú |
|---|---|---|---|
| Spinne (Sternenakte) | 99% | 14,9 dB | toàn video |
| Venera 13 (Tiefe & Ferne) | 91% | 11,8 dB | |
| Perseverance (Tiefe & Ferne) | 70% | 10,0 dB | mẫu có đoạn tắt nhạc nhường tiếng gốc |
| Apollo 13 (vince) | 97% | 9,9 dB | |
| 5 Gründe (Terra X) | 93% | 8,9 dB | |
| Im Weltraum sterben (Kolorz) | 99% | 7,8 dB | |
| Apollo 11 (NZZ) | 100% | 1,3 dB | mẫu có nhiều tiếng gốc radio, có lẽ bị tách sang lớp "còn lại" |
| Mars Chroniken | **0%** | | xác nhận không có nhạc |
| Voyager (Sternenakte) | 98% | 17,2 dB | |

Kết luận đo:
- Hai kênh có nhạc nhỏ nhất là hai kênh faceless dùng giọng TTS: Sternenakte nhỏ hơn giọng 15-17 dB, Tiefe & Ferne 10-12 dB. Các phim có người đọc thật để nhạc to hơn, chỉ nhỏ hơn giọng 8-10 dB.
- Gemini nghe và ước 14-18 dB cho mọi video, tức với nhiều video nó nghe ra nhạc nhỏ hơn thực tế.
- Mức DNA đang đặt (dưới giọng 18-20 dB) gần với Sternenakte (15-17 dB), nhưng nhỏ hơn các video còn lại. Bản test dùng 18 dB. Nếu Sếp và Gemini thấy nhạc "quá nhỏ", mức hợp lý để thử tiếp là 14-16 dB.

### 0.3 Kết luận
**Nhạc: nên có, nhưng nhỏ và biết im đúng lúc.**
- 9/10 video có nhạc chạy 86-100% thời lượng. Với dạng kể chuyện, có nhạc là chuẩn của ngách.
- Ngoại lệ duy nhất là Mars Chroniken (339k), gần như không có nhạc. Đây là dạng phân tích có người dẫn, giống podcast, không phải kể chuyện.
- Nhạc không quyết định view. Vikonus để nhạc to vẫn đạt 760k, Mars Chroniken không nhạc vẫn đạt 339k. Đề tài và đóng gói vẫn quyết định nhiều hơn (DNA mục 0).
- Điểm chung của các video kể chuyện thành công:
  - Nhạc nằm **dưới giọng 14-18 dB**, có ducking (hạ nhạc khi có giọng).
  - **Đổi nhạc 7-19 lần theo chương.**
  - Có **những đoạn tắt nhạc để nhường tiếng gốc**: NZZ 50 giây radio đời thường của Apollo 11, Tiefe & Ferne hơn 1 phút lúc đáp Sao Hỏa, vince khoảng 20 giây nhiễu radio lúc mất liên lạc.
  - Theo Gemini, các đoạn tắt nhạc này là điểm mạnh nhất về âm thanh của từng video.
- Ngách tiếng Đức đã có lời chê nhạc to (`research/niche-dna-2026-12-04/audience-demand.md`). Vì vậy giữ mức DNA (dưới giọng 18-20 dB) là an toàn.

**SFX (hiệu ứng âm thanh): không bắt buộc để viral, nhưng là chỗ để làm khác.**
- Các kênh faceless nhỏ viral nhất dùng rất ít hoặc không dùng SFX:
  - Sternenakte: khoảng 1,2-1,3 SFX/phút, chủ yếu whoosh và tiếng trầm nhấn.
  - Tiefe & Ferne: 0 SFX.
- Các phim làm dày (vince, Terra X, NZZ: 2,2-3,2 SFX/phút) dùng **âm thanh "thật" gắn với hình**: tiếng động cơ phóng, tiếng bíp Quindar (tiếng bíp mở/đóng kênh liên lạc Apollo), nhiễu radio, gió lúc vào lại khí quyển. Kèm theo đó là **3-6 phút tiếng gốc**. Không video nào rải whoosh dày.
- Đề xuất cho Raumzeugen:
  - Khoảng 1,5-2,5 SFX/phút.
  - Ít nhất 70% là âm thật gắn với cảnh tư liệu.
  - Whoosh và tiếng trầm nhấn chỉ dùng ở chỗ chuyển chương hoặc khi sa bàn hiện ra.

**Tiếng gốc là khác biệt lớn nhất giữa phim "kênh nhỏ" và phim "làm dày".**
- Ba video có tiếng gốc nhiều nhất chiếm 20-30% thời lượng là tiếng gốc.
- DNA hiện giới hạn 3-5 đoạn, tổng tối đa khoảng 100 giây. Bản test sẽ thử mức cao hơn (mục 2). Đổi DNA phải hỏi Sếp.

## 1. Câu hỏi bản test phải trả lời
| Mã | Giả thuyết | Biến thể so sánh |
|---|---|---|
| H1 | Sa bàn Remotion giúp hiểu cơ chế mà **không làm mất cảm giác tư liệu thật** | B so với B-không-sa-bàn |
| H2 | Âm thanh 5 lớp, SFX thật và tiếng gốc làm video sống hơn hẳn bản chỉ có giọng và nhạc | B so với A |
| H3 | Cách dùng nhạc: nhạc nhỏ có tắt nhạc cho tiếng gốc, nhạc phủ kín, hay không nhạc | B, B-nhạc-kín, B-không-nhạc |
| H4 | Tiếng gốc làm điểm ngắt nhịp thay được người dẫn (không có chỗ "chết" quá 45 giây) | Đo trên B |
| H5 | Quy trình làm được trong thời gian chấp nhận được | Ghi giờ công từng bước |

## 2. Đề và phạm vi
- **Đề: Apollo 13, một đoạn dưới 60 giây** (Sếp chốt 2026-12-04), khoảng 110-120 chữ lời đọc:
  - 0-15 giây: sự cố bình oxy, kèm tiếng gốc "Houston, we've had a problem".
  - 15-45 giây: CO2 tăng dần. Hộp lọc vuông của khoang chỉ huy không lắp vừa lỗ tròn của module Mặt Trăng. Sa bàn chiếm khoảng 12-15 giây.
  - 45-60 giây: dùng băng dính, túi nhựa và bìa ghép bộ lọc, có tiếng gốc xác nhận từ Houston, rồi chốt câu.
- **Vì sao chọn đề này:**
  - Không có người chết, nên không vướng luật đạo đức.
  - Kho nguồn dày, đều thuộc tầng A:
    - images.nasa.gov có 18 video năm 1970: phóng, họp báo hủy đổ bộ, hạ cánh xuống biển.
    - NARA RG 255-PV có phim Apollo 7-13.
    - archive.org có băng âm thanh Apollo 13 do JSC đăng, gồm bản `Apollo13AudioMix` (Public Domain Mark).
    - Apollo Flight Journal có chỉ mục video.
  - Có một cơ chế **phải giải thích**, đúng chỗ cho sa bàn: hộp lọc CO2 vuông của khoang chỉ huy không lắp vừa lỗ tròn của module Mặt Trăng.
  - Nhu cầu đã được chứng minh: vince 749k, Niklas Kolorz 117k, HD Dokus 194k.
  - Băng gốc có những khoảnh khắc tắt nhạc rất mạnh (đã kiểm ở video của vince).
- **Đây là bản thử kỹ thuật, chưa phải tập 1.** Nếu Sếp chọn Apollo 13 làm tập, đoạn này dùng lại được. Mọi con số và ngày tháng phải có nguồn trong `research/apollo13-test/facts.md` trước khi viết lời.
- **Tiếng gốc trong 60 giây:** 2 đoạn, tổng khoảng 10-12 giây (khoảng 20%).

## 3. Các biến thể
Cả 3 bản render từ **một composition Remotion**, bật tắt bằng props. Mỗi bản dưới 60 giây, hình và giọng giống nhau.

| Bản | Hình | Tiếng gốc | Nhạc | SFX và tiếng nền |
|---|---|---|---|---|
| **A**: nền, giống LaikaV4 | Tư liệu cộng ảnh tĩnh, không sa bàn | Có, nhưng nhạc vẫn chạy dưới | 1 bài phủ kín, dưới giọng 18 dB | Không |
| **B**: đầy đủ | Tư liệu cộng 1 khối sa bàn (12-15 giây) | 2 đoạn, tắt nhạc khi phát | 1 bài, tắt khoảng 1 giây trước cú lật | Khoảng 3-4 điểm (Quindar, báo động thật, nhiễu radio, tiếng nền khoang tàu) |
| **C**: như B nhưng không nhạc | như B | như B | Không có | như B |

A so với B kiểm H1 và H2 cùng lúc (sa bàn cộng âm thanh). B so với C kiểm H3. Nếu A với B chênh nhiều, tách sa bàn ra làm thêm một bản phụ để biết yếu tố nào tạo khác biệt.

## 4. Chuẩn bị nguyên liệu
| # | Việc | Công cụ, nguồn | Ai | Ước giờ |
|---|---|---|---|---|
| 1 | `facts.md` (có nguồn từng dữ kiện), kịch bản tiếng Đức khoảng 420-450 chữ, bản lược tiếng Việt | Apollo Flight Journal, NASA, NARA | Claude → **Sếp duyệt ý** | 1,5 giờ |
| 2 | Tải tư liệu và lập bảng nguồn theo mẫu ở `nguon-tu-lieu-hop-phap.md` mục 2.2 | images.nasa.gov API, NARA RG 255, AFJ; yt-dlp `--write-info-json` | Claude | 1,5 giờ |
| 3 | Tải băng gốc, kiểm trường `licenseurl`, cắt 3-4 đoạn, làm phụ đề tiếng Đức | archive.org `Apollo13AudioMix` và các file JSC | Claude | 1 giờ |
| 4 | Giọng Konrad cùng mốc thời gian từng từ | skill `tts` và mlx-whisper (tắt nối ngữ cảnh) | Claude | 0,5 giờ |
| 5 | **Bộ mẫu Remotion dùng chung** ở `pilot/shared/`: `GridStage`, `ScaleCompare`, `ArchivalFrame`, `OTonSubtitle`, `ChapterBreak`, `SourceCredits`, và `AutoDuck` (hạ nhạc theo mốc từng từ, tắt nhạc theo dòng `[O-TON]`) | Remotion 4 | Claude | 3-4 giờ |
| 6 | Vật thể cho sa bàn: hộp lọc vuông, lỗ tròn, module Mặt Trăng dạng đất sét trắng (2-3 ảnh), ghi "KI-Illustration" | 9router `cx/gpt-image-2.6-sunburst` | Claude | 0,5 giờ |
| 7 | **Nhạc: 3 bài từ YouTube Audio Library** | YouTube Studio > Audio Library. Lọc "Attribution not required", không lời; thể loại Cinematic hoặc Ambient; tâm trạng Dark, Calm, Dramatic; dài từ 2 phút | **Sếp tải** (em không vào được Studio). Hoặc Sếp cho em dùng Chrome của Sếp để chọn | 0,5 giờ |
| 8 | SFX: Quindar, báo động, nhiễu radio lấy từ băng NASA. Tiếng gầm phóng lấy từ tiếng gốc phim phóng KSC 1970. Tiếng nền từ Freesound CC0. Whoosh và tiếng trầm nhấn tự tổng hợp bằng ffmpeg (không vướng giấy phép) | NASA, Freesound CC0, ffmpeg | Claude | 1 giờ |
| 9 | Dựng `pilot/apollo13-test/` và render 5 bản 480p (bản B thêm 1080p) | Remotion | Claude | 2 giờ |

Với bản dưới 60 giây, kịch bản chỉ khoảng 110-120 chữ. Các bước 1-4 và 6-8 giảm còn khoảng một nửa. Bước 5 (bộ mẫu Remotion) làm một lần, dùng lại cho mọi tập. Tổng khoảng 6-8 giờ, gói trong 1-2 phiên. Render 3 bản ở 480p, riêng bản B thêm 1080p. Media để ngoài Git (luật 9), đặt ở `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/apollo13-test/`.

## 5. Đo và chấm
**Đo tự động** (script ffmpeg, chạy cho cả 5 bản):
- Video tư liệu từ 80% thời lượng (luật 1).
- Số giây mỗi cảnh: tư liệu 3-6 giây, sa bàn 8-15 giây.
- Âm lượng -14 LUFS (±1), đỉnh dưới -1 dBTP.
- Nhạc thấp hơn giọng 16-20 dB, đo bằng cách tách lớp.
- Đếm SFX, tổng giây tiếng gốc, đoạn dài nhất chỉ có một loại hình.

**Gemini 4 Neon chấm mù:**
- Mỗi bản mang nhãn ngẫu nhiên (X1-X5), chấm trong phiên riêng, cấp file mp4 và mp3. Chạy 2 lượt, đổi thứ tự để giảm nhiễu.
- Thang 1-10 cho 7 tiêu chí:
  1. Muốn xem tiếp (chỉ ra chỗ muốn tua).
  2. Hiểu cơ chế lọc CO2.
  3. Cảm giác tư liệu thật.
  4. Âm thanh dễ chịu (nhạc có lấn giọng không).
  5. Khớp hình với lời.
  6. Sai thời đại.
  7. Lỗi đọc.
- Thêm một lượt so từng cặp: A với B, B với từng biến thể của B.

**Sếp chấm:** xem 3 bản (mỗi bản dưới 60 giây, tổng khoảng 3 phút) theo cùng thang, rồi chọn bản thích nhất.

**Ngưỡng quyết định:**
- **H2 đạt** nếu B hơn A ít nhất 1 điểm trung bình ở cả Gemini lẫn Sếp.
- **H1 đạt** nếu tiêu chí "hiểu cơ chế" tăng ít nhất 1 điểm và "cảm giác tư liệu thật" không giảm quá 0,5. Không đạt thì sa bàn chỉ dùng cho quỹ đạo và số liệu, không dùng ảnh AI.
- **H3:** chọn bản nhạc có điểm "âm thanh" cộng "muốn xem tiếp" cao nhất. Nếu B-không-nhạc chỉ kém B dưới 0,5 điểm và Sếp thích hơn, cân nhắc "nhạc tối thiểu" (chỉ ở mở đầu, chuyển chương và cao trào).
- **H4 đạt** nếu không có đoạn quá 45 giây chỉ một loại hình, và Gemini không đánh dấu chỗ chán quá 20 giây.
- **H5:** ghi giờ công từng bước, tách phần làm một lần (bộ mẫu Remotion) khỏi phần làm mỗi tập, để ước chi phí cho một tập 12 phút.

Sau khi test xong:
- Ghi kết quả vào `research/apollo13-test/ket-qua.md`.
- Đề xuất sửa DNA (mục 5 nhịp cảnh, 8 hình, 9 âm thanh) và `card-rules.md` (cách tính số trong sa bàn) để Sếp duyệt.

## 6. Cần Sếp quyết trước khi làm
1. Duyệt đề test Apollo 13, đoạn dưới 60 giây.
2. Tiếng gốc trong bản test thử ở mức khoảng 20% thời lượng, cao hơn trần hiện tại của DNA. Chỉ là thử, chưa đổi DNA.
3. Nhạc: Sếp tự tải 1-2 bài từ YouTube Audio Library theo tiêu chí ở bước 7, hay cho em dùng Chrome đã đăng nhập của Sếp để chọn?
4. Đặt bộ mẫu dùng chung ở `pilot/shared/` được không?
