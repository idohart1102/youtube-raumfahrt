# Bản đồ đề tài (topic map) — ngách lịch sử vũ trụ trên YouTube tiếng Đức

Ngày lấy dữ liệu: 2026-12-04. Nguồn: vidIQ (`vidiq_outliers`, `vidiq_channel_videos`). Người làm: Claude (subagent).
Mục đích: biết đề nào đang "nổ" (outlier, tức video vượt xa mức trung bình của chính kênh đó) trên YouTube tiếng Đức, để chọn đề cho kênh **Raumzeugen** (phim tài liệu dài 25-30 phút, dựng từ tư liệu thật).

---

## 1. Phương pháp

### 1.1 Cài đặt chung
- Công cụ `vidiq_outliers`, `language: "de"`, `contentType: "long"`, `publishedWithin: "oneYear"`, `limit` 25-30.
- **Giới hạn quan trọng của vidIQ**: với ngôn ngữ khác tiếng Anh, vidIQ chỉ quét **6 tháng gần nhất**. Mọi kết quả đều đăng từ 2026-06-07 đến 2026-12-03. Vì vậy "oneYear" và "sixMonths" cho ra cùng một khung. Em **không chạy thêm lượt sixMonths** (sẽ trùng 100%), mà dùng số lượt đó để thử từ khóa thứ hai cho các cụm bị nhiễu.
- "Breakout" (hệ số bứt phá) = lượt xem của video / lượt xem điển hình của kênh. 10x nghĩa là gấp 10 lần mức thường của kênh.
- Số người đăng ký (subs) là số vidIQ ghi lúc quét. Có kênh bị ghi cũ (ví dụ Sternenakte ghi 987 subs).

### 1.2 Truy vấn chính xác (24 lượt gọi vidIQ, 1 lượt lỗi)
| # | Cụm | Từ khóa (tiếng Đức) | Kết quả liên quan |
|---|---|---|---|
| 1 | Apollo | `Apollo Mondlandung Dokumentation` | 1/25 (rất nhiễu) |
| 2 | Apollo 13 | `Apollo 13 Beinahe-Katastrophe im All` | 4/25 |
| 3 | Shuttle | `Challenger Columbia Space Shuttle Unglück` | 1/25 |
| 4 | Liên Xô | `sowjetische Raumfahrt Kosmonauten Gagarin Sojus` | 3/25 |
| 5 | Apollo 13 | `Apollo 13` | 9/25 |
| 6 | Shuttle | `Challenger Katastrophe` | 1/25 |
| 7 | Liên Xô | `Kosmonaut` | 0/25 (toàn tin WELT Space, game) |
| 8 | Apollo | `Mondlandung` | 1/29 (gần như toàn rác) |
| 9 | Chiến tranh lạnh | `Wettlauf ins All Kalter Krieg USA gegen Sowjetunion` | 0/25 (toàn tin chiến sự Ukraine) |
| 10 | Trạm vũ trụ | `Raumstation Mir Skylab ISS Geschichte` | 1/25 |
| 11 | Sao Hỏa | `Mars Rover NASA Mission` | 3/25 + 3 video giật tít |
| 12 | Tàu thăm dò | `Voyager Raumsonde` | 8/28 (lẫn Star Trek Voyager) |
| 13 | Kính thiên văn | `James Webb Hubble Teleskop Geschichte` | 9/24 (không video nào kể lịch sử) |
| 14 | Động vật | `Tiere im Weltall Laika Affen Raumfahrt` | **lỗi máy chủ**, không có dữ liệu |
| 15 | Đức/ESA | `deutsche Astronauten ESA Raumfahrt Geschichte` | 1/25 |
| 16 | V2 | `V2 Rakete Peenemünde Wernher von Braun` | 2/24 |
| 17 | Động vật | `Hündin Laika Tiere im All` | 0/24 (toàn video chó nuôi) |
| 18 | Bí ẩn | `mysteriöses Signal aus dem All NASA` | 8/24 |
| 19 | Shuttle | `Space Shuttle Columbia Absturz Astronauten` | 1/25 (Challenger, không có Columbia) |
| 20 | Liên Xô | `Juri Gagarin erster Mensch im All` | 0/24 |
| 21 | Liên Xô | `Kosmonauten starben im All Sowjetunion vertuscht` | 2/24 |
| 22 | Thảm họa chung | `Raumfahrt Unglück Dokumentation NASA Fehler` | 0/25 |
| 23 | Kênh | `vidiq_channel_videos` Sternenakte (UC5rjGaEcdm-RmuRKcUD1y0A), popular | 7 video |
| 24 | Kênh | `vidiq_channel_videos` Kosmos Archiv (UCnllo8zC7yMAaBt4DrrnHWg), popular | 13 video |

