# E006 Gemini 6A / 7: nghiên cứu tiêu đề (skill `dat-tieu-de`, nhánh A), 2026-12-08

Trạng thái: **chờ Sếp duyệt tiêu đề**. Chưa chốt, chưa ghi sổ đóng gói, không tải media, không commit.

## 0. Credit và nhánh
- `vidiq_balance` trước: **144** (đã dưới ngưỡng 150). Sau: **64**. Dùng 80 (4 lệnh nghiên cứu + 12 lượt chấm).
- **Cần nạp thêm vidIQ**: thumbnail E006 cần khoảng 60-100 credit; credit gói chỉ làm mới ngày 2026-12-19.
- Nhánh **A**.
- Tham số: `LANG=de`, `REGION=DE`, `MIN_VIEWS=100000`, bỏ Shorts.

## 1. Lệnh đã chạy
| Lệnh | Từ khóa | Ghi chú |
|---|---|---|
| `vidiq_outliers` sort=viewCount | NASA Astronaut Raumfahrt Mission Doku | chủ yếu tin Starship, Voyager |
| `vidiq_outliers` sort=breakoutScore | Astronaut Weltraum Rakete Raumschiff | như trên |
| `vidiq_youtube_search` order=viewCount | NASA Gemini Apollo Astronauten Doku deutsch | không thấy video Đức nào về Gemini đạt 100K |
| `vidiq_youtube_search` order=relevance, 4-20 phút | Astronauten Mission fast gescheitert Rakete Doku | thêm để lấy video kể chuyện |

- Khác đề bài: gộp từ khóa vào 2 lượt outliers thay vì chạy riêng từng từ, và không chạy outliers cho "Gemini", để tiết kiệm credit.
- Giới hạn công cụ: outliers tiếng Đức chỉ phủ khoảng 6 tháng gần đây dù đặt `allTime`.

## 2. Video mẫu (≥ 100.000 view)
| # | Tiêu đề | Nghĩa | Kênh (người theo dõi) | View | Breakout | Nguồn / link |
|---|---|---|---|---|---|---|
| 1 | In 3,5 Tagen zum Mars – mit einem Antrieb, den es nicht geben dürfte | Tới Sao Hỏa trong 3,5 ngày, bằng động cơ lẽ ra không thể có | Mars Chroniken (64K) | 339K | 7,5x | số đo 2026-12-04 (`research/packaging-2026-12-04/dataset.md`) |
| 2 | Du landest auf dem Mars: Sieben Minuten an Bord von Perseverance – echte Aufnahmen | Bạn đáp xuống Sao Hỏa: 7 phút trên Perseverance | Tiefe & Ferne (1,5K) | 129K | 2,1x | số đo 2026-12-04 (dataset) |
| 3 | Apollo 11: Wie die erste Mondlandung möglich wurde - und doch beinahe scheiterte | Lần đổ bộ đầu tiên thành hiện thực thế nào, và vẫn suýt hỏng | NZZ (122K) | 225K | – | https://www.youtube.com/watch?v=-0jm7V1phnk |
| 4 | Starship: Warum die NASA ihre Astronauten nicht damit starten lässt | Vì sao NASA không cho phi hành gia phóng bằng Starship | SENKRECHTSTARTER (116K) | 156K | 1,5x | https://www.youtube.com/watch?v=luXAxVrI7NA |
| 5 | Warum diese 40 Meter über die Mond-Zukunft entscheiden | Vì sao 40 mét này quyết định tương lai Mặt Trăng | SENKRECHTSTARTER (116K) | 151K | 1,3x | https://www.youtube.com/watch?v=wR-l1Y3jZjQ |
| 6 | Explosion im All: Die unglaubliche Geschichte von Apollo 13 | Nổ giữa vũ trụ: chuyện khó tin của Apollo 13 | Niklas Kolorz (756K) | 118K | – | https://www.youtube.com/watch?v=lRVU4vR1pPI |
| 7 | 5 Gründe warum die Mondlandung fast gescheitert wäre | 5 lý do cuộc đổ bộ Mặt Trăng suýt thất bại | Terra X History (1,4M), thương hiệu lớn, chỉ tham khảo | 434K | – | https://www.youtube.com/watch?v=yixanGOSNFw |

