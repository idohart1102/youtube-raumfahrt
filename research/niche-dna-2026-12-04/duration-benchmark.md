# Độ dài video trong ngách vũ trụ tiếng Đức: 25-30 phút có chạy không?

Ngày đo: 2026-12-04. Nguồn: vidIQ MCP (24 lượt gọi). Người làm: Claude (subagent nghiên cứu).
Câu hỏi của Sếp: làm phim tài liệu 25-30 phút thay cho 10-12 phút có hợp ngách Đức không, và "tốt" trông như thế nào theo độ dài và cỡ kênh.

## 1. Cách làm

- **Chọn kênh** (13 kênh, chia 3 nhóm):
  - Kênh nhỏ kể chuyện vũ trụ, không lộ mặt (faceless).
  - Kênh ru ngủ (Doku zum Einschlafen, tức "phim tài liệu để ngủ") dài trên 60 phút.
  - Kênh lớn đã đứng vững.
  - Tìm bằng `vidiq_similar_channels` (từ Sternenakte), hai lượt `vidiq_channel_search` (lọc tiếng Đức, và lọc độ dài trung bình 20-40 phút), cùng ba lượt `vidiq_outliers` (video vượt trội) tiếng Đức.
  - Loại kênh chỉ đăng tin ngắn.
- **Lấy video**: `vidiq_channel_videos` dạng dài.
  - Kênh nhỏ: một lượt, vì danh sách "phổ biến" và "mới nhất" trùng nhau.
  - Kênh lớn: lấy danh sách mới nhất (khoảng 50 video). Danh sách này ít thiên lệch hơn danh sách phổ biến.
  - Riêng Astro-Tim, SENKRECHTSTARTER và WELT Space lấy cả hai danh sách.
- **Chuẩn hóa**: lấy view của mỗi video chia cho **trung vị view của chính kênh đó** trong mẫu đã lấy. Kết quả gọi là "tỉ lệ so trung vị kênh", gần giống breakout score.
  - Video đăng dưới 3 ngày bị loại ở WELT Space. Các kênh khác giữ nguyên (ghi chú bên dưới).
- **Nhóm độ dài**: dưới 12 phút, 12-20, 20-35, 35-60, trên 60.
- **Giới hạn lớn nhất**:
  - vidIQ không có tỉ lệ giữ chân người xem (retention) và thời lượng xem trung bình (AVD). Vì thế bài này đo **view**, không đo **thời gian xem**.
  - Video có tuổi khác nhau (từ vài ngày tới vài tháng), nên tỉ lệ có nhiễu.
  - Ba lượt tìm outlier tiếng Đức trả về rất nhiều kết quả lạc đề, nên danh sách video thắng ở mục 4 chủ yếu lấy từ danh sách video của các kênh.

## 2. Bảng kênh