### 1.3 Bộ lọc đã áp
Đã loại: tin thời sự dưới khoảng 8 phút (tagesschau, WELT, BILD, :newstime, SAT.1 Bayern), bản tin vũ trụ định kỳ (SENKRECHTSTARTER "SPACE NEWS"), let's play và game (Space Engineers, No Man's Sky, Moon Sweepers, MSFS), phim truyện (Forsaken), chính trị/Apollo News, chiêm tinh, và các kết quả không liên quan bị từ khóa kéo vào. Video "Doku zum Einschlafen" (phim tài liệu ru ngủ) dài trên 60 phút được tách riêng ở mục 3.14.

**Lưu ý trung thực**: tìm kiếm của vidIQ cho tiếng Đức rất nhiễu. Từ khóa đơn ("Mondlandung", "Kosmonaut") gần như vô dụng. Từ khóa dạng câu ("Was die Apollo-Astronauten…") cho kết quả tốt hơn. Nhiều cụm có **mẫu cực mỏng (0-2 video)**. Không có kết quả không có nghĩa chắc chắn là không có nhu cầu. Có thể chỉ là vidIQ không bắt được, hoặc chưa ai làm trong 6 tháng qua.

---

## 2. Bảng xếp hạng cụm đề

Thứ hạng là **suy luận** của em. Nó gộp 4 yếu tố: số liệu, độ khớp với format tư liệu thật 25-30 phút, độ bão hòa, và kho video NASA. Các cột số là **sự thật** lấy từ vidIQ (sau lọc). "Kênh" = số kênh khác nhau. "AI" = tỷ lệ video có nhãn AI của YouTube (đa số video chưa được vidIQ kiểm nhãn, nên con số này là mức tối thiểu).

| Hạng | Cụm | Số outlier liên quan | Median views | Max views | Median breakout | Thời lượng điển hình | AI | Kênh | Đánh giá ngắn |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Apollo / Mặt Trăng (chuyện phi hành gia) | 14 | 19,9K | 342,8K | 8,5x | ~25 phút (8 phút đến 1h44) | 2/14 | 9 | Mạnh nhất về số và breakout. Riêng đề Charles Duke đã bão hòa |
| 2 | Voyager và tàu thăm dò | 8 (+3 tin, +3 ru ngủ) | 16,3K | 120,7K | 9,1x | ~22 phút | 2/8 | 5 | Có móc tin tức lớn. Đầy giật tít "NASA bestätigt". Sternenakte đã làm |
| 3 | Challenger / thảm họa tàu con thoi | 2 | 28,8K | 51,4K | 2,35x | 32-37 phút | 0/2 | 2 | Mẫu mỏng nhưng ít người làm. Kênh 824 subs đạt 51K |
| 4 | Liên Xô / phi hành gia Liên Xô | 4 | 11,6K | 46,5K | 9,5x | 44 phút đến 1h01 | 0/4 | 2 | Ít đối thủ, breakout cao. Gagarin, Sojus 11, Leonow: 0 video |
| 5 | V2 / Peenemünde / von Braun | 2 | 205K | 342,8K | 2,25x | 10-47 phút | 1/2 | 2 | ARTE thắng lớn. Đề nhạy cảm, phải kể kèm phê phán |
| 6 | Sao Hỏa (rover, sứ mệnh) | 2 lõi (+1 bí ẩn, +3 giật tít) | 109K | 112,1K | ~9x (0,6x và 17x) | 13-51 phút | 0/2 | 2 | Mẫu mỏng. Opportunity và Mars 3 đã bị Sternenakte làm |
| 7 | Đức / ESA / phi hành gia Đức | 1 lõi (+1 thời sự SWR) | 85,9K | 267,8K (SWR) | 4,4x | 20 phút | 0 | 2 | Gần như trống. Góc "người Đức" giúp tiêu đề (xem 3.1) |
| 8 | Bí ẩn / tín hiệu lạ (*kề ngách, rủi ro giật tít*) | 8 | 75K | 159,4K | 3,45x | ~12 phút | 2/8 | 7 | Nhiều view nhưng toàn giật tít, trái luật cứng số 7 |
| 9 | Trạm vũ trụ (Mir, Skylab, ISS) | 1 lõi | 13,5K | 13,5K | 3,1x | 49 phút | 0 | 1 | Gần trống. Riêng con nhện Skylab của Sternenakte đạt 679K |
| 10 | Động vật trong vũ trụ | 0 qua tìm kiếm (lỗi + nhiễu) | n/a | 679K (Sternenakte, ngoài tìm kiếm) | n/a | 12-19 phút | n/a | n/a | Trái chiều: một cú nổ lớn, còn bản sao của Kosmos Archiv thì dưới 650 view |
| 11 | Hubble / James Webb | 9 (toàn tin khám phá, 0 lịch sử) | 5,6K | 47,4K | 3,7x | 10-31 phút | 1/9 | 6 | Không ai kể lịch sử (ví dụ gương Hubble lỗi). Toàn giật tít |
| 12 | Apollo 13 và các lần suýt hỏng | 1 (dạng phim "20 Dinge") | 35K | 35K | 1,5x | 9 phút | 0 | 1 | **Không có phim tài liệu nào** trong 6 tháng. Là khoảng trống hoặc là không có cầu, chưa rõ |
| 13 | Cuộc đua vũ trụ / Chiến tranh lạnh | 0 | n/a | n/a | n/a | n/a | n/a | 0 | Từ khóa bị tin chiến sự Ukraine lấn át. Không có dữ liệu |