Chủ đề đang kéo view: Starship/SpaceX và Voyager (tin), Mondlandung (huyền thoại, suýt hỏng). Gemini gần như trống ở tiếng Đức.

## 3. Khung rút ra
| Khung | Lấy từ | Áp cho E006 |
|---|---|---|
| A. Con số thời gian/độ dài nhỏ quyết định chuyện lớn | #5, #2 | 1,2 Sekunden |
| B. Thành tựu lớn suýt hỏng | #3, #7 | cuộc gặp đầu tiên |
| C. Warum [người/tổ chức] không làm [việc đáng lẽ làm] | #4 | không kéo ghế phóng |
| D. [Lời hứa lớn] cạnh [chi tiết nhỏ nghịch lý] | #1 | cái nắp bỏ quên |
| E. [Biến cố] trên vũ trụ + tên sứ mệnh | #6 | tắt máy trên bệ |

## 4. Nháp và điểm
Tất cả đạt `check_title.py` (`--register research/so-dong-goi.md --skin raumzeugen`; ngoài bảng K thì `--khuon ""`). Không nháp nào dùng K3.

| Vòng | Tiêu đề | Ký tự | Khuôn | vidIQ |
|---|---|---|---|---|
| 2 | Gemini 6: Eine vergessene Kappe und das erste Rendezvous im All | 63 | ngoài bảng | **84** |
| 3 | Gemini 6: Eine vergessene Kappe und das erste Treffen im All | 60 | ngoài bảng | **84** |
| cũ 1 | Gemini 6: 1,2 Sekunden, die über das erste Treffen im All entschieden | 69 | K1 | **82** |
| 1 | Gemini 6: Eine vergessene Schutzkappe vor dem ersten Treffen im All | 67 | ngoài bảng | 81 |
| 2 | Gemini 6: Warum ein Astronaut auf der Rakete sitzen blieb | 57 | K5 | 81 |
| 1 | Gemini 6: Warum Wally Schirra den Schleudersitz nicht auslöste | 62 | K5 | 80 |
| 2 | Gemini 6: Triebwerk aus auf der Startrampe – er blieb sitzen | 60 | ngoài bảng | 80 |
| 3 | Gemini 6: Die vergessene Kappe, die das erste Rendezvous bedrohte | 65 | ngoài bảng | 80 |
| 1 | Gemini 6 1965: Countdown bei null – dann ging das Triebwerk aus | 63 | K10 | 79 |
| 1 | Gemini 6 und 7: Nur 30 Zentimeter Abstand bei 28.000 km/h | 57 | ngoài bảng | 79 |
| 1 | Gemini 6: Zündung und Abbruch – gerettet durch Schirras Nerven | 62 | K4 | 78 |
| 1 | Gemini 6: Nach 1,2 Sekunden blieb Wally Schirra einfach sitzen | 62 | ngoài bảng | 78 |
| cũ 2 | Gemini 6 1965: Zündung auf der Rampe – dann ging das Triebwerk aus | 66 | K10 | 78 |
| 1 | Gemini 6: Die Rakete ging aus – und niemand zog den Rettungsgriff | 65 | ngoài bảng | 76 |
| 1 | Gemini 7: 14 Tage zu zweit auf engstem Raum – dann kam Besuch | 61 | ngoài bảng | 72 |

Hai nháp qua máy nhưng không chấm: "Gemini 6: Die 1,2 Sekunden, in denen Wally Schirra sitzen blieb" (sai nhịp: Schirra ngồi lâu hơn 1,2 giây) và "Gemini 6 und 7: Das erste Treffen im All – auf 30 Zentimeter".

**Không tiêu đề nào đạt mốc 85** sau 2 vòng viết thêm. Cao nhất 84.

## 5. Top 3 trình Sếp

