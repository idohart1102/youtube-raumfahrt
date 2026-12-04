# Dữ liệu đợt 2 (2026-12-04): so sánh thắng và thua trong cùng kênh, các lần đổi tiêu đề và thumbnail, kiểm độ tin của điểm vidIQ

Lệnh vidIQ đã dùng:
- `title_thumbnail_wins` ×4
- `outliers` (kênh dưới 60k sub)
- `channel_videos` ×6
- `get_images` 10 cái
- `score_thumbnail` ×6
- `comment_insights` ×2

Tổng khoảng 110 credit.

## A. Cùng kênh, cùng phong cách, khác đề: view chênh 100-800 lần
Trong mỗi kênh dưới đây, thumbnail và giọng tiêu đề gần như giống hệt nhau giữa các video. Vậy chênh lệch view chủ yếu đến từ **đề và góc kể**.

### Akte Ernstfall (824 sub, faceless, lịch sử quân sự và thảm họa, thumbnail AI có băng chữ đỏ)
| Tiêu đề | Nghĩa | View |
|---|---|---|
| Schwarzer Donnerstag als die US Bomber über Schweinfurt starben | Thứ Năm đen, khi máy bay ném bom Mỹ bị bắn rơi trên Schweinfurt | **335k** |
| Sie verflogen sich über Hessen und verloren in sechs Minuten 25 von 35 Bombern | Họ bay lạc trên bang Hessen và mất 25/35 máy bay ném bom trong 6 phút | **86k** |
| Warum 450 Schiffe Iwo Jima nicht in fünf Tagen erobern konnten | Vì sao 450 tàu không chiếm nổi Iwo Jima trong 5 ngày | 61k |
| 100 deutsche Jäger stießen in die Lücke des Bomberstroms | 100 tiêm kích Đức lao vào khe hở của đoàn máy bay ném bom | 57k |
| Wie Boisjoly die NASA vor dem Gummiring warnte | Boisjoly đã cảnh báo NASA về vòng đệm cao su thế nào (Challenger) | **51k** |
| Neun junge Soldaten starben bei einer Übung | Chín lính trẻ chết trong một cuộc diễn tập | 397 |
| In 69 Sekunden tot und die Air Force gab dem Piloten die Schuld | Chết trong 69 giây, Không quân đổ lỗi cho phi công | 976 |
| Was von Amerika in Deutschland bleibt | Những gì của Mỹ còn lại ở Đức | 798 |

Nhận xét:
- Hai video lớn nhất có **địa danh Đức** (Schweinfurt, Hessen).
- Video thua là chuyện Mỹ ít người biết, hoặc tiêu đề mơ hồ.
- Challenger (51k) thắng nhờ đề lớn, lại có tên người (Boisjoly) và vật cụ thể (Gummiring, vòng đệm cao su).

### Die versiegelte Akte (298 sub, tiêu đề in hoa toàn bộ, chuyện Liên Xô)
| Tiêu đề | View |
|---|---|
| GAGARINS WITWE SCHWIEG 50 JAHRE: ER WAR NICHT DER ERSTE IM ALL (vợ góa Gagarin im lặng 50 năm: ông không phải người đầu tiên) | **53k**. Đây là thuyết âm mưu sai sự thật |
| SOJUS 11: DREI KOSMONAUTEN, EINE PERFEKTE LANDUNG – UND DREI LEICHEN | 22k |
| DER SOWJETISCHE OFFIZIER, DER DEN DRITTEN WELTKRIEG VERHINDERTE (Petrow) | 8,7k |
| SALYUT 7 – WIE ZWEI KOSMONAUTEN EINE TOTE RAUMSTATION … WIEDERERWECKTEN | 4,5k |
| TERESCHKOWA VERBARG DIES BEI DER LANDUNG \| KGB SUCHTE 60 JAHRE | 282 |
| DIE NEDELIN-KATASTROPHE: 78 TOTE AUF DER STARTRAMPE … | 757 |
| KAPUSTIN JAR / TUNGUSKA / TSCHERNOBYL … | 86-277 |