---

## 3. Video hàng đầu theo từng cụm

Định dạng: videoId | tiêu đề (nghĩa tiếng Việt) | kênh | subs | views | breakout | thời lượng | ngày đăng.

### 3.1 Apollo / Mặt Trăng
1. `5QpGaMpSXiU` | *Was die Apollo-Astronauten wirklich auf dem Mond sahen – und warum Deutschland mitflog* (Phi hành gia Apollo thật sự thấy gì trên Mặt Trăng, và vì sao nước Đức "bay cùng") | Kosmos Archiv | 4,3K | 71,5K | **241x** | 40:37 | 2026-11-17
2. `sNQBmSzyiEI` | *Nazi Space Race: Die dunkle Seite der Mondlandung* (Cuộc đua vũ trụ của Quốc xã: mặt tối của cuộc đổ bộ Mặt Trăng) | ARTEde | 2,8M | 342,8K | 1,4x | 46:33 | 2026-09-14
3. `Y-vd0QA0a5Y` | *Warum die NASA nach 1972 nie wieder Astronauten zum Mond schickte* (Vì sao sau 1972 NASA không bao giờ đưa người lên Mặt Trăng nữa) | Kosmos Archiv | 4,3K | 49,8K | 19x | 40:33 | 2026-11-23

Các video đáng chú ý khác: `SFh9yk0QFYM` *Mit 91 verrät Apollo-Astronaut Duke…* (Ở tuổi 91, phi hành gia Duke tiết lộ…) Kosmos Archiv 23,4K, 42x, 24:19 · `xfv6-1STix0` *Was Apollo-Astronauten nachts auf dem Mond erlebten* (Phi hành gia Apollo trải qua gì ban đêm trên Mặt Trăng) 22,4K, 8,3x, 26:33 · `UB9L68AkXYI` Duke, Oh Großartig! (13,8K subs) 33,2K, 3,7x, 30:41 · `TSAq8CW8UyM` Duke, AstroWissen (8K subs) 14,9K, 4,9x · `0M7PZNqm9As` Duke, Kosmos Archiv 7,9K, 49x · `EGX0ioImp6I` Unbekannte Chronik (1,1K subs) 3K, 13x, 41:21 · `b9TpjK7LDfo` *Die LETZTE Reise zum Mond: Was die NASA wirklich fand!* (Chuyến cuối lên Mặt Trăng: NASA thật sự tìm thấy gì) Doku Deutschland 17,3K, 7x, 1:44:19 · `hfQIOjwrc14` Mission Kosmos (153 subs, nhãn AI) 6,9K, 8,7x.
Móc tin tức: Charles Duke tròn 91 tuổi (tháng 10/2026). Có làn sóng video về Duke trong tháng 6 và tháng 11/2026.

### 3.2 Apollo 13 và các lần suýt hỏng
1. `ohVuIAExgfA` | *20 DINGE, die du über APOLLO 13 NICHT wusstest* (20 điều bạn chưa biết về Apollo 13, góc phim Hollywood) | Lussorich Movie DE | 16,1K | 35K | 1,5x | 8:48 | 2026-07-07
Không có phim tài liệu Apollo 13 tiếng Đức nào lọt vào danh sách outlier 6 tháng qua.