| Kênh (ID) | Loại | Sub | Lập kênh | Nhịp đăng dài | Độ dài thường dùng | Sub / 1.000 view (cả đời kênh) |
|---|---|---|---|---|---|---|
| Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A) | Faceless, chuyện có thật | 985 (03/12) | 21/10/2026 | 7 video trong 25 ngày (~2/tuần) | 9-13 phút | 0,8 |
| Kosmos Archiv (UCnllo8zC7yMAaBt4DrrnHWg) | Faceless, giọng AI + ảnh AI (tự ghi trong mô tả), đăng ký ở BR | 4.280 | 25/01/2026 | 13 video trong 16 ngày (gần như ngày nào cũng đăng) | 14-41 phút (TB 30 ngày ~25 phút) | 24 (kênh rất mới, mẫu số nhỏ) |
| Mission Unendlichkeit (UCOZBUTEVDsF5l7rRqgT1Opw) | Faceless, chuyện có thật + vũ trụ học | 487 | 08/11/2026 | 12 video trong 25 ngày | 9-11 phút | 0,7 |
| Unmögliches Universum (UCyYGJ-fpFHnjGrpUYyktn8Q) | Faceless, danh sách | 574 | 11/2026 | 8 video trong ~15 ngày | 8-13 phút | 1,7 |
| Universum Mysterien (UCshg2vPIIs1RP7Hi0nx6kFw) | Ru ngủ, đăng ký ở TR | 7.490 | 22/07/2025 | ~23 video/30 ngày | ~94 phút | 3,1 |
| Späte Wissenschaft (UCiS21VCfZ0I_G598DiNQPng) | Ru ngủ, đăng ký ở TR | 9.690 | 23/07/2025 | 21 video/30 ngày | ~93 phút | 3,4 (chỉ có số liệu kênh) |
| Die Weltraumbibliothek (UCDgEyp1eZjvSWfuwxuUGH7Q) | Audio-doku ru ngủ | 1.340 | 24/08/2026 | 40 video trong 3,5 tháng (~3/tuần) | 95-134 phút | 6,7 |
| TheSimplySpace (UCUby3_hkUyXaJGu4htWV3Zg) | Faceless khoa học vũ trụ | 267.000 | 05/2020 | 33 video/năm, view 1 năm giảm 52% | Hai cỡ: ~12 phút và 60-75 phút (bản gộp) | 6,6 |
| Astro-Tim (UCTkYT9IjUuhmkXbwYEohIwQ) | Có mặt, khoa học/thảm họa | 432.000 | 10/2015 | 148 video dài/năm (~3/tuần) | 9-16 phút ngày thường + 35-51 phút cuối tuần | 4,4 |
| Urknall, Weltall und das Leben (UClDnGiwSyTyu7gxO8X5U18g) | Bài giảng | 365.000 | 09/2014 | 97/năm (2/tuần, thứ Năm và Chủ nhật) | 15-80 phút | 2,5 |
| SENKRECHTSTARTER (UCxKve2IFHOPx7NR4BQw16zw) | Có mặt, tin và kỹ thuật tên lửa | 116.000 | 11/2019 | 73/năm (tin mỗi Chủ nhật) | 17-26 phút | 3,8 |
| Mars Chroniken (UChGMgfuwNjUwoCsfH38ZeNQ) | Có mặt, công nghiệp vũ trụ (AT) | 64.200 | 09/2020 | 121 video dài + 875 Shorts/năm | 14-30 phút | 4,1 |
| WELT Space (UCWXKxhH_3mJ0W34iqlfkR3w) | Đài truyền hình, phim tài liệu mua lại | 59.200 | 01/2018 | 56/năm | 5-6 phút (clip), 20-30 và 45-53 phút (phim) | 2,4 |

Ghi chú: Sub mỗi 1.000 view chỉ tính được ở mức kênh (tổng sub chia tổng view), không tính được cho từng video.

## 3. Phân tích theo độ dài

### 3a. Từng kênh

Mỗi ô ghi: số video / tỉ lệ trung vị so với trung vị kênh / like trên view / bình luận trên 1.000 view.

| Kênh (cỡ mẫu, trung vị view) | Dưới 12 | 12-20 | 20-35 | 35-60 | Trên 60 |
|---|---|---|---|---|---|
| Sternenakte (7; 58.400) | 6 / 0,95x / 0,43% / 0,54 | 1 / 1,92x | - | - | - |
| Kosmos Archiv (13; 1.829) | - | 6 / **0,34x** / 0,53% / 1,0 | 4 / **8,3x** / 0,71% / 1,0 | 3 / **27x** / 0,64% / 1,4 | - |
| Mission Unendlichkeit (12; 18.170) | 12 / 1,00x / 0,36% / 0,57 | - | - | - | - |
| Unmögliches Universum (8; 7.258) | 7 / 0,95x / 0,49% | 1 / 2,8x | - | - | - |
| Universum Mysterien (50 video top trên 205; 23.766) | - | - | - | - | 50 / 1,0x / 0,79% |
| Die Weltraumbibliothek (40, đủ cả kênh; 1.396) | - | - | - | - | 40 / 1,0x |
| TheSimplySpace (50; 126.548)* | - | 34 / 0,97x (bản ~12 phút) | - | - | 16 / 1,13x |
| Astro-Tim (50 mới nhất; 224.116) | 13 / 1,00x / 2,15% / 1,6 | 21 / 0,89x / 2,48% / 1,8 | 2 / 1,99x / 1,93% / 1,9 | 13 / 1,04x / 2,05% / 1,9 | 1 / 1,14x |
| SENKRECHTSTARTER (49 mới nhất; 55.225) | - | 20 / 0,93x / 2,99% / 1,9 | 27 / **1,36x** / 2,80% / 1,9 | 2 / 0,73x | - |
| WELT Space (36 mới nhất; 46.891) | 7 / 1,02x / 0,64% / 1,9 | 3 / 0,49x / 0,65% / 2,4 | 17 / 0,73x / 0,59% / 0,5 | 9 / **1,87x** / 0,57% / 0,8 | - |
| Urknall WudL (49 mới nhất; 49.658) | 1 / 9,6x (clip Lesch 6 phút) | 9 / 1,00x / 2,02% / 1,8 | 18 / **1,37x** / 2,07% / 2,6 | 12 / 0,93x / 2,61% / 2,5 | 9 / 0,93x |
| Mars Chroniken (49 mới nhất; 40.704) | 3 / 0,79x / 4,56% | 23 / **1,20x** / 3,16% / 1,7 | 18 / 0,92x / 3,54% / 2,8 | 2 / 1,49x | 3 / 0,17x (phỏng vấn) |