Nhận xét:
- Đề Liên Xô chỉ ăn khi có tên rất nổi tiếng (Gagarin, Sojus 11).
- Tên ít người biết (Nedelin, Kapustin Jar) không ăn, dù tiêu đề cũng giật.
- Video ăn nhất lại sai sự thật. Mình không đi đường này.

### Mission Unendlichkeit (490 sub)
| Tiêu đề | View |
|---|---|
| Was, wenn Apophis die Erde trifft? Forscher berechneten mögliche Einschlagsorte | **227k** |
| New Horizons hat Pluto zum ersten Mal gesehen – und es ist erschreckend. | **173k** |
| Ein Lichtjahr ist so gewaltig, dass dein Gehirn kapituliert | 132k |
| Apophis, đăng lại dưới tiêu đề gần giống (bản 2 và bản 3) | 104k → 38k |
| Pluto, đăng lại dưới tiêu đề gần giống (bản 2 và bản 3) | 10k → 6k |
| Die NASA schickte Bienen ins All. Dann taten sie etwas Unerwartetes. | **672** |
| Die NASA schickte Spinnen in die Schwerelosigkeit. Dann passierte etwas Seltsames. | **1.027** |

Nhận xét:
- Chép khuôn tiêu đề "Die NASA schickte X ins All…" của Sternenakte chỉ được dưới 1,1k view. Kosmos Archiv chép khuôn này ("2.000 Quallen") cũng chỉ được 632.
- Lặp lại cùng đề và cùng tiêu đề thì view giảm dần qua mỗi lần: 227k → 104k → 38k.

### Kosmos Archiv (4,3k sub). Số breakout lấy từ `vidiq_outliers` ngày 2026-12-04.
| Tiêu đề | View | Breakout |
|---|---|---|
| Was die Apollo-Astronauten wirklich auf dem Mond sahen – und warum Deutschland mitflog | 72k | **241x** |
| Warum die NASA nach 1972 nie wieder Astronauten zum Mond schickte | 50k | 19x |
| Mit 91 verrät Apollo-Astronaut Duke… – Die Antwort schockierte alle | 23k | 42x |
| Wo sind Laika und ihre Kapsel heute? | 498 | 3,5x |

### Unmögliches Universum (578 sub)
"12 Entfernungen, die dein Gehirn nicht begreift" (12 khoảng cách não bạn không hình dung nổi) được 282k. Năm video sau đó dùng biến thể của cùng khuôn chỉ được 1,3-20k. Lại thêm một trường hợp lặp khuôn thì view giảm.

### NOTLANDUNG (9,3k sub, thảm họa hàng không, faceless). Đây là ngách gần với mình nhất về cách kể.
| Tiêu đề | View | Breakout |
|---|---|---|
| Gute Nacht… Wir sterben \| LOT Polish Airlines – Flug 5055 | **244k** | 26x |
| Spantax 995 – Die letzten Sekunden vor der Katastrophe | **187k** | 28x |
| Vom Cockpit in den Albtraum \| Die erschütternde Geschichte von Air-Canada-Flug 621 | 170k | 11x |
| DER LETZTE START VON DELTA 1141 | 127k | 8,5x |
| Als die Boeing 747 ihre Nase verlor – und trotzdem weiterstieg! \| Flug TWA 800 | 105k | 5x |
| XL Airways Germany Flug 888T (2008) \| Es sollte nur ein Testflug werden | 71k | 2,3x |
| Hapag-Lloyd Flug 3378 / Lufthansa Flug 540 Nairobi 1974 | 63k / 54k | 3,7x / 3,8x |

Nhận xét:
- **Khi tên chuyến bay không ai biết, câu móc đứng trước, tên đứng sau dấu "|".**
- Hai video lớn nhất có **câu nói thật** từ buồng lái (băng ghi âm) hoặc từ người trong cuộc, in to trên thumbnail: „Gute Nacht… Wir sterben“ (chúc ngủ ngon… chúng ta chết đây), „Das Bauchgefühl sagte: Kehr um…“ (linh cảm bảo: quay lại đi).
- Có hãng Đức (Lufthansa, Hapag-Lloyd, XL Airways Germany) thì đạt 2,3-3,8x, ổn định.