### 3.3 Challenger / Columbia
1. `Qd2BHBN286E` | *Wie Boisjoly die NASA vor dem Gummiring warnte* (Kỹ sư Boisjoly đã cảnh báo NASA về vòng đệm cao su như thế nào) | Akte Ernstfall | **824** | 51,4K | 1,9x | 31:42 | 2026-10-23
2. `hJEc3TpaoZI` | *Dinge über die Challenger Katastrophe, die Sie umhauen werden* (Những điều về thảm họa Challenger sẽ làm bạn sửng sốt) | Oh Großartig! | 13,8K | 6,2K | 2,8x | 36:58 | 2026-09-27
3. (Kề ngách, giật tít) `yEh3FTRuH84` | *Riesen-Alien an Bord des Space Shuttle* (Người ngoài hành tinh khổng lồ trên tàu con thoi) | Mystery Files | 66,7K | 37,9K | 3,4x | 14:20
Ghi chú: Akte Ernstfall là kênh "thảm họa kỹ thuật". Video *Wie Amerika eine unnötige Atomkatastrophe auslöste* (Mỹ đã gây ra một thảm họa hạt nhân không đáng có) của kênh này đạt 45,7K. Đây là đối thủ có format gần nhất với Raumzeugen: phim dài khoảng 30 phút, kể chuyện điều tra.

### 3.4 Liên Xô / phi hành gia Liên Xô
1. `P6znuIZJ2dU` | *TERESCHKOWA IM ALL: „Das dürfte es nicht geben!"* (Tereshkova trên quỹ đạo: "Chuyện này lẽ ra không thể xảy ra!") | Geheimakte UdSSR (KZ) | 1K | 46,5K | 11x | 1:01:28 | 2026-11-04
2. `TElOP-4x25k` | *Schwanger aus dem All? Soll der KGB das 60 Jahre vertuscht haben?* (Mang thai từ vũ trụ? KGB đã che giấu suốt 60 năm?) | Geheimakte UdSSR | 1K | 18,4K | 8x | 49:59 | 2026-11-07
3. `UEXS27uGL0Q` | *Das 100-Tonnen-Raketenmonster der Sowjetunion, das niemand finden konnte* (Quái vật tên lửa 100 tấn của Liên Xô mà không ai tìm thấy) | Waffenchronik | 2,4K | 4,8K | 13x | 43:40 | 2026-09-07
Kề ngách: `1O8EGEDlfCc` Fritz Meinecke xem lại chuyến thám hiểm tàu Buran ở Kazakhstan, 221,8K, 0,9x (dạng reaction, không đếm vào thống kê). Gagarin, Sojus 11, Leonow, Komarov: **0 kết quả**.

### 3.5 Cuộc đua vũ trụ / Chiến tranh lạnh
Không có video vũ trụ nào. Kề ngách: `gUrxsgjp8rU` *Die U-2 stürzte 1960 über dem Ural ab…* (Máy bay U-2 rơi trên dãy Ural năm 1960…) | Dr. Stefan Brückner | 1,8K | 13,6K | 17x | 34:55. Video này cho thấy chuyện điệp viên Chiến tranh lạnh có cầu.

### 3.6 Trạm vũ trụ
1. `LF0zXtXoe0A` | *Wie China die modernste Raumstation der Welt baute! … Tiangong* (Trung Quốc xây trạm vũ trụ hiện đại nhất thế giới như thế nào) | Shah Cyrux | 15,7K | 13,5K | 3,1x | 48:59 | 2026-07-04
Ngoài tìm kiếm: `5gGPCWzLWMQ` Sternenakte *Die NASA schickte eine Spinne ins All…* (NASA đưa một con nhện lên vũ trụ…, chuyện Skylab 1973) 679K, 3,73x, 11:47. Kề ngách: `GMe8rv3zL_g` *Iridium: … die größte Tech-Pleite* (Iridium: vụ phá sản công nghệ lớn nhất) | Am Werkstor | 3,5K | 20,4K | 30x | 47:20.

### 3.7 Sao Hỏa
1. `ig03OHebBnw` | *Die gespenstischen letzten Bilder des Mars-Rovers Opportunity* (Những hình ảnh cuối cùng rợn người của xe tự hành Opportunity) | Sternenakte | (987, số cũ) | 112,1K | 0,6x | 12:42 | 2026-11-07
2. `pvE5AYcJT8Q` | *MENSCHEN AUF DEM MARS: Wie Roboter den Weg … bereiten* (Con người trên Sao Hỏa: robot dọn đường ra sao) | WELT Space | 59,2K | 106,7K | 17x | 51:04 | 2026-08-30
3. (Kề ngách) `D1i83fvzGnA` | *UAP auf dem Mars? – Rover Curiosity fotografiert Objekt* (Vật thể bay không xác định trên Sao Hỏa? Curiosity chụp được một vật thể) | LPIndie | 216K | 62K | 3,5x | 10:45
Giật tít, ít view: SONNENSEITE *NASA entdeckt pyramidengroße Struktur auf dem Mars* (NASA phát hiện cấu trúc to bằng kim tự tháp trên Sao Hỏa) 1,7K và *Forscher entdecken ein Tier auf dem Mars* (Nhà nghiên cứu phát hiện một con vật trên Sao Hỏa) 2,3K, dù kênh có 1,5M subs.

