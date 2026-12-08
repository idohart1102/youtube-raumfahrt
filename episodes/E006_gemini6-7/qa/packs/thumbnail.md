# Gói phiên Opus: thumbnail · E006
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **5,216 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 232 |  |
| Tờ mẫu tao-thumbnail | 0 | chưa có |
| Máy kiểm metadata | 0 | chưa có |
| Lời hứa | 4,723 |  |
| metadata.md hiện tại | 261 |  |
| Khung nguồn ứng viên | 0 |  |

## Đề đã duyệt
- topic: Gemini 6A và 7 (12-16/12/1965): động cơ Titan II tắt trên bệ sau đánh lửa, Wally Schirra không kéo ghế phóng; nắp nhựa bỏ quên; 3 ngày sau gặp Gemini 7 cách 30 cm; Borman và Lovell 14 ngày trong khoang
- angle: Tắt máy trên bệ 1,2 giây, quyết định không kéo ghế phóng, nắp nhựa bỏ quên và cuộc gặp 30 cm trên quỹ đạo
- length_group: 15-20
- skin: raumzeugen
- title_approved: Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet
- title_approved_by: Sếp, 2026-12-08, duyệt trực tiếp PA3 (vidIQ 81, ngoại lệ ngoài bảng K & không tên sứ mệnh; đưa Gemini 6 vào thumbnail/mô tả/thẻ)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Lời hứa
# Phiếu lời hứa: E006
Giai đoạn 1 của `dong-goi`. Ngày: 2026-12-08. Trạng thái: **đã duyệt** (chủ đề + tiêu đề: Sếp duyệt trực tiếp 2026-12-08). Phiên Opus 5.5 Medium, lượt 1; cổng `qc-promise` do điều phối chạy.

## 1. Góc kể (mục 0 của nguyên tắc)
- Đề: Gemini 6A và Gemini 7 (12-16/12/1965), cuộc gặp có điều khiển đầu tiên giữa hai tàu có người lái.
- Đạt điều kiện nào: **yếu**. "Gemini" không thuộc nhóm tên neo lớn (Apollo, Challenger, Gagarin…), không có móc DACH, không có thiên thể (`title-vidiq-2026-12-08.md` mục 7). Đề đi qua nhờ **Sếp duyệt trực tiếp** 2026-12-08; góc kể bù bằng kiểu chuyện thắng "suýt hỏng" (luật mục 1 điểm 2) và tên neo "NASA" trong tiêu đề.
- Trùng đề Sternenakte đã làm: **không**.
- Góc kể trong một câu: Ngày 12/12/1965 động cơ Titan II đánh lửa rồi tắt sau khoảng 1,2 giây ngay trên bệ LC-19; Wally Schirra và Tom Stafford ngồi trên tên lửa đầy nhiên liệu nhưng không kéo vòng ghế phóng (D-ring), nhờ vậy 3 ngày sau Gemini 6A vẫn bay lên và áp sát Gemini 7 (Borman, Lovell, 14 ngày trong khoang) chỉ còn khoảng 30 cm.

## 2. Tiêu đề (skill `dat-tieu-de`)
Nhánh: **A vidIQ** (credit đợt 1: 144 → 64; đợt 2: 49 → 4). **Cần nạp vidIQ** trước khi chấm thumbnail (ước 60-100 credit; gói làm mới 2026-12-19).
Tham số thị trường: LANG=de, REGION=DE, MIN_VIEWS=100000, bỏ Shorts; TOPIC_KW = NASA Gemini Apollo Astronauten; NICHE_KW = Raumfahrt Doku, fast gescheitert. Chi tiết lệnh: `research/title-vidiq-2026-12-08.md` mục 1.