\* Danh sách TheSimplySpace vidIQ trả về chỉ có video từ 100k view trở lên, dừng ở 08/2025, nên có thể đã bị lọc. Đọc như tham khảo.

### 3b. Gộp toàn mẫu

Đơn vị là tỉ lệ so trung vị kênh.

| Nhóm | Số video | Trung vị | Trung bình | Tỉ lệ video ≥2x |
|---|---|---|---|---|
| Dưới 12 phút | 49 | 0,98 | 2,95 | 29% |
| 12-20 | 118 | 0,96 | 1,37 | 17% |
| **20-35** | 86 | **1,13** | 1,74 | 24% |
| 35-60 | 41 | 1,10 | 2,81 | 15% |
| Trên 60 | 119 | 1,01 | 2,17 | 24% |

- **20-35 phút, bỏ Kosmos Archiv** (82 video): trung vị **1,03x**. Tức gần như ngang bằng.
- **Chỉ xét 24-31 phút** (31 video ở 5 kênh): trung vị **1,36x**. Bỏ Kosmos Archiv còn **1,27x**.
- **So trực tiếp 20-35 với 12-20 trong cùng kênh** (kênh có ít nhất 3 video mỗi nhóm):

  | Kênh | Hệ số 20-35 so với 12-20 |
  |---|---|
  | SENKRECHTSTARTER | 1,46x |
  | WELT Space | 1,49x |
  | Urknall | 1,37x |
  | Mars Chroniken | 0,76x |
  | Kosmos Archiv | 24x (mẫu rất nhỏ) |

- **Like/view**:
  - Kênh faceless nhỏ ở mức 0,4-0,7%. Kênh có người dẫn ở mức 2-4,5%.
  - Đổi độ dài không làm like/view đổi rõ trong cùng kênh. Riêng Kosmos Archiv 20-35 phút đạt 0,71%, cao hơn mức 0,53% của nhóm 12-20.
- **Bình luận trên 1.000 view**: không có xu hướng nhất quán theo độ dài, dao động 0,5-2,8.

## 4. Video 20-40 phút về lịch sử vũ trụ có trên 30k view (tất cả tìm được)

Mẫu rất mỏng. Không tìm thấy video nào của kênh faceless dùng tư liệu thật nằm gọn trong 20-40 phút và vượt 30k view.

| videoId | Tiêu đề (nghĩa tiếng Việt) | Kênh (sub) | View | Dài | Ngày đăng | Nhãn AI |
|---|---|---|---|---|---|---|
| ux1f-vacv3o | APOLLO 11: Die unglaubliche Wahrheit über die Mondlandung! Die wichtigste NASA-Mission (Apollo 11: sự thật khó tin về cuộc đổ bộ Mặt Trăng) | WELT Space (59,2k) | 64.386 | 27:22 | 21/10/2026 | vidIQ không ghi |
| SmfbsLPrgww | MARS-BESIEDLUNG: Vom Mythos zur Mission – Wo die Reise zum Roten Planeten begann, Folge 1 (Định cư sao Hỏa: từ huyền thoại tới sứ mệnh, tập 1) | WELT Space (59,2k) | 52.938 | 21:47 | 13/09/2026 | vidIQ không ghi; chỉ một phần là lịch sử |
| MVVOq3IPQCY | Warum die NASA ihre wiederverwendbaren Shuttle-Triebwerke im Pazifik versenkt (Vì sao NASA đánh chìm động cơ tàu con thoi tái sử dụng xuống Thái Bình Dương) | Mars Chroniken (64,2k) | 51.892 | 29:37 | 04/10/2026 | vidIQ không ghi; có người dẫn |
| DYiXcSguKKw | MARS-ROVER PERSEVERANCE: Die Suche nach den Geheimnissen des Universums (Xe tự hành Perseverance đi tìm bí mật vũ trụ) | WELT Space (59,2k) | 34.169 | 28:01 | 03/09/2026 | vidIQ không ghi; sứ mệnh gần đây, sát ranh giới "lịch sử" |
| 5QpGaMpSXiU | Was die Apollo-Astronauten wirklich auf dem Mond sahen – und warum Deutschland mitflog (Phi hành gia Apollo thật sự thấy gì trên Mặt Trăng, và vì sao Đức cùng bay) | Kosmos Archiv (4,3k) | 71.548 | **40:37** (vượt 40 phút một chút) | 17/11/2026 | Kênh tự ghi dùng giọng AI và ảnh AI; vidIQ chưa gắn nhãn |
| Y-vd0QA0a5Y | Warum die NASA nach 1972 nie wieder Astronauten zum Mond schickte (Vì sao sau 1972 NASA không đưa người lên Mặt Trăng nữa) | Kosmos Archiv (4,3k) | 49.845 | **40:33** (vượt 40 phút một chút) | 23/11/2026 | Như trên |