### 3.8 Voyager và tàu thăm dò
1. `LsDVhmTBoKA` | *NASA bestätigt: Voyager 1 empfängt Signale aus dem tiefen interstellaren Raum* (NASA xác nhận: Voyager 1 nhận tín hiệu từ không gian liên sao) | Beweis | 2,5K | 120,7K | **212x** | 17:46 | 2026-08-12 | **nhãn AI, giật tít**
2. `wVgo8xOs3BA` | *MERKUR, VENUS UND MARS: Raumsonden auf spektakulären Missionen* (Sao Thủy, Sao Kim, Sao Hỏa: những sứ mệnh ngoạn mục của tàu thăm dò) | WELT Space | 59,2K | 61,3K | 3,5x | 52:03 | 2026-10-07
3. `yQe9GY_3H_A` | *Voyager 2 schaffte, was Voyager 1 nie konnte – und veränderte alles* (Voyager 2 làm được điều Voyager 1 không làm được, và thay đổi tất cả) | Beweis | 2,5K | 38K | 1,9x | 30:28 | 2026-07-31
Các video khác: `-7g0W98SG7I` *VOYAGER 1 tat etwas UNMÖGLICHES* (Voyager 1 đã làm điều không thể) Quantenschwelle (ES) 18,3K, 15x · `3C-EQF5-k88` *NASA BESTÄTIGT: Voyager 2 empfängt ein Signal…* (NASA XÁC NHẬN: Voyager 2 nhận được tín hiệu…) KOSMISCHER ALARM (1,1K subs) 14,2K, 30x · `WbJmq1DIg60` Beweis 6,8K, nhãn AI.
Ngoài tìm kiếm: Sternenakte `ebiJfaQXHCA` *Voyager 1 fliegt seit 49 Jahren … ohne zusammenzustoßen* (Voyager 1 bay 49 năm không va phải thứ gì) 251,6K, 8:57 · `h5Sm1KUAcwY` Voyager một ngày ánh sáng 58,4K. Tin tức: tagesschau `uUy4BBACeGU` 302,7K, WELT `YxuLlDVjg2o` 152,6K (cả hai ngày 2026-11-18).

### 3.9 Hubble / James Webb
1. `dBE6eYX6tYM` | *NASAs neues ROMAN Teleskop hat sein erstes Foto gemacht – und es sieht seltsam aus* (Kính Roman mới của NASA chụp ảnh đầu tiên, và nó trông lạ) | Mission Kosmos | 153 | 47,4K | 13x | 12:08 | 2026-11-15 | nhãn AI
2. `WKLy4n5zGHQ` | *Die schönsten James Webb Zooms, Teil 2* (Những cú zoom James Webb đẹp nhất, phần 2) | Dein Universum | 36,2K | 17,9K | 3,9x | 17:20 | 2026-11-28
3. `lqwnh62_fOM` | *Wissenschaftler sind von den neuesten Bildern des Vera-Rubin-Teleskops verblüfft!* (Giới khoa học sững sờ trước ảnh mới của kính Vera Rubin) | Beweis | 2,5K | 16K | 19x | 26:00 | 2026-08-15
Không video nào kể **lịch sử** Hubble hay JWST (gương lỗi 1990, sứ mệnh sửa chữa, các lần hoãn phóng JWST).

### 3.10 Động vật trong vũ trụ
Tìm kiếm không cho kết quả (1 lượt lỗi máy chủ, 1 lượt toàn video chó nuôi). Dữ liệu duy nhất đến từ danh sách kênh:
- Sternenakte `5gGPCWzLWMQ` Spinne (con nhện) 679K, 3,73x, 11:47.
- Kosmos Archiv sao chép cùng chủ đề: `gTkMkNAQeyg` Spinne 604 view · `Maf4EQW6iHw` *Wo sind Laika und ihre Kapsel heute?* (Laika và khoang tàu của nó giờ ở đâu?) 498 view · `OLsZlI5lM-Q` tinh tinh Ham 326 view · `IC8dla3RcQo` *2.000 Quallen* (2.000 con sứa) 632 view.