### 2a. Video mẫu
| # | Tiêu đề mẫu (nghĩa tiếng Việt) | Kênh | Người theo dõi | Lượt xem | Breakout | Link |
|---|---|---|---|---|---|---|
| 1 | In 3,5 Tagen zum Mars – mit einem Antrieb, den es nicht geben dürfte (tới Sao Hỏa trong 3,5 ngày, bằng động cơ lẽ ra không thể có) | Mars Chroniken | 64K | 339K | 7,5x | dataset 2026-12-04 |
| 2 | Du landest auf dem Mars: Sieben Minuten an Bord von Perseverance – echte Aufnahmen (bạn đáp xuống Sao Hỏa: 7 phút trên Perseverance) | Tiefe & Ferne | 1,5K | 129K | 2,1x | dataset 2026-12-04 |
| 3 | Apollo 11: Wie die erste Mondlandung möglich wurde - und doch beinahe scheiterte (lần đổ bộ đầu tiên thành hiện thực thế nào, và vẫn suýt hỏng) | NZZ | 122K | 225K | – | https://www.youtube.com/watch?v=-0jm7V1phnk |
| 4 | Starship: Warum die NASA ihre Astronauten nicht damit starten lässt (vì sao NASA không cho phi hành gia phóng bằng Starship) | SENKRECHTSTARTER | 116K | 156K | 1,5x | https://www.youtube.com/watch?v=luXAxVrI7NA |
| 5 | Warum diese 40 Meter über die Mond-Zukunft entscheiden (vì sao 40 mét này quyết định tương lai Mặt Trăng) | SENKRECHTSTARTER | 116K | 151K | 1,3x | https://www.youtube.com/watch?v=wR-l1Y3jZjQ |
| 6 | Explosion im All: Die unglaubliche Geschichte von Apollo 13 (nổ giữa vũ trụ: chuyện khó tin của Apollo 13) | Niklas Kolorz | 756K | 118K | – | https://www.youtube.com/watch?v=lRVU4vR1pPI |
| 7 | 5 Gründe warum die Mondlandung fast gescheitert wäre (5 lý do cuộc đổ bộ Mặt Trăng suýt thất bại) | Terra X History | 1,4M | 434K | – | https://www.youtube.com/watch?v=yixanGOSNFw |

