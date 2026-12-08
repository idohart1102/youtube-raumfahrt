# Gói phiên Opus: brief · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **19,089 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 188 |  |
| raw.md tóm tắt | 1,804 |  |
| Danh sách nghi gộp (Neon + GPT) | 91 |  |
| brief.md hiện tại | 5,925 |  |
| facts.md hiện tại | 11,081 |  |

## Đề đã duyệt
- topic: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS
- angle: Echtzeit-Notfall im Weltall: 1,5 Liter Kühlwasser im Helm bei Schwerelosigkeit, Blindflug im Schatten der Erde und die übersehene Warnung von EVA-22 (NASA MIB 2014)
- length_group: 22-26
- skin: raumzeugen
- title_approved: An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser
- title_approved_by: Sếp, 2026-12-08, qua MrBeast (ngoại lệ ngoài bảng K1-K10, tiền lệ E003/E006)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## raw.md tóm tắt
# Số liệu thô tập E007 (`raw.md`) — Luca Parmitano & EVA-23 (16/07/2013)
> **Ghi chú kiểm tra dữ liệu đầu vào:** Tại thời điểm phiên `research` chạy, `brief.md` và `promise.md` được cung cấp ở trạng thái `(CHƯA CÓ)`; `footage.yaml` chỉ mới có phần chú thích mẫu (chưa có file media thực tế để mở xem/nghe). Toàn b
---
## 1. Dữ kiện chính thức theo mã (`F01` – `F42`)
### A. Bối cảnh sứ mệnh, nhân sự và thiết bị
### B. Lời cảnh báo bị bỏ qua ở EVA-22 (09/07/2013)
### C. Diễn biến theo thời gian thực của EVA-23 (16/07/2013)
### D. Lượng nước, cơ chế hỏng hóc kỹ thuật & Báo cáo điều tra NASA MIB (2014)
### E. Góc DACH (Đức – Áo – Thụy Sĩ) trực tiếp & hệ quả
---
## 2. Lời trích nguyên văn có thể dùng (Người nói, Ngày, Nguồn)
> *Lưu ý kịch bản:* Toàn bộ lời trích dưới đây là nguyên văn tiếng Anh từ tài liệu chính thức của NASA và ESA (khi đưa vào `script.de.md` có thể phát `[O-TON]` tiếng gốc kèm phụ đề Đức hoặc trích dịch sát nghĩa có nguồn trong `facts.md`).
1. **Luca Parmitano (EV2)** — *16/07/2013, 12:41:00 UTC, trên kênh bộ đàm EVA-23 (trích nguyên văn trong Báo cáo NASA MIB, 2014)*:
2. **Shane Kimbrough (CAPCOM tại Houston)** — *16/07/2013, ~13:05 UTC, truyền lệnh của Flight Director David Korth trên kênh không-địa NASA TV*:
3. **Chris Cassidy (EV1)** — *16/07/2013, ~13:38 UTC, báo cáo về Houston ngay sau khi mở mũ bảo hiểm cho Parmitano bên trong chốt gió Quest*:
4. **Luca Parmitano** — *20/08/2013, bài viết hồi ức chính thức trên blog ESA từ trạm ISS „EVA 23: exploring the frontier“*:
> **Lưu ý đầu phiên**: Ở thời điểm chạy bước 3a, `brief.md` và `promise.md` trong gói đầu vào đang ở trạng thái `(CHƯA CÓ)`, `footage.yaml` mới ở khung mẫu chú thích. Báo cáo dưới đây bám trực tiếp chủ đề, góc kể (`angle`) và tiêu đề đã duy
---
## 1. Dữ kiện theo mã (`F01` – `F52`)
### A. Nhân sự, sứ mệnh và bối cảnh trạm ISS (Expedition 36 / Sứ mệnh *Volare*)
### B. Cảnh báo bị bỏ qua: Chuyến đi bộ EVA-22 (09/07/2013)
### C. Diễn biến từng phút của EVA-23 (16/07/2013)
### D. Khám nghiệm kỹ thuật & Báo cáo Ủy ban Điều tra NASA (MIB 2014)
### E. Hệ quả kỹ thuật và các biện pháp cứu sinh ra đời từ EVA-23
### F. Góc kết nối DACH (Đức – Áo – Thụy Sĩ)
---
## 2. Lời trích nguyên văn có thể dùng (Ngắn, đúng nguồn để dẫn hoặc dịch sang tiếng Đức)
> **Quy tắc sử dụng cho bước 3b/3c**: Kịch bản tiếng Đức (`script.de.md`) sẽ dịch tự nhiên sang tiếng Đức hoặc lồng sau `[O-TON]`; mọi lời trích dưới đây đều xác thực người nói, ngày và nguồn chính thức. Chỉ giữ trích dẫn tiếng Anh cực ngắn
1. **Luca Parmitano** — Báo cáo đầu tiên về nước sau gáy trên sóng vô tuyến EVA-23, **16/07/2013 lúc 12:41:00 UTC** (PET 00:44):
2. **Chris Cassidy (EV1)** — Báo cáo cho Houston sau khi nếm/kiểm tra đặc tính nước và khi tháo mũ cho Parmitano trong khoang khóa khí *Quest*, **16/07/2013 (~12:55 UTC & 13:38 UTC)**:
3. **Shane Kimbrough (CAPCOM tại MCC-Houston)** — Lệnh chấm dứt sớm chuyến đi bộ truyền lên trạm, **16/07/2013 lúc 13:05:00 UTC** (PET 01:08):
4. **Luca Parmitano** — Hồi ký ngôi thứ nhất viết trên trạm ISS, đăng trên blog chính thức của ESA ngày **20/08/2013** (*"EVA 23: exploring the frontier"*):
5. **Chris Hansen (Chủ tịch Ủy ban Điều tra MIB của NASA)** — Họp báo công bố báo cáo điều tra ngày **26/02/2014**:
---
## 3. Băng tiếng gốc & Video tư liệu hợp pháp có thật (`O-TON` & Timestamp tham chiếu)
> Vì đây là sự kiện năm 2013 (không nằm trong *Apollo Flight Journal* của thập niên 1960–1970, mà nằm trong kho **NASA TV / Internet Archive / DVIDS / NTRS** thuộc phạm vi công cộng **Public Domain — NASA**), dưới đây là danh sách băng hình
1. **Bản ghi truyền hình trực tiếp NASA TV của EVA-23 (16/07/2013) — Bản tóm tắt chính thức của NASA (8 phút 42 giây)**
2. **Video thí nghiệm tái hiện lỗi EMU 3011 ngay bên trong trạm ISS (Tháng 07–08/2013 & Họp báo MIB tháng 02/2014)**
3. **Ảnh chụp độ phân giải cao Public Domain (NASA / Flickr NASA Johnson)**
---
## 4. Chi tiết ít người biết (Tạo chiều sâu khác biệt cho kịch bản)
1. **Tín hiệu điện tử đã báo trước 6 phút trước khi da gáy Parmitano cảm thấy ướt**: Ở phút 38 (~12:35 UTC, tức 6 phút trước câu báo cáo đầu tiên lúc 12:41 UTC), cảnh báo `CO2 Sensor Bad` đã bật sáng. Cảm biến CO2 của bộ đồ EMU dùng tia hồn
---
## 5. Điểm các nguồn mâu thuẫn hoặc dễ nhầm lẫn (Đánh dấu để bước 3b `facts.md` chốt chuẩn)
1. **Lượng nước thực tế ở EVA-23: `1,5 lít` so với `1,0 – 1,5 lít` hoặc `1,4 lít`**
2. **Lượng nước ở chuyến cảnh báo EVA-22 (09/07/2013): `0,5 lít` so với `0,5 – 1,0 lít`**
3. **Thời điểm phát hiện/xảy ra rò nước ở EVA-22 (09/07/2013)**
4. **Nguồn gốc chất bẩn làm tắc 8 lỗ trống tách nước (Vi khuẩn/mồ hôi vs. Cặn vô cơ Silicat)**
5. **Độ dài dự kiến của EVA-23 và tổng thời gian thực tế**
6. **Lưu ý kiểm chứng ảnh tư liệu (Tránh râu ông nọ cắm cằm bà kia)**
---
## 6. Danh mục nguồn chính thức cốt lõi (Dùng cho `facts.md`)
1. **NASA Mishap Investigation Board (MIB) Report (2014)** — *International Space Station (ISS) EVA Suit Water Intrusion High Visibility Close Call Mishap Investigation Report* (Chủ tịch ủy ban: Chris Hansen; công bố công khai 26/02/2014):

## Danh sách nghi gộp (Neon + GPT)
# Danh sách nghi gộp (E007, facts.md c5733b9da63a)
Nguồn: Neon Medium fact-check_v1.md; GPT (chưa kiểm bản này). Opus xử lý từng dòng (sửa facts.md / kịch bản, hoặc ghi lý do giữ).

| Mã | Dữ kiện (đầu dòng) | Neon Medium | GPT 6.2 sol |
|---|---|---|---|