### 3.11 Đức / ESA / phi hành gia Đức
1. `q3aEZ1aCx4U` | *Warum Europas genialstes Raumschiff pleiteging (Und wie es jetzt aufersteht)* (Vì sao con tàu vũ trụ thiên tài nhất châu Âu phá sản, và nay nó hồi sinh ra sao; nói về Hermes) | Mars Chroniken (AT) | 64,2K | 85,9K | 4,4x | 20:05 | 2026-07-07
2. (Thời sự) `rZuDmU7xFJo` | *Kampf gegen SpaceX: Die Frau, die Europas Raumfahrt retten will* (Đấu với SpaceX: người phụ nữ muốn cứu ngành vũ trụ châu Âu) | SWR Doku | 686K | 267,8K | 1,6x | 1:21:06 | 2026-10-22
3. (Kề ngách, phỏng vấn) `AYvX4AA1hnY` | *Raumfahrt im Rollstuhl – mit Michaela Benthaus* (Bay vào vũ trụ trên xe lăn) | Ali Hackalife | 6K | 121K | 28x | 2:00:43
Lịch sử Sigmund Jähn, Ulf Merbold, Spacelab D1/D2: **0 kết quả**. Chi tiết đáng giữ: video số 1 của cụm Apollo thêm "und warum Deutschland mitflog" (và vì sao nước Đức bay cùng) vào tiêu đề và đạt 241x.

### 3.12 V2 / Peenemünde / von Braun
1. `sNQBmSzyiEI` | *Nazi Space Race: Die dunkle Seite der Mondlandung* | ARTEde | 2,8M | 342,8K | 1,4x | 46:33 | 2026-09-14
2. `64yGwg1y87s` | *Sie fragten, warum Wernher von Braun sich den Amerikanern ergab. Die Antwort hatte drei Teile.* (Người ta hỏi vì sao von Braun đầu hàng người Mỹ. Câu trả lời có ba phần) | Feldarchiv (AT) | 1,2K | 67,7K | 3,1x | 10:00 | 2026-11-23 | **nhãn AI**

### 3.13 Bí ẩn / tín hiệu lạ (kề ngách, rủi ro giật tít)
1. `Fav8AQPvnok` | *WIR HABEN EIN SIGNAL EMPFANGEN! … „Es kommt aus EINEM ANDEREN UNIVERSUM!"* (Chúng ta đã nhận được tín hiệu! "Nó đến từ vũ trụ khác!") | Astro-Tim | 432K | 159,4K | 0,7x | 12:42 | 2026-09-10
2. `-ffzX9Arf1w` | *Schon wieder ein Signal aus dem Nichts – irgendetwas stimmt da draußen nicht* (Lại một tín hiệu từ hư không, có gì đó không ổn ngoài kia) | Entropy | 159K | 139,8K | 1,2x | 11:59 | 2026-10-28
3. `LsDVhmTBoKA` | Voyager "NASA bestätigt" | Beweis | 2,5K | 120,7K | 212x | nhãn AI (xem 3.8)
Các video khác: `LGUujrhI08w` LPIndie SETI 87,9K (2026-12-01) · `EhTn5hQvKIE` *Falcon Lake, Socorro … UFO-Akten* (Hồ sơ UFO Falcon Lake, Socorro…) Subtile Mysterien TV 27,3K, 73x, nhãn AI.

### 3.14 Format riêng: "Doku zum Einschlafen" (phim tài liệu ru ngủ, trên 60 phút). Không trộn vào bảng trên
13 video. Median khoảng 3,6K view. Max 85,9K (`EOH-D0so2QQ`, Universum Mysterien (TR), 1:33:29, 6,8x). Các kênh: Universum Mysterien (TR), Späte Wissenschaft (TR), Nachtflug Kosmos (BR), Kosmos zum Einschlafen (BR), Schlummernde Geheimnisse (BR), Schlaf auf Science (BR), Wissenschaft und Schlaf, Wissenschaft der Nacht. Gần như toàn kênh đặt ở nước ngoài, nhắm khán giả Đức. Đề tài thiên về khoa học giả định ("1.000 Jahre im Weltraum", tức 1.000 năm trong không gian), không phải lịch sử.

---

## 4. Lịch móc tin tức

### 4.1 Đã thấy trong dữ liệu (sự thật)
| Ngày | Sự kiện | Bằng chứng |
|---|---|---|
| 2026-06 và 2026-11 | Charles Duke (Apollo 16) tròn 91 tuổi | 6 video "Duke verrät…" (Duke tiết lộ…) từ 4 kênh |
| 2026-08-12 | Nhật thực ở Đức | planet schule 93,8K, 175x |
| khoảng 2026-09-03 | Kính Nancy Grace Roman được phóng | WELT Space 139K, 20x. Mission Kosmos 47,4K |
| 2026-09-07 đến 09 | Isar Aerospace (Đức) lên được quỹ đạo | DW *Deutschland erreicht Orbit* (Nước Đức lên quỹ đạo) 105,9K |
| 2026-10-15 đến 20 | Phóng MMX (Nhật) kèm xe tự hành Idefix của DLR/CNES lên mặt trăng Phobos | tagesschau 234,6K. WELT Space 46K. DLR |
| 2026-11-15 | Starship được bắt lại từ quỹ đạo (chuyến bay 15) | tagesschau, :newstime, SENKRECHTSTARTER |
| **2026-11-18** | **Voyager 1 cách Trái Đất đúng một ngày ánh sáng** | tagesschau 302,7K. WELT 152,6K. WELT Space 151,7K. Sternenakte 58,4K |
| 2026-11-23 | Tin Nga định đưa vũ khí hạt nhân lên vũ trụ | WELT 101,9K, WELT Space 65,3K |
| 2026-11-30 | Isar Aerospace ra mắt tên lửa 101 m và nhà máy mới | SAT.1 Bayern 103K, 147x. BR24 70K |

