# Trang kênh Raumzeugen
Sếp chốt tên ngày 2026-12-04. Lý do chọn và điểm chấm: xem `docs/decisions.md`.

## Tên và handle
- Tên hiển thị: **Raumzeugen** (nhân chứng vũ trụ, chơi chữ từ "Zeitzeugen" = nhân chứng lịch sử).
- Handle: `@raumzeugen`. vidIQ ngày 2026-12-04 không thấy kênh trùng (tên, handle, mô tả). Vẫn phải thử trực tiếp trên YouTube khi tạo kênh.
- Rủi ro đã biết: dễ đọc nhầm thành "Trauzeugen" (phù dâu, phù rể). Vì vậy câu đầu mô tả và banner phải nói rõ "Raumfahrt".

## Mô tả và từ khóa: 2 bản qua QC (2026-12-04)
Quy trình: 2 bản nháp (A, B) → Opus 5.5 và Gemini 4 chấm độc lập theo 7 tiêu chí → cả hai chọn trộn → 2 bản chung kết → chấm lại → áp lỗi còn sót của cả hai.

| | Opus 5.5 | Gemini 4 | Trung bình |
|---|---|---|---|
| **Bản 1 (khuyên dùng)** | 8,6 | 8,57 | **8,59** |
| Bản 2 | 8,1 | 8,64 | 8,37 |

7 tiêu chí: tiếng Đức tự nhiên; câu mở 150 ký tự đầu; SEO; niềm tin và minh bạch; khác Sternenakte, không giật tít; lời mời đăng ký; độ gọn trên điện thoại.

### Bản 1 (khuyên dùng): kể theo mạch chuyện
```
Raumzeugen: Weltraum-Dokus mit wahren Geschichten aus der Raumfahrt – von Sputnik bis Rosetta, von Apollo 13 bis zur ISS.

Jede Folge erzählt von einer echten Mission oder den Menschen dahinter – vom Moment, in dem alles auf der Kippe stand, von Entscheidungen unter Druck und von dem, was bis heute geblieben ist. Auch die deutsche Seite gehört dazu – von Sigmund Jähn bis Alexander Gerst.

Ausführliche Dokus mit Originalaufnahmen der NASA und aus anderen öffentlichen Archiven – und, wo es ihn gibt, mit dem Originalton der Missionen.

So arbeiten wir:
• Jede Zahl und jedes Datum ist belegt – die Quellen stehen in der jeweiligen Videobeschreibung.
• Was nicht aus dem Archiv stammt, ist gekennzeichnet: Symbolbilder im Bild, KI-Illustrationen in der Videobeschreibung.
• Katastrophen schildern wir mit Respekt, nicht als Spektakel.
• Die Erzählstimme wird synthetisch erzeugt.

Abonniert Raumzeugen, wenn ihr wissen wollt, wie es wirklich war.
```
Từ khóa:
```
Raumzeugen, Weltraum Doku, Raumfahrt Doku, Raumfahrtgeschichte, Raumfahrt, Weltraum, Weltall, Dokumentation, NASA, Apollo 13, Apollo 8, Apollo, Sputnik, Sojus, ISS, Raumsonden, Astronauten, Kosmonauten, ESA, deutsche Raumfahrt, Sigmund Jähn, Alexander Gerst
```

### Bản 2: liệt kê nhanh các mảng đề tài
```
Raumzeugen: Weltraum-Dokus über die Geschichte der Raumfahrt – von Sputnik bis Rosetta, von Apollo 13 bis zur ISS.

Missionen, die beinahe gescheitert wären. Katastrophen und die Lehren daraus. Raumsonden, die Unmögliches leisteten. Und die Menschen hinter den Raketen – von Sigmund Jähn bis Alexander Gerst.

Jede Folge ist eine ausführliche Dokumentation mit Originalaufnahmen der NASA und aus anderen öffentlichen Archiven – und, wo es ihn gibt, mit dem Originalton der Missionen.

So arbeiten wir:
• Jede Zahl und jedes Datum ist belegt – die Quellen stehen in der jeweiligen Videobeschreibung.
• Was nicht aus dem Archiv stammt, ist gekennzeichnet: Symbolbilder im Bild, KI-Illustrationen in der Videobeschreibung.
• Katastrophen schildern wir mit Respekt, nicht als Spektakel.
• Die Erzählstimme wird synthetisch erzeugt.

Abonniert Raumzeugen, wenn ihr wissen wollt, wie es wirklich war.
```
Từ khóa: như Bản 1, thêm `Space History` ở cuối (từ tiếng Anh, 397k lượt/tháng nhưng phần lớn ngoài DACH).

### Quyết định biên tập khi hai người chấm khác ý
- "Jede Zahl und jedes Datum **ist** belegt": giữ số ít (Duden: chủ ngữ ghép bằng jede/jedes chia số ít). Opus đồng ý; Gemini vòng 1 muốn "sind".
- Câu mở dùng "Weltraum-Dokus **mit** wahren Geschichten": tránh cụm "Dokus über Geschichten" (Opus chê vụng) và tránh chồng dấu "– … :" (Gemini chê khựng).
- Bỏ "keine erfundenen Signale" (cả hai: nghe như chê khéo đối thủ, mở bằng ý phủ định).
- Bỏ "Raumsonden, die … länger durchhielten als geplant" (Opus: gợi đúng đề Voyager/Opportunity của Sternenakte).

## Số liệu vidIQ làm căn cứ (DE, đo 2026-12-03 đến 2026-12-04)
| Từ khóa | Volume | Cạnh tranh | Overall | Lượt tìm ước tính/tháng | Ghi chú |
|---|---|---|---|---|---|
| weltraum doku | 71 | 32 | 70 | 58.585 (+41,7%) | Từ khóa chính tốt nhất: cạnh tranh thấp, đang tăng, DE chiếm 35% |
| weltraum | 79 | 44 | 70 | 195.020 | DE 37% |
| weltall | 75 | 46 | 66 | 105.736 | DE 37% |
| dokumentation | 86 | 49 | 72 | 561.679 | DE 28% |
| universum | 82 | 46 | 71 | 330.262 | Rộng, nghiêng thiên văn, không đưa vào |
| raumfahrt | 63 | 41 | 61 | 16.835 | Đúng ngách |
| space history | 84 | 45 | 72 | 396.590 | Tiếng Anh, chỉ ở Bản 2 |
| apollo 8 | 72 | 58 | 60 | 69.585 (+78,9%) | DE 10% |
| nasa | 99 | 68 | 72 | 4.317.374 | Cạnh tranh cao, giữ làm từ nhận diện |
| n24 doku | 62 | 20 | 69 | 13.903 | Tên thương hiệu khác, **không dùng** |

Chưa đo được vì hết credit vidIQ (nạp lại 2026-12-19): raumfahrt doku, raumfahrt geschichte, sputnik, sojus, iss, sigmund jähn, alexander gerst.