## B. Đổi tiêu đề hoặc thumbnail rồi view/giờ tăng gấp đôi trở lên (ngách lịch sử, tài liệu, kỹ thuật tiếng Đức, 3 tháng)
| Trước | Sau | Tăng |
|---|---|---|
| Warum Hitlers Flotte keine Chance hatte | Hätte Nazi-Deutschland 1941 Großbritannien WIRKLICH EROBERN können? | ×32 (đổi sang câu hỏi "nếu…", có năm) |
| Der österreichische Geländewagen, den 4.500 Mal die Schweizer Armee kaufte – und niemand vergisst | **Puch Haflinger:** Der Geländewagen, den 4.500 Mal die Schweiz kaufte | ×5,2 (tên lên đầu, ngắn lại) |
| Alle lachten über die störrische Eselin … – in der Flut trug sie seine Kinder ans Ufer | Niemand wollte die störrische Eselin der Witwe. **Dann stieg der Fluss über die Ufer** | ×4,7 (giấu cái kết, chỉ treo tình huống) |
| Rebecca Reusch: Seit 2019 verschwunden – **was geschah wirklich?** | Rebecca Reusch: **Das pinke Auto und die rätselhafte Spur nach Polen** | ×2,6 (bỏ câu hỏi chung chung, đưa chi tiết cụ thể) |
| Die Einhornhöhle: Was verbirgt sich in Deutschlands rätselhaftester Höhle? | Das Geheimnis der Einhornhöhle: **Was geschah hier vor 51.000 Jahren?** | ×2,6 (thêm mốc thời gian cụ thể) |
| Wie der reichste Innovator der Welt lebt: Ein Einblick in den luxuriösen Lebensstil von Elon Musk | **Elon Musk:** So lebt der reichste Mensch der Welt wirklich | ×2,9 (tên lên đầu, ngắn lại) |

Các thumbnail được đổi và thắng (xem ảnh ghép của vidIQ) đều theo cùng hướng:
- Chữ ngắn hơn và to hơn.
- Một câu hỏi hoặc một câu nói gợi tình huống ("WAS TAT ER HIER?", "ES WAR UNTER MIR").
- Bỏ bớt chi tiết phụ.

Lưu ý: đây là tương quan sau khi đổi, chưa chứng minh nhân quả.

## C. Điểm thumbnail của vidIQ không dự báo được view
| Video | View | Điểm thumbnail |
|---|---|---|
| Akte Ernstfall, Schweinfurt | 335k | 93 |
| Akte Ernstfall, Neun Soldaten | 397 | **93** |
| Akte Ernstfall, 69 Sekunden | 976 | **88** |
| Versiegelte Akte, Gagarin | 53k | 91 |
| Versiegelte Akte, Tereschkowa | 282 | 82 |
| NOTLANDUNG, LOT 5055 | 244k | 95 |
| (đợt 1) Kosmos Archiv, Laika | 498 | 56 |

Kết luận:
- Điểm vidIQ đo độ nét, độ sáng, độ tương phản, mức độ rõ của chủ thể. Thumbnail dưới khoảng 80 thường có lỗi kỹ thuật thật.
- Trên khoảng 85 thì điểm không còn phân biệt video thắng với video thua.
- Thumbnail ảnh AI sắc màu dễ đạt 88-95. Ảnh lưu trữ thật của mình đạt 82-90, nên ngưỡng áp dụng (v4.2) là: dưới 80 bắt buộc sửa, từ 85 thì dừng. Thumbnail của vince (749k) được 78 và Sternenakte (678k) được 80, nên 80 chỉ là sàn kỹ thuật, không phải thước đo chất lượng.

## D. Bình luận (comment_insights, kênh vũ trụ tiếng Đức)
- Phàn nàn kiểu "Was für ein clickbait Titel" (tiêu đề giật tít gì thế này) và "das Thema war doch: …" (chủ đề là … cơ mà). Cả hai cùng nói một ý: video không trả đúng lời hứa của tiêu đề.
- Phàn nàn kiểu "Wissenschaft, aber bitte keine Politik" (khoa học thôi, đừng làm chính trị): khán giả ghét lồng quan điểm chính trị.

Mẫu bình luận nhỏ, chỉ 3 kênh có bình luận được đánh chỉ mục, nên chỉ dùng để củng cố, không làm căn cứ chính.