### 4.2 Ngày kỷ niệm sắp tới (suy luận từ kiến thức chung, **cần kiểm dữ kiện trước khi dùng**)
- 2027-01-27: 60 năm vụ cháy Apollo 1.
- 2027-01-28 và 2027-02-01: 41 năm Challenger, 24 năm Columbia (không phải năm tròn).
- 2027-04-12: Gagarin (66 năm). 2027-04-24: **60 năm Sojus 1, Komarov tử nạn**.
- 2027-06-30: 56 năm Sojus 11.
- **2027-10-04: 70 năm Sputnik**. **2027-11-03: 70 năm Laika (Sputnik 2)**. Đây là hai mốc tròn lớn nhất năm 2027.
- Voyager 2 và Voyager 1 tròn 50 năm vào 2027-08-20 và 2027-09-05. Gần như chắc chắn sẽ thành làn sóng tin tức, nhưng Sternenakte đã chiếm đề Voyager.

---

## 5. Đề đã bão hòa và đề nên tránh

1. **"Was Charles Duke wirklich auf dem Mond sah"** (Charles Duke thật sự thấy gì trên Mặt Trăng): ít nhất 6 video từ 4 kênh trong 6 tháng (Kosmos Archiv có 4 bản). Hai bản ra sau cùng chỉ đạt 1,8K và 7,9K. Tránh.
2. **"NASA BESTÄTIGT: Voyager … Signal"** (NASA xác nhận: Voyager… tín hiệu): Beweis, KOSMISCHER ALARM, Sonnenseite Mysteriös. Đúng kiểu giật tít mà luật cứng số 7 cấm. Tránh.
3. **"James Webb entdeckte etwas Erschreckendes/Unmögliches"** (James Webb phát hiện điều đáng sợ, điều không thể): Beweis, Das wertvolle Gut (MX), Kosmos Archiv, Das Kosmische Auge, SONNENSEITE. Nhiều kênh nhỏ, median khoảng 5K. Tránh.
4. **Sao Hỏa kiểu "NASA entdeckt Pyramide/Tier"** (NASA phát hiện kim tự tháp, con vật): kênh 1,5M subs mà chỉ được 1,7-2,3K. Khán giả không còn mua kiểu này. Tránh.
5. **Phim ru ngủ 90 phút về vũ trụ**: hơn 8 kênh ở TR/BR, median 3,6K. Không hợp format của Raumzeugen.
6. **Đề Sternenakte đã làm** (theo luật dự án): Voyager 1 (2 video), Opportunity, Mars 3, Psyche, nhện trên Skylab, SpaceX.
7. **Đề Kosmos Archiv đã làm**: Duke (4 bản), Apollo "thật sự thấy gì / có Đức bay cùng", "vì sao sau 1972 không quay lại Mặt Trăng", Apollo về đêm, "tiếng nhạc" Apollo 10, Laika, Ham, sứa, nhện, JWST (2 bản). Tất cả đăng từ 2026-11-11 đến 2026-11-26, nghĩa là kênh mới khoảng 1 tháng, đặt ở BR, ra rất dày (khoảng 1 video mỗi ngày).
8. **Dấu hiệu "trang trại nội dung" (content farm) nước ngoài**: nhiều kênh outlier đặt ở BR, TR, MX, ES, KZ và có subs rất thấp (153 đến 2,5K). Ít nhất 9 video có nhãn AI. Thị trường đang bị đổ vào các video AI giọng Đức. Lợi thế của Raumzeugen là **tư liệu thật và kiểm dữ kiện**.

---

## 6. Sự thật và suy luận