**Sát ngưỡng**, dưới 30k hoặc không hẳn là lịch sử:

- Kosmos Archiv có hai video Apollo/Duke dài 24-27 phút (SFh9yk0QFYM 24:19, 23,4k; xfv6-1STix0 26:33, 22,4k). Tính theo kênh, cả hai là cú vượt 12x so với trung vị.
- SENKRECHTSTARTER "STARSHIP: Der lange Weg in den Orbit" (Starship: đường dài tới quỹ đạo), oWIxdIegzXk, 25:16, 65k.
- WELT Space "Stephen Hawking… Folge 1", voLCFg6KzfU, 26:38, 36,6k.

**Đối chứng: chuyện lịch sử vũ trụ ngắn thắng lớn hơn nhiều**:

- TheSimplySpace, video về chuyến đi bộ ngoài không gian của Leonov, mCYtbu3rz8k: 12:26, 980k view.
- Astro-Tim, chuyện Komarow, TIx1kuyUHVw: 9:47, 340k.
- Astro-Tim, chuyện Venera, JTp8p5IlKcU: 11:02, 422k.
- Sternenakte, nhện trên Skylab: 11:47, 679k.

**Trên 40 phút**:

- ARTE "Nazi Space Race: Die dunkle Seite der Mondlandung" (Cuộc đua vũ trụ của Quốc xã: mặt tối của cuộc đổ bộ Mặt Trăng), sNQBmSzyiEI: 46:33, 343k, kênh 2,8 triệu sub.
- Urknall "382 Kilo vom Mond • Was Apollo wirklich zur Erde brachte" (382 kg từ Mặt Trăng: Apollo thật sự mang gì về), rVdiJyCctus: 65 phút, 73,7k.

## 5. FACTS và INFERENCES

### FACTS (số đo trực tiếp từ vidIQ, ngày 04/12/2026)

1. Trong 82 video 20-35 phút ở các kênh vũ trụ Đức (không tính Kosmos Archiv), trung vị view bằng **1,03 lần** trung vị kênh. Video 24-31 phút đạt 1,27-1,36 lần.
2. Ở 3 trên 4 kênh lớn có cả hai cỡ (SENKRECHTSTARTER, WELT Space, Urknall), video 20-35 phút có trung vị view cao hơn video 12-20 phút khoảng 1,4-1,5 lần. Mars Chroniken ngược lại (0,76 lần).
3. Kênh faceless nhỏ duy nhất làm 20-40 phút là Kosmos Archiv. Các video 14-19 phút của kênh này nằm ở 326-1.829 view. Mọi cú vượt của kênh đều nằm ở video 24-41 phút về Apollo: 22-72k view, gấp 12-39 lần trung vị.
   - Kênh dùng giọng AI và ảnh AI, bị khán giả chê ảnh AI sai (xem `docs/reference-dna.md`).
   - Kênh mới chạy dạng này khoảng 3 tuần.
