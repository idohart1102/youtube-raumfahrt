# Gói phiên Opus: viet-kich-ban · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **34,499 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 232 |  |
| Lời hứa | 4,723 |  |
| Brief | 5,596 |  |
| facts.md | 14,095 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Sổ tay A (kịch bản) | 6,103 |  |
| Tư liệu tóm tắt | 1,098 |  |
| Tiếng gốc | 383 |  |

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


## Brief
# Brief E006: Gemini 6A & 7 — 1,2 giây trên bệ LC-19 và cuộc gặp 30 cm
Opus 5.5 High, phiên `brief` lượt 1 (2026-12-08); lượt 2 (2026-12-08) sửa theo fact-check Neon Medium + GPT 6.2 sol (F59 „gần 2 ngày“, người nói đoạn Jingle Bells, 3,2 s, hoãn hàng tháng, 240 m, hai giờ, Trossingen). Mọi dữ kiện trỏ về `facts.md` (mã F..). Dòng nào `facts.md` ghi **KHÔNG DÙNG** thì kịch bản không được nhắc.

## 1. Đề, tiêu đề, độ dài
- **Đề (Sếp duyệt 2026-12-08)**: Gemini 6A và Gemini 7 (12-16/12/1965): Titan II tắt máy trên bệ ngay sau đánh lửa, Wally Schirra không kéo ghế phóng; nắp nhựa chắn bụi bỏ quên; 3 ngày sau gặp Gemini 7 sát tới khoảng 30 cm; Borman và Lovell 14 ngày trong khoang.
- **Tiêu đề (Sếp duyệt 2026-12-08, PA3)**: „Ein Zug am Griff hätte die NASA das erste Treffen im All gekostet“ (Một cú kéo tay nắm đã có thể khiến NASA mất cuộc gặp đầu tiên ngoài vũ trụ).
- **Nhóm độ dài**: 15-20 phút. Mục tiêu khoảng **2.100-2.400 chữ** tiếng Đức (khoảng 16-19 phút đọc ở 130 chữ/phút, cộng tiếng gốc và màn hình kết). Chất liệu quyết định; thiếu thì ngắn lại, không kéo (hiến pháp Điều 7).
- **Chương**: 7 chương + hook, trung bình 2-3 phút mỗi chương (A.4: 6-8 chương cho nhóm 15-20).

## 2. Lời hứa của tiêu đề và ba điều bắt buộc
1. **Trả lời rõ câu hỏi của tiêu đề trước mốc 75%** (dự kiến ở chương 3, khoảng 35-45%; nhắc lại một câu khi hai tàu gặp nhau ở chương 5): vì sao một cú kéo vòng chữ D (D-Ring) đã có thể làm NASA mất cuộc gặp đầu tiên.
   - Chuỗi lý lẽ được phép nói (F25-F30, F60): theo luật, đồng hồ đã chạy thì chỉ huy lẽ ra phải phóng ghế; ghế phóng bắn hai người ra bằng gia tốc trên 20 g; khoang tàu thành vô dụng (NASM); trong khi Gemini 7 chỉ còn khoảng 6 ngày trên quỹ đạo → không còn tàu nào lên kịp (suy luận, thể giả định). **Không nói** „hoãn hàng tháng“ (chỉ một câu Wikipedia không dẫn nguồn). Cộng thêm nỗi sợ Stafford kể năm 1997: khoang ngâm oxy nguyên chất 15-16 psi suốt một tiếng rưỡi, ghế phóng chưa từng thử trong oxy.
   - **Không nói** "khoang tàu nổ tung / bị phá hủy hoàn toàn" (nguồn chỉ nói khoang bị hỏng). **Không nói** chắc chắn họ sẽ chết khi phóng ghế; chỉ nói "có thể bị thương nặng" (SP-4203) và hình ảnh "zwei römische Lichter" là **lời Stafford**, gắn tên ông.
2. **"Gemini 6" vắng khỏi tiêu đề** → trong **30 giây đầu** phải nói rõ tên tàu: „Gemini 6“ (hoặc „Gemini 6A“) và người: Wally Schirra, Tom Stafford. Ngay sau đó (trước 1:30) nói Gemini 7 đang bay trên đầu họ, đó chính là "cuộc gặp" của tiêu đề.
3. **Không có bất kỳ câu nào báo AI** trong lời đọc (luật cứng 12), không nói về giọng đọc hay ảnh tạo.

## 3. Kiểu cấu trúc và mốc
**K1, mở giữa biến cố rồi lùi lại** (Sếp/điều phối chỉ định; tập trước E005 dùng kiểu khác). Biến cố mở ở giây đầu, kể đầy đủ ở chương 3 (khoảng 32-45%), lật ở chương 4 (phần điều tra: lỗi thứ hai).