### 6.1 SỰ THẬT (số liệu vidIQ, quét ngày 2026-12-04)
- F1. Khung dữ liệu thực tế là 6 tháng (2026-06-07 đến 2026-12-03), do giới hạn của vidIQ với ngôn ngữ khác tiếng Anh.
- F2. Video outlier mạnh nhất trong ngách lịch sử vũ trụ là `5QpGaMpSXiU` (Kosmos Archiv, 4,3K subs): 71,5K view, breakout 241x, dài 40:37.
- F3. Ba video 40 phút của Kosmos Archiv (71,5K, 49,8K, 22,4K ở bản 26 phút) vượt xa các video 15-20 phút của chính kênh này (326 đến 3,4K view).
- F4. Sternenakte: nhện 679K, Voyager 251,6K, Opportunity 112,1K, Voyager một ngày ánh sáng 58,4K, Psyche 52,7K, Mars 3 36K, SpaceX 1,4K. Tất cả dài 9-12 phút.
- F5. Đề động vật: Sternenakte (nhện) 679K. Bốn bản của Kosmos Archiv (nhện, Laika, Ham, sứa) đều dưới 650 view.
- F6. Challenger: Akte Ernstfall (824 subs) đạt 51,4K với video dài 31:42 về Boisjoly. Columbia: 0 video.
- F7. Liên Xô: Geheimakte UdSSR (1K subs, KZ) đạt 46,5K và 18,4K với video dài 50-61 phút. Gagarin, Sojus 11, Leonow: 0 video.
- F8. Apollo 13, cuộc đua vũ trụ, phi hành gia Đức, lịch sử Hubble: 0 phim tài liệu outlier trong khung dữ liệu.
- F9. Ngày 2026-11-18 (Voyager một ngày ánh sáng) tạo ít nhất 4 video trên 58K view trong vòng 1 tuần.
- F10. Ít nhất 9 video trong mẫu có nhãn AI. Các video giật tít "NASA bestätigt" có breakout cao (212x, 30x) nhưng đều từ kênh dưới 2,5K subs.

### 6.2 SUY LUẬN (ý kiến của em, cần Sếp cân nhắc)
- I1. **Độ dài 25-40 phút đang thắng** ở các kênh nhỏ (Kosmos Archiv, Akte Ernstfall, Geheimakte UdSSR). Điều này ủng hộ format 25-30 phút của Raumzeugen. Còn Sternenakte thắng bằng 9-12 phút với một đề lạ. Cả hai đường đều chạy được.
- I2. **Khoảng trống tốt nhất** là thảm họa và suýt-hỏng kể theo kiểu điều tra (Challenger/Boisjoly, Apollo 1, Apollo 13, Sojus 1, Sojus 11, Columbia, Mir 1997). Có bằng chứng cầu: Akte Ernstfall đạt 51K chỉ với 824 subs. Gần như không có đối thủ. Kho NASA dày. Khớp DNA "suýt hỏng, thảm họa".
- I3. **Liên Xô** là khoảng trống thứ hai: breakout cao, chỉ 1-2 kênh làm, mà làm theo kiểu "KGB vertuscht" (KGB che giấu). Một bản kể đúng sự thật bằng tư liệu Roscosmos/Net-Film sẽ khác biệt. Rủi ro: bản quyền tư liệu Liên Xô phải kiểm kỹ, vì không phải tư liệu nào cũng thuộc phạm vi công cộng như NASA.
- I4. **Apollo** có cầu lớn nhất, nhưng phải tránh góc "Duke/thật sự thấy gì". Góc khác hợp lệ: người Đức trong Apollo (đội von Braun, kèm phê phán), Apollo 1, Apollo 13 kể bằng âm thanh gốc từ trung tâm điều khiển.
- I5. **Góc "người Đức"** trong tiêu đề ("und warum Deutschland mitflog", và vì sao nước Đức bay cùng) có thể là đòn bẩy click cho khán giả DACH (Đức, Áo, Thụy Sĩ). Mới có 1 điểm dữ liệu, cần thử thêm.
- I6. **Mốc 70 năm Sputnik và Laika (10-11/2027)** cùng **50 năm Voyager (8-9/2027)** là hai làn sóng tin tức lớn nhất năm tới. Nên chuẩn bị trước 4-6 tuần. Đề Laika đã có bản thử ở `pilot/laika/`.
- I7. Cụm bí ẩn và James Webb có view nhưng lệch DNA và trái luật cứng số 7. Chỉ nên dùng làm "móc" trong một câu chuyện có thật (ví dụ tín hiệu "Wow!" năm 1977 kể trung thực), không làm cụm chính.
- I8. Mẫu nhỏ: trừ Apollo (14 video) và Voyager (8 video), mọi cụm có từ 0 đến 4 video. Thứ hạng từ hạng 3 trở xuống chỉ là định hướng. Nên kiểm thêm bằng `vidiq_keyword_research` (lượng tìm kiếm) hoặc dò kênh tiếng Anh cùng đề (thị trường EN thường đi trước DE).