## brief.md hiện tại
# Brief E007 · Luca Parmitano, EVA-23 (16.07.2013)
Opus 5.5 High · phiên brief (bước 3b) · 2026-12-08 · phân vai v5 · core `ac5ecd3f69c8`

## 1. Thông tin tập
| Mục | Nội dung |
|---|---|
| Mã | E007 · `parmitano-eva23` · bộ áo `raumzeugen` |
| Đề | Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS |
| Góc kể | Echtzeit-Notfall im Weltall (sự cố thời gian thực): rund 1,5 Liter Kühlwasser im Helm, Blindflug im Erdschatten (bay mù trong bóng Trái Đất), và lời cảnh báo bị bỏ qua từ EVA-22 (NASA MIB 2014) |
| Tiêu đề Sếp chốt | **An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser** („Ở trạm ISS, một phi hành gia suýt chết đuối – trong 1,5 lít nước“). Sếp duyệt 2026-12-08 qua MrBeast, ngoại lệ ngoài bảng K1-K10 (tiền lệ E003/E006) |
| Nhóm độ dài | 22-26 phút (chuẩn). Mục tiêu **2.650-3.000 từ tiếng Đức ≈ 22-25 phút** lời đọc ở 130 từ/phút, cộng khoảng 1,5-2 phút tiếng gốc + màn hình kết. Bản nháp nhắm **khoảng 2.850 từ (~24 phút)** |
| Sàn tư liệu thật | 75% chuẩn (footage-scout_v1: đủ tư liệu, không xin `floor_override`) |
| Người chết | Không. Không có băng tử nạn (`death_audio: false`). Vẫn kể tôn trọng, không phô nỗi sợ |

**Bắt buộc vì tiêu đề không có tên người** (tiêu đề ngoại lệ):
- Câu đầu mô tả video có **„Luca Parmitano“** và **sự kiện đi bộ ngoài ISS** (vd. „…Luca Parmitano bei seinem Außenbordeinsatz an der ISS am 16. Juli 2013…“).
- Tag có: `Luca Parmitano`, `EVA 23`, `Weltraumspaziergang`, `Außenbordeinsatz ISS`, `Raumanzug Wasser`, `NASA`, `ESA`.
- Kịch bản: tên „Luca Parmitano“ đọc trong **30 giây đầu**; cụm „Außenbordeinsatz“ (đi bộ ngoài trạm) hoặc „Weltraumspaziergang“ (đi bộ không gian) xuất hiện trong hook và ít nhất 3 lần nữa.
- Từ ngữ: „rund anderthalb Liter“ / „bis zu 1,5 Liter“ cho EVA-23 (xem facts F36); **không** nói „genau 1,5 Liter“. Động từ „ertrinken“ chỉ dùng như tiêu đề, kiểu „beinahe ertrunken“ (suýt chết đuối); không nói anh „ertrank“.

## 2. Kiểu cấu trúc: **K2 Giải cứu lai K1** (A.6)
Lệnh phiên ghi „K1 Echtzeit-Störfall / K2 Rätsel“; trong thực đơn A.6 hai kiểu đó ứng với **K2 Giải cứu** (sự cố suýt hỏng, mỗi vấn đề một bậc) và phần lõi của **K1 Đếm ngược** (lần theo cảnh báo bị bỏ qua). Em chọn:
- **Xương sống K2**: sự cố → 4 vấn đề nối tiếp, mỗi vấn đề một bậc câu hỏi: (1) nước từ đâu, (2) sao Houston không gọi về ngay mà anh lại đi một mình, (3) mù và điếc trong bóng Trái Đất thì tìm đường về cửa thế nào, (4) đã vào chốt gió sao vẫn phải chờ mới được tháo mũ.
- **Mảnh K1 nằm sau giải cứu** (đơn vị 2): hồi tưởng ngắn EVA-22 (09.07.2013) ngay ở chương bối cảnh như một chi tiết đời thường („tóc ướt, lời giải thích dễ chịu: túi nước uống“) → khi giải cứu xong mới lật: ủy ban điều tra NASA (MIB) tìm ra **cùng bộ đồ, cùng lỗi, 7 ngày trước**, và nút thắt kỹ thuật (bộ FPS 19.000 vòng/phút tắc cặn từ bộ lọc dưới mặt đất).
- **Lật lớn ở ~66-72%**: „Der Fehler kam nicht aus dem All. Er kam aus einem Filter auf der Erde – und er hatte sich eine Woche vorher schon gemeldet.“ (Lỗi không đến từ vũ trụ, nó đến từ một bộ lọc dưới đất, và nó đã báo trước một tuần.)
- Biến cố đến sớm (phút 5) như K1; đỉnh cảm xúc ở lời giải cuối (cửa trong mở, mũ tháo 13:38) như K2.
- Kết thúc giả: **2 lần** (về tới chốt gió; mũ được tháo). Hài: không.
- Cài trước, trả sau (2 cặp):
  - **Cài #1 „Trinkbeutel“** (túi nước uống): hook có câu Parmitano „không nghĩ là từ túi nước“ → chương 3 anh hút cạn túi để chứng minh → **trả ở chương 7**: một tuần trước chính cái túi này đã bị đổ lỗi.
  - **Cài #2 „die Hand von Chris Cassidy“** (bàn tay Cassidy): chương 2, hai người tập cùng nhau dưới bể nước, Cassidy là người đỡ anh ở EVA-22 → **trả ở chương 6**: trong chốt gió, câm và điếc, Parmitano chỉ còn bóp găng tay Cassidy.

## 3. Thang câu hỏi (Fragestufen), 7 bậc trên 9 chương
Câu hỏi lớn: **Wie kann ein Mensch 400 Kilometer über der Erde in anderthalb Litern Wasser beinahe ertrinken – und warum hatte sein Anzug es eine Woche vorher schon angekündigt?** (Sao một người có thể suýt chết đuối trong 1,5 lít nước, ở độ cao 400 km, và vì sao bộ đồ đã báo trước một tuần?)

| Bậc | Câu hỏi (Đức · nghĩa Việt) | Mở ở | Trả ở |
|---|---|---|---|
| 1 | Woher kommt das Wasser, wenn nicht aus dem Trinkbeutel? · Nước từ đâu nếu không từ túi uống? | Ch0-Ch3 | Ch3 trả một nửa (nước lạnh, vị lạ → mạch làm mát), Ch8 trả hết (FPS) |
| 2 | Warum ruft Houston „Terminate“ und nicht „Abort“ – und warum ist Luca plötzlich allein? · Sao lệnh là kết thúc có trật tự chứ không hủy khẩn, sao anh lại một mình? | cuối Ch3 | Ch4 |
| 3 | Wie findet ein Mann zurück, der nichts sieht und nichts hört? · Không thấy, không nghe thì về bằng cách nào? | cuối Ch4 (13:09, mặt trời lặn) | Ch5 (dây an toàn tự cuộn, trí nhớ tay vịn) |
| 4 | Er ist in der Schleuse – warum ist es nicht vorbei? · Đã vào chốt gió, sao chưa xong? | cuối Ch5 (kết thúc giả 1) | Ch6 (tăng áp theo quy trình thường, 13:29 → 13:35 → 13:38) |
| 5 | Ist das zum ersten Mal passiert? · Đây có phải lần đầu? | cuối Ch6 (kết thúc giả 2) | Ch7 (EVA-22, 0,5-1 lít, chẩn đoán sai, không điều tra) |
| 6 | Was steckte wirklich im Anzug? · Thực sự cái gì nằm trong bộ đồ? | cuối Ch7 | Ch8 (8 lỗ trống tách nước tắc silicat từ bộ lọc ALCLR) |
| 7 | Was hat sich geändert – und reicht es? · Điều gì đã thay đổi, và đã đủ chưa? | cuối Ch8 | Ch9 (HAP + ống thở; Gerst 2014; Kopra 2016; Maurer 2022, NASA dừng EVA 7 tháng) |

Câu hỏi thật có dấu „?“ trong lời đọc: 7-9 câu, mỗi câu là một bậc ở trên. Vòng mở ưu tiên câu khẳng định.