### PA1 (khuyên dùng), góc nắp bỏ quên
**Gemini 6: Eine vergessene Kappe und das erste Rendezvous im All**
- Nghĩa: Gemini 6: Một cái nắp bị bỏ quên và cuộc gặp đầu tiên trên vũ trụ.
- 63 ký tự, ngoài bảng K1-K10 (tiền lệ E003, cần Sếp duyệt), khung D. vidIQ **84**, `check_title.py` ĐẠT.
- Vì sao: điểm cao nhất; vật nhỏ đặt cạnh chuyện lớn tạo tò mò; không lộ quyết định của Schirra.
- Độ chính xác: cái nắp **không phải thứ trực tiếp làm tắt máy**. Phích cắm đuôi tuột sớm kích hoạt tắt máy; cái nắp được tìm thấy sau và đằng nào cũng làm hỏng lực đẩy. Kịch bản phải nói đúng thứ tự này. Chất liệu cái nắp (nhựa) cần kiểm trong `facts.md`.
- Biến thể cùng điểm 84, dễ hiểu hơn nhưng kém chính xác hơn một chút: „… und das erste Treffen im All“.

### PA2, góc 1,2 giây (tiêu đề cũ 06/12)
**Gemini 6: 1,2 Sekunden, die über das erste Treffen im All entschieden**
- Nghĩa: Gemini 6: 1,2 giây quyết định cuộc gặp đầu tiên trên vũ trụ.
- 69 ký tự, K1, khung A. vidIQ **82**, ĐẠT.
- Vì sao: đúng khuôn của kênh, có con số cụ thể, hợp thumbnail cảnh bệ phóng.
- Độ chính xác: 1,2 giây theo NASA SP-4203 (có nguồn ghi khoảng 1,5 giây). Phải vào `facts.md` và xuất hiện trong 60 giây đầu. Quyết định không kéo ghế diễn ra sau mốc đó, lời đọc không được gộp thành một.

### PA3, góc quyết định của Schirra
**Gemini 6: Warum Wally Schirra den Schleudersitz nicht auslöste**
- Nghĩa: Gemini 6: Vì sao Wally Schirra không kích hoạt ghế phóng thoát hiểm.
- 62 ký tự, K5, khung C. vidIQ **80**, ĐẠT.
- Vì sao: góc con người, khác hẳn hai phương án trên; trả lời được bằng một câu.
- Độ chính xác: chỉ huy là Schirra, Tom Stafford ngồi cạnh. Bản "ein Astronaut … sitzen blieb" được 81 nhưng dễ hiểu là chỉ có một người nên không chọn.

## 6. Kiểm dữ kiện nhanh (qua tóm tắt tìm kiếm, chưa mở văn bản gốc)
- Tắt máy 1,24 giây do phích cắm đuôi 3D1M tuột sớm: báo cáo đánh giá tên lửa của NASA ([NTRS](https://ntrs.nasa.gov/api/citations/19660020347/downloads/19660020347.pdf)). Chưa đọc được đoạn tương ứng của SP-4203.
- Nút bụi bỏ quên trong đường ống bộ sinh khí: [Smithsonian](https://www.airandspace.si.edu/stories/editorial/heart-stopping-shutdown-gemini-vi).
- Khoảng cách gần nhất khoảng 1 foot (30 cm): [NASA](https://www.nasa.gov/missions/gemini/dual-gemini-flights-achieved-crucial-spaceflight-milestones/). Danh mục ảnh [NSSDC](https://nssdc.gsfc.nasa.gov/imgcat/html/object_page/g06_s65_63204.html) ghi 2 m: `facts.md` phải xử lý chỗ lệch này nếu dùng "30 cm".
- 28.000 km/h chưa kiểm (chỉ nằm trong nháp bị loại).

## 7. Rủi ro cần MrBeast biết
- Luật tiêu đề mục 0 (30 tập đầu): "Gemini" không nằm trong nhóm tên neo lớn, không có móc DACH, không có thiên thể. Đề đang yếu ở điều kiện này; có thể đây là lý do điểm không qua 84.
- Khán giả có thể nhầm "Gemini" với AI của Google: thumbnail phải cho thấy ngay tên lửa hoặc tàu vũ trụ.