| # | Chương (tên Đức gợi ý) | Thời lượng ước | Nội dung | Móc cuối chương |
|---|---|---|---|---|
| Hook | (không tên) | 0:00-0:50 | Präsens. Chủ nhật 12/12/1965, 9:54 sáng, bệ LC-19, Mũi Kennedy. Đánh lửa. **1,2 giây**: một phích cắm rơi khỏi đáy tên lửa, đồng hồ trong buồng lái chạy như thể đã cất cánh. Động cơ im bặt (F18-F20). Trong buồng lái có vòng chữ D kích hoạt ghế phóng (không nói vị trí vòng: nguồn lệch). Theo luật, lẽ ra phải kéo (F25). Tên **Gemini 6**, Schirra, Stafford trong 30 s đầu. Câu hỏi lớn: ông có kéo không, và vì sao một cú kéo có thể khiến NASA mất cuộc gặp đầu tiên ngoài vũ trụ. Cài chi tiết #1: **đồng hồ buồng lái đang chạy** | Khẳng định, không hỏi lửng: "Um zu verstehen, was an diesem Griff hing, müssen wir sieben Wochen zurück." |
| 1 | „Fünf Trümmerteile“ | ~2:30 | 25/10/1965: Schirra và Stafford đã ngồi trong khoang trên bệ 19; tên lửa Atlas-Agena mang mục tiêu ghép nối cất cánh lúc 10 giờ, hơn sáu phút sau mất tín hiệu Agena; radar Không quân thấy dường như khoảng năm mảnh; nói „zerbrochen“, không nói „explodiert“ như chắc chắn (F05-F06). Gần một giờ sau thì hủy, Carnarvon báo „No joy“ (F07). Ý tưởng của Burke và Yardley (McDonnell): lấy chính Gemini 7 làm mục tiêu (F08). Bị chê, rồi được duyệt; 28/10 Nhà Trắng công bố ở Texas, người trả lời báo chí là thư ký báo chí Bill Moyers (F09). Biệt danh „Spirit of '76“ (F10) | Gemini 7 sẽ bay 14 ngày; Gemini 6A phải lên cùng bệ trong vòng mấy ngày. Ai làm nổi? |
| 2 | „Zwei Wochen im Käfer“ | ~2:30 | 4/12 Gemini 7 cất cánh (F11): Borman 37, Lovell 37 (thẻ nhân vật). Khoang chật, Borman ví với ghế trước của VW Käfer (F14, **lời ví của Borman**, không phải số đo). Bộ đồ G5C, được cởi đồ (F13). Ở mặt đất: **Guenter Wendt**, trưởng bệ người Berlin, đọc lịch 9 ngày: „Oh, man, you are crazy!“ (F12). Bệ sửa xong, GLV-6 dựng, sớm 1 ngày (F15, F16). Cài chi tiết #2: **Wendt là người cuối cùng đóng cửa khoang** | "Am Morgen des 12. Dezember schließt Wendt die Luken. Noch am selben Vormittag wird er sie wieder öffnen." (không nói „zwei Stunden“: giờ đóng cửa không có nguồn; tổ bay ra lúc 11:33, F31) |
| 3 | „Eins Komma zwei Sekunden“ | ~3:00 | Kể lại 12/12 theo từng nhịp: đánh lửa 9:54 → 1,2 s phích cắm rơi, đồng hồ chạy → hệ thống tự động tắt máy (nguồn lệch khoảng 1 / 1,2 / 1,5 s; trong lời dùng „nach rund einer Sekunde“ hoặc „Sekundenbruchteile später“, xem F19-F20). Giọng Schirra bình thản: „Fuel pressure is lowering.“ (F22). Al Bean, người duy nhất được hô "liftoff", im lặng (F23, lời kể của Stafford). Họ không cảm thấy chuyển động (F21, F24). **Trả lời câu hỏi tiêu đề** (F25-F30). Hecht ngạc nhiên vì tổ bay không phóng ghế (F21). Wendt quay lại phòng trắng, mở cửa; 11:33 hai người ra khỏi khoang (F31; **trả cài #2**). Họp báo: "chỉ là một phích cắm" (F33) → **kết thúc giả #1** | "Nur ein Stecker. Das glaubten alle. Bis jemand auf die Kurven der Schubmessung sah." |
| 4 | „Der Deckel aus Baltimore“ | ~3:00 | Đường lực đẩy sụt **trước** khi phích cắm rơi (F34). Kỹ sư Aerojet tháo động cơ suốt đêm, không thấy gì (F35). 9 giờ sáng 13/12, một kỹ sư chạy vào: nắp nhựa chắn bụi trong cổng nạp chất oxy hóa của máy sinh khí, động cơ số 2 (F36). Bỏ quên nhiều tháng trước ở nhà máy Martin, **Baltimore**, chỗ chỉ làm được bằng gương soi và tay sờ (F37). **Lật: lỗi kép** (F38-F40). **Gỡ huyền thoại nhỏ**: Stafford tin phích cắm "đã cứu mạng" họ; theo NASA, nắp nhựa cũng sẽ làm hệ thống tắt máy, chỉ chậm chừng một giây, và việc tắt tự động đã ngăn cất cánh (F39-F40). Không đọc số „3,2 Sekunden“ như số chắc (chỉ Wikipedia). Trình tự kỹ thuật theo NASA; nhận định „cứu mạng“ là hồi tưởng của Stafford, gắn tên ông. Thay phích cắm chặt hơn, buộc dây an toàn (F41); kế hoạch 96 giờ rút còn 72 (F42) | "Gemini 7 kreist noch. Der nächste Startversuch: in drei Tagen." |
| 5 | „Dreißig Zentimeter“ | ~3:30 | 15/12, 8:37: „for the third time, go“ (F43). Vào quỹ đạo sau Gemini 7 khoảng 2.000 km (F44); radar bắt được từ khoảng 400 km (F45). Hơn 5 giờ: Schirra thấy một điểm sáng, Stafford đoán là Sirius, đó là Gemini 7 (F46; tiếng gốc theo bản gỡ băng GT06, không dùng „My gosh… That must be Sirius“ làm O-Ton). Khoảng 14:33 giờ Florida: dừng cách 120 ft, knapp 40 m, không còn chuyển động tương đối (F47); lời Schirra về "thế nào mới là hội ngộ" (F48), so với Vostok (F49). Gut fünf Stunden, hơn ba vòng Trái Đất, khoảng cách 0,30 m đến 90 m (F50). Dây dải lủng lẳng: Borman „You got a lot of stuff all around the back end of you.“, rồi cả Gemini 7 cũng có dây treo (F51, nguyên văn theo GT06; không dùng „So do you.“). Tấm bìa **BEAT ARMY** hiện ở cửa sổ Gemini 6 cho Borman, người West Point; không nêu tên người cầm (F52). Một câu nhắc lại lời hứa tiêu đề: cuộc gặp này đã treo trên một cái vòng kéo | "Am nächsten Morgen meldet Gemini 6 ein unbekanntes Flugobjekt." |
| 6 | „Ein Objekt auf Polbahn“ | ~2:30 | Gemini 6 báo "vật thể bay trên quỹ đạo cực" (F53, tiếng gốc từ phút 6 trở đi; **không gắn tên người nói**: GT06 ghi Schirra, SP-4203/NASM ghi Stafford), rồi „Jingle Bells“: Schirra thổi harmonica „Little Lady“ của hãng Hohner ở **Trossingen** (F55, F56; nói về hãng, không nói chiếc kèn làm ở đâu), Stafford lắc chuông nhỏ (F54). Nhạc cụ đầu tiên vang trong vũ trụ theo Smithsonian (F56). Gemini 6A hạ cánh 16/12, lần vớt tàu đầu tiên truyền hình trực tiếp qua vệ tinh (F57, F58). Gemini 7 còn **knapp zwei Tage** (46 giờ 36 phút sau khi 6A hạ cánh): hai động cơ điều chỉnh tư thế hỏng, pin nhiên liệu yếu, bốn khối pin còn lại đủ điện (F59). 18/12 hạ cánh, 330 giờ 35 phút, kỷ lục tới Soyuz 9 năm 1970 (F60, F61) | Dẫn sang 3 năm sau |
| 7 | „Drei Jahre später“ | ~1:30 | Borman và Lovell: Apollo 8, tháng 12/1968 (F62). Schirra: Apollo 7, và ông đòi bằng được Wendt làm trưởng bệ (F63). Stafford: Apollo 10 (F64). Kết: quay về hình mở đầu, cái vòng chữ D, đồng hồ đã chạy mà tên lửa không nhúc nhích. Lời kết dưới 30 giây | — |

Kết thúc giả: 1 lần rõ (chương 3), 1 chỗ ngắt nhẹ (cuối chương 4, "ba ngày nữa mới phóng lại"). Đề không có người chết trong sự kiện; không đổi giọng bi.

## 4. Thang câu hỏi (4 bậc, ghi ở đầu kịch bản)
1. **(Hook → ch.1)** Schirra có kéo vòng chữ D không, và vì sao một cú kéo đã có thể làm NASA mất cuộc gặp đầu tiên trong vũ trụ? → mở ra: cuộc gặp nào, với ai, sao lại gấp thế?
2. **(Ch.1-2)** Làm sao một tàu có người lái lại thành "mục tiêu", và có kịp phóng Gemini 6A từ cùng một bệ trước khi Gemini 7 hết 14 ngày không?
3. **(Ch.3-4)** Vì sao Titan II tắt trên bệ, có thật chỉ vì một phích cắm? → lật: lỗi kép, nắp nhựa từ Baltimore.
4. **(Ch.5-6)** Khi cuối cùng lên được, hai con tàu có thể bay gần nhau tới đâu, và người ta làm gì ở khoảng cách đó?

Câu hỏi thật có dấu "?": 4-6 câu cả tập, mỗi câu gắn một bậc. Câu hỏi bậc 1 **được trả lời ở chương 3** (trước 75%).

## 5. Điều mới so với video tiếng Đức
Thị trường Đức gần như trống về đề này (`research/title-vidiq-*.md`). Video phổ thông (kể cả tiếng Anh) thường chỉ nói "một phích cắm rơi, Schirra không phóng ghế". Tập này thêm:
- **Lỗi kép**: phích cắm tạo tín hiệu cất cánh giả; nắp nhựa chắn bụi bỏ quên từ Baltimore làm động cơ số 2 hụt lực đẩy độc lập. Hai lỗi không liên quan, cùng một buổi sáng (F34-F40).
- **Hai cách đọc về "phích cắm cứu mạng"**: Stafford 1997 vs NASA (SP-4002: nắp nhựa sẽ làm tắt máy chậm chừng 1 s; SP-121: tắt tự động đã ngăn cất cánh). Gỡ huyền thoại có chứng cứ, không tự dựng.
- **Nguy cơ cháy trong khoang oxy nguyên chất 15-16 psi**: ghế phóng chỉ thử ở China Lake trong khoang nạp nitơ (F28, lời Stafford). Nhắc Apollo 1 **một câu**, tôn trọng, không hình vụ cháy (luật cứng 5).
- **Người hô "liftoff"**: Al Bean nhìn màn hình, không hô vì không thấy chuyển động (F23).
- Chi tiết nghề: thợ làm "bằng gương và bằng tay" dưới đáy thùng nhiên liệu (F37); phích cắm mới có dây an toàn (F41).

## 6. Góc DACH (tự nhiên, không chen ép)
- **Guenter Wendt** (sinh 28/08/1923 ở Berlin, 42 tuổi tháng 12/1965), trưởng bệ McDonnell: đọc lịch 9 ngày và nói „Oh, man, you are crazy!“; ngày 12/12 là người mở cửa khoang đưa Schirra và Stafford ra (F12, F31, F65). Sau này Schirra đòi Wendt làm trưởng bệ Apollo 7 (F63). Thẻ nhân vật: „Guenter Wendt · Pad Leader, 42“.
  - **Luật cứng 6**: Wendt từng là kỹ sư bay của Luftwaffe thời Thế chiến II (F65). Tập này **không nhắc** quá khứ chiến tranh; nếu nhắc thì phải kể kèm phê phán theo A.10. Mặc định: chỉ "người Berlin, sang Mỹ năm 1949".
- **Kèn harmonica Hohner „Little Lady“** của hãng Hohner ở **Trossingen (nay thuộc Baden-Württemberg)**, thành lập 1857 (F55, F56). Nói về hãng; không nói chiếc kèn này làm ở Trossingen (chưa nguồn). Không nói kích thước (chưa có nguồn chắc), chỉ "winzig" (NASM: "tiny harmonica"). Không nói "Schwarzwald".
- **VW Käfer**: Borman ví khoang nhỏ hơn ghế trước một chiếc Volkswagen Käfer (F14). Dùng như **lời ví của Borman**.
- **Gốc gác Schirra**: raw.md ghi ông nội từ làng Loco (Ticino, Thụy Sĩ), có quyền công dân danh dự 1976. **Không xác minh được**; Wikipedia (dẫn Burgess 2016) lại ghi ông nội Adam Schirra di cư **từ Bayern** (facts.md, mục KHÔNG DÙNG). Hai nguồn lệch, cả hai chưa đủ chắc → **không dùng** trong lượt này; nếu fact-check tìm được nguồn gốc thứ hai cho Bayern thì có thể thêm một câu.
- **Raisting / Bochum / ARD**: raw.md nói châu Âu xem trực tiếp qua Raisting, Đài quan sát Bochum thu sóng. **Không có nguồn kiểm được** → không dùng. Chỉ nói "lần vớt tàu đầu tiên được truyền hình trực tiếp qua vệ tinh" (F58).

## 7. Tiếng gốc (O-Ton) và lời trích
- Không đặt `[O-TON]` trong 6 phút đầu (A.9). Hook và chương 1-2 chỉ có lời kể.
- Ứng viên (bước 2a kiểm băng thật, `oton.yaml`):
  - o01 đếm ngược + tắt máy 12/12/1965 (ch.3, nếu có băng rõ trong phim NASA; nếu không thì lời kể + câu „Fuel pressure is lowering“ đọc bằng tiếng Đức, ghi rõ là lời Schirra).
  - o02 hội ngộ 15/12 (ch.5): theo bản gỡ băng GT06 (Schirra: „…It may be a star and it may be VII“; Stafford: „It's either Sirius or VII“; „We have 120 feet steady“). Câu „My gosh…“ không có trên băng, không dùng làm O-Ton (F46).
  - o03 báo cáo „object… polar orbit“ + „Jingle Bells“ 16/12 (ch.6). **Người nói: nguồn lệch** (GT06 ghi Schirra, SP-4203/NASM ghi Stafford) → không thẻ tên, không phụ đề tên người nói; kèn do **Schirra** thổi, chuông do **Stafford** lắc (F53-F55).
- Lời trích chỉ lấy từ bảng `facts.md` (F12, F22, F24, F27, F28, F40, F43, F46, F48, F51, F53, F56, F68; tùy chọn F69 „a little traffic up here“ / „Call a policeman“ của trạm Hawaii, F70 „You're too much“). **Không dùng** các câu raw.md gán cho Kraft, câu "fly by the seat of your pants" gán cho Schirra, câu "easier to fly to the moon" và „So do you.“ như nguyên văn (F51); „You're too much“ chỉ dùng đúng như F70, không thêm „Six“ — xem mục KHÔNG DÙNG trong `facts.md`.

## 8. Hình (gợi ý cho kế hoạch cảnh, không thay bước 4b)
- Tư liệu thật: phim NASA về Gemini 7/6 (khai ở `footage.yaml`), ảnh NASA cuộc hội ngộ (trong đó S65-64040 tấm BEAT ARMY chụp từ Gemini 7, F52), ảnh bệ 19 cháy sém sau phóng Gemini 7 (SP-4203 có in), ảnh Wendt chào Schirra ở phòng trắng bệ 19 (ảnh McDonnell/NASA trên Wikipedia „Günter Wendt“, bước 2a kiểm giấy phép), vớt tàu trên USS Wasp.
- Minh họa trước 2:00 (luật cứng 1): sa bàn **Titan II trên bệ với dòng thời gian 0 → 1,2 s (phích cắm rơi) → tắt máy → mốc nhả bệ (không ghi số giây, không bao giờ tới)**; đồng hồ buồng lái chạy. Sau đó (ch.4): sơ đồ máy sinh khí động cơ số 2 + nắp chắn bụi ở cổng oxy hóa (cách a/c, B.5). Ch.5: sa bàn quỹ đạo rượt đuổi (thấp hơn nhanh hơn, rund 2.000 km → knapp 40 m).
- Không dựng cảnh ghế phóng bắn ra hay cháy như thật (chưa từng xảy ra; luật thumbnail/hình "không vẽ cảnh chưa từng xảy ra"). Nếu cần cho câu "nếu kéo" thì chỉ sa bàn sơ đồ (đường bay ghế ra xa tên lửa, không ghi số mét), rõ là minh họa.
- Thẻ thông tin (từ E006, card-rules mục 7): thẻ nhân vật Schirra 42, Stafford 35, Borman 37, Lovell 37, Wendt 42; thẻ mốc „12. Dezember 1965 · 9:54 Uhr · Startrampe 19“, „15. Dezember 1965 · Cape Kennedy“; thẻ tàu „Titan II · 136 Tonnen Treibstoff“ (F17). Thanh dòng thời gian từ chương 1.

## 9. Cách viết số và tên trong kịch bản Đức
- Giờ phóng dùng giờ Florida (EST): „9:54 Uhr“, „8:37 Uhr“. 1,2 → „eins Komma zwei Sekunden“ (lexicon nếu cần).
- Tên: „Gemini 6“ lần đầu, sau đó có thể „Gemini 6A“ một lần kèm giải thích ngắn (đổi tên sau khi mất Agena, F01); radio gọi „Gemini Six“. „Gemini 7“ (không dùng số La Mã trong lời).
- Khoảng cách: „rund 30 Zentimeter“ / „einen Fuß“ (F50). Điểm dừng hội ngộ „knapp 40 Meter“ (120 Fuß, F47). Không viết „36,6 m“, không dùng „110 Meter“. Radar „rund 400 Kilometer“ (F45). Gemini 7 sau khi 6A về: „knapp zwei Tage“ (F59).
- Thời gian bay Gemini 6A: „gut 25 Stunden“ hoặc „etwas mehr als ein Tag“ (F57, nguồn lệch về giây).
- Không nói khoảng cách hạ cánh tới USS Wasp hay tới điểm đích bằng con số (nguồn lệch 7-8 dặm / 12,9 km / 13 km / 18 km).
- Thời điểm tắt máy 12/12: „nach rund einer Sekunde“ (F20); không đọc „1,5“ hay „3,2 Sekunden“.


## facts.md
# facts.md: E006 Gemini 6A & 7 (tháng 10-12/1965)
Opus 5.5 High, phiên `brief` lượt 1 (2026-12-08); **lượt 2 (2026-12-08)**: sửa lỗi nặng F59 (Neon Medium), xử lý 30 dòng nghi (Neon Medium + GPT 6.2 sol), thêm nguồn chính thức thứ hai. Mọi con số, ngày, lời trích trong `script.de.md` phải có dòng ở đây. Giờ: giờ Florida (EST) khi nói về phóng/hội ngộ; UTC ghi riêng.
Đối chiếu ngày 2026-12-08 (lượt 2, đọc trực tiếp toàn văn): [SP4203] (PDF NASA), [SP4002], [MR-6A], [SP121-RDV] + [SP121], [GT06] (PDF NASA hiện hành), [OH-STAF] (PDF NASA hiện hành), [NASA-6], [NASA-7], [NASA-S76], [NASA-DUAL], [NASM-JB], [AGLE98], [ASTRO], [WP-6A]. Mọi URL dưới đây đã mở được (HTTP 200) ngày 2026-12-08; link JSC `historycollection.jsc.nasa.gov` cũ nay chuyển về trang chung nên đã thay bằng PDF trên nasa.gov. Dòng không đối chiếu được ghi ở mục **KHÔNG DÙNG**.

## Nguồn
- [SP4203] Barton C. Hacker & James M. Grimwood, *On the Shoulders of Titans: A History of Project Gemini*, NASA SP-4203, 1977; bản PDF chính thức NASA History (link cũ history.nasa.gov/SP-4203 chuyển hướng về đây): https://www.nasa.gov/wp-content/uploads/2023/03/sp-4203.pdf ; NTRS: https://ntrs.nasa.gov/citations/19780012208 . Chương 12 „Spirit of 76“, tr. 266-296 (số trang in); phụ lục „Flight Data Summary“ tr. in ở PDF trang 547.
- [SP4002] James M. Grimwood, Barton C. Hacker, Peter J. Vorzimmer, *Project Gemini Technology and Operations: A Chronology*, NASA SP-4002, 1969, phần III(A) (niên biểu 1965, mỗi mục dẫn Mission Report GT-VIA / GT-VII): https://www.nasa.gov/history/SP-4002/p3a.htm ; PDF: https://www.nasa.gov/wp-content/uploads/2024/09/sp-4002.pdf
- [MR-6A] NASA MSC, *Gemini Program Mission Report: Gemini VI-A* (phần phóng Atlas-Agena 25/10/1965), MSC-G-R-65-5 (NASA TM-X-61012), tháng 10/1965; bản quét tài liệu NASA: https://tothemoon.im-ldi.com/download_document?file_name=gemini_6A_mission_report.pdf&project=GEMINI (mục 1.0 tr. 1-1; 5.4; 9.0)
- [SP121] *Gemini Midprogram Conference Including Experiment Results*, NASA SP-121, 23-25/02/1966: https://ntrs.nasa.gov/citations/19660020336 ; [SP121-RDV] Thomas P. Stafford, Walter M. Schirra, Dean F. Grimm, „Rendezvous of Gemini VII and Gemini VI-A“, trong SP-121 (tr. 283-296): https://ntrs.nasa.gov/citations/19660020364
- [GLVDEV] Walter D. Smith, „Gemini Launch Vehicle Development“, trong SP-121, NTRS 19660020347: https://ntrs.nasa.gov/citations/19660020347
- [GT06] NASA, *Gemini VI Voice Communications (Air-to-Ground, Ground-to-Air and On-Board Transcription)* (GT06_TEC), bản PDF NASA hiện hành: https://www.nasa.gov/wp-content/uploads/2026/01/gt06-tec.pdf . Ký hiệu người nói: C6 = chỉ huy Gemini VI (Schirra), P6 = phi công (Stafford), C7/P7 = Borman/Lovell, CC = CAPCOM/trạm mặt đất. Trang ghi theo số trang in (PDF = số in + 1).
- [OH-STAF] Thomas P. Stafford, NASA JSC Oral History Project, phỏng vấn William Vantine và Michelle Kelly, Houston, 15/10/1997; bản PDF NASA hiện hành (tr. 12-5 đến 12-8): https://www.nasa.gov/wp-content/uploads/2025/08/staffordtp-10-15-97.pdf
- [NASA-6] NASA, Gemini VI mission page: https://www.nasa.gov/mission/gemini-vi/
- [NASA-7] NASA, Gemini VII mission page: https://www.nasa.gov/mission/gemini-vii/
- [NASA-S76] NASA History, „55 Years Ago: The Spirit of 76 – The First Rendezvous in Space“ (08/12/2020): https://www.nasa.gov/history/55-years-ago-the-spirit-of-76-the-first-rendezvous-in-space/
- [NASA-DUAL] NASA, „Dual Gemini Flights Achieved Crucial Spaceflight Milestones“ (loạt 50 năm Gemini, 2015): https://www.nasa.gov/missions/gemini/dual-gemini-flights-achieved-crucial-spaceflight-milestones/
- [NASM-JB] Smithsonian National Air and Space Museum, „Tom Stafford's Jingle Bells and Wally Schirra's Harmonica“: https://airandspace.si.edu/stories/editorial/tom-staffords-jingle-bells-and-wally-schirras-harmonica
- [AGLE98] D. C. Agle, „Flying the Gusmobile“, *Air & Space*, 09/1998; bản lưu: https://web.archive.org/web/20191020192204/https://www.airspacemag.com/flight-today/flying-the-gusmobile-218187/?all
- [AX-6] Astronautix, „Gemini 6“ (chép lại đoạn SP-4203 + niên biểu; không phải nguồn độc lập cho đoạn chép): https://web.archive.org/web/2016/http://www.astronautix.com/g/gemini6.html
- [WP-6A] Wikipedia „Gemini 6A“ (bản đọc 2026-12-08; dẫn Martin „Launch Vehicle No. 6 Flight Evaluation“ qua một bản sao Scribd không truy cập được, GT06_TEC, [OH-STAF]): https://en.wikipedia.org/wiki/Gemini_6A
- [WP-7] Wikipedia „Gemini 7“ (dẫn [SP4203]): https://en.wikipedia.org/wiki/Gemini_7
- [WP-WENDT] Wikipedia „Günter Wendt“: https://en.wikipedia.org/wiki/G%C3%BCnter_Wendt
- [WP-BIO] Wikipedia tiểu sử: https://en.wikipedia.org/wiki/Wally_Schirra ; https://en.wikipedia.org/wiki/Thomas_P._Stafford ; https://en.wikipedia.org/wiki/Frank_Borman ; https://en.wikipedia.org/wiki/Jim_Lovell (ngày sinh, học viện, sứ mệnh sau)
- [WP-HOHNER] Wikipedia „Hohner“: https://en.wikipedia.org/wiki/Hohner
- [ASTRO] Astronomy.com, „The ultimate in social distancing: NASA's Gemini 7 mission“ (trích Borman: „smaller than the front seat of a Volkswagen Bug“): https://www.astronomy.com/space-exploration/the-ultimate-in-social-distancing-nasas-gemini-7-mission/ ; [DREW] Drew Ex Machina, „Gemini 7: Two Weeks in the Front Seat of a Volkswagen“, 26/03/2020: https://drewexmachina.com/2020/03/26/gemini-7-two-weeks-in-the-front-seat-of-a-volkswagen
- [NASA-S65-64040] NASA ảnh S65-64040 (tấm „Beat Army“ chụp từ Gemini 7): https://www.nasa.gov/image-detail/amf-s65-64040/

## Dữ kiện
| Mã | Dữ kiện | Nguồn | Ghi chú / cách dùng |
|---|---|---|---|
| F01 | Tên: sứ mệnh ban đầu là Gemini VI; sau khi mất Agena đổi thành Gemini VI-A (Gemini 6A). Radio vẫn gọi „Gemini VI“ (bản gỡ băng: „Gemini VII, this is Gemini VI“) | [MR-6A] tr. 1-1; [SP4203] ch. 12; [GT06] tr. 116; [WP-6A] | Lời Đức: „Gemini 6“ trong 30 s đầu; „6A“ chỉ khi giải thích đổi tên |
| F02 | Mục tiêu ban đầu của Gemini VI: hội ngộ và ghép nối với tầng mục tiêu Agena (GATV 5002) | [SP4203] tr. 266-267; [SP4002] 25/10/1965; [WP-6A] | |
| F03 | Ngày phóng gốc: 25/10/1965 | [SP4203] tr. 267; [MR-6A] tr. 1-1; [WP-6A] | |
| F04 | 15 phút trước khi Atlas-Agena cất cánh, Schirra và Stafford đã vào khoang trên bệ 19 | [SP4203] tr. 267; [NASA-S76] (hai người ngồi trong khoang ở bệ 19 khi Atlas-Agena cất cánh) | Mốc „15 phút“ chỉ ở SP-4203 |
| F05 | 10 giờ sáng 25/10/1965 (10:00:04 EST, 15:00:04 UTC), Atlas-Agena cất cánh từ bệ 14 | [SP4203] tr. 267; [SP4002] 25/10; [MR-6A] tr. 4-1 (15:00:04,490 GMT) | Lời: „um 10 Uhr“. Báo cáo sứ mệnh tr. 1-1 in „9:00:04 a.m.e.s.t.“, lệch với GMT của chính nó → theo 15:00 GMT = 10:00 EST |
| F06 | Agena tách khỏi Atlas bình thường; động cơ chính khởi động rồi tắt sau chưa đầy 1 giây; khoảng 375 giây sau phóng (hơn 6 phút) mất mọi tín hiệu. Radar Không quân theo dõi được thứ dường như là khoảng năm mảnh | [MR-6A] tr. 1-1, 5-1, 9-1; [SP4002] 25/10; [SP4203] tr. 268-269 (năm mảnh; đại tá Allen „nghĩ là Agena có lẽ đã nổ“) | **Hai cách mô tả**: trang NASA hiện hành, [NASA-S76], [NASM-JB] gọi là „nổ“; báo cáo sứ mệnh [MR-6A]: „không có dấu hiệu nổ lớn của động cơ“, dữ liệu cho thấy vỡ đường ống/đứt dây, tàu „vỡ“. Lời theo báo cáo: „zerbrochen“, „auf dem Radar rund fünf Teile“; không nói „explodiert“ như chắc chắn |
| F07 | NASA hủy đếm ngược Gemini VI lúc 10:54 EST, khoảng 54 phút sau phóng Agena, khi trạm Carnarvon (Úc) không bắt được mục tiêu; người phát ngôn Paul Haney thuật lại báo cáo của Carnarvon: „No joy – No joy“ | [SP4002] 25/10 (10:54); [MR-6A] tr. 1-1, 9-1 (khoảng 54 phút); [SP4203] tr. 268 („after 50 minutes“, lời Haney) | Nguồn lệch 50/54 phút → lời: „knapp eine Stunde später“. „No joy“ chỉ có ở SP-4203 (gắn Haney/Carnarvon) |
| F08 | Ý tưởng dùng Gemini 7 làm mục tiêu đến từ hai lãnh đạo McDonnell Walter Burke và John Yardley, ngay ngày 25/10 | [SP4203] tr. 269-272; [SP4002] 28/10 („spurred by suggestions from Walter F. Burke and John F. Yardley of McDonnell“); [NASA-DUAL] | |
| F09 | Thứ Năm 28/10/1965, Nhà Trắng công bố kế hoạch Gemini VII/VI-A; thư ký báo chí Bill Moyers (William D. Moyers) trả lời báo chí. Nơi họp báo: „Texas White House“ ([SP4203]); biên bản „News Conference #176-A at the White House (Austin, Texas)“ ([SP4002]) | [SP4203] tr. 273-274; [SP4002] 28/10 | Người công bố là **Moyers**, không phải Johnson. Lời: „Am 28. Oktober gibt das Weiße Haus in Texas den Plan bekannt“; không nói „auf Johnsons Ranch“ |
| F10 | Biệt danh nhiệm vụ kép: „Spirit of '76“ (7 và 6) | [SP4203] tên chương 12; [NASA-S76]; [WP-6A] | |
| F11 | Gemini 7 cất cánh 4/12/1965, 14:30:03 EST (19:30:03,702 UTC) từ bệ 19, Cape Kennedy; Frank Borman chỉ huy, Jim Lovell phi công | [NASA-7]; [SP4203] phụ lục (2:30:03.702 p.m. e.s.t.); [WP-7] | Giờ đã bỏ phần lẻ giây; lời chỉ cần „am Nachmittag des 4. Dezember“ hoặc „14:30 Uhr“ |
| F12 | Trưởng bệ McDonnell Guenter Wendt khi xem lịch „S/C #6 Pad Schedule“ (9 ngày dồn dập sau phóng Gemini 7) phản ứng đầu tiên: „Oh, man, you are crazy!“ | [SP4203] tr. 275 (cũng chép ở [AX-6]) | Một nguồn cho lời trích; gắn tên Wendt, ghi „so erinnert sich…“ không cần |
| F13 | Gemini 7 thử bộ đồ áp suất nhẹ G5C (mũ trùm khóa kéo thay mũ cứng). Khoảng giờ thứ 45, Lovell được cởi đồ trước; sau tranh luận, ban lãnh đạo cho cả hai cởi đồ (Bộ chỉ huy NASA cho phép ngày 12/12) | [SP4203] tr. 281-282; [SP4002] 4/12 (45 giờ); [NASA-7]; [NASA-S76] | Không dùng số cân nặng bộ đồ (raw, chưa đối chiếu) |
| F14 | Lời ví: Borman nói khoang tàu nhỏ hơn ghế trước của một chiếc Volkswagen „Bug“ (Käfer): „It was smaller than the front seat of a Volkswagen Bug.“ | [ASTRO]; [DREW] (tiêu đề bài); [NASA-S76] (khoang „thường được tả“ rộng bằng ghế trước VW Beetle, không gắn tên) | Chỉ là **lời ví của Borman**, không phải số đo. Không dùng số thể tích khoang (raw: 55 ft³, chưa nguồn) |
| F15 | Sau khi Gemini 7 rời bệ, bệ 19 hư hại ít; đội Martin dựng tên lửa GLV-6 và lắp tàu lên trong một ngày. GLV-6 dựng lại ngày 5/12 | [SP4203] tr. 282; [GLVDEV]; [SP4002] 4/12 („within 24 hours“); [NASA-S76] | |
| F16 | Kế hoạch phóng Gemini 6A ngày thứ 9 sau Gemini 7 (13/12); ngày 9/12 quyết phóng sớm một ngày → 12/12 (8 ngày sau 4/12) | [SP4203] tr. 283; [SP4002] 4/12 („initially scheduled for December 13, was rescheduled for December 12“); [SP121] (phóng „ngày thứ 8 hoặc 9“) | |
| F17 | Titan II của Gemini 6A mang 136 tấn (150 tấn Mỹ) chất đẩy (nhiên liệu cộng chất oxy hóa, „propellants“) trong vỏ kim loại mỏng | [SP4203] tr. 283 | 136 t là **tổng chất đẩy**. Lời: „136 Tonnen Treibstoff“ hiểu theo nghĩa rộng; nếu cần chính xác: „136 Tonnen Treibstoff und Oxidator“. Thẻ tàu „Titan II · 136 t Treibstoff“ được |
| F18 | Chủ nhật 12/12/1965, đúng 9:54 sáng EST, động cơ Titan II đánh lửa | [SP4203] tr. 283; [SP4002] 12/12; [WP-6A] | |
| F19 | **Ở giây 1,2 sau đánh lửa**, một phích cắm điện ở đuôi (tail plug, „electrical umbilical connector“) tuột khỏi đáy tên lửa, kích hoạt bộ lập trình trên tàu: đồng hồ trong buồng lái bắt đầu chạy, dù đáng lẽ chỉ chạy khi tên lửa đã cất cánh | [SP4203] tr. 283 („At 1.2 seconds, an electrical tail plug dropped…“); [SP4002] 12/12 („electrical umbilical connector separated prematurely“); [NASA-S76]; [NASA-DUAL] | **1,2 s là mốc phích cắm rơi** (SP-4203). bài NASA 2020 lại viết động cơ „shut off after just 1.2 seconds“ → lời không gắn 1,2 s với lúc tắt máy. „1,24 s“: xem KHÔNG DÙNG |
| F20 | Hệ thống tự động tắt động cơ ngay sau đó: [SP4002] „Master Operations Control Set“ tắt tên lửa „khoảng một giây sau đánh lửa“; [SP4203]: hệ thống phát hiện hỏng hóc (malfunction detection system) nhận ra sai và dừng động cơ | [SP4002] 12/12; [NASA-6] („one second after engine ignition“); [SP4203] tr. 283; [NASA-DUAL] và [WP-6A] („1.5 seconds“) | **Nguồn lệch về số giây** (khoảng 1 s / 1,2 s / 1,5 s; không rõ đo lệnh tắt hay lúc lực đẩy mất hẳn). Lời: „nach rund einer Sekunde“ hoặc „Sekundenbruchteile später verstummen die Triebwerke“. Không dùng „1,5“, không viết „nach 1,2 Sekunden schalten die Triebwerke ab“ |
| F21 | Kenneth Hecht, trưởng văn phòng thoát hiểm-hạ cánh-thu hồi Gemini, ngạc nhiên vì tổ bay không phóng ghế, „như lẽ ra phải làm nếu tuân thủ nghiêm luật mặt đất“; nếu tên lửa đã nhấc lên dù vài centimet, tắt máy sẽ làm nó rơi lại bệ, không lối thoát. Cả Schirra lẫn Stafford không cảm thấy chuyển động. Hội nghị NASA 1966: tổ bay „chẩn đoán đúng là không cần thoát hiểm“ | [SP4203] tr. 283; [SP121] (bài huấn luyện tổ bay); [OH-STAF] tr. 12-5 | |
| F22 | Lời Schirra lúc đó, giọng không chút cảm xúc: „Fuel pressure is lowering.“ | [SP4203] tr. 283 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F23 | Theo Stafford: người duy nhất được hô "liftoff" là một phi hành gia nhìn đáy tên lửa trên màn hình; hôm đó là Al Bean, và ông không hô. Al Bean là CAPCOM ở Cape hôm đó | [OH-STAF] tr. 12-5; [NASA-DUAL] (Bean làm CAPCOM ngày 12/12); [WP-6A] (Cape CAPCOM) | Chi tiết „không hô“ là lời kể của Stafford (1997): viết „Stafford erinnert sich…“ |
| F24 | Stafford 1997: „we could tell in the seat of our pants we hadn't lifted off at all, but also we had a dead man's curve of at least a second“ – tức **cả chuỗi** (kéo vòng chữ D, phản xạ, chuỗi pháo hoa ghế phóng) mất ít nhất khoảng 1 giây; phản xạ riêng của ông đo được khoảng 0,38 giây | [OH-STAF] tr. 12-6 | Câu "seat of our pants" là của **Stafford**, không phải Schirra. Không viết „1 giây phản xạ cộng thêm thời gian ghế“ |
| F25 | Vì đồng hồ cất cánh đã chạy, theo luật (mission rules / ground rules) chỉ huy Schirra lẽ ra phải kéo ngay vòng chữ D để kích hoạt ghế phóng; Schirra là người sẽ kéo vòng | [NASA-DUAL] („Mission rules dictated that he should immediately pull a D-shaped ring“); [SP4203] tr. 283 (Hecht: „as they should have if ground rules had been strictly followed“; „Schirra… would have been the one to pull the "D-ring"“); [WP-6A] | Văn bản luật gốc ngày 12/12 chưa tra được → lời: „Nach den Regeln hätte Schirra…“, không trích „luật ghi rằng…“. **Không nói vị trí vòng** (nguồn lệch: „giữa hai đầu gối“ [WP-6A] / „trên bảng điều khiển giữa“ [NASA-DUAL]); không nói tay ông "đặt trên vòng" |
| F26 | Phóng ghế từ bệ cần gia tốc hơn 20 g để ném ghế đủ xa khỏi tên lửa; ngay cả phi hành gia đã chuẩn bị tinh thần cũng có thể bị thương nặng; Stafford nghĩ tốt nhất ông cũng đau lưng hàng tháng | [SP4203] tr. 285; [NASA-DUAL] („blasting the astronauts safely away“); [WP-6A] | Lời: „mehr als das Zwanzigfache der Erdbeschleunigung“. Khoảng cách „800 ft / 240 m“: xem KHÔNG DÙNG |
| F27 | Schirra: „If that booster was about to blow … if we really had a liftoff and settled back on the pad, there was no choice. It's … death or the ejection seat.“ | [SP4203] tr. 285 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F28 | Stafford 1997: „So it turns out what we would have seen, had we had to do that, would have been two Roman candles going out, because we were 15 or 16 psi, pure oxygen, soaking in that for an hour and a half… NASA never tested it under the conditions… They did have some tests at China Lake… but what they did is fill it full of nitrogen.“ | [OH-STAF] tr. 12-6 (bản gỡ băng NASA); [WP-6A] (trích lại) | Nguyên văn theo **phỏng vấn 1997** (không phải hồi ký 2002); dùng „15 oder 16 psi“. Luôn gắn tên Stafford. Apollo 1 chỉ nhắc 1 câu, không hình cháy |
| F29 | Nếu phóng ghế, khoang tàu sẽ hỏng („would have ruined the spacecraft“) và tính mạng phi hành gia bị đe dọa | [NASM-JB]; [WP-6A] („ruin the spacecraft and delay the mission for months“, câu không dẫn nguồn riêng) | **Hạ câu chữ**: khoang hỏng có 2 nguồn; „hoãn hàng tháng“ chỉ có Wikipedia không dẫn nguồn → không nói „Monate“. Lời: „das Raumschiff wäre unbrauchbar gewesen“; không nói „zerstört“ |
| F30 | Sau vụ tắt máy, Seamans nói với Webb: Gemini 7 còn 6 ngày trên quỹ đạo, hy vọng đủ để tìm lỗi và phóng Gemini 6A | [SP4203] tr. 284; phép tính từ F60 (12/12 → 18/12) | Ghép F29 + F30 + F60 = lý do tiêu đề: khoang hỏng → không còn tàu 6 nào lên kịp trước khi Gemini 7 hạ cánh 18/12. Đây là **suy luận** từ các dữ kiện; lời kể dùng giả định „hätte… wohl“ |
| F31 | Khi khói tan, tháp dựng được nâng lên lại (thủ tục khẩn cấp làm chậm tới 11:28 EST); Guenter Wendt và đội McDonnell quay về phòng trắng, kiểm áp suất khoang, chờ tổ bay khóa an toàn pháo ghế phóng, rồi Wendt mở cửa và đỡ hai người ra; tổ bay ra khỏi khoang lúc 11:33 EST | [SP4203] tr. 283-284; [SP4002] 12/12 (11:28, 11:33) | Giờ đóng cửa khoang sáng 12/12 **không có nguồn** → không nói „zwei Stunden später“. Lời được: „Erst um 11:33 Uhr, gut anderthalb Stunden nach dem Abschalten, steigen die beiden aus“ |
| F32 | Tổng thống Johnson "rất phiền lòng" vì thất bại (qua cuộc gọi của Webb) | [SP4203] tr. 284 | Một nguồn; tùy chọn |
| F33 | Lúc đầu mọi người (kể cả báo chí) tin chỉ là phích cắm tuột; Merritt Preston họp báo; dự kiến phóng lại sau 4 ngày | [SP4203] tr. 284 | Một nguồn; kết thúc giả #1 |
| F34 | Đường đo lực đẩy cho thấy lực đẩy một động cơ đã sụt **trước** khi lệnh tắt được phát. Stafford: buồng đốt cả hai tăng áp, rồi một cái tụt | [SP4203] tr. 284; [SP4002] 12/12 („decaying thrust in one first stage engine subassembly before shutdown had been commanded“); [OH-STAF] tr. 12-7; [WP-6A] | |
| F35 | Từ 7 giờ tối 12/12, kỹ sư Aerojet ở Cape tháo động cơ từng món suốt đêm, không thấy gì | [SP4203] tr. 284; [WP-6A] | |
| F36 | Khoảng 9 giờ sáng 13/12, khi Charles Mathews ghé, một kỹ sư chạy vào báo đã tìm ra: một **nắp chắn bụi bằng nhựa** bỏ quên ở cổng nạp chất oxy hóa của máy sinh khí (gas generator) thuộc cụm động cơ bị sụt lực đẩy | [SP4203] tr. 284-285 (mốc 9 giờ, Mathews); [SP4002] 12/12 („protective dust cap… in the gas generator oxidizer injector inlet port“); [WP-6A] (động cơ số 2) | Vị trí nắp theo [SP4002]/[SP4203]; Stafford 1997 nhớ là "đường nhiên liệu" → không theo. Không nói "rạng sáng" (nguồn: 9 giờ sáng). Không nói giá "2 xu" (không nguồn) |
| F37 | Nhiều tháng trước, ở nhà máy Martin tại **Baltimore**, máy sinh khí được tháo ra làm sạch; khi tháo van một chiều ở cổng oxy hóa, thợ đậy nắp nhựa để chắn bụi, rồi quên khi lắp lại. Van nằm trên đỉnh động cơ, ngay dưới thùng nhiên liệu, không nhìn thấy được; mọi việc phải làm bằng gương soi và bằng tay | [SP4203] tr. 285; [NASA-S76] (Titan II lắp ráp ở Baltimore) | Chi tiết gương soi chỉ ở SP-4203. Chi tiết hình mạnh cho minh họa |
| F38 | Một cụm động cơ tầng 1 tăng lực đẩy bình thường; cụm kia (động cơ số 2, nơi có nắp nhựa) bị sụt lực đẩy và không lên được mức bay | [SP4002] 12/12; [SP4203] tr. 284; [OH-STAF] tr. 12-7; [WP-6A] (dẫn báo cáo Martin) | **Hạ câu chữ**: „gần 100% lực đẩy“ là diễn giải của Wikipedia, không có số đo trong nguồn đọc được → không nói phần trăm. Lời: „Ein Triebwerk baut normal Schub auf, das andere nicht“ |
| F39 | Nắp nhựa sẽ khiến hệ thống tắt máy chậm hơn chừng 1 giây so với lần tắt thực tế do phích cắm ([SP4002]: „would have caused shutdown about 1 second later“), tức khoảng giây 2,2 ([WP-6A] dẫn báo cáo Martin: T+2,2 s). Theo [WP-6A], tên lửa chỉ được nhả bệ ở T+3,2 s → kể cả không có phích cắm, tên lửa vẫn chưa rời bệ. Hội nghị NASA 1966: khả năng tắt tự động „đã ngăn cất cánh“ ở Gemini VI-A | [SP4002] 12/12; [SP121] („the automatic-shutdown capability was used successfully to prevent lift-off“); [WP-6A] (2,2 s; 3,2 s) | Mốc nhả bệ **3,2 s chỉ có ở Wikipedia** (báo cáo Martin gốc chỉ có bản sao Scribd, không mở được) → lời không đọc „3,2 Sekunden“ như số chắc; dùng „noch bevor die Rakete freigegeben worden wäre – so die spätere Auswertung“. raw.md 3,3-3,4 s: không dùng. **Không nói** nắp nhựa sẽ làm tên lửa rơi sập (trái nguồn) |
| F40 | Stafford 1997: „We launched and we had double failure that morning… it turns out they just kind of rattled and fell out, and that really saved our lives“ | [OH-STAF] tr. 12-7 | **Quan điểm hồi tưởng** của Stafford; lệch với F39 ([SP4002], [SP121]). „We launched“ là cách nói của ông, tên lửa không rời bệ. Lời: gắn tên Stafford, kể cạnh F39, trình tự kỹ thuật theo F39 |
| F41 | Hồ sơ cho thấy phích cắm đã lắp đúng; thử nghiệm cho thấy một số phích cắm lỏng hơn, tuột dễ hơn. Loại khó rút hơn, thêm dây an toàn, thành chuẩn cho Gemini | [SP4203] tr. 284; [WP-6A] | |
| F42 | Máy sinh khí được làm sạch và lắp lại ngày 13/12, không hư hại; kế hoạch chuẩn bị lại 96 giờ được rút còn 72 giờ → phóng 15/12. Thực tế từ lúc tắt máy (12/12, 9:54) tới lúc cất cánh (15/12, 8:37) khoảng 70 giờ 43 phút | [SP4203] tr. 285; [SP4002] 12/12, 15/12 (giờ) | 96 và 72 giờ là **mốc kế hoạch**. Lời: „in knapp drei Tagen“ |
| F43 | 15/12/1965, 8:37 sáng EST (8:37:26), Gemini 6A cất cánh; Schirra: „for the third time, go“ | [SP4203] tr. 286; [SP4002] 15/12; [NASA-6] (8:37:26); [GT06] tr. 1 (lift-off 13:37:26 GMT) | Lời trích chỉ ở SP-4203. Lần thứ ba = 25/10, 12/12, 15/12 |
| F44 | Vào quỹ đạo 161 × 259 km; lúc vào quỹ đạo chậm sau Gemini 7 khoảng 1.992 km ([SP4203]) / khoảng 1.900 km ([NASA-6]); quỹ đạo thấp hơn nên bay nhanh hơn, đuổi dần | [SP4203] tr. 286; [NASA-6]; [WP-6A] | Hai trị số chính thức → lời: „rund 2.000 Kilometer“ (mốc: lúc vào quỹ đạo, không phải lúc rời bệ) |
| F45 | Sau khoảng 3 giờ, radar bắt được Gemini 7: lần khóa đầu ở 246 dặm (~396 km) ([SP4002], [NASA-6]); khóa ổn định ở 434 km ([SP4203]) / 270 dặm (~435 km) ([NASA-S76], [NASA-DUAL]). Mốc 3 giờ 15 phút: [SP4203] là lúc CAPCOM báo sắp bắt được tín hiệu; [NASA-DUAL] là lúc radar tiếp xúc lần đầu | [SP4002] 15/12; [NASA-6]; [SP4203] tr. 286-287; [NASA-S76]; [NASA-DUAL] | Các trị số 396-435 km → lời: „nach gut drei Stunden erfasst das Radar Gemini 7 – aus rund 400 Kilometern“. Không nói „434“ hay „3:15“ như mốc chắc |
| F46 | Khoảng 5 giờ 4-5 phút sau phóng: Schirra báo thấy một điểm sáng phía trước, „có thể là một ngôi sao, có thể là VII“; Stafford: „It's either Sirius or VII.“ Đó là Gemini 7, phản chiếu nắng từ khoảng 100 km ([SP4203]) | [GT06] tr. 53 (C6 05:04:50 „I have a lighted target at about 12 o'clock. It may be a star and it may be VII“; P6 05:05:11 „It's either Sirius or VII“); [SP4203] tr. 287 (Schirra: „My gosh, there is a real bright star out there. That must be Sirius.“); [NASA-S76] | **Hai bản lời**: câu „My gosh… That must be Sirius“ có ở [SP4203] và [NASA-S76] nhưng **không có** trong bản gỡ băng [GT06]. Tiếng gốc (O-Ton) phải theo GT06 (người nói C6/P6 như trên). Lời kể: „Schirra sieht einen hellen Punkt – ein Stern? Stafford tippt auf Sirius. Es ist Gemini 7.“ |
| F47 | Hai tàu dừng cách nhau 120 ft (~37 m), không còn chuyển động tương đối: hội ngộ có người lái đầu tiên; khoảng 2:33 chiều EST, 15/12/1965 (19:33 UTC) (P6 lúc GET 05:56:51: „We have 120 feet steady“). Phòng điều khiển vẫy cờ nhỏ, Kraft và Gilruth châm xì gà | [GT06] tr. 76; [SP121-RDV] („at a distance of 120 feet“); [SP4002] 15/12 („about 120 feet“); [SP4203] tr. 287 („approximately 120 feet [40 meters]“); [NASA-6] (2:33 EST); [NASA-S76] (130 ft; xì gà) | Trang NASA hiện hành ghi „110 meters“ (lệch hẳn mọi nguồn khác, có lẽ lỗi đổi đơn vị) → không dùng. Lời: „knapp 40 Meter“ hoặc „rund 37 Meter“ |
| F48 | Schirra: „I don't think rendezvous is over until you are stopped—completely stopped—with no relative motion between the two vehicles, at a range of approximately 120 feet. That's rendezvous!“ | [SP4203] tr. 288 | Một nguồn; lời trích dùng được, gắn tên Schirra |
| F49 | Vostok 3 bay cách Vostok 4 khoảng 5 km (12/8/1962), nhưng ở hai mặt phẳng quỹ đạo khác nhau và không thể cơ động để dừng lại | [SP4203] tr. 287; [NASA-DUAL] („no closer than several miles“); [WP-6A] | |
| F50 | Bay giữ vị trí (stationkeeping) hơn ba vòng quanh Trái Đất, hai tàu giữ cự ly từ 1 ft (0,30 m) đến khoảng 300 ft (90 m); có lúc mũi đối mũi; có lúc 20 phút không ai chạm cần lái. Thời lượng: 5 giờ 19 phút qua ba vòng rưỡi ([NASA-6], [NASA-7]) | [SP4203] tr. 288; [SP4002] 15/12 („three and a half orbits at distances from 1 to 300 feet“); [NASA-6]; [NASA-7]; [NASM-JB] (sát tới 0,3 m; „khoảng năm giờ“) | Thời lượng lệch ([WP-6A] 270 phút; [NASA-DUAL] „five and a half hours“) → lời: „gut fünf Stunden“, „mehr als drei Erdumrundungen“. Khoảng cách gần nhất: „rund 30 Zentimeter“ / „einen Fuß“ |
| F51 | Bản gỡ băng: Borman (C7, GET 05:57:01): „You got a lot of stuff all around the back end of you.“ Hai phút sau Schirra (C6) thấy dây treo ở Gemini 7, ước dài 10-15 ft; Borman: „That's exactly where you have one, too.“; Schirra: dây „about 8 or 9 feet long and double wire“. [SP4203] tóm: dây, dải dài 3-5 m bay phất phơ sau cả hai tàu | [GT06] tr. 76-78; [SP4203] tr. 288 | **Hai bản**: SP-4203 rút gọn thành „So do you.“ của Schirra (không có trong GT06) → trích nguyên văn theo GT06. Lời: „Hinter beiden Kapseln flattern meterlange Drähte“ |
| F52 | Tấm „Beat Army“ hiện ở cửa sổ Gemini 6A, gửi Borman, người duy nhất xuất thân Học viện Lục quân West Point; Schirra, Stafford, Lovell từ Học viện Hải quân. Trận Army-Navy 27/11/1965 hòa 7-7. Ảnh NASA S65-64040 chụp từ Gemini 7 | [NASA-S65-64040]; [NASA-DUAL] (thông điệp của tổ bay Schirra và Stafford; học viện; tỉ số 7-7); [WP-BIO] (học viện) | **Ai cầm tấm bìa: nguồn lệch** → lời: „im Fenster von Gemini 6 erscheint ein Schild“ / „die Crew von Gemini 6 hält ein Schild ans Fenster“; không nêu tên người cầm. Không nói tấm bìa đang ở bảo tàng nào |
| F53 | Sáng 16/12 (GET 23:57:30 ≈ 8:35 EST), từ Gemini 6: „Gemini VII, this is Gemini VI. We have an object, looks like a satellite going from north to south, probably in a polar orbit… Looks like he might be going to reenter soon. Stand by one… You just might let me try to pick up that thing.“ Ngay sau đó (23:58:03) vang „Jingle Bells“ | [GT06] tr. 116; [SP4203] tr. 289; [NASM-JB]; [NASA-S76]; [NASA-DUAL] | **Người nói: nguồn lệch** – [GT06] ghi C6 (Schirra); [SP4203], [NASM-JB] ghi Stafford; [NASA-DUAL] ghi Schirra; [NASA-S76] chỉ ghi „Gemini VI“. Lời: „meldet Gemini 6“, **không gắn tên** người nói, không thẻ tên trên tiếng gốc. Nguyên văn theo [GT06] („probably in a polar orbit“) |
| F54 | Stafford lắc chuông nhỏ. Frances Slaughter (văn phòng tổ bay ở Cape) từng buộc chuông vào giày ông trong một buổi tập mô phỏng để đùa; ông mang chúng lên làm phần nhịp | [SP4203] tr. 289 (chú thích); [NASM-JB] („small sleigh bells“, Stafford lắc chuông); [NASA-DUAL] | Số chuông lệch (5 / 6 theo hai bản Smithsonian, không mở được) → chỉ nói „kleine Glöckchen“. Không dùng chuyện "mua ở cửa hàng tạp hóa" (raw, trái nguồn) |
| F55 | Kèn: Michael Kapp (nhà sản xuất đĩa) tặng Schirra một kèn harmonica nhỏ 4 lỗ ngày 8/12/1965. Đó là kèn Hohner „Little Lady“ 8 nốt; Schirra thổi | [SP4203] tr. 289 (chú thích); [NASM-JB]; [NASA-S76]; [WP-6A] | Không dùng "3,5 cm" (chưa nguồn chắc); NASM: „tiny harmonica“ |
| F56 | Hohner: hãng nhạc cụ Đức, Matthias Hohner thành lập năm 1857 ở Trossingen (nay thuộc bang Baden-Württemberg). Smithsonian gọi đây là „first musical interlude from space“; [NASA-S76]: kèn và chuông là „the first musical instruments played in outer space“. Hai người tặng kèn và chuông cho NASM năm 1967. Stafford (2005): „Wally came up with the idea… we practiced two or three times before we took off, but of course we didn't tell the guys on the ground.“ | [WP-HOHNER]; [NASM-JB]; [NASA-S76]; [WP-6A] | Nơi **sản xuất chiếc kèn này** chưa có nguồn → lời: „eine Mundharmonika der Firma Hohner aus Trossingen“ (nói về hãng), không nói „in Trossingen gebaut“. Lời: „gilt als das erste Musikinstrument, das im All gespielt wurde“ (không nói "Guinness") |
| F57 | Gemini 6A hạ cánh 16/12/1965, 10:28:50 EST (15:28:50 UTC), Tây Đại Tây Dương, sau 16 vòng. Thời gian bay 25 giờ 51 phút 24 giây (khớp phép trừ giờ phóng/hạ cánh). Cả tổ bay ở lại trong khoang khi khoang được cẩu lên tàu sân bay | [NASA-6]; [SP4203] phụ lục tr. PDF 547 (25 h 51 min 24 s); [SP4002] 16/12; [WP-6A] | [SP4203] chương 12 tr. 291 in „25 hours, 15 minutes, 58 seconds“ (lệch với phụ lục của chính sách; [NASA-S76] chép lại „25 hours and 16 minutes“) → theo 25:51:24. Lời: „gut 25 Stunden“ / „etwas mehr als einen Tag“. Độ lệch điểm đích lệch giữa các nguồn (7-8 dặm, 12,9 km, 13 km, 18 km) → không nói số |
| F58 | Lần thu hồi tàu vũ trụ có người lái đầu tiên được truyền hình trực tiếp qua vệ tinh, từ tàu sân bay USS Wasp (trạm mặt đất vệ tinh di động trên boong). [SP4203]: Schirra chọn ở lại trong khoang khi khoang được cẩu lên boong; [SP4002]: „the crew remained in the spacecraft“ | [SP4203] tr. 291; [NASA-DUAL] (trạm vệ tinh di động trên boong Wasp, truyền hình trực tiếp); [SP4002] 16/12 | Tên vệ tinh Early Bird / Intelsat I chỉ ở [WP-6A], [AX-6] → lời chỉ nói „per Satellit“. Lời về khoang: „die Crew bleibt in der Kapsel“ (cả hai), không nói chỉ Schirra. Không nói châu Âu/Đức xem trực tiếp (không nguồn) |
| F59 | Gemini 7 sau khi Gemini 6A hạ cánh (16/12, 10:28:50 EST) còn bay thêm **46 giờ 36 phút** (gần 2 ngày) tới lúc hạ cánh 18/12, 9:05:04 EST. Cuối chuyến hai động cơ điều chỉnh tư thế (số 3 và 4) chỉ phun nhiên liệu chưa cháy; pin nhiên liệu tới cuối ngày thứ 12 chỉ cho một phần công suất; hai khối pin được ngắt, bốn khối còn lại đủ điện tới lúc trở về. Borman đọc „Roughing It“ (Mark Twain), Lovell đọc „Drums along the Mohawk“ (Walter D. Edmonds) | Phép trừ F57 → F60; [NASA-7] („reentered two days later“); [NASA-DUAL] („remained in space two days after Gemini VI's return“); [SP4002] 4/12 (pin nhiên liệu, động cơ sau 283 giờ); [SP4203] tr. 291-292 (sách; động cơ 3 và 4; pin) | **Đã sửa lỗi nặng lượt 1** („còn gần 3 ngày“ sai phép tính). [SP4203] tr. 291 và [NASA-S76] ghi „almost three days“ / „three more days“, chỉ hợp nếu tính từ lúc hai tàu tách nhau tối 15/12 → **không dùng**. Lời: „Für Gemini 7 bleiben noch knapp zwei Tage“. Không nói "pin dự phòng" (nguồn: bốn khối pin nhiên liệu còn lại) |
| F60 | Gemini 7 hạ cánh 18/12/1965, 9:05:04 EST (14:05:04 UTC), Tây Đại Tây Dương, tàu thu hồi USS Wasp; 206 vòng; 330 giờ 35 phút 1 giây (13 ngày 18 giờ 35 phút) | [NASA-7]; [SP4203] phụ lục; [SP4002] 4/12; [WP-7] | |
| F61 | Gemini 7 giữ kỷ lục chuyến bay có người lái dài nhất tới Soyuz 9 (6/1970), và là chuyến dài nhất của Mỹ tới các chuyến Skylab (1973) | [NASA-DUAL]; [NASA-S76] („a mark that stood for more than 4 years“); [WP-7] | |
| F62 | Tháng 12/1968, Borman và Lovell bay cùng nhau lần nữa trên Apollo 8 (cùng William Anders), bay quanh Mặt Trăng | [NASA-DUAL]; [NASA-7] (Lovell); [WP-BIO] | Nối E001 (Apollo 8) được, một câu |
| F63 | Schirra chỉ huy Apollo 7 (10/1968), chuyến Apollo có người lái đầu tiên; là phi hành gia duy nhất bay cả Mercury, Gemini và Apollo. Sau vụ Apollo 1, ông đòi bằng được Wendt làm trưởng bệ cho chuyến Apollo của mình, thuyết phục Slayton và North American thuê Wendt | [NASA-DUAL] (Apollo 7, duy nhất cả ba chương trình); [WP-BIO] Schirra; [WP-WENDT] | Chuyện đòi thuê Wendt chỉ ở Wikipedia (hai trang) → lời dạng nhẹ: „Schirra setzte durch, dass Wendt wieder sein Pad Leader wurde“ được; không thêm chi tiết |
| F64 | Stafford bay tiếp Gemini 9A (1966), chỉ huy Apollo 10 (1969), chuyến tập dượt hạ cánh Mặt Trăng, chuyến có người lái thứ hai bay quanh Mặt Trăng | [NASA-DUAL]; [WP-BIO] Stafford | |
| F65 | Guenter (Günter) Wendt: sinh 28/08/1923 ở Berlin, mất 03/05/2010; sang Mỹ năm 1949; kỹ sư McDonnell, phụ trách đội đóng khoang ở bệ cho toàn bộ Mercury và Gemini; thời Thế chiến II là kỹ sư bay trên máy bay tiêm kích đêm của Luftwaffe | [WP-WENDT]; [SP4203] (vai trò pad leader, tr. 275, 283-284) | Tuổi tháng 12/1965: **42** (sinh nhật 28/8 đã qua). Quá khứ Luftwaffe: **không nhắc** trong tập (luật cứng 6); nếu nhắc phải kèm phê phán |
| F66 | Tuổi tháng 12/1965 (từ ngày sinh): Wally Schirra sinh 12/03/1923 → **42**; Thomas Stafford sinh 17/09/1930 → **35**; Frank Borman sinh 14/03/1928 → **37**; Jim Lovell sinh 25/03/1928 → **37** | [WP-BIO] | Thẻ nhân vật |
| F67 | Schirra từng bay Mercury-Atlas 8 „Sigma 7“ (6 vòng, 3/10/1962); Gemini 6A là chuyến bay vũ trụ đầu tiên của Stafford | [NASA-DUAL]; [NASA-S76] („space rookie Thomas P. Stafford“); [WP-BIO]; [SP4203] | |
| F68 | Schirra (1998) về khả năng điều khiển khi bay quanh Gemini 7: „There is no turbulence in space so there were no bumps in the road… I was amazed at my ability to maneuver. I did a fly-around inspection of Gemini 7, literally flying rings around it, and I could move to within inches of it in perfect confidence.“ | [AGLE98] (bài gốc, đã đọc bản lưu); [WP-6A] (trích lại) | Lời hồi tưởng 1998, gắn tên Schirra; tùy chọn |
| F69 | Sau khi gặp nhau, Stafford (P6, GET 06:03:39): „There just seem to be a little traffic up here, that's all.“ Trạm mặt đất Hawaii (CC, 06:03:43): „Call a policeman.“ | [GT06] tr. 79 | Một nguồn (bản gỡ băng chính thức). Người đáp là CAPCOM **trạm Hawaii**, không phải Elliot See ở Houston. Tùy chọn |
| F70 | Ngay sau „Jingle Bells“, CAPCOM ở Houston (CC, GET 23:58:36): „You're too much, …“ (chữ cuối không đọc được trong bản gỡ băng). CAPCOM Houston lúc đó là Elliot See | [GT06] tr. 116; [NASA-S76] (Elliot See là CAPCOM trong đoạn này) | Trích đúng „You're too much“, không thêm „Six“. Tùy chọn |

## Mâu thuẫn nguồn đã chốt (tóm tắt cho kịch bản)
1. **1,2 s / ~1 s / 1,5 s / 2,2 s / 3,2 s**: 1,2 s = phích cắm rơi, đồng hồ chạy ([SP4203], F19). Tắt máy: „khoảng một giây sau đánh lửa“ ([SP4002], [NASA-6]); 1,5 s chỉ ở [NASA-DUAL]/[WP-6A] → lời „nach rund einer Sekunde“ / „Sekundenbruchteile später“ (F20). Nắp nhựa sẽ gây tắt máy chậm hơn chừng 1 s ≈ 2,2 s ([SP4002], [WP-6A]); nhả bệ 3,2 s chỉ ở [WP-6A] → lời không đọc số 3,2 (F39). raw.md 3,3-3,4 s và „1,24 s“: bỏ.
2. **Thứ tự nhân quả lỗi kép**: (a) lực đẩy động cơ số 2 đã sụt vì nắp nhựa, trước khi có lệnh tắt (F34, F38); (b) phích cắm rơi ở 1,2 s → đồng hồ chạy + hệ thống tắt máy (F19-F20); (c) phát hiện nắp nhựa sáng 13/12 (F36); (d) theo NASA, không có phích cắm thì nắp nhựa vẫn làm hệ thống tắt máy chậm chừng 1 s, và việc tắt tự động đã ngăn cất cánh (F39). Phích cắm là thứ **tạo ra tín hiệu cất cánh giả**, tức tạo ra tình huống ghế phóng.
3. **Vì sao kéo D-ring làm mất cuộc gặp đầu tiên**: theo luật phải phóng ghế (F25) → gia tốc trên 20 g, có thể thương nặng (F26, F27) + nguy cơ cháy trong khoang oxy 15-16 psi theo Stafford (F28) → khoang tàu hỏng (F29, không nói „hàng tháng“) → Gemini 7 chỉ còn 6 ngày (F30) và hạ cánh 18/12 (F60). Lời kể dùng thể giả định („hätte… wohl“), không mạnh hơn nguồn.
4. **Khoảng cách**: điểm dừng hội ngộ 120 ft ≈ 37 m (F47; lời „knapp 40 Meter“; không dùng 110 m của trang NASA). Gần nhất 1 ft ≈ 30 cm (F50). Ban đêm 6-18 m ([SP4203]). Không dùng "2 m" của danh mục ảnh (chưa đối chiếu). Radar: „rund 400 Kilometer“ (F45). Lúc vào quỹ đạo: „rund 2.000 Kilometer“ (F44).
5. **Thời gian bay Gemini 6A**: 25 h 51 min 24 s (phụ lục SP-4203, NASA) vs 25 h 15 min 58 s (SP-4203 ch. 12) → „gut 25 Stunden“ (F57).
6. **Gemini 7 còn bao lâu sau khi 6A về**: 46 h 36 min = „knapp zwei Tage“ (F59; [NASA-7], [NASA-DUAL]); „gần 3 ngày“ của [SP4203]/[NASA-S76] chỉ đúng nếu tính từ tối 15/12 → không dùng.
7. **Ai nói „We have an object…“**: GT06 ghi Schirra (C6), SP-4203/NASM ghi Stafford → không gắn tên (F53). Kèn: Schirra; chuông: Stafford (F54, F55: các nguồn khớp).
8. **Câu „Sirius“**: GT06 khác SP-4203 → O-Ton theo GT06, lời kể không đặt câu „My gosh…“ trong ngoặc như nguyên văn băng (F46).

## KHÔNG DÙNG (raw.md có, không đối chiếu được hoặc trái nguồn)
- Câu gán cho Chris Kraft „greatest single piece of airmanship I ever saw…“ (raw nói từ *Flight*, 2001): không tìm thấy nguồn.
- Câu gán cho Schirra „You don't fly by the clock, you fly by the seat of your pants“ và „I had my hands on the sequence, not on the D-ring“: không tìm thấy; câu "seat of our pants" có thật là của **Stafford** (F24).
- Các câu raw.md ghi là trích SP-4203 nhưng **không có** trong SP-4203: „After burning for 1.5 seconds, the engines shut down“, „An electrical umbilical… dropped out 2.2 seconds early, 1.2 seconds after engine ignition“, „Mission rules dictated immediate ejection…“, „six minutes after launch… the target vanished from tracking screens“.
- „1,24 s“: không có trong toàn văn NTRS 19660020347 [GLVDEV]; chỉ thấy qua bản sao Scribd của báo cáo Martin ER 13227-6 (không truy cập được, không phải nguồn chính thức) → không dùng.
- Mốc nhả bệ „3,2 s“ như số chắc (chỉ [WP-6A]); „động cơ số 1 gần 100% lực đẩy“ (diễn giải của [WP-6A]).
- Ghế phóng phải ném phi hành gia „ít nhất 800 ft (~240 m)“: chỉ [WP-6A] (dẫn trang space1.com), không có trong nguồn NASA đã đọc.
- „Sứ mệnh hoãn hàng tháng“ sau khi phóng ghế: chỉ một câu Wikipedia không dẫn nguồn (F29).
- Vị trí vòng chữ D („giữa hai đầu gối“ / „trên bảng điều khiển giữa“): nguồn lệch (F25).
- Wendt đóng cửa khoang rồi „hai giờ sau“ mở lại: không có giờ đóng cửa trong nguồn (F31).
- Nắp nhựa sẽ làm tên lửa "hụt hơi rơi sập xuống bệ": trái với nguồn (F39).
- Nắp nhựa "2 xu", "nhỏ bằng đầu ngón tay"; phát hiện "rạng sáng" (nguồn: 9 giờ sáng).
- Lời „So do you.“ như nguyên văn của Schirra: chỉ là bản rút gọn của [SP4203], không có trong [GT06] (F51).
- Câu „My gosh, there is a real bright star out there. That must be Sirius.“ làm tiếng gốc: không có trong bản gỡ băng (F46).
- Tên người nói trong đoạn „We have an object…“: nguồn lệch (F53).
- „Còn gần 3 ngày“ cho Gemini 7 sau khi 6A hạ cánh: sai phép tính (F59).
- Gốc Thụy Sĩ của Schirra (làng Loco, Ticino, công dân danh dự 1976) và câu „It was easier for me to fly to the moon than to get up here“: không nguồn kiểm được. Wikipedia (dẫn Colin Burgess, *Sigma 7*, Springer 2016) ghi ông nội Adam Schirra di cư **từ Bayern**, trong khi danh mục Wikipedia lại ghi "gốc Thụy Sĩ-Ý" → lệch, chưa dùng.
- Đài quan sát Bochum / Heinz Kaminski thu sóng Gemini 6A/7; khán giả Đức xem trực tiếp qua Raisting / Eurovision: không nguồn.
- Kèn dài 3,5 cm, số chuông („5“/„6“: hai bản Smithsonian lệch, không mở được), "Guinness", Stafford "mua chuông ở cửa hàng tạp hóa", tấm BEAT ARMY "ở bảo tàng Học viện Hải quân", tên người cầm tấm BEAT ARMY: không nguồn, trái nguồn hoặc nguồn lệch.
- „You're too much, Six.“ (thêm chữ „Six“): bản gỡ băng không đọc được chữ cuối → chỉ dùng „You're too much“ (F70).
- Thể tích khoang 55 ft³ / 20-27 ft³ mỗi người, bộ G5C nặng 16 lb, "túi đồ lót niêm phong": chưa đối chiếu. (Lovell cởi đồ khoảng giờ thứ 45: đã có nguồn, xem F13.)
- Gemini 6A cách USS Wasp "6,6-7 hải lý"; khoảng cách tới điểm đích lúc hạ cánh (nguồn lệch); Gemini 6A lùi ra qua đêm (16 km [SP4203] / 10 dặm [NASA-S76] / 30 dặm [SP4002] / hơn 30 km [WP-6A] / 50 km [NASA-6]) → không nói số.
- Trang NASA hiện hành ghi điểm dừng hội ngộ „110 meters“: lệch mọi nguồn khác (F47).
- Phim „Proud Conquest: Gemini VII and VI“ (mã NASA HQ-146): bước 2a xác minh trước khi khai `footage.yaml`; không nhắc trong lời.
- Elliot See tử nạn 28/02/1966: đúng sự kiện nhưng ngoài trục chuyện; không đưa vào tập này.

## Thực thể
- Gemini 6 | tàu
- Gemini 6A | tàu
- Gemini 7 | tàu
- Titan II | tàu
- Agena | tàu
- Atlas | tàu
- Vostok 3 | tàu
- Vostok 4 | tàu
- Apollo 7 | tàu
- Apollo 8 | tàu
- Apollo 10 | tàu
- Soyuz 9 | tàu
- USS Wasp | tàu
- Wally Schirra | người
- Tom Stafford | người
- Thomas Stafford | người
- Frank Borman | người
- Jim Lovell | người
- Guenter Wendt | người
- Walter Burke | người
- John Yardley | người
- Al Bean | người
- Kenneth Hecht | người
- Charles Mathews | người
- Michael Kapp | người
- Lyndon B. Johnson | người
- Bill Moyers | người
- Elliot See | người
- Cape Kennedy | nơi
- Startrampe 19 | nơi
- Startrampe 14 | nơi
- Florida | nơi
- Baltimore | nơi
- Berlin | nơi
- Trossingen | nơi
- Baden-Württemberg | nơi
- Texas | nơi
- Houston | nơi
- Hawaii | nơi
- Carnarvon | nơi
- Atlantik | nơi
- China Lake | nơi
- West Point | nơi
- NASA | tổ chức
- McDonnell | tổ chức
- Martin | tổ chức
- Aerojet | tổ chức
- Hohner | tổ chức
- Smithsonian | tổ chức
- US Navy | tổ chức
- Spirit of '76 | sự kiện
- Apollo 1 | sự kiện


## Sổ tay đạo diễn (craft-playbook H)
## H. Sổ tay đạo diễn (phụ lục, luồng v5 từ E006)
Tầng sổ tay: không thêm luật, không nới hay siết luật nào. Mỗi dòng trỏ tới luật/mục đã có; gặp chỗ lệch thì luật thắng. Opus 5.5 (High) viết 2026-12-07 từ phiếu chấm chương lượt 1 của E002-E005; Neon Medium đối chiếu luật kênh (ĐẠT 95); MrBeast duyệt 2026-12-07. Cập nhật mỗi 5 tập. `pack.py` đưa mục này vào phiên viết kịch bản và kế hoạch cảnh (`research/model-roles-v5.md` 4.3).

### H.1 Đọc gì trước khi chọn
- Một phiên một chương: kịch bản chương kèm mốc giọng, ý đồ hình của chương (`y_do.md`), tờ ứng viên (`qa/candidates/<chương>/`), dòng lint mang nghĩa. Không mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu nguyên file (`research/model-roles-v5.md` 4.3, 4.5).
- Luật để chọn: `docs/visual-policy.md` (ba loại hình, sàn, mức lỗi), AGENTS.md luật cứng 1, 3, 4, 14, sổ tay B.1, B.4, B.5, `card-rules.md` mục 6.

### H.2 Cách đọc một trang tờ ứng viên
- Một trang = một mốc lời; A, B, C là cảnh danh mục trong đoạn nguồn bảng phủ đã gán; 3 khung là đầu, giữa, cuối cảnh. Xem đủ 3 khung: cảnh đổi giữa chừng, thẻ chữ phim gốc, chữ tiếng Anh, khung tối thường nằm ở khung 1 hoặc 3.
- Chữ nhỏ trên bảng điều khiển, phù hiệu, tên tàu: phóng khung (`candidates.py --zoom <mốc>/<A|B|C>/<1-3>`) trước khi chọn (sổ lỗi 81; E005 ch03 "CM RCS").
- Không ứng viên nào đúng điều câu khẳng định: không chọn "gần đúng". Xin thêm (`--more`, kể cả `--src/--range` ngoài bảng phủ) hoặc chuyển câu sang minh họa (luật cứng 1, câu kể nơi/người/sự việc cụ thể; B.4).
- Ghi lựa chọn một lần cho cả chương: mã cảnh, điểm vào/ra nếu cần, lý do một dòng. Người chạy máy ghép `edl.json` và chạy lint; lỗi mang nghĩa quay về Opus (`research/model-roles-v5.md` 4.4).

### H.3 Hỏi trước mỗi cảnh (trỏ luật, không thêm luật)
1. Hình có đúng người/vật/nơi lời đang nói không? (luật cứng 1, 3; visual-policy "Mức lỗi")
2. Đúng năm và đúng trạng thái sự kiện (trước/sau hạ cánh, trước/sau sửa) không? (luật cứng 3)
3. Từ then chốt trong lời rơi vào cảnh nào? Cú cắt có đúng từ đó không? (B.2: mốc cắt neo vào chữ trong lời, `at` theo `timeline.py`)
4. Có chữ phim gốc, đồ thị tiếng Anh, chữ bị cắt mép không? (B.1; visual-policy "Ba loại hình" (Sai) và "Dấu hiệu khuôn mẫu")
5. Chương có đang dựa quá nhiều vào một nguồn hay một góc máy không? (B.1 dùng lại; cảnh báo nguồn tập trung `coverage.py`)
6. Nếu là đứng thay: lời đoạn đó có khẳng định hoặc chỉ thẳng vào hình như chính sự kiện không? Hình không mang nhãn. (luật cứng 3; card-rules mục 6 điểm 2; `stand_in`)

### H.4 Cặp đúng / sai (từ phiếu chương lượt 1, E002-E005)
1. **Người được nói tới.** Sai (E005 ch01): lời giới thiệu vai Guidance Officer, hình là cận cảnh Gene Kranz. Đúng: hình đúng người đó (nhãn tên/vai ở lần đầu khi đạt card-rules mục 3 điểm 4); không có thì hình bối cảnh cùng sứ mệnh, cùng giai đoạn, không gắn nhãn tên người không có trong khung, hoặc minh họa khi câu khẳng định người cụ thể. Xem luật cứng 1; visual-policy "Ba loại hình"; card-rules mục 3 điểm 4, mục 6 điểm 2 và 4.
2. **Nhân vật chính lúc được giới thiệu.** Sai (E003 ch05): 27 giây giới thiệu Claude Nicollier mà không lần nào thấy ông. Đúng: hình người đó trong đoạn giới thiệu. Xem B.1 (bài học E001, sổ lỗi 39: hình chuyển động của nhân vật chính).
3. **Trạng thái sự kiện.** Sai (E005 ch06): sau "Contact light", hình vẫn là phim 16 mm tàu đang bay trên miệng hố. Đúng: hình sau hạ cánh (bề mặt đứng yên qua cửa sổ, phòng điều khiển). Xem luật cứng 3.
4. **Đúng từ then chốt.** Sai (E002 ch03): quả cầu lửa hiện 5-6 giây trước câu đếm giờ nổ. Đúng: cắt vào vụ nổ ở đúng từ trong lời (`at` đặt vào từ đó). Xem B.2.
5. **Đọc chữ trên khung.** Sai (E005 ch03): bảng có `CM RCS`, `SM RCS` (khoang chỉ huy) cho đoạn kể mô-đun Mặt Trăng. Đúng: phóng khung đọc nhãn trước khi chọn; sai tàu thì đổi hoặc minh họa. Xem luật cứng 3; sổ lỗi 81.
6. **Đúng thời đại.** Sai (E002 ch07, E004, E005 ch02): mô phỏng rác quỹ đạo hiện đại cho Hiệp ước 1967; ảnh Truly năm 1981 cho đêm 25/12/1973; ảnh LRO hiện đại cho phút trước hạ cánh. Đúng: hình đúng năm; không có thì minh họa, không lấy hình năm khác cho câu có ngày. Xem luật cứng 3.
7. **Rác tư liệu.** Sai (E002 ch03): thẻ tiêu đề phim gốc `STAR FISH / MAUNA LOA` lọt vào câu cao trào. Đúng: điểm vào sau thẻ chữ; xem khung 1 của ứng viên. Xem B.1; visual-policy "Ba loại hình" (Sai).
8. **Đúng bên.** Sai (E002 ch06): đồ thị tiếng Anh của quân đội Mỹ cho vụ thử Liên Xô trên Kazakhstan. Đúng: phía không có tư liệu thì minh họa cách a (bản đồ động, sơ đồ dẫn dòng facts, B.4) hoặc sa bàn dựng bằng asset PNG nền trong (B.5). Xem luật cứng 1; B.4; B.5; visual-policy "Mức lỗi".
9. **Không để khung trống.** Sai (E005 ch10): 5 giây nền lưới chỉ có logo, đúng lúc kể Nixon trao huân chương. Đúng: đoạn kể sự việc cụ thể có tư liệu đúng, không có thì minh họa có nội dung rõ (không để nền lưới trống kéo dài). Xem luật cứng 1; B.4; khung trống do kế hoạch là lỗi nội dung (`research/model-roles-v5.md` 4.4, sổ lỗi 83).
10. **Không bám một góc máy.** Sai (E005 ch05): một góc cửa sổ 16 mm chiếm khoảng 60% chương, kể cả khi lời đã chuyển sang Aldrin đọc số và phòng điều khiển. Đúng: theo nghĩa lời mà xen cửa sổ, buồng lái, phòng điều khiển. Xem B.1; cảnh báo nguồn tập trung.
11. **Minh họa đúng dữ kiện.** Sai (E003 ch01): sơ đồ quang học vẽ tia mép gương hội tụ sai phía so với "zu flach geschliffen". Đúng: dựng minh họa theo dòng facts đã dẫn và tự kiểm hướng, tỉ lệ trước khi gửi soi. Xem B.4; `coverage.md` dẫn dòng F.
12. **Chú thích nói đúng cái trong hình.** Sai (E003 ch04): chú thích `Spiegelarme von COSTAR` trên cảnh không có tay gương. Đúng: chú thích chỉ mô tả cái thấy được trong khung. Xem card-rules mục 6 điểm 7.
13. **Cảnh chen quá ngắn, lạc nghĩa.** Sai (E002 ch01): cảnh 1 giây phòng thí nghiệm động vật chen giữa câu về thiết bị đo. Đúng: không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền (trừ đoạn dựng nhanh khai `montage_ok`), mỗi cảnh ngắn vẫn khớp lời. Xem B.1 nhịp cảnh; config `pace`.

### H.5 Khi viết kịch bản (cùng gốc lỗi)
- Câu khẳng định nơi/người cụ thể mà bảng phủ chỉ có đứng thay: viết lại câu hoặc lên minh họa ngay ở bảng phủ, đừng để tới chọn cảnh (luật cứng 1; `coverage.py`).
- Đoạn có tiếng gốc: kiểm ở `oton.yaml` rằng câu trích nghe được rõ; mốc vào/ra lệch là việc máy (`research/model-roles-v5.md` 4.4), câu trích không nghe được là việc nội dung (E005 ch07 `o05`, `o07`).

## Sổ tay A (kịch bản)
## A. Kịch bản

### A.1 Điều cần đạt trước khi chạy TTS
1. Không xin đăng ký, like, bấm chuông trong lời đọc ở 2 phút đầu. **[S]** Bản chép thua 3k xin đăng ký ở 1:21.
2. Xưng hô:
   - Mặc định kể ngôi thứ ba.
   - Gọi thẳng người xem bằng "ihr" (các bạn) 1-3 lần mỗi tập.
   - Không xưng "Sie" (ngài). **[D]** 10/10 video thắng không xưng "Sie".
3. Không lặp chương, không kể cùng một chuyện hai lần. **[S]**
4. Bản địa hóa: hệ mét, °C, km/h, tên riêng đọc đúng (thử TTS trước).
5. Tiêu đề hứa gì thì trả bằng một điều cụ thể trước mốc 75%. Con số trên tiêu đề phải xuất hiện trong 60 giây đầu.
6. Câu đầu tiên đặt người xem vào giữa một cảnh. Không chào, không "Willkommen".
7. **Khuôn câu của đối thủ cấm chép** (thuộc hiến pháp Điều 3 mục 8), kể cả khi thay vài chữ:
   - "Damit hätte die Geschichte enden können." (Câu chuyện đáng lẽ đã có thể kết thúc ở đây.)
   - "Und damit sind wir wieder bei der Szene vom Anfang." (Và thế là ta quay lại cảnh lúc đầu.)
   - "Und ganz ehrlich…" (Và thật lòng mà nói…)
   - "[X] ist nicht hier, weil … [X] ist hier, weil …" ([X] ở đây không phải vì…, mà vì…)
   - "ein Name, den in Deutschland kaum jemand kennt" (một cái tên ở Đức hầu như không ai biết)
   - "Die eigentliche Frage war also nicht mehr …, sondern …" (câu hỏi thật không còn là…, mà là…)
   - Các khuôn tiêu đề trong `title-thumbnail-rules.md` 2.1 mục 9.
8. Câu sáo bị cấm (giọng kênh giật tít):
   - "Doch dann geschah etwas Unglaubliches" (rồi chuyện khó tin xảy ra).
   - "Was dann passierte, ist unfassbar" (điều xảy ra sau đó không thể tin nổi).
   - "Die Antwort wird euch schockieren" (câu trả lời sẽ khiến các bạn sốc).
   - "Bleibt bis zum Ende dran" (hãy xem đến cuối).

### A.2 Bản sắc giọng: khác Sternenakte ở đâu
Giọng mặc định là giọng **người dẫn một cuộc điều tra điềm tĩnh**, đưa người xem tới gần các nhân chứng (tiếng gốc, tài liệu gốc, người trong cuộc).

| | Sternenakte (tham chiếu tay nghề) | Raumzeugen |
|---|---|---|
| Nhân vật trung tâm | Con vật, đồ vật dễ thương | Con người ra quyết định dưới áp lực |
| Chứng cứ | Lời kể lại, ảnh | Tiếng gốc, tài liệu gốc, trích có nguồn |
| Sắc thái | Ấm, tinh nghịch | Ấm, chính xác, tiết chế. Hài rất ít |
| Điểm nhấn kết | Hình ảnh thơ | Một câu nói thật, hoặc một hệ quả còn thấy hôm nay |

### A.3 Giọng văn: tay nghề từng câu
Lấy từ video nhiều view nhất của Sternenakte: "Spinne ins All" (con nhện lên vũ trụ), 679k view. Số đo ở `style-reference-spinne.md`.

| # | Mặc định | Khoảng tham chiếu |
|---|---|---|
| 1 | Thì hiện tại kể chuyện (Präsens) cho diễn biến. Quá khứ cho đánh giá, phân tích, hậu chuyện | Video Nhện kể diễn biến ở Präsens suốt, kể cả đoạn năm 2011 |
| 2 | Câu ngắn | Trung bình 8-10 chữ. Khoảng 1/4 số câu dài ≤5 chữ. Câu ≥20 chữ hiếm (Nhện: 8,6 chữ; 28% câu ≤5 chữ) |
| 3 | Câu thông tin, rồi câu cụt chốt lại | "Sie tut es nicht." (Nó không làm.) |
| 4 | Bộ ba: liệt kê ba vế để tạo nhịp | "Kein Muster, keine Speichen, keine Spirale." (Không hoa văn, không nan, không xoắn ốc.) |
| 5 | Điệp khúc: một vế ngắn lặp ở 2 chỗ, gắn với nhân vật. Tối đa 1 điệp khúc mỗi đơn vị câu chuyện | "…Judith schon." (…Judith thì có.) |
| 6 | Nhân vật có tên, có vai. Gọi tên thay đại từ. Người đã mất thì gọi tên thật, không đặt biệt danh | Tên nhân vật chính xuất hiện đều suốt tập |
| 7 | So sánh đời thường: ít nhất 1 lần cho mỗi khái niệm kỹ thuật | Video thắng 10/10 có. Challenger dùng 4 lần: quả bóng, mỏ hàn, nút bít, máy bay chở khách |
| 8 | Con số ít mà đắt, mỗi số kèm nghĩa của nó. Không chồng quá 2 con số trong một câu | "3.400 đề xuất, chỉ 25 được chọn" |
| 9 | Hài khô, rất ít. Đề thảm họa: tối đa 1-2 chỗ và chỉ trước biến cố. Không bao giờ hài ở đoạn có nạn nhân | Nhện có 4-5 chỗ trong 12 phút. Raumzeugen ít hơn |
| 10 | Giọng nói, không phải giọng văn viết. Câu hay mở bằng "Und", "Doch", "Dann", "Also" (và, nhưng, rồi, vậy). Lời bình của người kể 2-3 lần mỗi tập | |

### A.4 Khung tập theo độ dài
**Chọn nhóm độ dài** (hiến pháp Điều 7). Đề quyết định độ dài, ghi trong phiếu đề xuất:
| Nhóm | Hợp với | Thang câu hỏi | Chương | Số chữ (130 chữ/phút, trừ phần không lời) |
|---|---|---|---|---|
| **15-20 phút** | Một thí nghiệm, một chi tiết lạ, một quyết định, sóng nóng cần làm nhanh | 4-5 bậc, 1-2 đơn vị câu chuyện | 6-8 chương | 15 phút: khoảng 1.650 chữ; 18 phút: khoảng 2.050; 20 phút: khoảng 2.300 (trừ khoảng 2 phút) |
| **22-26 phút (chuẩn)** | Một sự cố có nhân vật, có điều tra, có hệ quả | 6-7 bậc, 2-3 đơn vị | 8-10 chương | 22 phút: khoảng 2.550; 24 phút: khoảng 2.850; 26 phút: khoảng 3.100 (trừ 2-2,5 phút) |
| **27-30 phút** | Chuyện lớn, kho tư liệu rất dày, nhiều tầng | 8-9 bậc, 3 đơn vị | 10-11 chương | 27 phút: khoảng 3.200; 30 phút: khoảng 3.600 (trừ 2-2,5 phút) |

**[S]** Căn cứ chọn mức chuẩn:
- Trong mẫu khoảng 400 video của 13 kênh, nhóm 24-31 phút có view gấp 1,27-1,36 lần trung vị của kênh, cao nhất các nhóm.
- Trong cùng kênh lớn, video 20-35 phút hơn video 12-20 phút khoảng 1,4 lần.
- Hit lớn nhất của ngách (Nhện, Leonov, Venera) dài 9-13 phút, đến từ kênh lớn hoặc ăn đúng sóng. Vì vậy chuyện nhỏ, lạ vẫn có chỗ ở nhóm 15-20 phút.
- Mẫu nhỏ và lẫn yếu tố đề tài. Sau khoảng 8-10 tập, so tổng giờ xem và view/ngày theo nhóm (mục E) rồi chỉnh lại mức chuẩn.

**Khung nhóm 15-20 phút**: dựa trên khung video Nhện (một đơn vị câu chuyện 12 phút), kéo rộng thêm một đơn vị ngắn hoặc nhiều chương bối cảnh hơn.
- Mốc theo % giữ như bảng dưới, gộp "Đơn vị 3: ý nghĩa" vào phần hậu chuyện.
- Kết thúc giả 1-2 lần. Câu hỏi thật 4-6 câu. Hook ngắn (30-60 giây).

Phần còn lại của A.4 tả **khung dài**, dùng cho nhóm chuẩn và nhóm dài. Bảng mốc tính cho bản 27 phút; với bản 22-26 phút thì giữ nguyên % và đổi ra phút.
Ghép hai nguồn:
- **Tay nghề từng câu và nhịp nhỏ** lấy từ video Nhện.
- **Khung lớn** lấy từ các video dài thắng. Gần với kênh mình nhất là **Challenger của Akte Ernstfall** (31:42, tư liệu NASA/NARA, 14 chương có tên, 51k view). Thêm Apollo 40 phút của Kosmos Archiv (71,5k và 49,8k).

**Thang câu hỏi.** Mỗi tập có một câu hỏi lớn, chia thành nhiều bậc: **4-5 bậc** ở nhóm 15-20 phút, **6-7** ở nhóm chuẩn, **8-9** ở nhóm dài (**[T]**).
- Mỗi bậc được trả lời thì mở ra bậc sau, lớn hơn bậc trước.
- Video Nhện có 4 bậc trong 12 phút.
- Video Challenger đi từ "cô ấy là ai" → "vì sao không ai thấy" → "các kỹ sư tìm thấy gì" → "họ có biết mình ngồi trên cái gì không".

Viết thang câu hỏi trước khi viết lời, ghi ở đầu kịch bản.

**Chương.** Số chương theo bảng nhóm độ dài ở trên, **trung bình 2,5-3 phút mỗi chương**, có tên ngắn và cụ thể ("Eis in Florida", tức băng ở Florida).
- **[S]** Challenger có 14 chương, trung bình khoảng 2:15 mỗi chương.
- Mỗi chương thường là một bậc câu hỏi hoặc một bước diễn biến, kết bằng **một câu móc cụ thể**. **[D]** 9/10 video thắng có câu móc cuối chương khoảng 2-3,5 phút một lần; Challenger có khoảng 10 lần trong 31 phút.

**Các mốc của một tập 27 phút.** Đây là khung mặc định, các mốc nối tiếp nhau đủ 100%. Dời mốc theo kiểu cấu trúc ở A.6. Phần cơ chế và chương DACH **nằm bên trong** các đơn vị, không cộng thêm.
| Mốc | % (phút ở bản 27) | Việc phải có | Căn cứ |
|---|---|---|---|
| Mở giữa cảnh | 0-3% (0:00-0:50) | Präsens. Một con số hoặc khoảnh khắc gây sốc. Nơi chốn, người hoặc vật trung tâm. **Cài chi tiết #1** | Challenger: "73 giây", cài ngày của bản ghi nhớ (2%). Nhện: 47 giây |
| Đảo khung, câu hỏi lớn | 3-8% (0:50-2:10) | Chuyển sang người và lý do đứng sau. Nêu câu hỏi lớn, hoặc 3 câu hỏi tập sẽ trả lời. **Không** có câu nói rõ giọng tổng hợp (từ E002, Sếp chốt 2026-12-05) | Nhện ở khoảng 13%. Apollo đưa ra 5 câu hỏi trong 2 phút đầu |
| Con người và bối cảnh | 8-22% (2:10-6:00) | 1-3 nhân vật, mỗi người một chi tiết đời thường. **Cài chi tiết #2** | Challenger: tổ bay, mỗi người một chi tiết, cài "ô cửa sổ" (14%) |
| Đơn vị 1: biến cố hoặc diễn biến chính | 22-37% (6:00-10:00) | Kể theo từng giây, từng bước. Cơ chế (so sánh đời thường) chen vào nơi cần. Kết bằng **kết thúc giả** hoặc một câu hỏi mới | Challenger: vụ nổ ở 31%; vòng chữ O "phồng như quả bóng" |
| Đơn vị 2: điều tra, hồi tưởng | 37-63% (10:00-17:00) | Lần theo những cảnh báo và quyết định. Chương DACH (nếu có thật, khoảng 2 phút) chen đúng chỗ. **Trả cài #1**. Kết bằng một kết thúc giả mở sang đỉnh | Challenger trả ngày của bản ghi nhớ ở 54%; Spacelab D1, Oberpfaffenhofen |
| Đỉnh hoặc lật lớn | 63-75% (17:00-20:15) | Khoảnh khắc quyết định, có chứng cứ (ưu tiên tiếng gốc). Mở ra điều người xem từng tin. Hợp chỗ để dùng "ihr" | **[D]** 7/10 video thắng lật trong khoảng 50-80%. Challenger 71%, Apollo 75% |
| Hệ quả, cái giá con người | 75-85% (20:15-23:00) | Kể ngắn, tôn trọng. Gỡ huyền thoại #2. **Trả cài #2** | Challenger: gỡ "nổ như bom", trả "ô cửa sổ" |
| Đơn vị 3: ý nghĩa | 85-94% (23:00-25:20) | Điều tra, phát hiện sau đó, người còn sống hôm nay | Thí nghiệm cốc nước đá của Feynman ở 86% |
| Hậu chuyện | 94-96% (25:20-25:55) | Đến hôm nay | Challenger: Barbara Morgan bay năm 2007 |
| Kết | 96-100% (25:55-27:00) | Lời kết dưới 30 giây, chậm lại, quay về hình ảnh mở đầu. Tiếp theo là màn hình kết (từ E003 bỏ màn hình ghi nguồn) (khoảng 20-30 giây), đã tính trong phần 2-2,5 phút không lời khi tính số chữ | Challenger kết bằng tờ ghi nhớ "đã viết, đã đọc, rồi cất vào hồ sơ" |

**Hook: hai cách mặc định.**
- **Ngắn** (30-60 giây): mở giữa cảnh, kết bằng một nhận định hoặc lời hứa. Hợp với đề một sự kiện. Challenger 37 giây, Nhện 47 giây.
- **Dài** (95-140 giây): liệt kê nhiều điều lạ rồi đưa 3-5 câu hỏi. Hợp với đề lớn nhiều tầng như Apollo. **[S]** Video Apollo thắng của Kosmos Archiv có hook 95-135 giây. Khi dùng hook dài, mốc "đảo khung" dời tới khoảng 2:20-3:00.

**Móc hiện tại.** **[D]** 8/10 video thắng có một trong các móc sau:
- Mốc kỷ niệm.
- Chương trình đang chạy (Artemis).
- "Đồng hồ người còn sống" ("chỉ còn 4 người, đều ngoài 90").

**Số chữ.** Tính ở khoảng 130 chữ/phút, đã gồm khoảng nghỉ (Konrad đo ngày 2026-12-04, `docs/voice-konrad.md`). Trừ khoảng 2-2,5 phút cho tiếng gốc, màn hình kết. Tập dùng nhiều tiếng gốc hơn thì giảm số chữ tương ứng.
- **[S]** Nhện đọc 126 chữ/phút, Challenger khoảng 145. Kênh AI đọc 160-170 chữ/phút bị chê "lải nhải".
- 25 phút: khoảng 2.950 chữ. 27 phút: khoảng 3.200. 30 phút: khoảng 3.600. `script_check.py` ước độ dài theo tốc độ này.

**Đề thiếu chất liệu**: số bậc câu hỏi hoặc tư liệu không đủ cho nhóm đã chọn thì Opus tự chuyển xuống nhóm ngắn hơn (hiến pháp Điều 7). Nhóm 15-20 phút vẫn không đủ khoảng 75% tư liệu thật thì trả đề về Sếp. Không kể chậm để kéo dài.

### A.5 Nhịp giữ chân
| Thiết bị | Mặc định cho khung dài (nhóm 15-20 phút: giảm theo tỉ lệ) | Căn cứ |
|---|---|---|
| **Cú rẽ nhỏ** (Doch / Aber / allerdings, tức nhưng / tuy nhiên; đổi hướng; hé lộ) | Khoảng 30-60 giây một cú | Nhện khoảng 20 cú trong 11:47 |
| **Câu móc cuối chương** | Mỗi chương một câu, cụ thể | Challenger khoảng 10 câu trong 31 phút |
| **Câu hỏi thật** (có dấu "?") | 6-10 câu, mỗi câu là một bậc trong thang câu hỏi **[T]** | Nhện 4-5 câu trong 12 phút |
| **Vòng mở bằng câu khẳng định** | Ưu tiên hơn câu hỏi | Nhện |
| **Kết thúc giả** | 2-4 lần, đề thảm họa tối đa 2 lần **[T]** | Nhện 1 lần nói thẳng, 2 chỗ ngắt tương tự |
| **Cài trước, trả sau** | 1-2 cặp | Challenger 2 cặp, video NASA không quay lại 2 cặp |
| **Gỡ huyền thoại** | 1-2 lần khi đề có huyền thoại thật. Không tự dựng huyền thoại để gỡ | **[D]** 7/10 video thắng |
| **Đổi sắc thái cảm xúc** | Khoảng 1-2 phút một lần | Nhện |
| **Khoảng lặng** | 1-1,5 giây sau cú lật và trước câu kết | |

### A.6 Kiểu cấu trúc: thực đơn, không phải khuôn
Mặc định: hai tập liền nhau dùng hai kiểu khác nhau. Được tạo kiểu mới (K5, K6…); ghi vào đây khi đã dùng.

| Kiểu | Hợp với | Xương sống | Mốc dời so với A.4 |
|---|---|---|---|
| **K1 Đếm ngược** | Thảm họa | Phút trước biến cố → biến cố → điều tra những cảnh báo bị bỏ qua → điều đã thay đổi | Biến cố sớm (25-35%), lật ở phần điều tra. Hài tối đa 1-2 chỗ, chỉ trước biến cố |
| **K2 Giải cứu** | Suýt hỏng (Apollo 13, Gemini 8, cứu Skylab) | Sự cố → 3-4 vấn đề nối tiếp, mỗi vấn đề một lời giải → lời giải cuối → người trong cuộc hôm nay | Mỗi vấn đề là một bậc câu hỏi. Đỉnh ở lời giải cuối |
| **K3 Câu hỏi lớn** | Chuyện vì sao, thí nghiệm lạ | Câu hỏi → các bậc câu hỏi lớn dần → câu trả lời thật → điều nó nói về thế giới của người xem | Giống video Nhện nhất, nên soát kỹ A.1 mục 7 |
| **K4 Chân dung** | Con người, góc DACH | Một khoảnh khắc của nhân vật → đời trước sứ mệnh → sứ mệnh → biến cố → người đó sau này | Thang câu hỏi xoay quanh lựa chọn của nhân vật |

### A.7 Đoạn mẫu giọng Raumzeugen
Kiểu K2, đề Apollo 13, khoảng 50 giây. Đoạn này viết để minh họa giọng; **phải kiểm dữ kiện trong `facts.md` trước khi dùng thật**.

> Montagabend in Houston, der 13. April 1970. Apollo 13 ist seit fast 56 Stunden unterwegs. Die Erde liegt mehr als 300.000 Kilometer hinter ihr. Die Crew hat gerade eine Fernsehübertragung beendet. Kaum ein Sender hat sie gezeigt. Der Flug zum Mond ist Routine geworden. Dann kommt aus Houston eine kleine Bitte. Jack Swigert soll die Tanks umrühren. Er legt die Schalter um. Eineinhalb Minuten lang passiert nichts. Dann ein Knall. Das Raumschiff ruckt. Auf den Anzeigen fällt ein Wert nach dem anderen. Swigert funkt nach unten.
> `[O-TON: Apollo 13 Air-to-Ground, Swigert | DE: „Okay, Houston, wir hatten hier ein Problem."]`
> Drei Männer. Ein Raumschiff, das seinen Sauerstoff verliert. Und fast vier Tage bis nach Hause.

Dịch ý: Tối thứ Hai theo giờ Houston, 13/4/1970. Apollo 13 đã bay gần 56 giờ, Trái Đất đã ở xa phía sau hơn 300.000 km. Tổ bay vừa xong một buổi truyền hình mà hầu như không đài nào phát, vì bay lên Mặt Trăng đã thành chuyện thường. Rồi Houston nhờ một việc nhỏ: Jack Swigert khuấy các bình chứa. Anh gạt công tắc. Một phút rưỡi không có gì. Rồi một tiếng nổ. Con tàu giật mạnh. Trên màn hình, chỉ số này đến chỉ số khác tụt xuống. Swigert gọi về mặt đất. *(tiếng gốc: "Okay, Houston, chúng tôi vừa gặp sự cố ở đây.")* Ba người. Một con tàu đang mất oxy. Và gần bốn ngày nữa mới về tới nhà.

### A.8 Viết quanh tiếng gốc
- Đánh dấu trong kịch bản: `[O-TON: nguồn, mốc giờ | phụ đề DE: "…"]`.
- Trước đoạn tiếng gốc: nói ai đang nói, trong hoàn cảnh nào.
- Sau đoạn tiếng gốc: nói ý nghĩa của câu đó, không dịch lại từng câu.
- Tiếng gốc là "nhân chứng" của kênh. Dùng ở chỗ trả lời một bậc câu hỏi hoặc ở cú lật.
- **Tiếng gốc sớm** (bài học E001, sổ lỗi 43): trong 6 phút đầu có ít nhất 1-2 đoạn tiếng gốc hoặc lời nhân chứng có nguồn (băng, phỏng vấn, biên bản). Không để đoạn mở toàn lời kể biên niên.
- **Mật độ tiếng gốc** (một chuẩn duy nhất, dùng chung với B.2): khoảng 2,5-3 phút một đoạn, mỗi đoạn 5-20 giây, có phụ đề tiếng Đức dịch sát nghĩa (`title-thumbnail-rules.md` K9). Theo nhóm độ dài: 15-20 phút có 4-6 đoạn; 22-26 phút có 6-9 đoạn; 27-30 phút có 8-11 đoạn. Tập thiếu băng gốc thì ít hơn.
- Không phát âm thanh lúc tổ bay tử nạn (hiến pháp Điều 3 mục 5). Được nói rằng băng đó tồn tại, và trích 1 câu ngắn bằng phụ đề nếu thật cần, kèm nguồn.

### A.9 Kiểm tự động trước khi chạy TTS
Chạy script đo trên kịch bản tiếng Đức, ghi kết quả vào nhật ký tập. Các số này để soát, không phải để chấm điểm:
- Độ dài câu trung bình, % câu ≤5 chữ, số câu ≥20 chữ.
- Số dấu "?", số câu có chứa "doch / aber / allerdings / jedoch / sondern" trên mỗi phút. Người viết tự đánh dấu thêm `[RẼ]` cho cú rẽ không có từ khóa.
- Có xưng "Sie" không. Có câu sáo hay khuôn cấm (A.1 mục 7-8) không.
- Có đơn vị Mỹ không: "Meilen", "Fuß", "Zoll", "Fahrenheit", "Pfund" (dặm, feet, inch, độ F, pound). Có thì đổi sang hệ mét.
- Không có câu nào báo AI trong lời đọc: giọng tổng hợp, ảnh AI (từ E002, hiến pháp Điều 3 mục 9).
- Lặp chương, và lời hứa của tiêu đề đã được trả trước 75% chưa. Hai mục này kiểm trên toàn kịch bản.

### A.10 Viết về cái chết và đề dính Quốc xã
Phần chi tiết của hiến pháp Điều 3 mục 5 và 6:
- **Từ ngữ**: dùng "Unglück", "Tragödie" (tai nạn, bi kịch), "die letzten Minuten" (những phút cuối). Không tả thi thể. Không dùng cảnh nổ cận làm điểm nhấn.
- **Độ dài**: đoạn kể sự mất mát 30-60 giây, toàn dữ kiện có nguồn, không nhạc bi. Kết đoạn bằng một hình ảnh dịu. Đây là cách video Nhện và video Challenger làm.
- **60 giây đầu** không mô tả chi tiết cái chết (lý do quảng cáo, mục F).
- **Đề dính Quốc xã**:
  - Nói rõ lao động cưỡng bức ở Mittelbau-Dora, việc von Braun là đảng viên NSDAP và SS.
  - Không gọi von Braun là "Genie" (thiên tài).
  - Tiêu đề theo `title-thumbnail-rules.md` 2.1 mục 8.
  - Mẫu tham khảo: video Apollo 40 phút của Kosmos Archiv kể von Braun kèm phê phán rõ ràng.

### A.11 Bản giao cho dựng
- Mỗi kịch bản có bản lược tiếng Việt (`script.vi.md`) cho Sếp đọc, không chặn tiến độ (`docs/pipeline.md` mục 0).
- Đầu kịch bản ghi:
  - Kiểu cấu trúc.
  - Thang câu hỏi.
  - Các cặp cài trước và trả sau.
  - "Điều mới" của tập.
  - Thí nghiệm (nếu có).
- File kịch bản chia theo chương, mỗi câu một dòng, đoạn văn cách nhau một dòng trống (mỗi đoạn là một lượt TTS). Có các dòng `[O-TON …]`, `[PAUSE 1.5s]`, `[KAPITEL: Tên]`, `[RẼ]`.
- Từ điển phát âm cho viết tắt: ESA đọc "E-S-A", NSDAP đọc từng chữ. Cắt lượt TTS theo đoạn văn (dòng trống).

---

## Tư liệu tóm tắt
| Mã | Tên | Năm | Loại | Giấy phép |
|---|---|---|---|---|
| F01 | Project Gemini Mission Review NASA 1965 | 1965 | video | Public Domain (NASA, US Government work) |
| F02 | HD 049 Mercury Gemini Apollo Resource Reel 1 (Silent) | 1965 | video | Public Domain (NASA, US Government work) |
| F03 | Small Steps Giant Strides (NARA) | 1973 | video | CC0 1.0 Public Domain (NARA / FedFlix) |
| F04 | NASA Destination Tomorrow DT9 Project Gemini | 2004 | video | Public Domain (NASA, US Government work) |
| A01 | Project Gemini Highlights (NASA Audio) | 1965 | audio | Public Domain Mark 1.0 (NASA JSC) |
| I01 | Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I02 | Gemini 7 seen from Gemini 6A during rendezvous | 1965 | image | Public Domain (NASA, US Government work) |
| I03 | Gemini 7 close-up from Gemini 6A over Earth | 1965 | image | Public Domain (NASA, US Government work) |
| I04 | Gemini 7 in orbit photographed from Gemini 6A | 1965 | image | Public Domain (NASA, US Government work) |
| I05 | Thomas Stafford inside Gemini 6A spacecraft preflight | 1965 | image | Public Domain (NASA, US Government work) |
| I06 | Gemini 6 blockhouse activity at Cape Kennedy | 1965 | image | Public Domain (NASA, US Government work) |
| I07 | Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I08 | Mission Control Center Houston during Gemini 7 (Chris Kraft) | 1965 | image | Public Domain (NASA, US Government work) |
| I09 | Gemini 7 prime crew Frank Borman and Jim Lovell portrait | 1965 | image | Public Domain (NASA, US Government work) |
| I10 | Frank Borman preflight physical Gemini 7 | 1965 | image | Public Domain (NASA, US Government work) |
| I11 | Gemini 6 recovery USS Wasp Spirit of 76 sign (16 Dec 1965) | 1965 | image | Public Domain (NASA, US Government work) |
| I12 | Technicians assist Gemini 7 prime crew in systems checks | 1965 | image | Public Domain (NASA, US Government work) |
| I13 | Gemini 6 Beat Army sign held in window during rendezvous | 1965 | image | Public Domain (NASA, US Government work) |
| I14 | NASA technical diagram: Use of Gemini ejection seats | 1964 | doc | Public Domain (NASA, US Government work) |
| I15 | NASA technical diagram: Gemini ejection sequence of events | 1964 | doc | Public Domain (NASA, US Government work) |
| I16 | Pad Leader Guenter Wendt portrait (NASA) | 1965 | image | Public Domain (NASA, US Government work) |
| I17 | Astronaut Walter M. Wally Schirra suited portrait | 1962 | image | Public Domain (NASA, US Government work) |
| I18 | Astronaut Thomas P. Stafford portrait | 1966 | image | Public Domain (NASA, US Government work) |
| I19 | Gemini 7 prime and backup crew (Borman, Lovell, White, Colli | 1965 | image | Public Domain (NASA, US Government work) |
| I20 | Astronaut Frank Borman portrait | 1964 | image | Public Domain (NASA, US Government work) |
| I21 | Astronaut James A. Lovell Jr. portrait | 1970 | image | Public Domain (NASA, US Government work) |

## Tiếng gốc
# Tiếng gốc dùng trong tập (sổ tay A.8, B.2). Khai ở đây rồi đặt [O-TON o01] trong kịch bản.
# Nguồn: A01 (Project Gemini Highlights, NASA JSC, Public Domain Mark 1.0). Không có death_audio.

o01:
  src: A01
  in: 527.1
  dur: 10.8
  sub: „Fünf, vier, drei, zwei, eins … Zündung. Triebwerke laufen, wir haben Liftoff.“
  who: Startkontrolle, NASA · 4. Dezember 1965
  speaker_checked: NASA Project Gemini Highlights (A01 08:47-08:58), Gemini VII launch 04.12.1965
  mute_music: true

o02:
  src: A01
  in: 611.0
  dur: 4.5
  sub: „Wir fliegen einfach Nase an Nase, etwa viereinhalb Meter voneinander entfernt.“
  who: Jim Lovell · 15. Dezember 1965
  speaker_checked: NASA Project Gemini Highlights (A01 10:11-10:15), Capcom confirms "Roger, Jim" at 10:24
  mute_music: true

o03:
  src: A01
  in: 576.4
  dur: 8.1
  sub: „Mark – ihr habt soeben den Weltrekord für bemannte Raumflüge übertroffen.“
  who: Flugkontrolle Houston, NASA · Dezember 1965
  speaker_checked: NASA Project Gemini Highlights (A01 09:36-09:44), Gemini VII endurance record callout
  mute_music: true