## 4. Khung chương (bản ~24 phút, khoảng 2.850 từ)
| # | Tên chương (Đức · Việt) | Thời gian | Từ | Việc chính | Câu móc cuối |
|---|---|---|---|---|---|
| 0 | Hook (không thẻ chương) | 0:00-0:50 | ~100 | Präsens. 13:09 UTC, ISS lao vào bóng Trái Đất, nước phủ mũi; tên Luca Parmitano + „Außenbordeinsatz“; **O-Ton o01** câu báo nước đầu tiên. Cài #1 | „Und das Wasser kommt nicht aus seinem Trinkbeutel.“ |
| 1 | Wasser hat kein Unten · Nước không có phía dưới | 0:50-2:00 | ~140 | Đảo khung + câu hỏi lớn. **Sa bàn 3D bắt buộc** (mục 6). So sánh đời thường: trên Trái Đất giọt nước rơi; ở đây nó bò lên mặt | Câu hỏi lớn |
| 2 | Volare · Volare (bay) | 2:00-5:00 | ~380 | Parmitano 36 tuổi, phi công thử nghiệm, chọn 2009, lớp „Shenanigans“ ở EAC Köln cùng Alexander Gerst; bể NBF Köln, huấn luyện viên Hervé Stevenin; Sojus TMA-09M 28.05.2013; làm việc trong Columbus (điều khiển từ Oberpfaffenhofen). Cassidy 43, cựu Navy SEAL, EV1 sọc đỏ. EVA-22 09.07.2013: người Ý đầu tiên đi bộ ngoài trạm, 6 giờ 07; hồi tưởng ngắn: cuối chuyến tóc ướt, lời giải thích nhanh: túi nước. Cài #2 | „Sieben Tage später steigt er wieder in denselben Anzug.“ |
| 3 | Minute 44 · Phút 44 | 5:00-8:00 | ~370 | 11:57 bắt đầu; 12:35 „CO2 Sensor Bad“ bị bỏ qua (cảm biến vốn nhạy ẩm); 12:41 báo nước (**O-Ton o02** nếu tách được đoạn hội thoại kiểm túi/vị nước); hút cạn túi; nước lạnh, vị lạ; 13:00 hỏi đồ lót làm mát LCVG; 13:02 nước tăng. Bậc 1 | „Um 13:05 Uhr fällt in Houston eine Entscheidung. Aber es ist nicht das Wort, das man erwartet.“ |
| 4 | Terminate · Kết thúc có trật tự | 8:00-10:30 | ~310 | **O-Ton o03** Kimbrough „terminate the EVA“. Giải thích Terminate khác Abort (sổ tay: so sánh đời thường). Parmitano về trước, Cassidy dọn ở Z1. 13:06 quay về; 13:08 liên lạc chập chờn. Bậc 2 | „Um 13:09 Uhr geht die Sonne unter.“ |
| 5 | Blindflug · Bay mù | 10:30-13:30 | ~380 | Bóng Trái Đất; trích blog (đọc dịch, không O-Ton vì là văn bản): nước phủ mũi, không chắc hơi thở sau là khí hay nước; ý định mở van an toàn cạnh tai trái, giữ làm phương án cuối; dây an toàn tự cuộn kéo về Quest; trí nhớ tay vịn từ bể tập. Sa bàn đường về (mục 6). Bậc 3. **Kết thúc giả 1** | „Er ist in der Schleuse. Es ist vorbei. – Es ist nicht vorbei.“ |
| 6 | Sechs Minuten · Sáu phút | 13:30-16:00 | ~300 | 13:26 đóng cửa ngoài; 13:29 tăng áp **theo quy trình thường** (có bước dừng kiểm rò); không nói, không nghe; bóp găng Cassidy, giơ ngón cái (**trả #2**); 13:35 cửa trong mở; 13:38 tháo mũ, khối nước bay ra; **O-Ton o04** Cassidy „He looks miserable, but he's OK“. Bậc 4. **Kết thúc giả 2** | „Ein glückliches Ende. Bis die Ermittler eine Woche zurückblättern.“ |
| 7 | Eine Woche vorher · Một tuần trước | 16:00-18:45 | ~330 | NASA xếp „High Visibility Close Call“, lập MIB do Chris Hansen làm chủ tịch. EVA-22: 0,5-1 lít trong mũ, chẩn đoán „túi nước rò“, không điều tra bất thường chính thức, cùng EMU 3011 cấp phép lại sau 7 ngày (**trả #1**). **Lật lớn (~16:45, ~70%)**. Bậc 5. „Normalisierung von Abweichungen“ (normalization of deviance) | „Die Spur führte zurück auf die Erde.“ (không dùng hình ảnh kích thước lỗ: 0,7 mm đang CHỜ KIỂM, F39) |
| 8 | Acht verstopfte Löcher · Tám lỗ bị bít | 18:45-21:00 | ~290 | Cụm Fan/Pump/Separator (FPS), một trục ~19.000 vòng/phút làm 3 việc; 8 lỗ trống tách nước bít bởi silica/silicat; nguồn là bộ lọc trao đổi ion ALCLR xử lý dưới mặt đất; nước tràn sang mạch thông gió, thổi vào mũ sau gáy. Sa bàn 2 (cơ chế FPS). Báo cáo ký 20.12.2013, công bố 26.02.2014, 49 khuyến nghị; MIB: „could have been prevented“. Bậc 6 | „Also baute die NASA zwei Dinge in jeden Helm, die es vorher nie gebraucht hatte.“ |
| 9 | Was bleibt · Điều còn lại | 21:00-23:30 | ~300 | HAP (đệm thấm sau gáy) + ống thở „Schnorchel“; EVA-24/25 tháng 12/2013. Góc DACH: Gerst EVA-27 07.10.2014 mặc bộ có HAP + ống thở; Maurer EVA-80 23.03.2022: nước phủ khoảng 50% kính mũ, HAP ướt, NASA dừng EVA bằng bộ đồ Mỹ 7 tháng. Parmitano 2019: chỉ huy ISS người Ý đầu tiên, 4 lần ra ngoài sửa AMS-02. Bậc 7 | – |
| Kết | – | 23:30-24:00 + màn kết | ~50 | Chậm lại, quay về hình mở (bóng tối, sợi dây). Trích ý blog „explorers, not colonisers… better not forget“ (nguyên văn chờ kiểm, facts F48) | – |

Tổng lời đọc ≈ 2.850 từ. Thiếu chất liệu thì cắt Ch9 (Kopra) trước, không kéo dài.
Mốc nhịp A.5: cú rẽ nhỏ 30-60 s; đổi sắc thái mỗi 1-2 phút (căng → kỹ thuật bình tĩnh → con người → căng); khoảng lặng 1-1,5 s sau lật lớn Ch7 và trước câu kết.

## 5. Điều mới so với các video tiếng Đức cùng đề
Các video phổ thông thường dừng ở „nước tràn mũ, may mà sống“. Raumzeugen dựng tập trên **báo cáo NASA MIB 2014** và bài ICES 2015 (NTRS 20150003027):
1. **Cảnh báo một tuần trước bị „bình thường hóa“**: sau EVA-22 (09.07.2013) có 0,5-1 lít nước trong mũ, cùng bộ đồ EMU 3011; nhóm chấp nhận lời giải thích dễ nhất (túi nước uống rò), không mở điều tra bất thường chính thức, không phân tích mẫu nước. MIB gọi đúng tên hiện tượng: *normalization of deviance* (thuật ngữ quen từ Challenger/Columbia, nói rõ cầu nối này một câu, không kể lại Challenger).
2. **Cơ chế kỹ thuật cụ thể**: cụm Fan/Pump/Separator (FPS, Item 123, S/N 006), một trục quay khoảng 19.000 vòng/phút vừa quạt khí, vừa bơm nước làm mát, vừa quay trống tách nước; **cả 8 lỗ trống tách nước bị bít** bởi silica/silicat; nguồn cặn là bộ lọc trao đổi ion ALCLR do quy trình xử lý **dưới mặt đất**. Lỗi gây nguy hiểm trên quỹ đạo đến từ Trái Đất.
3. **Quyết định tăng áp tiêu chuẩn** thay vì khẩn: trong chốt gió, khi Parmitano đã không nói và không nghe được, quy trình tăng áp vẫn chạy theo nhịp thường (có bước dừng kiểm rò), vì mặt đất không biết nước đã lên tới mũi. Kể như một sự thật của dòng thời gian, **không** gán MIB lời phê phán mà facts chưa có nguyên văn (F32).
4. **Terminate khác Abort**: giải thích đúng nghĩa thủ tục, vì sao Parmitano phải tự về một mình. Không nói MIB „chỉ trích“ quyết định này (chưa có trích, F24).
5. **Hệ quả kéo tới 2022**: HAP + ống thở ra đời từ vụ này; vẫn có Kopra 2016 và Maurer 2022 (người Đức), khiến NASA dừng EVA bằng bộ đồ Mỹ 7 tháng. Câu hỏi bậc 7 mở: bộ đồ thiết kế từ thời tàu con thoi.

## 6. Kế hoạch sa bàn / minh họa và tiếng gốc
**Sa bàn bắt buộc trước 2:00** (luật cứng 1; `plan_lint` kiểm):
- **S1 „Wasser hat kein Unten“, khoảng 1:05-1:20 (10-14 s)**: mặt cắt mũ EMU (mũ cứng trong suốt + Snoopy cap), đầu người dạng mô hình trung tính (không mặt người AI giống Parmitano). Ống thông gió chữ T sau gáy đẩy nước vào; nước không rơi xuống mà tạo màng bám da, bò qua tai, lên kính, phủ mũi nhờ sức căng bề mặt (Oberflächenspannung). Đối chiếu nửa màn hình: cùng lượng nước trên Trái Đất rơi xuống cổ. Cách (d) 3D hoặc (c) asset 9router mũ EMU nền trong **có ảnh tham chiếu** (sơ đồ EMU Commons, footage-scout F08) + Remotion lo dòng nước, mũi tên, nhãn ngắn („Lüftung“, „Oberflächenspannung“). Ghi `illus_method`, `illus_reason` = „không có hình quay trong mũ lúc sự cố“. Không vẽ cảnh như thật, rõ là sa bàn.
- **S2 „Der Weg zurück“, Ch5 (~11:30, 8-12 s)**: mô hình ISS 3D NASA (footage-scout F09), đường từ Z1 về Quest, vạch ngày/đêm lướt qua lúc 13:09, sợi dây an toàn kéo về chốt gió. Nền trời sao/Trái Đất đêm do 9router.
- **S3 „Fan/Pump/Separator“, Ch8 (~19:15, 10-15 s)**: mặt cắt FPS: một trục, quạt / bơm / trống; 8 lỗ trống bị bít, nước tràn sang luồng khí lên mũ. Ưu tiên sơ đồ gốc trong PDF MIB (trang tài liệu có chuyển động camera = tư liệu thật) rồi mới dựng sa bàn; số „19.000“ và „8“ trên hình có trong facts.
- Khối minh họa liền ≤ 30 s; tổng minh họa ≤ 25%.

**Tiếng gốc (O-Ton)** từ băng NASA TV F01 (archive.org, Public Domain) và họp báo F02; người chạy máy nghe xác nhận người nói + nguyên văn rồi ghi `oton.yaml` (`speaker_checked`). Không tin Whisper.
| Id | Vị trí | Người nói · nội dung | Ghi chú |
|---|---|---|---|
| o01 | Hook ~0:25-0:32 | Parmitano báo nước sau đầu (đoạn quanh 12:41 UTC, băng F01 ~00:35-01:45 theo raw) | **Bắt buộc trong 6 phút đầu.** Nguyên văn phụ đề lấy từ băng, đối chiếu F19 |
| o02 | Ch3 ~5:40-6:00 | Cassidy/Parmitano kiểm túi nước, vị nước | Thứ 2 trong 6 phút đầu; nếu không tách sạch thì thay bằng Kimbrough hỏi trạng thái |
| o03 | Ch4 ~8:10 | Shane Kimbrough: „…terminate the EVA…“ | Nguyên văn phải nghe từ băng (F23 đang chờ kiểm) |
| o04 | Ch6 ~15:20 | Chris Cassidy: „He looks miserable, but he's OK.“ (hoặc nguyên văn nghe được) | Đỉnh cảm xúc, tắt nhạc |
| o05 (tùy) | Ch7 ~16:30 | Quản lý NASA trong họp báo 16.07.2013 (F02) | Chỉ dùng nếu có câu ngắn nói về EVA-22 / nguyên nhân chưa rõ |
Không dùng: băng không có, không lồng giọng giả người thật. Blog Parmitano là **văn bản**: đọc dịch bằng giọng Konrad, ghi „schrieb er später“ (anh viết sau đó), không giả làm tiếng gốc.

**Tư liệu cần chú ý** (dựng): ảnh ISS036-E-016552 (phản chiếu kính mũ) là **EVA-22 09.07**, chỉ đặt ở Ch2 hoặc lời không khẳng định là 16.07 (F56). Hình camera mũ / camera ngoài trạm lúc tối 13:09 là chất liệu mở tốt; GPT 6.2 sol xếp hạng cảnh mở ở `hook.yaml`.

## 7. Góc DACH (ghép vào chương, không tách chương riêng)
- **Ch2**: EAC (Europäisches Astronautenzentrum) ở Köln-Porz, trong khuôn viên DLR: nơi lớp phi hành gia ESA 2009 („Shenanigans“, có Parmitano và Alexander Gerst) huấn luyện cơ bản; bể NBF ở Köln, huấn luyện viên EVA Hervé Stevenin, trước khi sang bể NBL Houston. Columbus-Modul, nơi Parmitano làm thí nghiệm, được điều khiển từ Col-CC của DLR ở Oberpfaffenhofen gần München.
  - **Không** nói Col-CC/EUROCOM theo dõi sinh hiệu Parmitano trong sự cố: raw có hai bản mâu thuẫn, chưa có nguồn chắc (F52).
- **Ch9**: Alexander Gerst (lớp cùng khóa) đi bộ ngoài trạm lần đầu 07.10.2014 (EVA-27, 6 giờ 13, cùng Reid Wiseman), phi hành gia ESA đầu tiên ra ngoài sau EVA-23, bộ đồ đã có HAP + ống thở. Matthias Maurer (Đức, ESA) 23.03.2022, EVA-80: nước phủ khoảng 50% kính mũ, HAP ướt; NASA dừng EVA bằng bộ đồ Mỹ khoảng 7 tháng.
- Tùy chọn một câu: AMS-02 mà Parmitano sửa năm 2019 có đóng góp của RWTH Aachen và KIT (F55, dùng nếu còn chỗ).

## 8. Thẻ thông tin dự kiến (card-rules mục 7; số/tên phải có trong facts, mục „Chuỗi cho thẻ“)
- Thẻ nhân vật: „Luca Parmitano · ESA · 36 Jahre“ (Ch2, sau 2:00); „Chris Cassidy · NASA · 43 Jahre“ (CHỜ KIỂM tuổi, F05); „Shane Kimbrough · CAPCOM Houston“ (Ch4); „Chris Hansen · Leiter der Untersuchung“ (Ch7); „Alexander Gerst · ESA“ / „Matthias Maurer · ESA“ (Ch9).
- Thẻ mốc: „16. Juli 2013 · 13:09 UTC · ISS“; „9. Juli 2013 · EVA-22“; „26. Februar 2014 · NASA-Bericht“.
- Thẻ thiết bị: „Fan/Pump/Separator · 19.000 U/min“; „Trinkbeutel · 0,95 Liter“. Không ghép „EMU 3011 · 1,5 Liter“ (dễ hiểu là dung tích bộ đồ).
- Thanh dòng thời gian từ Ch1: trục giờ UTC 11:57 → 13:38 cho Ch3-Ch6; trục ngày 09.07.2013 → 2022 cho Ch7-Ch9.
- Không thẻ trong 8 s đầu trừ giây 5-8, cảnh mở sạch.

## 9. Lưu ý khác
- Không chép khuôn câu đối thủ (A.1). Không câu nói về giọng tổng hợp hay ảnh AI.
- Không gọi chuyến đi là „Spaziergang“ suông kiểu đùa; dùng „Außenbordeinsatz“.
- Tên Nga viết kiểu Đức: Fjodor Jurtschichin, Pawel Winogradow (lexicon cần thử).
- Mọi chỗ facts.md đánh **CHỜ KIỂM**: kịch bản chỉ dùng khi người chạy máy xác nhận nguồn (hoặc dùng cách nói không cần con số đó). Danh sách ở cuối facts.md.


## facts.md hiện tại
# facts.md · E007 · Luca Parmitano, EVA-23 (16.07.2013)
Opus 5.5 High · phiên brief (bước 3b) · 2026-12-08. Lọc từ `raw.md` (hai lượt nghiên cứu gộp, đánh mã lại ở đây; mã F trong file này **không** trùng mã nguồn trong `footage.yaml`).

Quy ước:
- Mỗi dòng: mã · dữ kiện · nguồn (tên, năm/bản) · URL. Lời trích tiếng Anh giữ nguyên văn như raw.md ghi.
- **CHỜ KIỂM**: raw.md chỉ có ở một lượt, hai lượt mâu thuẫn, hoặc em bổ sung ngoài raw.md. Phiên này không mở được web (WebFetch bị chặn) nên chưa đối chiếu được. Kịch bản **không** dùng con số/nguyên văn đó tới khi người chạy máy xác nhận và gỡ cờ.
- **KHÔNG DÙNG**: raw.md suy diễn quá nguồn hoặc sai; ghi lại để không ai đưa vào.
- Nguồn gốc viết tắt:
  - **MIB 2014** = NASA, *International Space Station (ISS) EVA Suit Water Intrusion High Visibility Close Call – Mishap Investigation Report*, chủ tịch Chris Hansen, công bố 26.02.2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
  - **ICES 2015** = Steele, Metselaar et al., *Failure Analysis Results and Corrective Actions Implemented for the Extravehicular Mobility Unit 3011 Water in the Helmet Mishap*, ICES-2015 (NTRS 20150003027) · https://ntrs.nasa.gov/citations/20150003027
  - **Blog 2013** = Luca Parmitano, „EVA 23: exploring the frontier“, blog ESA, 20.08.2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
  - **NASA TV 2013** = NASA Television, „Space Station Spacewalk Ended Early for Malfunction“, 16.07.2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction (bản YouTube NASA: https://www.youtube.com/watch?v=QJfTjoR_22g)

## A. Nhân sự và sứ mệnh
- **F01** · Luca (Salvo) Parmitano sinh 27.09.1976 tại Paternò (Sicilia, Ý); phi công thử nghiệm Không quân Ý (thiếu tá năm 2013); được chọn làm phi hành gia ESA tháng 5/2009 (raw ghi 20.05.2009). **Ngày 16.07.2013 anh 36 tuổi.** Trích: *"Born in Paternò, Italy, on 27 September 1976... selected as an ESA astronaut in May 2009."* · ESA, hồ sơ phi hành gia · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts/Luca_Parmitano
- **F02** · Parmitano phóng lên ISS ngày 28.05.2013 (20:31 UTC) trên Sojus TMA-09M từ Baikonur, cùng chỉ huy Sojus Fjodor Jurtschichin (Roscosmos) và Karen Nyberg (NASA). Sứ mệnh dài ngày **Volare** (tiếng Ý: „bay“; theo thỏa thuận ASI–NASA), Expedition 36/37; hạ cánh 11.11.2013. Trích: *"Soyuz TMA-09M launched on 28 May 2013..."* · ESA, trang sứ mệnh Volare · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare
- **F03** · Tổ Expedition 36 trên ISS tháng 7/2013 gồm 6 người: chỉ huy Pawel Winogradow, Alexander Missurkin, Fjodor Jurtschichin (Roscosmos), Chris Cassidy, Karen Nyberg (NASA), Luca Parmitano (ESA). · NASA, Expedition 36 · https://www.nasa.gov/mission/expedition-36/
- **F04** · Bạn đi bộ ngoài trạm của Parmitano ở cả EVA-22 và EVA-23 là Christopher „Chris“ Cassidy (NASA), cựu Navy SEAL, từng bay STS-127 (2009) và đã có kinh nghiệm EVA. Cassidy là **EV1** (bộ đồ sọc đỏ), Parmitano là **EV2** (bộ đồ trắng không sọc). Trích: *"EV1 (Chris Cassidy) and EV2 (Luca Parmitano)..."* · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F05** · **CHỜ KIỂM (bổ sung ngoài raw.md, để làm thẻ nhân vật)** · Ngày sinh và tuổi ngày 16.07.2013: Chris Cassidy 04.01.1970 → 43; Karen Nyberg 07.10.1969 → 43; Shane Kimbrough 04.06.1967 → 46; Fjodor Jurtschichin 03.01.1959 → 54; Pawel Winogradow 31.08.1953 → 59; Alexander Missurkin 23.09.1977 → 35. · Hồ sơ phi hành gia NASA / Roscosmos; URL tạm để đối chiếu: https://en.wikipedia.org/wiki/Christopher_Cassidy · https://en.wikipedia.org/wiki/Karen_Nyberg · https://en.wikipedia.org/wiki/Shane_Kimbrough · https://en.wikipedia.org/wiki/Fyodor_Yurchikhin · https://en.wikipedia.org/wiki/Pavel_Vinogradov · https://en.wikipedia.org/wiki/Aleksandr_Misurkin (thay bằng trang hồ sơ NASA khi kiểm).
- **F06** · Tổ mặt đất ở Trung tâm điều khiển Houston (MCC-H) ngày 16.07.2013: giám đốc bay EVA chính David Korth, sĩ quan EVA chính Karina Eversley, CAPCOM là phi hành gia NASA Shane Kimbrough. Hỗ trợ trong trạm (IV): Karen Nyberg, cùng Fjodor Jurtschichin (lượt 1) hoặc Pawel Winogradow/Jurtschichin (lượt 2). **Người IV thứ hai CHỜ KIỂM**; kịch bản chỉ nêu Nyberg ở vai IV. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf

## B. Bộ đồ và thiết bị
- **F07** · Parmitano mặc cùng một bộ đồ ở EVA-22 và EVA-23: **Extravehicular Mobility Unit số 3011 (EMU 3011)**, có ba lô sinh tồn PLSS (*Portable Life Support System*), nhà sản xuất Hamilton Sundstrand / UTC Aerospace Systems. Trích tên bài: *"Extravehicular Mobility Unit 3011 Water in the Helmet Mishap"* · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F08** · Trong thân áo cứng (HUT) có túi nước uống dùng một lần **DIDB** (*Disposable In-suit Drink Bag*), dung tích danh định **32 ounce Mỹ ≈ 946 ml (~0,95 Liter)**. Trên đầu đội mũ vải liên lạc **CCA** (*Communications Carrier Assembly*, gọi là „Snoopy cap“) có tai nghe và micro. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F09** · **LCVG** (*Liquid Cooling and Ventilation Garment*): đồ lót làm mát có mạng ống nhựa nhỏ chạy nước sát da. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf

## C. EVA-22, ngày 09.07.2013: lời cảnh báo bị bỏ qua
- **F10** · 09.07.2013, Cassidy (EV1) và Parmitano (EV2, EMU 3011) làm **US EVA-22**, từ **12:02 UTC** tới **18:09 UTC**, dài **6 Stunden 7 Minuten** (6 giờ 07 phút). Parmitano trở thành **người Ý đầu tiên đi bộ ngoài không gian**. · ESA News 09.07.2013 · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare/First_spacewalk_for_Luca_Parmitano (raw lượt 1 ghi URL khác: …/Volare/Luca_completes_first_spacewalk; một trong hai sẽ chết, kiểm khi dùng)
- **F11** · Sau khi tăng áp chốt gió Quest cuối EVA-22, tổ thấy khoảng **0,5 bis 1 Liter** (500–1.000 ml) nước trong mũ của EV2, mũ vải CCA ướt sũng. Trích: *"Following EVA 22 repressurization, approximately 0.5 to 1.0 liter of water was found in EV2's helmet."* · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F12** · Nước ở EVA-22 lộ ra rõ **ở cuối chuyến / trong chốt gió và lúc tháo mũ**, không phải giữa chuyến. **KHÔNG DÙNG** dị bản „Parmitano thấy nước trong lúc đi bộ ở EVA-22 rồi phớt lờ“ (raw mục 5.3 ghi là cách kể sai của video phổ thông). · MIB 2014 (theo raw mục 5.3) · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F13** · **CHỜ KIỂM (chỉ lượt 2)** · Cuối EVA-22 telemetry của EMU 3011 cũng báo „CO2 Sensor Bad“. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F14** · Sự cố nước EVA-22 bị **chẩn đoán sai** (*misdiagnosed*): tổ và kỹ sư mặt đất cho rằng túi nước uống DIDB rò, vì Parmitano cúi người trong chốt gió, cằm hoặc thân tì vào van cắn. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F15** · Vì tin là túi nước rò, mặt đất **không mở điều tra bất thường chính thức**, không phân tích mẫu nước, chỉ thay túi DIDB mới và cho **cùng bộ EMU 3011** ra ngoài lần nữa **7 ngày sau**. Trích: *"The MIB determined this mishap could have been prevented if the water intrusion at the end of EVA 22 had been properly investigated."* · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf

## D. EVA-23, ngày 16.07.2013: dòng thời gian (UTC = GMT; PET = thời gian từ lúc bắt đầu EVA)
- **F16** · US EVA-23 dự kiến **6 giờ 15 phút** (báo chí làm tròn 6,5 giờ; kịch bản nói „gut sechs Stunden geplant“). Việc: đi cáp điện/dữ liệu dự phòng (MBSU) ở giàn Z1, kéo cáp Ethernet chuẩn bị cho mô-đun Nga MLM Nauka, việc chuẩn bị ở giàn. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F17** · **11:57 UTC** (07:57 EDT Houston), sớm 13 phút so với lịch, hai người chuyển bộ đồ sang pin trong: EVA-23 chính thức bắt đầu (**PET 00:00**). Hai người tách ra làm việc ở hai hướng. Trích: *"11:57:00 GMT: EVA 23 started (PET=0:00)."* · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F18** · Khoảng **38 phút** sau khi bắt đầu (~**12:35 UTC**) telemetry EMU 3011 báo **„CO2 Sensor Bad“**. Mặt đất ghi nhận, cho làm tiếp vì cảm biến CO2 quang học vốn nhạy ẩm và hộp lọc CO2 (Metox) vẫn chạy. Về sau được hiểu là dấu hiệu đầu tiên nước lỏng đã vào mạch thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F19** · **12:41 UTC** (**PET 00:44**), Parmitano báo lần đầu: sau đầu có nhiều nước, anh không nghĩ là từ túi nước. Trích (bảng mốc MIB theo raw): *"12:41:00 GMT: EV2 reported, 'I feel a lot of water on the back of my head, but I don't think it is from my bag.'"* · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf. **Nguyên văn phụ đề O-Ton phải lấy từ băng NASA TV 2013**, không lấy dòng này nếu băng nói khác.
- **F20** · Khoảng **12:42–12:54 UTC** (PET 00:45–00:57): Cassidy tới nhìn qua kính mũ, thấy nước; Parmitano **hút cạn túi nước uống** để loại trừ giả thuyết túi rò; nước vẫn tiếp tục đến từ phía sau gáy. · MIB 2014; Blog 2013 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F21** · Nước có **vị khác nước uống** (raw lượt 2: Cassidy/Parmitano nói *"funny taste"*; nước uống phía Mỹ ISS khử trùng bằng i-ốt) và Parmitano thấy nước **lạnh** hơn: dấu hiệu nước đến từ hệ làm mát. Mô tả cụ thể „vị nhựa/hóa chất“ là diễn giải của raw: **KHÔNG DÙNG**; kịch bản chỉ nói „schmeckte anders / seltsam“ (vị lạ). · MIB 2014; NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction
- **F22** · **13:00 UTC** (PET 01:03) Parmitano hỏi có phải đồ lót làm mát LCVG rò không. Trích: *"13:00:00 GMT: EV2 questioned LCVG as a possible leak source."* **13:02 UTC** (PET 01:05) anh báo nước tiếp tục tăng ở sau đầu dù túi uống đã cạn. · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F23** · **13:05 UTC** (**PET 01:08**, 24 phút sau báo cáo đầu tiên) Houston (giám đốc bay David Korth, qua CAPCOM Shane Kimbrough) ra lệnh **„Terminate“** EVA, không phải **„Abort“**. Trích bảng mốc: *"13:05:00 GMT: Ground IV called to Terminate the EVA."* (MIB 2014). Lời CAPCOM trên băng theo raw lượt 1: *"Chris, after discussion, we want to terminate the EVA. Terminate the EVA. Have Luca head back to the airlock, and you clean up at the Z1 and head back as well."* — **nguyên văn CHỜ KIỂM, phải nghe băng NASA TV 2013** trước khi làm phụ đề. · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf · https://www.youtube.com/watch?v=QJfTjoR_22g
- **F24** · Khác biệt thủ tục: **Abort** = bỏ việc, cả hai về chốt gió ngay; **Terminate** = kết thúc có trật tự, ở đây **Parmitano về chốt gió trước, Cassidy ở lại thu dọn ở Z1** rồi về sau, nên hai người tách nhau. · MIB 2014 (theo raw lượt 2, Operational Findings) · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf. **KHÔNG DÙNG** câu „MIB phê bình Houston vì chỉ gọi Terminate“ (raw mục 4.2): chưa có nguyên văn.
- **F25** · **13:06 UTC** (PET 01:09) Parmitano bắt đầu về chốt gió. **13:08 UTC** (PET 01:11) liên lạc với anh bắt đầu chập chờn (nước làm ướt tai nghe/micro trong mũ vải). Trích: *"13:06:00 GMT: EV2 headed towards the airlock. 13:08:00 GMT: Intermittent comm with EV2 began."* · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F26** · **13:09 UTC** (**PET 01:12**) ISS vào bóng Trái Đất (đêm quỹ đạo). Trích: *"13:09:00 GMT: Start of night-pass (sunset)."* ISS bay một vòng khoảng 90 phút, mỗi vòng có khoảng 35–45 phút đêm; vận tốc khoảng 28.000 km/h. · MIB 2014, bảng mốc; số quỹ đạo theo raw · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F27** · Trong vi trọng lực (Schwerelosigkeit), nước không rơi xuống mà nhờ sức căng bề mặt (Oberflächenspannung) bám thành màng quanh đầu, tràn từ gáy qua tai lên mắt, phủ mũi; mũ vải không giữ thêm được. · MIB 2014; Blog 2013 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F28** · Parmitano viết về lúc mặt trời lặn: *"As I turn 'upside-down', two things happen: the sun sets, and my ability to see – already compromised by the water – completely vanishes, making my eyes useless; and worse than that, the water covers my nose – a really awful sensation that I make worse by my vain attempts to move the water by shaking my head."* và *"By now, the upper part of the helmet is full of water and I can't even be sure that the next time I breathe I will fill my lungs with air and not liquid."* · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Ghi chú: „upside-down“ là tư thế của anh trên đường về; **KHÔNG DÙNG** cách hiểu của raw (F22/F23 lượt 2, mục 4.4) rằng đó là „mẹo lộn ngược để tìm túi khí“: nguyên văn không nói vậy.
- **F29** · Parmitano nghĩ tới việc mở **van an toàn cạnh tai trái** để xả bớt nước bằng giảm áp có kiểm soát, coi là phương án cuối cùng. Trích (raw chỉ có đoạn đầu): *"The only idea I can think of is to open the safety valve by my left ear: if I create controlled depressurisation, I…"* — **phần sau CHỜ KIỂM** trên blog. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. **KHÔNG DÙNG** chi tiết raw tự thêm („có thể đóng băng van“, „0,3 atm / 4,3 psi“).
- **F30** · Không thấy, gần như không nghe, Parmitano lần về theo **lực kéo của dây an toàn tự cuộn** (*retractable safety tether*, neo ở chốt gió Quest) và trí nhớ vị trí tay vịn từ huấn luyện. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Chiều dài „85 feet ≈ 26 m“: **CHỜ KIỂM**. **KHÔNG DÙNG** chữ „SAFER“ cho sợi dây (raw lượt 2 nhầm: SAFER là ba lô phản lực cứu hộ, không phải dây).
- **F31** · Parmitano về chốt gió trước, vào khoang Crew Lock, chờ Cassidy. Raw lượt 2 ghi tới nơi khoảng 13:15–13:18 UTC: **CHỜ KIỂM**. **13:26 UTC** (PET 01:29) Cassidy vào, đóng và khóa cửa ngoài. Trích: *"13:26:00 GMT: Airlock hatch closed and locked."* · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F32** · **13:29 UTC** (**PET 01:32**) bắt đầu **tăng áp theo quy trình thường** (*nominal repress*), không phải tăng áp khẩn; mốc này là **kết thúc chính thức của EVA-23: 1 Stunde 32 Minuten** (1 giờ 32 phút). Trích: *"13:29:00 GMT: EVA 23 ended (nominal repress started)."* Lý do theo raw: mặt đất không biết nước đã ngập tới đâu vì mất liên lạc thoại. · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf. Bước dừng kiểm rò ở 5 psi: **CHỜ KIỂM**. „Tăng áp khẩn chỉ dưới 1 phút“ và „quạt bơm thêm nước suốt 6 phút“: **KHÔNG DÙNG** (raw không dẫn nguyên văn).
- **F33** · Trong chốt gió, Parmitano không nói và không nghe được (nước ngập tai, micro), giữ bình tĩnh, thở nông bằng miệng, **bóp găng tay Cassidy** và giơ ngón cái (thumbs-up) khi được hỏi. · Blog 2013; MIB 2014 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F34** · **13:35 UTC** (PET 01:38) cửa trong mở; Pawel Winogradow, Fjodor Jurtschichin, Karen Nyberg tháo găng, khóa cổ mũ. **13:38 UTC** mũ được tháo; khối nước tròn bay lơ lửng, được thu bằng khăn. Trích: *"13:35:00 GMT: Crew lock hatch opened. 13:38:00 GMT: Helmet removed."* Từ báo cáo đầu tiên (12:41) tới lúc tháo mũ (13:38) là **57 Minuten**; từ lệnh Terminate (13:05) là **33 Minuten**; từ mốc kết thúc EVA (13:29) là **9 Minuten** (tính từ bảng mốc). · MIB 2014, bảng mốc · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F35** · Cassidy báo về Houston sau khi tháo mũ: *"He looks miserable, but he's OK."* (raw lượt 2 viết *"…but he's ok"*). **Nguyên văn CHỜ KIỂM trên băng.** · NASA TV 2013 · https://www.youtube.com/watch?v=QJfTjoR_22g

## E. Lượng nước, nguyên nhân, điều tra MIB
- **F36** · Tổng nước làm mát tràn vào mạch thông gió EMU 3011 ở EVA-23: **khoảng 1,5 Liter** theo MIB 2014 và ICES 2015 (raw). Ước tính ban đầu của NASA ngày 16–18.07.2013: *"1 to 1.5 liters"*; phần thấm trực tiếp từ mũ/mặt/Snoopy cap khoảng 1,0–1,4 lít (raw lượt 2). Kịch bản nói **„rund anderthalb Liter“** hoặc **„bis zu 1,5 Liter“**, không nói „genau“. · MIB 2014; ICES 2015 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf · https://ntrs.nasa.gov/citations/20150003027
- **F37** · NASA xếp sự cố là **„High Visibility Close Call“** (theo NPR 8621.1B), dừng các EVA thường kỳ phía Mỹ, lập **Mishap Investigation Board (MIB)** do kỹ sư trưởng chương trình ISS **Christopher P. „Chris“ Hansen** làm chủ tịch. Số thành viên „6“: **CHỜ KIỂM**. · MIB 2014; NASA thông cáo 26.02.2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F38** · Cụm hỏng trong PLSS: **Fan/Pump/Separator (FPS), Item 123, S/N 006**. Một trục động cơ quay khoảng **19.000 U/min** (vòng/phút; raw lượt 2: ~18.500–19.000) làm cùng lúc 3 việc: quạt khí thở, bơm nước làm mát, quay trống tách nước ly tâm (tách hơi ẩm ngưng tụ khỏi dòng khí). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F39** · FPS S/N 006 được đưa về Trái Đất để mổ xẻ (raw lượt 1: trên Sojus tháng 11/2013; lượt 2: Sojus và Dragon: **CHỜ KIỂM**, kịch bản chỉ nói „zurück zur Erde“). Kết quả: **cả 8 lỗ trên trống tách nước bị bít** bởi hỗn hợp silica và silicat. Trích: *"All 8 water separator drum holes were found completely blocked by a mixture of silica and silicates."* Đường kính lỗ „0,7 mm“: **CHỜ KIỂM** (chỉ lượt 2). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F40** · Lỗ trống bị bít nên nước không về được mạch nước mà tràn sang mạch thông gió, bị luồng khí thổi qua ống dẫn sau gáy vào mũ. Trước khi gửi linh kiện về, tổ ISS đã chạy thử bộ đồ trên trạm và quay video nước ra từ ống thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf. Tốc độ „25–30 ml mỗi phút“: **KHÔNG DÙNG** (raw không có nguồn trực tiếp).
- **F41** · Nguyên nhân gốc phần cứng: cặn silicat bắt nguồn từ **bộ lọc trao đổi ion ALCLR** (*Airlock Cooling Loop Recovery Ion Filter Bed*; raw nêu lô S/N 1003) do sai sót **quy trình xử lý dưới mặt đất**, khiến silic hòa tan vào nước cấp cho bộ đồ rồi kết tủa ở trống quay. Phỏng đoán ban đầu 2013 (vi khuẩn, chất chống mờ, sợi vải) bị loại. · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F42** · Báo cáo MIB **222 Seiten**, ký nội bộ **20.12.2013**, công bố **26. Februar 2014**, gồm **49 Empfehlungen** (khuyến nghị) về phần cứng và văn hóa an toàn. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F43** · Nguyên nhân tổ chức: MIB chỉ ra **„normalization of deviance“** (bình thường hóa sai lệch): sau EVA-22, nhóm chấp nhận lời giải thích dễ nhất (túi nước rò) mà không kiểm chứng phản biện, dù lịch sử EMU chưa từng có túi DIDB nào rò gần 1 lít khi kết thúc EVA. Lời Chris Hansen tại họp báo 26.02.2014: raw chỉ có **ý** „could have been prevented“, **không có nguyên văn câu nói của Hansen** → kịch bản dẫn câu của báo cáo (F15), không đặt lời vào miệng Hansen. · MIB 2014 · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf
- **F44** · EVA-22 và EVA-23 cách nhau **7 ngày**; một việc của EVA-23 là đi cáp chờ mô-đun Nauka, mô-đun này mãi tới **21.07.2021** mới phóng. Raw (lượt 2) gán cho MIB nhận định nhóm „vội giữ lịch Nauka“: **CHỜ KIỂM**; kịch bản chỉ được nói sự thật hai mốc (cáp cho Nauka năm 2013, Nauka phóng 2021), không nói MIB quy lỗi cho lịch Nauka. · MIB 2014 (theo raw); NASA · https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf

## F. Hệ quả
- **F45** · NASA thêm 2 thiết bị vào mũ EMU: **HAP** (*Helmet Absorption Pad*, đệm thấm sau gáy; dùng kiểm tra định kỳ „HAP check“) và **ống thở khẩn** (*Helmet Breathing Snorkel*, ống dẫn khí từ thân áo lên gần miệng để thở khí trong thân áo khi mũ ngập). Lắp trước **US EVA-24 và EVA-25 tháng 12/2013** (Rick Mastracchio, Michael Hopkins sửa bơm amoniac làm mát ngoài trạm), ngoại lệ trong thời gian dừng EVA. Sức thấm của HAP (raw: „vài trăm ml“ / „800–900 ml“, mâu thuẫn): **KHÔNG DÙNG số**. · MIB 2014; ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F46** · **CHỜ KIỂM toàn dòng** · 15.01.2016, **US EVA-35**: Tim Kopra (NASA, đi cùng Tim Peake của ESA) thấy bong bóng nước lạnh trong mũ (raw: ~8 cm, lượt 2 thêm ~15 ml), HAP ẩm; Houston cho kết thúc sớm ở **4 Stunden 43 Minuten**. Raw nói bộ đồ là EMU 3011 (sau khi thay FPS): **CHỜ KIỂM**, kịch bản không khẳng định „cùng bộ đồ“ tới khi xác nhận. · NASA Space Station Blog 15.01.2016 · https://www.nasa.gov/blogs/spacestation/2016/01/15/spacewalk-ends-early-after-water-bubble-forms-in-helmet/ (lượt 2 ghi URL khác: https://www.nasa.gov/missions/station/spacewalk-ends-early-after-water-bubble-forms-in-helmet/)
- **F47** · Parmitano không bỏ EVA: sứ mệnh thứ hai **Beyond** (Expedition 60/61, 2019–2020), **người Ý đầu tiên làm chỉ huy ISS** (người châu Âu thứ ba sau Frank De Winne và Alexander Gerst), thực hiện **4 Außenbordeinsätze** (4 lần đi bộ ngoài trạm) cuối 2019–đầu 2020 để sửa máy dò **AMS-02**. Số hiệu EVA (59, 60, 61, 64) không dùng. · ESA, trang sứ mệnh Beyond · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Beyond
- **F48** · Câu kết blog (raw lượt 2 chỉ dẫn ý + từ khóa): không gian là biên giới khắc nghiệt, *"we are explorers, not colonisers"*; công nghệ khiến mọi thứ trông dễ hơn thực tế; *"Better not to forget"* (hoặc „Better not forget“). **Nguyên văn CHỜ KIỂM**; trước khi kiểm chỉ được dùng ý, đọc dịch. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F49** · Bài blog „EVA 23: exploring the frontier“ đăng ngày **20.08.2013**, Parmitano viết khi còn ở trên ISS. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/

## G. Góc DACH
- **F50** · **EAC (Europäisches Astronautenzentrum)** ở Köln-Porz, trong khuôn viên **DLR**, là cơ sở huấn luyện của Parmitano (raw lượt 2: từ 09/2009). Bể **NBF** (*Neutral Buoyancy Facility*) ở Köln; huấn luyện EVA nền tảng dưới trưởng huấn luyện EVA của ESA **Hervé Stevenin**, trước khi sang bể NBL ở Houston. Số đo bể (10 m, 3,7 triệu lít): **CHỜ KIỂM**, không dùng. · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F51** · Lớp phi hành gia ESA 2009 (6 người, tự gọi „The Shenanigans“) huấn luyện cơ bản tại EAC Köln, gồm Luca Parmitano và phi hành gia Đức **Alexander Gerst**. · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F52** · **Columbus-Kontrollzentrum (Col-CC)** của DLR ở **Oberpfaffenhofen** gần München (Bayern) điều khiển mô-đun châu Âu **Columbus** trên ISS, trực trong suốt sứ mệnh Volare. · DLR · https://www.dlr.de/de/rb/standorte-und-einrichtungen/columbus-kontrollzentrum. **KHÔNG DÙNG** „EUROCOM/Col-CC/đội y sinh Köln theo dõi sinh hiệu Parmitano ngày 16.07“: hai lượt raw ghi khác nhau về chỗ đặt EUROCOM, không có nguồn trực tiếp.
- **F53** · **07.10.2014**, Alexander Gerst đi bộ ngoài trạm lần đầu (**US EVA-27**, **6 Stunden 13 Minuten**, cùng Reid Wiseman, sứ mệnh Blue Dot): phi hành gia ESA đầu tiên ra ngoài ISS sau EVA-23, bộ đồ đã có HAP, ống thở và kiểm tra ẩm sau gáy. Gerst sinh 03.05.1976 → 38 tuổi ngày đó (**ngày sinh CHỜ KIỂM**, ngoài raw). · ESA Blue Dot · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Blue_dot/First_spacewalk_for_Alexander_Gerst (lượt 1: …/Blue_dot/Alexander_Gerst_completes_first_spacewalk)
- **F54** · **23.03.2022**, Matthias Maurer (ESA, Đức, sứ mệnh Cosmic Kiss) làm **US EVA-80** (**6 Stunden 54 Minuten**, cùng Raja Chari). Cuối chuyến, màng nước phủ khoảng **50 Prozent** mặt trong kính mũ, HAP ướt; Maurer về an toàn. NASA dừng EVA bằng bộ đồ Mỹ khoảng **7 Monate** để rà soát (NASA thông báo nối lại 18.10.2022; raw lượt 1: chuyến EVA tiếp theo tháng 11/2022). Bộ EMU thiết kế từ thời tàu con thoi, hơn 40 năm. Số bộ đồ của Maurer (3015 hay 3026): mâu thuẫn, **KHÔNG DÙNG**. Maurer sinh 18.03.1970 → 52 tuổi (**CHỜ KIỂM**, ngoài raw). · NASA Space Station Blog 18.10.2022 · https://blogs.nasa.gov/spacestation/2022/10/18/nasa-resumes-spacewalks-following-spacesuit-review/ · ESA Cosmic Kiss · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Cosmic_Kiss
- **F55** · **AMS-02** (Alpha Magnetic Spectrometer) tích hợp tại CERN (Genève), có đóng góp của RWTH Aachen, KIT Karlsruhe và Đại học Genève (raw). Tùy chọn, một câu. · CERN · https://home.cern/science/experiments/ams

## H. Tư liệu hình (ràng buộc đúng sự kiện)
- **F56** · Ảnh NASA **ISS036-E-016552** (kính mũ Parmitano phản chiếu Cassidy và tấm pin) chụp ở **EVA-22, 09.07.2013**, không phải EVA-23 (raw mục 5.6; **mã ảnh CHỜ KIỂM** khi tải). Chỉ đặt ở đoạn kể EVA-22 hoặc lời không khẳng định là 16.07. · NASA, chuỗi ảnh ISS036-E · https://images.nasa.gov/
- **F57** · Băng NASA TV 2013 (archive.org, Public Domain NASA) có bình luận viên NASA TV Rob Navias xen sóng không-đất (Kimbrough, Cassidy, Parmitano), camera mũ và camera ngoài trạm; mốc trong băng theo raw (chưa nghe): ~00:35–01:45 báo nước; ~02:10–03:30 lệnh terminate; ~03:45–05:30 trạm vào bóng tối; ~06:30–08:30 trong Quest, tháo mũ. · NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction

## Chuỗi cho thẻ và chữ trên hình (dạng Đức; mỗi chuỗi dựa trên dòng F ghi kèm)
- „Luca Parmitano · ESA · 36 Jahre“ (F01) · „Chris Cassidy · NASA · 43 Jahre“ (F05, CHỜ KIỂM) · „Shane Kimbrough · CAPCOM, Houston“ (F06) · „Chris Hansen · Leiter der Untersuchung“ (F37) · „Alexander Gerst · ESA“ (F51) · „Matthias Maurer · ESA“ (F54)
- „9. Juli 2013 · EVA-22“ (F10) · „16. Juli 2013 · ISS“ (F17) · „11:57 UTC“ (F17) · „12:35 UTC“ (F18) · „12:41 UTC“ (F19) · „13:05 UTC“ (F23) · „13:08 UTC“ (F25) · „13:09 UTC“ (F26) · „13:26 UTC“ (F31) · „13:29 UTC“ (F32) · „13:35 UTC“ (F34) · „13:38 UTC“ (F34) · „26. Februar 2014“ (F42) · „7. Oktober 2014 · EVA-27“ (F53) · „23. März 2022 · EVA-80“ (F54)
- „EMU 3011“ (F07) · „Trinkbeutel · 0,95 Liter“ (F08) · „Fan/Pump/Separator · 19.000 U/min“ (F38) · „8 Löcher“ (F39) · „rund 1,5 Liter“ (F36) · „0,5 bis 1 Liter“ (F11) · „1 Stunde 32 Minuten“ (F32) · „57 Minuten“ (F34) · „49 Empfehlungen“ (F42) · „7 Tage“ (F15) · „6 Stunden 7 Minuten“ (F10)

## Danh sách CHỜ KIỂM (người chạy máy đối chiếu nguồn, gỡ cờ rồi mới cho kịch bản dùng)
F05 (tuổi các nhân vật trừ Parmitano) · F06 (người IV thứ hai) · F10/F46/F53 (URL thay thế) · F13 · F23 (nguyên văn CAPCOM) · F29 (phần sau câu van an toàn) · F30 (85 feet) · F31 (giờ tới chốt gió) · F32 (bước dừng 5 psi) · F35 (nguyên văn Cassidy) · F37 (6 thành viên) · F39 (đường về Trái Đất, 0,7 mm) · F44 (MIB và lịch Nauka) · F46 (cả dòng Kopra) · F48 (nguyên văn câu kết blog) · F50 (số đo bể) · F53/F54 (ngày sinh Gerst, Maurer) · F56 (mã ảnh)

## Thực thể
Tên đúng như sẽ viết trong kịch bản Đức. Bảng cho người đọc; danh sách gạch đầu dòng bên dưới là bản máy đọc (`coverage.py`, `names.py` chỉ đọc dạng `- Tên | loại`).

| Tên trong kịch bản Đức | Loại |
|---|---|
| Luca Parmitano | người |
| Chris Cassidy | người |
| Karen Nyberg | người |
| Fjodor Jurtschichin | người |
| Pawel Winogradow | người |
| Alexander Missurkin | người |
| Shane Kimbrough | người |
| David Korth | người |
| Karina Eversley | người |
| Chris Hansen | người |
| Hervé Stevenin | người |
| Alexander Gerst | người |
| Matthias Maurer | người |
| Reid Wiseman | người |
| Raja Chari | người |
| Tim Kopra | người |
| Tim Peake | người |
| Rick Mastracchio | người |
| Michael Hopkins | người |
| Frank De Winne | người |
| Paternò | nơi |
| Sizilien | nơi |
| Baikonur | nơi |
| Houston | nơi |
| Köln | nơi |
| Köln-Porz | nơi |
| Oberpfaffenhofen | nơi |
| München | nơi |
| Genf | nơi |
| ISS | tàu |
| Quest | tàu |
| Columbus | tàu |
| Nauka | tàu |
| Z1 | tàu |
| Sojus TMA-09M | tàu |
| EMU 3011 | tàu |
| PLSS | tàu |
| Fan/Pump/Separator | tàu |
| Trinkbeutel | tàu |
| Snoopy Cap | tàu |
| LCVG | tàu |
| ALCLR | tàu |
| HAP | tàu |
| Schnorchel | tàu |
| AMS-02 | tàu |
| NBF | tàu |
| NASA | tổ-chức |
| ESA | tổ-chức |
| DLR | tổ-chức |
| EAC | tổ-chức |
| Roscosmos | tổ-chức |
| Col-CC | tổ-chức |
| MIB | tổ-chức |
| CERN | tổ-chức |
| RWTH Aachen | tổ-chức |
| KIT | tổ-chức |
| Volare | sứ-mệnh |
| Beyond | sứ-mệnh |
| Blue Dot | sứ-mệnh |
| Cosmic Kiss | sứ-mệnh |
| Expedition 36 | sứ-mệnh |
| EVA-22 | sứ-mệnh |
| EVA-23 | sứ-mệnh |
| EVA-27 | sứ-mệnh |
| EVA-35 | sứ-mệnh |
| EVA-80 | sứ-mệnh |

- Luca Parmitano | người
- Chris Cassidy | người
- Karen Nyberg | người
- Fjodor Jurtschichin | người
- Pawel Winogradow | người
- Alexander Missurkin | người
- Shane Kimbrough | người
- David Korth | người
- Karina Eversley | người
- Chris Hansen | người
- Hervé Stevenin | người
- Alexander Gerst | người
- Matthias Maurer | người
- Reid Wiseman | người
- Raja Chari | người
- Tim Kopra | người
- Tim Peake | người
- Rick Mastracchio | người
- Michael Hopkins | người
- Frank De Winne | người
- Paternò | nơi
- Sizilien | nơi
- Baikonur | nơi
- Houston | nơi
- Köln | nơi
- Köln-Porz | nơi
- Oberpfaffenhofen | nơi
- München | nơi
- Genf | nơi
- ISS | tàu
- Quest | tàu
- Columbus | tàu
- Nauka | tàu
- Z1 | tàu
- Sojus TMA-09M | tàu
- EMU 3011 | tàu
- PLSS | tàu
- Fan/Pump/Separator | tàu
- Trinkbeutel | tàu
- Snoopy Cap | tàu
- LCVG | tàu
- ALCLR | tàu
- HAP | tàu
- Schnorchel | tàu
- AMS-02 | tàu
- NBF | tàu
- NASA | tổ-chức
- ESA | tổ-chức
- DLR | tổ-chức
- EAC | tổ-chức
- Roscosmos | tổ-chức
- Col-CC | tổ-chức
- MIB | tổ-chức
- CERN | tổ-chức
- RWTH Aachen | tổ-chức
- KIT | tổ-chức
- Volare | sứ-mệnh
- Beyond | sứ-mệnh
- Blue Dot | sứ-mệnh
- Cosmic Kiss | sứ-mệnh
- Expedition 36 | sứ-mệnh
- EVA-22 | sứ-mệnh
- EVA-23 | sứ-mệnh
- EVA-27 | sứ-mệnh
- EVA-35 | sứ-mệnh
- EVA-80 | sứ-mệnh