Khung rút ra: B "thành tựu lớn suýt hỏng" (→ #3, #7) ghép C "vì sao [người] không làm [việc đáng lẽ làm]" (→ #4); tiêu đề duyệt viết dạng giả định một hành động nhỏ đổi kết cục.

### 2b. Nháp và điểm
Bảng đủ 15 nháp đợt 1 và 14 nháp đợt 2 ở `research/title-vidiq-2026-12-08.md` mục 4 và `title-vidiq-v2-2026-12-08.md` mục 1. Top 3 đợt 2 trình Sếp:

| # | Tiêu đề | Nghĩa tiếng Việt | Khung / khuôn K | Ký tự | Kiểm máy | vidIQ | Ghi chú độ chính xác |
|---|---|---|---|---|---|---|---|
| PA1 | Das erste Treffen im All wäre fast auf der Startrampe geplatzt | Cuộc gặp đầu tiên trên vũ trụ suýt đổ bể ngay trên bệ phóng | B / ngoài bảng | 62 | ĐẠT | 85 | "geplatzt" = đổ bể, dễ liên tưởng "nổ" |
| PA2 | Nur 30 Zentimeter trennten diese zwei NASA-Raumschiffe im All | Chỉ 30 cm ngăn cách hai tàu NASA này trên vũ trụ | A / ngoài bảng | 61 | ĐẠT | 81 | NASA ghi 1 foot, NSSDC ghi 2 m: chưa chốt |
| **PA3** | **Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet** | Chỉ một cú giật tay nắm là NASA mất cuộc gặp đầu tiên trên vũ trụ | B+C / ngoài bảng | 65 | ĐẠT | 81 | Câu giả định: cần nguồn cho việc phóng ghế sẽ làm mất chuyến bay lần đó |

Khuyên lúc trình: PA1. **Tiêu đề được duyệt: „Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet“** (Sếp, 2026-12-08, duyệt trực tiếp PA3; ngoài bảng K1-K10 và ngoại lệ không tên sứ mệnh, tiền lệ E003). Kiểm lại hôm nay: `check_title.py --anchor NASA --register research/so-dong-goi.md --skin raumzeugen` ĐẠT.
Dự phòng cho Test & Compare / sửa sau đăng: PA1 „Das erste Treffen im All wäre fast auf der Startrampe geplatzt“ (85).

Từ khóa chính có trong tiêu đề: **không** ("Gemini 6" vắng). Theo `dat-tieu-de` mục 6, **bắt buộc**:
- **Thumbnail**: chữ "GEMINI 6" có trên **cả 2 phương án** (chủ thể capsule Gemini không đủ để người xem nhận ra tên, nên đưa vào chữ).
- **Câu đầu mô tả video**: có "Gemini 6" (và "Gemini 7") trong 150 ký tự đầu.
- **Thẻ (tags)**: Gemini 6, Gemini 6A, Gemini 7, Projekt Gemini, Wally Schirra.
- `dong-goi` gđ 2 và `qc-tap` kiểm lại cả 3 chỗ.

## 3. Ý thumbnail (skill `tao-thumbnail`, luật v5.7 mục 3.6: ảnh ghép layer AI)
Nhánh: A vidIQ ở gđ 2, **chờ nạp credit** (còn 4; ước 60-100). Dùng chung danh sách video mẫu mục 2a: có, cộng ≥ 3 thumbnail viral vidIQ cùng ngách, tiếng Đức, ≥ 100K view lúc lên `goi-dang/thumb-plan.yaml` (luật 3.6 điểm 3).
Nguyên lý mượn từ mẫu (dự kiến, phải xác nhận khi lên plan): một chủ thể sáng rõ + chữ ngắn trên ảnh lưu trữ thật (→ #3 NZZ, #7 Terra X); một con số cụ thể làm móc (→ #5 "40 Meter", #1 "3,5 Tagen"). Phong cách không mượn: mặt người dẫn + mũi tên (#6 Niklas Kolorz), huy hiệu "echte Aufnahmen" (#2 Tiefe & Ferne), màu cam/vàng.

Xoay vòng: E005 dùng bố cục **A** → E006 **cả 2 phương án tránh A** (sổ đóng gói ghi "B hoặc C (dự kiến)"; `sigs.pack_rotation` ĐẠT). Vì thế ảnh `I01` (tên lửa tắt máy trên bệ) **không làm chủ thể chính** (sẽ thành bố cục A), chỉ làm hình mờ hoặc nền tư liệu.

| Phương án | Bố cục | Chữ thumbnail ≤ 6 từ (nghĩa tiếng Việt) | Từ khóa chủ đề + chủ thể (phép thử 1 giây) | Ảnh tư liệu dự kiến (nguồn, giấy phép) | Đối chiếu nguyên tắc kênh (14 dòng) |
|---|---|---|---|---|---|
| 1 (khuyên) | **B. Con người**, cảm xúc: căng thẳng, quyết định. Vì luật 3.6 bắt bên trái tối cho chữ, chân dung đặt **bên phải** (lệch khỏi mẫu B "chân dung trái"; báo MrBeast). Lớp: nền 9router = bệ LC-19 lúc chiều tối, khói/hơi lạnh dưới chân Titan II (không lửa, không nổ) → gradient tối trái → **hình mờ**: sơ đồ ghế phóng `I14` nhoè mạnh sau chữ → **chủ thể**: Wally Schirra `I17` tách nền (ảnh thật, mặt không AI sửa) → không khí: hơi lạnh, ánh đèn bệ phóng | **GEMINI 6 · ER ZOG NICHT** (Gemini 6 · ông ấy đã không kéo) | "Gemini 6" + phi hành gia mặc đồ bay trước bệ phóng tên lửa: nhìn 1 giây biết chuyện phi hành gia và tên lửa NASA | `I17` (NASA, PD), `I14` (NASA, PD); nền 9router `cx/gpt-image-2.6-sunburst` có ảnh tham chiếu `I01`, `I07` | dự kiến đạt; chú ý dòng 7 (chỉ ảnh thật, không đổi nét mặt), dòng 14 (`I17` là ảnh 1962: chữ không khẳng định đó là khoảnh khắc 12/12/1965; nếu Carbon/GPT chê thì thay bằng khung hình Schirra 1965 trong F01/F02) |
| 2 (khác hướng: bố cục C + chủ thể khác + cảm xúc "lạnh, sững") | **C. Dữ liệu**: con số lớn là cú lật. Lớp: nền 9router = bầu trời đêm/chạng vạng trên Cape Kennedy → gradient tối trái → **hình mờ**: đồng hồ đếm/thanh thời gian `0 → 1,2 s` dựng bằng code, nhoè → **chủ thể**: Titan II + Gemini 6 trên bệ `I01` tách nền, đặt nhỏ bên phải (~45% khung) → không khí: hơi nhiên liệu tan | **GEMINI 6: 1,2 SEKUNDEN, DANN STILLE** (Gemini 6: 1,2 giây, rồi im lặng) | "Gemini 6" + tên lửa nhận ra được; con số đi kèm đơn vị "Sekunden" (không mã kỹ thuật trần) | `I01` S65-59967 (NASA, PD); nền 9router có ảnh tham chiếu `I01`, `I06` | dự kiến đạt; dòng 13: "1,2 Sekunden" phải nằm trong 60 giây đầu; dòng 12: chủ thể tên lửa không được chiếm vai bố cục A (con số + thanh thời gian phải là điểm nhìn chính) |

Phương án dự phòng (khi PA2 trượt): chủ thể Gemini 7 nhìn từ Gemini 6A `I03`/`I04` (ảnh thật 15/12/1965), chữ „GEMINI 6 TRIFFT GEMINI 7“ (Gemini 6 gặp Gemini 7), bố cục C với thước khoảng cách, **chỉ dùng con số 30 cm khi `facts.md` đã chốt** chỗ lệch 1 foot / 2 m.

Mâu thuẫn mẫu ngoài ↔ nguyên tắc kênh (cho MrBeast):
- #6 Niklas Kolorz dùng mặt người dẫn + mũi tên → luật 1 điểm 5 loại nhóm này; thay bằng chân dung phi hành gia thật (`I17`).
- #2 Tiefe & Ferne dùng huy hiệu "ECHTES FOTO / echte Aufnahmen" → chữ ký kênh khác (luật 2.1 điểm 1); không dùng.
- Mẫu B "chân dung bên trái" ↔ luật 3.6 điểm 2 "bên trái tối cho chữ": em đặt chân dung bên phải, vẫn tính là biến thể B (chủ thể người). MrBeast xác nhận cách hiểu này.

- Chữ thumbnail: có từ khóa chủ đề "Gemini 6", ngoài từ khóa không lặp chữ tiêu đề ("zog" khác "Zug"): đã kiểm `check_title.py "<tiêu đề>" --anchor NASA --thumb "<chữ>" --topic "Gemini 6,Rakete"`: **cả 2 ĐẠT** (nháp „GEMINI 6 · RAKETE AUS NACH 1,2 SEKUNDEN“ trượt: 8 từ).
- Không nhãn AI, không "Symbolbild", không logo, không chữ nguồn; không lửa/nổ (không ai chết ở đề này, nhưng tránh hứa vụ nổ không có); không ISS hay thiết bị sau 1965.
- Bố cục khác tập trước (E005 = A): PA1 = B, PA2 = C.
- Ngưỡng vidIQ (luật 3.6 điểm 8): PA1 ≥ 80; PA2 ≥ 70 nếu khai `thumb-offer --khac2` (khác bố cục, chủ thể và cảm xúc). QC tối đa 2 lượt mỗi phương án.
- Không chờ Sếp chọn (v5.4): đủ cổng thì giao kho cả 2, Sếp chọn khi đăng.

## 4. Lời hứa kịch bản phải trả
| Lời hứa | Ở đâu trong video | Trạng thái dữ kiện |
|---|---|---|
| Con số trên thumbnail: **1,2 giây** từ đánh lửa tới tắt máy (NASA SP-4203; báo cáo NTRS ghi 1,24 s, có nguồn ghi ~1,5 s); kèm quy mô **khoảng 150 tấn nhiên liệu** dưới hai phi hành gia | Trong **60 giây đầu** | chưa kiểm; phải vào `facts.md` (chốt cách làm tròn 1,2) |
| Câu hỏi tiêu đề treo: "cú giật tay nắm" là gì và **vì sao Schirra không kéo vòng ghế phóng (D-ring)** dù luật cho phép; hệ quả nếu kéo (ghế phóng, tàu và tên lửa không dùng được, cuộc gặp lỡ) | Trả lời **trước mốc 75%** (nên ở chương 2-3, không dồn cuối) | chưa kiểm; cần nguồn cho hệ quả giả định ("hätte gekostet") |
| Nguyên nhân thật của tắt máy: **phích cắm điện ở đuôi tên lửa tuột sớm** kích hoạt tắt máy; **nắp chắn bụi bỏ quên** trong đường ống bộ sinh khí tìm ra sau, đằng nào cũng làm hỏng lực đẩy | Trước mốc 75%, kể đúng thứ tự (phích cắm trước, nắp sau) | chưa kiểm; chất liệu nắp (nhựa) phải có nguồn |
| "Cuộc gặp đầu tiên trên vũ trụ": rendezvous có điều khiển đầu tiên giữa hai tàu có người lái (15/12/1965), phân biệt với chuyến bay đôi Vostok 3/4 năm 1962 | Chương quỹ đạo | chưa kiểm |
| "Die NASA" mất cuộc gặp: lời đọc không nói quá ("suýt mất hai phi hành gia" là sai, không dùng) | Toàn bài | quy tắc giọng |
| Câu trích (không dùng K9): lời Schirra/Stafford/Wendt nếu dùng phải nguyên văn, có nguồn | Tùy chương | chưa có |

Không giật tít sai sự thật: tiêu đề là câu giả định, video phải chứng minh vế "hätte … gekostet" bằng nguồn, không biến thành khẳng định NASA đã mất điều gì.

## 5. Dữ kiện phải kiểm trước khi viết kịch bản
- Thời gian đánh lửa → tắt máy (1,2 / 1,24 / ~1,5 s): NASA SP-4203 (On the Shoulders of Titans), báo cáo đánh giá tên lửa NTRS 19660020347.
- Khối lượng nhiên liệu Titan II GLV (~150 t): tài liệu NASA/Martin về Titan II GLV.
- Phích cắm đuôi tuột sớm, nắp chắn bụi bỏ quên, chất liệu nắp: NTRS 19660020347, Smithsonian NASM "Heart-stopping shutdown of Gemini VI".
- Quy định kéo D-ring khi tắt máy trên bệ, lý do Schirra không kéo (không nghe/không thấy dấu hiệu cất cánh, đồng hồ không chạy), hậu quả nếu phóng ghế: SP-4203, hồi ký Schirra / phỏng vấn oral history JSC (Schirra, Stafford).
- Ngày giờ: 12/12/1965 hủy trên bệ; 15/12/1965 phóng Gemini 6A, gặp Gemini 7; 16/12 hạ cánh (USS Wasp); Gemini 7 phóng 4/12, bay 14 ngày: NASA mission pages.
- Khoảng cách gần nhất (1 foot ≈ 30 cm theo NASA; NSSDC ghi 2 m): `facts.md` phải chốt và ghi lý do chọn.
- Tên và vai: Wally Schirra (chỉ huy), Tom Stafford, Frank Borman, Jim Lovell, Guenter Wendt (pad leader), Chris Kraft.

## 6. Đánh giá nhanh bảng tư liệu (cho nhóm 15-20 phút)
- Kiểm kê (theo người chạy máy, bước 2a): **26 mục Tầng A**, khoảng **108 phút video thô** (F01-F04: phim NASA 1965, cuộn tư liệu Mercury/Gemini/Apollo không tiếng, phim NARA 1973 CC0, NASA DT9 2004), **21 ảnh** (I01-I21, NASA, PD), **32 phút audio** (A01 NASA JSC, PDM 1.0). Mọi nguồn PD/CC0, không có nguồn chưa rõ giấy phép.
- Sàn: video 15-20 phút cần ≥ 75% tư liệu thật, tức khoảng 11-15 phút hình thật. 108 phút thô gấp khoảng 7 lần nhu cầu; cộng 21 ảnh thật có chuyển động camera (được tính vào sàn từ 2026-12-06). **Kết luận: đủ sàn ≥ 75%** cả tập và 6 phút đầu, không cần sàn đề nghị thấp hơn.
- Rủi ro cần để ý ở kế hoạch cảnh:
  - F04 (2004) và F03 (1973) là phim hồi cứu: chỉ dùng phần khung hình lưu trữ 1965 bên trong, không dùng cảnh dựng mới/phỏng vấn sau này cho khoảnh khắc 1965 (luật cứng 3).
  - Khoảnh khắc tắt máy trên bệ có thể chỉ có ảnh `I01` và vài giây phim: nên chuẩn bị sa bàn ghế phóng (dựa `I14`/`I15`) làm cảnh minh họa có chiều sâu trước 2:00.
  - F01/F02 trùng cảnh nhau nhiều: mỗi đoạn chỉ dùng một lần.
  - `I17` Schirra là ảnh 1962, `I21` Lovell 1970: dùng khi giới thiệu người, không đặt vào khoảnh khắc 12-16/12/1965.


## metadata.md hiện tại
# Metadata E006 (bản trong kho, trung lập về kênh)
## Titel
| # | Tiêu đề | Ghi chú |
|---|---|---|
| 1 |  | chính |
| 2 |  | dự phòng |

## Beschreibung
```
(dòng 1-2: cảnh + câu hỏi lớn, ≤150 ký tự; có từ khóa chính nhất)

(đoạn 2)

Kapitel
0:00 ...

Quellen
- (cơ quan/tác giả: tên tài liệu, mã hồ sơ, năm; KHÔNG link)

Bild- und Tonmaterial
- (kho + tên phim/mã hồ sơ + gemeinfrei/giấy phép; KHÔNG link)

Transparenz
Die Erzählstimme ist synthetisch erzeugt. ...

[KANAL]

#Raumfahrt #...
```

## Keywords (keywords_main)
```
(từ khóa chính nhất)
(từ khóa 2)
(từ khóa 3)
```
Mỗi từ khóa ≥ 3 lần trong mô tả, không link (sổ tay C.1 mục 11-12). Ghi nguồn số liệu (vidIQ keyword_research, ngày) ở đây.

## Tags
```
tag1, tag2
```