4. Sternenakte, Mission Unendlichkeit và Unmögliches Universum đều làm 8-13 phút. Cả ba có video 130-680k view trong tháng đầu.
5. Không tìm thấy kênh faceless tiếng Đức nào kể lịch sử vũ trụ bằng **tư liệu thật** ở độ dài 25-30 phút để so.
6. Kênh ru ngủ trên 90 phút (Universum Mysterien, Späte Wissenschaft) đăng gần như mỗi ngày.
   - Universum Mysterien: trung vị trong 50 video top là ~24k view.
   - Die Weltraumbibliothek (đủ 40 video): trung vị chỉ 1,4k view.
   - Đề tài của nhóm này là vũ trụ học và khoảng cách, không phải lịch sử sứ mệnh.
7. Like/view không đổi rõ theo độ dài trong cùng một kênh.

### INFERENCES (suy luận, chưa kiểm được)

1. **Video 25-30 phút không bị phạt về view** trong ngách Đức. Ở kênh đã có khán giả, dạng này còn hơi nhỉnh hơn 12-20 phút.
   - Vì vidIQ không có retention, nếu tỉ lệ xem giữ ở mức hợp lý thì thời gian xem mỗi lượt view có thể gấp khoảng 2-2,5 lần. Đây là lợi thế chính của video dài về thuật toán và doanh thu.
   - Đây là suy luận, không phải số đo.
2. **Bằng chứng cho kênh mới, faceless, tư liệu thật ở 25-30 phút là yếu.**
   - Tín hiệu dương duy nhất (Kosmos Archiv) bị nhiễu: mẫu 13 video, đề Apollo đang nóng (Artemis II, Charlie Duke 91 tuổi), và tiêu đề kiểu "verrät ENDLICH" (cuối cùng cũng tiết lộ).
   - Có thể đề tài, chứ không phải độ dài, đã tạo cú vượt.
3. **Cú vượt lớn nhất của chuyện lịch sử vũ trụ ở Đức vẫn nằm ở 9-13 phút**: 340k-980k view, gồm Leonov, Komarow, Venera, Skylab. Video 20-40 phút về lịch sử đạt trần quan sát được khoảng 50-72k ở kênh 4-64k sub.
   - Điều này cho thấy 10-12 phút dễ "nổ" hơn, còn 25-30 phút cho mức sàn ổn định hơn ở kênh đã có người xem.
4. **Chi phí**: theo luật video tư liệu chiếm từ 80% thời lượng, 25-30 phút cần lượng cảnh thật gấp khoảng 2,5 lần.
   - Chỉ đề lớn và có kho NASA dày mới đủ: Apollo 13, Challenger, Sojus 11, Mir cháy, Skylab rơi.
   - Nhịp đăng sẽ tụt từ khoảng 2 video/tuần xuống khoảng 1 video/tuần. Mọi kênh faceless nhỏ đang thắng đều đăng 2-7 video/tuần.

## 6. Kết luận về 25-30 phút

- **Phán quyết**: 25-30 phút **khả thi**, không có dấu hiệu bị khán giả Đức chê. Nhưng **chưa có bằng chứng** rằng dạng này giúp một kênh faceless mới dùng tư liệu thật tăng nhanh hơn 10-12 phút. Bằng chứng hiện có nghiêng về:
  - 10-14 phút để tạo cú vượt khi mới mở kênh.
  - 25-30 phút như "tập lớn" cho đề lớn.
- **Độ tin cậy**:
  - Thấp-trung bình cho kênh nhỏ: 1 kênh so sánh, 4 video, nhiễu bởi AI và đề nóng.
  - Trung bình cho kênh lớn: 4 kênh, 86 video.
- **Gợi ý thử** (Sếp quyết; đổi `docs/channel-dna.md` hoặc `docs/decisions.md` cần Sếp duyệt):
  - Giữ chuẩn 12-15 phút.
  - Làm 3 tập 25-30 phút cho đề lớn có kho phim dày (ví dụ Apollo 13, Challenger, Sojus 11).
  - Đo AVD và tỉ lệ xem trong YouTube Studio sau 7 và 28 ngày, so với tập ngắn, rồi mới đổi chuẩn.
- **Ngưỡng "tốt" để so khi kênh đã chạy**:
  - Kênh faceless dưới 5k sub: video tốt đạt 20-70k view trong 2-3 tuần, like/view 0,5-0,7%.
  - Kênh 50-120k sub: video 25-30 phút đạt 50-200k, like/view 0,6% (đài truyền hình) tới 3% (có người dẫn).
