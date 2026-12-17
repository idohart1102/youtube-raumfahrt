# Gói phiên Opus: sua-kich-ban · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **25,214 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Máy A.9 | 381 |  |
| Phiếu Neon High (dòng lỗi) | 2,158 |  |
| Bản đồ rủi ro retention | 931 |  |
| Kịch bản | 9,214 |  |
| facts.md | 12,530 |  |

## Máy A.9
# Kiểm kịch bản bằng máy (A.9)

Kết luận: **ĐẠT** (0 lỗi chặn, 0 cảnh báo)

## Lỗi chặn

## Cảnh báo

## Số đo (để soát)
| Mục | Giá trị |
|---|---|
| Câu mời đăng ký (4 CTA E012+) | 2:05 (12 chữ), 16:47 (12 chữ) |
| Giống tập khác (5 chữ) | E009 0.1%, E007 0.0%, E008 0.0%, E001 0.0% |
| Tiếng gốc trong 6 phút đầu | 1 (mốc ước: 1.2, 6.2, 12.5, 12.9 phút) |
| Độ dài ước | 24.5 phút (2979 chữ, 130 chữ/phút) |
| Số câu | 364; trung bình 8.2 chữ; ≤5 chữ 28%; ≥20 chữ 3 |
| Câu hỏi | 12 (0.5/phút) |
| Từ rẽ + [RẼ] | 24 (1.0/phút) |
| Gọi ihr/euch | 3 |
| Chương | ch00 (mở đầu): 270 chữ, ch01 Der Festpreis: 313 chữ, ch02 Ein akzeptiertes Leck: 315 chữ, ch03 Beweise, die verglühen: 290 chữ, ch04 Die Thermoskanne: 325 chữ, ch05 Der 24. August: 267 chữ, ch06 Calypso fliegt allein: 285 chữ, ch07 Neun Monate: 347 chữ, ch08 Wer trägt die Schuld?: 298 chữ, ch09 Nach heutigem Stand: 269 chữ |

Máy không kiểm: lặp chương, lời hứa trả trước 75%, tôn trọng người chết, phê phán khi dính Quốc xã, điều mới so với video cùng đề. Neon High chấm các mục này ở cổng kịch bản.


## Phiếu Neon High (dòng lỗi)
(trích 16 dòng từ qc-script_v2.md)
| 2. Giữ chân (retention, open loops, chống tụt nhịp) | 13 | 15 | Vòng mở – đóng đều tay: vòng sonar (0:55 → Ch6), bộ đếm rò heli 1→3→4→5 (Ch2), 3 kết thúc giả, 6 cặp cài–trả rõ. Trừ 2đ vì Ch1 vẫn còn chuỗi 3 mốc lỗi cũ (2019–2022) hơi mang dáng lịch sử và Ch7 (347 chữ, dài nhất tập) hơi nặng nhịp tổng kết trước khi đáp biển. |
| 3. Sức hút cốt truyện (căng thẳng, cao trào, giải tỏa) | 14 | 15 | Đường cong cảm xúc tốt: đặt cược 4,2 tỷ → điều tra bí ẩn (bằng chứng tự cháy, bình giữ nhiệt) → quyết định 24/08 → giải tỏa Crew-9 → đỉnh/cú lật mạnh ở Ch8 khi chính Wilmore tự nhận lỗi trước rồi mở sang „Wir alle tragen das“, đặt cạnh báo cáo PIT 2026 của Isaacman. Trừ 1đ vì đoạn Orion (3 câu) chen giữa tương lai Starliner và phần nghỉ hưu ở Ch9 làm hơi khựng cảm xúc cuối tập. |
| 5. Tiếng Đức tự nhiên, nhịp nói cuốn | 17 | 20 | Văn nói phim tài liệu gọn, sắc (trung bình 8,2 từ/câu), quản lý thì Präsens và giống danh từ (`der Starliner` / `die Calypso`) chắc tay, hình ảnh đời thường hiệu quả (thợ sửa phòng tắm, nút cao su, bình giữ nhiệt). Trừ 3đ vì lỗi từ „festgesteckt“ (dịch sát tiếng Anh „stuck“, lệch nghĩa tiếng Đức), cụm „Sinngemäß sagt er“ và vế rào „bei völlig anderer Bauart, kein direkter Vergleich“ hơi giống văn ghi chú/báo cáo, cùng 2 chỗ hơi cứng miệng khi đọc thành tiếng. |
| 6 | Không kể liệt kê biên niên ở giữa tập | 8,0/10 | Ch3–Ch6 điều tra chặt theo nhân quả; Ch1 và Ch7 còn nhẹ nhịp liệt kê mốc nhưng đã có re-hook nối căng thẳng. |
*(Không tiêu chí nào dưới 6/10 — không phát sinh lỗi từ nhóm tiêu chí kênh mẫu.)*
| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
| Ch8: `Da war dieses eine Leck vor dem Start – die Dichtung, die drin blieb. Der Bericht macht daraus keinen einzelnen Schuldigen. Er beschreibt eine Dichtung, eine Hundehütte und ein Ziel, das Entscheidungen mitbestimmt hat.` | Nhẹ | **Nhập nhằng dữ kiện (F11 vs F20)**: câu 1 nhắc cái gioăng mặt bích rò heli trước phóng (`die Dichtung, die drin blieb`, F11), ngay câu 3 viết `eine Dichtung` trong báo cáo PIT — dễ làm người nghe tưởng nguyên nhân kỹ thuật của PIT là gioăng rò heli, trong khi PIT kết luận là gioăng poppet **Teflon** trong van oxy hóa (F20). | `Da war dieses eine Leck vor dem St
| Ch7: `Im Februar 2025 spricht Wilmore in einem Fernsehinterview mit dem US-Sender CNN. Sinngemäß sagt er, man fühle sich weder im Stich gelassen noch festgesteckt noch gestrandet.` | Nhẹ | **Tiếng Đức dịch sát tiếng Anh + văn hành chính**: `festgesteckt` là phân từ của ngoại động từ „ghim/cố định lại“ (không dùng như tính từ cho „feel stuck“); `Sinngemäß sagt er` nghe kiểu biên bản báo chí, thiếu tự nhiên khi đọc thành tiếng. | `Im Februar 2025 spricht Wilmore in einem Fernsehinterview mit dem US-Sender CNN. Er betont dort, sie fühlten sich nicht im Stich gelassen, sie steckten nicht fest, s
| Ch9: `Dass es bei genau solchen Modulen auch anders laufen kann, zeigt ein Blick nach Bremen. Dort baut Airbus für die ESA das Servicemodul von Orion, mit 24 Steuertriebwerken aus Lampoldshausen. Bei Artemis I arbeitet es wie geplant – bei völlig anderer Bauart, kein direkter Vergleich.` | Nhẹ | **Mâu thuẫn ngữ nghĩa nhẹ + văn rào đón**: câu 1 nói `bei genau solchen Modulen` („ở đúng loại module như vậy“), câu 3 lại tự bác `bei völlig anderer Bauart, kein direkter Vergleich` (nghe giống câu ghi chú rào F44 đưa thẳng vào lời đọc). Đồng thời `Artemis I` nên ghi chú lexicon để TTS đọc „eins“. |
| Ch00: `Die Antworten stecken in vier unscheinbaren Kästen am Servicemodul, in Prüfberichten und in einem Satz des Kommandanten.` | Nhẹ | **Từ vựng hơi hành chính**: `in Prüfberichten` (số nhiều, gợi biên bản kiểm định kỹ thuật khô) kém sức nặng hơn báo cáo điều tra PIT trung tâm của tập. | `Die Antworten stecken in vier unscheinbaren Kästen am Servicemodul, in einem Untersuchungsbericht und in einem Satz des Kommandanten.` |
| Ch2: `Neue Fluggeräte erproben, bevor andere ihnen trauen, war bei der Navy Wilmores Beruf.` | Nhẹ | **Nhịp đọc hơi cứng miệng**: cụm động từ nguyên thể kéo dài làm chủ ngữ ở đầu câu khiến TTS dễ ngắt nhịp gượng. | `Bei der Navy war es Wilmores Beruf, neue Fluggeräte zu erproben – bevor andere ihnen trauen.` |
| Ch5: `Und eine Woche später kommt aus ihrem Lautsprecher ein Geräusch.` | Nhẹ | **Cách diễn đạt hơi lạ tai**: nhân hóa tàu bằng sở hữu `ihrem Lautsprecher` („loa của cô ấy“) khi vừa nhắc `Calypso` hơi kém tự nhiên so với nói loa trên tàu. | `Und eine Woche später kommt aus einem Lautsprecher an Bord ein Geräusch.` |
| Ch9: `Und sollte Starliner 2028 wieder Menschen fliegen, oder wäre die NASA mit einem anderen Anbieter besser dran?` | Nhẹ | **Vế sau hơi mơ hồ**: NASA vốn đã có nhà cung cấp khác (SpaceX Crew Dragon), nên „mit einem anderen Anbieter“ dễ bị người xem hiểu lệch là „tìm thêm hãng mới“. | `Und sollte Starliner 2028 wieder Menschen fliegen – oder sollte die NASA das Kapitel schließen?` |
| 02:45 – 03:45 | Ch1 (`Der Festpreis`) | Trung bình | Sau mở đầu căng thẳng ở 200 m trước ISS, kịch bản lùi 10 năm về 2014 rồi đi qua 3 mốc lỗi cũ (2019, 2021, 2022) liên tiếp trước khi tới cú rẽ SpaceX; người xem nóng ruột chờ số phận tổ bay dễ tua qua phần nền. | Sau đoạn OFT-1 (2019), chèn nửa câu kéo ngược về hiện tại: *„Und das war erst der Anfang – noch weiß niemand, dass genau diese Kapsel fünf Jahre später mit Menschen an Bord wieder streiken wird.“* rồi lướt gọn 2021–2022 để vào cú rẽ SpaceX nhanh hơn. |
| 23:10 – 23:40 | Ch9 (`Nach heutigem Stand`) | Trung bình | Sau cao trào Ch8 và kết luận tương lai Starliner-1, 3 câu về Orion (Bremen / Lampoldshausen) chen ngang ngay trước đoạn Wilmore & Williams nghỉ hưu, dễ tạo cảm giác đã xong chuyện chính và khiến người xem tắt trước CTA 2 & CTA 3. | Đổi câu nối như bảng lỗi mục 5 để chuyển cảnh tự nhiên hơn và giữ đúng 2–3 câu gọn; hoặc nếu chỉnh nhẹ thứ tự, đặt đoạn Orion ngay sau câu „Das Fenster für Starliner ist schmal“ rồi dùng câu chốt *„Und für die beiden, die ganz oben saßen, ist dieses Fenster längst zu.“* để nối mượt sang đoạn nghỉ hưu. |
KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0

## Bản đồ rủi ro retention
## Bản đồ rủi ro tụt retention theo phút

| Phút | Chương | Mức rủi ro | Lý do | Gợi ý gọt (cho Opus) |
|---|---|---|---|---|
| 17:10 – 19:00 | Ch7 (`Neun Monate`) | Trung bình–Cao | Đoạn dài nhất tập (347 chữ), nằm ngay sau điểm giải tỏa Crew-9 và CTA 1; dồn nhiều mốc tổng kết (tiếp tế → 150 thí nghiệm → chỉ huy 22/09 → EVA 30/01 → CNN → khối DACH liệt kê 4 tên phi hành gia châu Âu) khiến căng thẳng chùng xuống trước lúc đáp biển. | Gọt khối DACH ở Ch7 ngắn đi ~15–20 chữ (rút gọn chuỗi liệt kê 4 tên thành 2 đại diện quen nhất với DACH hoặc ghép gọn nhịp), đồng thời đẩy câu móc *„Neun Monate Arbeit – und erst nach der Landung kommt der Moment, der alles dreht.“* lên sớm hơn một đoạn (ngay sau phần CNN) để giữ lực kéo qua đoạn DACH và đáp biển. |
| 02:45 – 03:45 | Ch1 (`Der Festpreis`) | Trung bình | Sau mở đầu căng thẳng ở 200 m trước ISS, kịch bản lùi 10 năm về 2014 rồi đi qua 3 mốc lỗi cũ (2019, 2021, 2022) liên tiếp trước khi tới cú rẽ SpaceX; người xem nóng ruột chờ số phận tổ bay dễ tua qua phần nền. | Sau đoạn OFT-1 (2019), chèn nửa câu kéo ngược về hiện tại: *„Und das war erst der Anfang – noch weiß niemand, dass genau diese Kapsel fünf Jahre später mit Menschen an Bord wieder streiken wird.“* rồi lướt gọn 2021–2022 để vào cú rẽ SpaceX nhanh hơn. |
| 23:10 – 23:40 | Ch9 (`Nach heutigem Stand`) | Trung bình | Sau cao trào Ch8 và kết luận tương lai Starliner-1, 3 câu về Orion (Bremen / Lampoldshausen) chen ngang ngay trước đoạn Wilmore & Williams nghỉ hưu, dễ tạo cảm giác đã xong chuyện chính và khiến người xem tắt trước CTA 2 & CTA 3. | Đổi câu nối như bảng lỗi mục 5 để chuyển cảnh tự nhiên hơn và giữ đúng 2–3 câu gọn; hoặc nếu chỉnh nhẹ thứ tự, đặt đoạn Orion ngay sau câu „Das Fenster für Starliner ist schmal“ rồi dùng câu chốt *„Und für die beiden, die ganz oben saßen, ist dieses Fenster längst zu.“* để nối mượt sang đoạn nghỉ hưu. |
| 08:00 – 08:45 | Ch3 (`Beweise, die verglühen`) | Trung bình | Khối mô tả thông số cụm động cơ (28 RCS 378 N, 20 OMAC mạnh hơn 18 lần, 4 Doghouses, 12 RCS khoang lái) nhiều con số kỹ thuật liên tiếp, dễ khô nếu không giữ câu hỏi điều tra bên cạnh. | Bỏ bớt 1 nhịp giải thích phụ hoặc gài câu nối ngay giữa khối số: *„Klingt nach viel Reserve – bis man sieht, wo sie sitzen.“* trước khi giới thiệu 4 Doghouses. |
| 04:30 – 05:20 | Ch2 (`Ein akzeptiertes Leck`) | Thấp–Trung bình | Giới thiệu nhân vật + mốc Atlas V 1963 + 2 lần hoãn phóng đi hơi chậm trước khi chạm tới „chỗ rò heli được chấp nhận“ mà tên chương đã hứa. | Giữ gọn phần Atlas V 1963 xuống 2 câu thay vì 4 câu ngắn rời rạc để vào nhanh 2 lần hủy phóng và chỗ rò heli. |

## Kịch bản
# E012 Skript (Deutsch)
<!-- Phần trên dòng --- là ghi chú cho người làm (sổ tay A.11), máy không đọc. -->
- Bản v2 (sửa gộp sau qc-script v1, 88/100): xóa „nagelneu“ (F07, lỗi nặng) ở câu 2 và câu hỏi 1 của mở đầu; sửa đủ 8 lỗi nhẹ; gọt theo bản đồ rủi ro retention (Ch00 khoảng −35 chữ, Ch1 gọt liệt kê OFT-2/2023 + re-hook SpaceX giữa chương, Ch7 gọn khối ESA + câu móc trước đáp biển, Ch9 khối Orion còn 3 câu); thêm nét Wilmore (F08); câu móc Ch3 sang White Sands; cài „vier unscheinbare Kästen“ (doghouse) trước 2:00 cho PA2; Ch5 bỏ 1 câu đệm.
- Kiểu cấu trúc (A.6): **K3 Câu hỏi lớn**, điều tra gỡ huyền thoại „gestrandet / im Stich gelassen“ (E011 dùng K2, đổi kiểu đúng mặc định). Hook ngắn mở giữa cảnh (06/06/2024, điểm chờ khoảng 200 m); hai con số „rund acht Tage“ / „286 Tage“ nói ở khoảng 0:35; đảo khung + 3 câu hỏi xong ở khoảng 1:35-1:45; câu chốt mở đầu nhắc hộp doghouse trước 2:00.
- Thang câu hỏi (7 bậc + câu kết; tổng 12 dấu „?“ trong lời):
  1. Mở: Warum fallen beim ersten bemannten Flug 200 Meter vor der Station die Triebwerke aus? → trả Ch4.
  2. Mở: Wie konnte ein Vertrag über 4,2 Milliarden Dollar hierher führen, und wusste man es vorher? → trả Ch1-Ch2.
  3. Ch3: Warum können die Ingenieure die defekten Triebwerke nicht einfach untersuchen? → trả Ch3 (bằng chứng tự cháy); câu nối „Doch wie testet man ein Teil, das noch im Orbit hängt?“ → White Sands.
  4. Ch4: Was genau schnürt die Triebwerke ab, und halten sie auf dem Heimweg? → trả Ch4 (Teflon, doghouse, 27/07).
  5. Ch5: Wer entscheidet, und warum schickt niemand sofort einen Dragon? → trả Ch5 (24/08, o03 Nelson + o04 Stich).
  6. Ch7: Sind die beiden jetzt gestrandet? → trả Ch7 (Q05 chỉ diễn giải, chỉ huy trạm, đi bộ ngoài trạm).
  7. Ch8: Wer trägt die Schuld? → trả Ch8 (đỉnh / lật: o09-o10 Wilmore nhận về mình trước rồi „wir alle“; PIT Type-A; Q08).
  - Ch9 mở bằng „Und was wird aus Starliner?“.
  - Kết (CTA #3, Ch9): „Hättet ihr Butch und Suni mit Starliner heimfliegen lassen …?“ + „Und sollte Starliner 2028 wieder Menschen fliegen …?“
- Cài trước → trả sau:
  - #1 (chính) Mở: „Was in diesen Minuten … schreibt die NASA erst knapp zwei Jahre später offiziell auf.“ → Ch8: PIT 19/02/2026 xác nhận tạm mất điều khiển 6 bậc tự do; đối chứng cách nói 06/2024 (F16, F16a, F38, khóa M4).
  - #2 (chính) Mở: chữ „gestrandet / im Stich gelassen“ → Ch7: Wilmore trên CNN 02/2025 (Q05, chỉ diễn giải, không băng, không hình CNN) + câu cuối „Gestrandet waren die beiden nie.“
  - #3 Ch2: Williams đặt tên Calypso (F07) → Ch6: Calypso hạ cánh „Nur ohne sie.“ (F29).
  - #4 Ch5: bộ đồ xanh Boeing không cắm được vào Dragon (F23) → Ch6: Crew-9 mang 2 bộ đồ may đo + 2 ghế trống (F31).
  - #5 Ch2: chấp nhận 1 chỗ rò heli trước phóng (F11) → Ch8: báo cáo không quy về một kẻ có lỗi duy nhất, nêu một mục tiêu chương trình đã chi phối quyết định trong và ngay sau sứ mệnh (F39, Q08). Lời KHÔNG nói việc chấp nhận chỗ rò là do mục tiêu đó.
  - #6 Mở: „vier unscheinbare Kästen am Servicemodul“ → Ch3: Doghouses / Hundehütten (F13) → Ch4: nghịch lý bình giữ nhiệt (F20a); Ch8 nói thêm lỗi tổ chức (không đổ hết cho cái hộp).
  - Cài nhỏ: Ch3 „Zwölf weitere Steuertriebwerke sitzen an der Kapsel selbst“ (F13) → Ch6 „Eines ihrer zwölf Steuertriebwerke zündet nicht“ (F28).
  - Vòng mở phụ: tiếng động cuối tháng Tám (Mở) → Ch6 tiếng „sonar“ (o05, F26).
- Re-hook giữa chương: Ch1 sau đoạn 2021 („Und während bei Boeing die Rechnung wächst …“ → SpaceX); Ch7 trước đoạn đáp biển („Neun Monate Arbeit – und erst nach der Landung kommt der Moment, der alles dreht.“ → Ch8 o09).
- Kết thúc giả: 3 (Ch2 ghép nối xong; Ch4 27 động cơ gần bình thường; Ch6 Calypso hạ cánh an toàn). Gỡ huyền thoại: 1 chính („gestrandet“, Ch7), 1 phụ (sonar, Ch6).
- Điều mới của tập: báo cáo PIT 19/02/2026 + Type-A (F38, Q08); cơ chế Teflon + nghịch lý doghouse „bình giữ nhiệt“ (F20, F20a, F20b); bằng chứng tự cháy + thử ở White Sands (F18, F19); nguyên văn Wilmore 31/03/2025 „I'll start with me … We all own this“ (Q07); hậu cần ít ai kể (bộ đồ, chỗ nằm trên sàn Crew-8, 2 ghế trống); thời sự hợp đồng 6 → 4, Starliner-1 không người, sớm nhất đầu 2027 (F37, F40).
- Lời hứa của tiêu đề (promise.md PA#1 „Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“) được trả ở: **Ch5 „Der 24. August“** (khoảng 12:00-13:10, khoảng 51-55%): quyết định đồng thuận 24/08 + o04 Stich (Q04) + câu chốt „Nicht, weil man weiß, dass Starliner versagt. Sondern, weil niemand sicher sagen kann, dass Starliner es nicht tut.“ Ch4 đặt nền (Boeing coi 27 động cơ là đủ, kỹ sư NASA phản bác). Thumbnail PA1 „200 M“ + „STEUERUNG WEG?“: nói trước 0:60, trả trọn ở Ch8 (PIT). Thumbnail PA2 „DIESE BOX / WAR SCHULD?“: hộp nhắc ở câu chốt mở đầu (trước 2:00), trả ở Ch3-Ch4.
- Bốn CTA (A.12, luật 4 CTA từ E012+, Sếp chốt 2026-12-16): CTA #1 cuối Mở đầu, ngay sau câu chốt „Die Antworten stecken …“ và trước Ch1 (khoảng 1:52-1:58, cao trào 3 câu hỏi điều tra; 12 chữ, ngôi thứ ba „Wer …“, không „ihr“, không chữ „verfolgen / Dokument“ để không lặp khuôn CTA #2); CTA #2 cuối Ch6, ngay sau giải tỏa Crew-9 ghép nối (khoảng 68%); CTA #3 ở Ch9 (2 câu hỏi tranh luận); CTA #4 là câu cuối, nối sang E004 Skylab 4 „Streik im All“ (trong kho 2026-12-07; câu không nêu năm nên không phải soát mốc 1974). Người làm gói end screen (C.5) gắn E004.
- Xưng „ihr/euch“: vẫn 3 lần (CTA #2 „ihr“, Ch8 „euch“, CTA #3 „ihr“); CTA #1 viết ngôi thứ ba nên không tăng số đếm. Không dùng „ihr“ làm đại từ sở hữu hay cách 3 ở chỗ khác, vì máy đếm chung.
- O-Ton: đánh số theo thứ tự xuất hiện. o01 ghép nối (Q01, khoảng 1:05) và o02 phóng (khoảng 5:20): 2 đoạn trong 6 phút đầu. Tổng 10 đoạn, khoảng 93 giây (o09 và o10 là 2 đoạn cắt của Q07). Q05 (CNN) không băng; Q02 chỉ diễn giải (không ngoặc kép); Q08 trích bằng chữ / lời kể.
- Ước độ dài: khoảng 2.960 chữ lời đọc (khoảng 22,8 phút ở 130 chữ/phút) + khoảng 93 giây tiếng gốc + 2,2 giây nghỉ, tổng khoảng 24,4 phút. Chạy lại `script_check.py` để chốt số.
- ⚠ trước cổng: o02, o05, o06, o08, o09, o10 đối chiếu từng chữ trên băng (facts OT01, OT04-OT06b); không khớp thì bỏ băng, chuyển sang lời kể.
- Thí nghiệm (hiến pháp Điều 6): không.

---
Sechster Juni 2024.
Zum ersten Mal nähert sich ein bemanntes Raumschiff von Boeing der Internationalen Raumstation.
Es heißt Starliner und fliegt für die NASA.
An Bord: Butch Wilmore und Suni Williams.
Dann meldet die Software das erste Triebwerk ab.
Kurz darauf das zweite.

Der Schub bricht ein, der Bordcomputer schaltet ab.
Am Ende sind es fünf von 28 Steuertriebwerken am Servicemodul.
Wilmore übernimmt von Hand.
Er hält das Raumschiff rund 200 Meter vor der Station an.

Geplant sind rund acht Tage an der Station.
Nach Hause kommen die beiden erst nach 286 Tagen im All.
Neun Monate.
[RẼ] Und nicht mit Boeing.

Später erzählt Wilmore: Nach dem zweiten Ausfall trennte sie nur noch ein einziger Fehler vom Verlust der Steuerung – in allen sechs Freiheitsgraden.
Eine Flugregel verlangt jetzt den Rückzug.
[RẼ] Die Regel wird ausgesetzt.
Kurze Testzündungen holen vier der fünf Triebwerke zurück.
Um 17:34 Uhr Weltzeit dockt Starliner an, über eine Stunde zu spät.
Wilmore funkt nach unten.

[O-TON o01]

Was in diesen Minuten wirklich passiert, schreibt die NASA erst knapp zwei Jahre später offiziell auf.
Bis dahin hat die Welt ein eigenes Wort gefunden: gestrandet.
Im Stich gelassen, im All vergessen.
Und Ende August geht ein Geräusch aus Starliner um die Welt.

Warum fallen beim ersten bemannten Flug 200 Meter vor der Station die Triebwerke aus?
Wie konnte ein Vertrag über 4,2 Milliarden Dollar hierher führen, und wusste man es vorher?
Und wurden Butch Wilmore und Suni Williams da oben wirklich zurückgelassen?
Die Antworten stecken in vier unscheinbaren Kästen am Servicemodul, in Prüfberichten und in einem Satz des Kommandanten.
Wer diesen drei Fragen bis zur Antwort folgen will, kann Raumzeugen abonnieren.

[KAPITEL: Der Festpreis]
Die Geschichte beginnt zehn Jahre früher, am 16. September 2014.
Die NASA vergibt zwei Aufträge, um Astronauten zur ISS zu fliegen.
Boeing bekommt 4,2 Milliarden Dollar.
SpaceX bekommt 2,6 Milliarden.
Beide Verträge haben einen Festpreis.
Jeder umfasst die Zulassung und bis zu sechs Flüge.

Ein Festpreis funktioniert wie beim Handwerker, der ein Bad pauschal saniert.
Wird es teurer, zahlt er die Differenz selbst.
Für die NASA klingt das sicher.
Für die Firmen ist es eine Wette.
[RẼ] Am Ende kommt Boeing genau diese Wette teuer zu stehen.

Dezember 2019, der erste Testflug, ohne Menschen.
Die Uhr an Bord geht um elf Stunden falsch.
Starliner verbrennt Treibstoff zur falschen Zeit und erreicht die Station nicht.
Nach zwei Tagen landet die Kapsel vorzeitig.
Eine Uhr, elf Stunden, und das wichtigste Ziel des Fluges ist verfehlt.

August 2021, zweiter Anlauf.
Kurz vor dem Start klemmen 13 Ventile im Antrieb des Servicemoduls.
Feuchtigkeit und Oxidator haben Salpetersäure gebildet, die sich in die Ventile frisst.
Erst im Mai 2022 erreicht Starliner die Station.
Er dockt an und landet sicher, aber mit Ärger an Bahn- und Steuertriebwerken.

[RẼ] Und während bei Boeing die Rechnung wächst, passiert nebenan etwas, das den Druck verdoppelt.
Seit 2020 fliegt SpaceX.
Crew Dragon bringt Astronauten zur Station, Flug um Flug.
Der kleinere Auftrag liefert.
Der größere nicht.

Juni 2023.
Der erste Flug mit Crew soll im Juli starten.
Dann zeigt sich: Verbindungsstücke der Fallschirme halten weniger Last aus als berechnet.
Und ein Klebeband um Kabelbündel kann unter bestimmten Bedingungen brennen.
Der Flug wird verschoben, ohne neues Datum.

Und Boeing zahlt drauf.
Wegen des Festpreises trägt die Firma die Mehrkosten selbst.
Bis Anfang 2025 summiert sich das auf mehr als zwei Milliarden Dollar Verlust.
Im Frühjahr 2024 hat noch kein einziger Mensch in einem Starliner das All erreicht.
Das soll sich im Juni ändern.
Mit zwei Testpiloten an Bord und einem kleinen Leck, von dem alle wissen.

[KAPITEL: Ein akzeptiertes Leck]
Butch Wilmore ist 61 Jahre alt und Kommandant.
Suni Williams ist 58 und Pilotin.
Beide sind ehemalige Testpiloten der US Navy.
Für beide ist es der dritte Flug ins All.
Neue Fluggeräte erproben, bevor andere ihnen trauen, war bei der Navy Wilmores Beruf.
Die Kapsel kennt Williams schon lange.
Sie hat sie im Dezember 2019 getauft: Calypso.
Nach dem Forschungsschiff von Jacques-Yves Cousteau.
Dieselbe Kapsel ist schon beim ersten Testflug geflogen.

Unter Calypso steht eine Atlas V.
Zum letzten Mal saß ein Mensch 1963 auf einer Atlas-Rakete.
Gordon Cooper, Mercury-Atlas 9.
Das ist 61 Jahre her.

Der erste Startversuch am 6. Mai endet rund zwei Stunden vor dem Abheben.
Ein Ventil an der Oberstufe Centaur vibriert und summt.
Am 1. Juni stoppt ein Computer am Boden den Countdown.
Drei Minuten und 50 Sekunden vor dem Start.

Zwischen diesen Versuchen finden die Ingenieure etwas Kleines.
Ein Heliumleck an einem Flansch, der zu einem Steuertriebwerk führt.
Winzig, auf den ersten Blick kaum der Rede wert.
Helium drückt den Treibstoff zu den Triebwerken.
NASA und Boeing entscheiden: Das Servicemodul wird nicht ausgebaut, die Dichtung nicht getauscht.
Die Rechnung der Teams: Starliner fliegt auch dann noch sicher, wenn das Leck hundertmal schlimmer wird.
Und dieses eine Leck lassen sie drin.

5. Juni 2024, 14:52 Uhr Weltzeit, Cape Canaveral in Florida.

[O-TON o02]

Zum ersten Mal fliegen Menschen mit Starliner.
In der ersten Nacht im Orbit tauchen zwei neue Lecks auf.
Jetzt sind es drei.
Jedes Leck kostet Helium, und Helium ist der Druck, der den Treibstoff bewegt.
Vor dem Schlafen schließt die Crew Heliumventile, damit der Druck hält.

Bis zum Andocken vergehen 26 Stunden und 42 Minuten.
Dann der Anflug, die abgeschalteten Triebwerke, der Haltepunkt.
Nach dem Andocken findet man das vierte Leck.
Eine Woche später das fünfte.
Calypso ist angekommen, mit Crew, mit Gepäck, mit Daten.
[RẼ] Ob sie die beiden auch wieder nach Hause bringt, weiß in diesem Moment niemand.

[KAPITEL: Beweise, die verglühen]
Normalerweise würde man ein kaputtes Teil einfach ausbauen.
Warum können die Ingenieure die defekten Triebwerke nicht einfach untersuchen?
Weil sie nie zur Erde zurückkommen.

Starliner besteht aus zwei Teilen.
Oben die Kapsel, in der die Crew sitzt.
Unten das Servicemodul mit dem Antrieb.
Die Kapsel hat einen Hitzeschild.
[RẼ] Das Servicemodul nicht.
Vor der Landung wird es abgetrennt und verglüht in der Atmosphäre.
Mit ihm verglühen alle Beweise.

Deshalb bleibt Starliner an der Station, den ganzen Sommer lang.
Solange die Kapsel angedockt ist, gibt es wenigstens Messwerte aus dem All.
Und am Boden kann man versuchen, den Fehler nachzubauen.
Für die beiden an Bord heißt das: warten auf Daten aus der Wüste.
Die Crew arbeitet.
Die Ingenieure rechnen.

Dafür muss man wissen, wie Starliner überhaupt steuert.
Am Servicemodul sitzen 28 kleine Steuertriebwerke, jedes mit rund 378 Newton Schub.
Dazu kommen 20 größere Bahntriebwerke, jedes rund 18-mal so stark.
Die meisten davon stecken in vier Kästen, die seitlich aus dem Modul ragen.
Die Ingenieure nennen sie Doghouses.
Hundehütten.
Darin liegen Triebwerke, Ventile und Leitungen dicht beieinander, eingepackt in Isolierung.
Zwölf weitere Steuertriebwerke sitzen an der Kapsel selbst.
Die Kapsel braucht sie für den Wiedereintritt.

Doch wie testet man ein Teil, das noch im Orbit hängt?
Juli 2024, die White Sands Test Facility der NASA in der Wüste von New Mexico.
Ein Triebwerk derselben Bauart steht auf dem Prüfstand.
Die Ingenieure feuern es genau so, wie Starliner auf dem Weg zur Station gefeuert hat.
Hunderte Zündimpulse, dicht hintereinander.
Dazu spielen sie Szenarien für den Rückflug durch.
[RẼ] Dann sackt der Schub ab.
In der Wüste passiert dasselbe wie in der Umlaufbahn.
Zum ersten Mal hat man den Fehler vor sich, auf einem Prüfstand statt im All.
Und die Spur führt zu einem Stück Kunststoff.

[KAPITEL: Die Thermoskanne]
Was genau schnürt die Triebwerke ab, und halten sie auf dem Heimweg?
Die Spur führt in die Ventile für den Oxidator.
In diesen Ventilen sitzt eine Dichtung aus Teflon.
Teflon ist weich.
Das ist gewollt, denn es dichtet gut.
[RẼ] Wird es heiß, wird es zu weich.

Die Dichtung quillt auf, verformt sich und drückt sich in den Kanal.
Wie ein Gummistopfen, der in der Wärme aufgeht und ein Röhrchen halb verschließt.
Der Oxidator kommt nicht mehr richtig durch.
Ein Teil davon verdampft schon in der Leitung, es bilden sich Bläschen.
Das Triebwerk bekommt zu wenig.
Der Schub bricht ein.
Und die Software schaltet ab.

So steht es später auch im Untersuchungsbericht.
Zweiphasige Strömung im Oxidator.
Herausgedrückte Teflondichtungen in den Ventilen.
Unter extremer Hitze.

Die Hitze kommt von den eigenen Zündungen.
Viele kurze Impulse, dicht hintereinander.
Dazu die Wärme der großen Bahntriebwerke direkt daneben.
Und dann die Hundehütte selbst.

Die Isolierung soll die Leitungen in der Kälte des Alls warm halten.
Genau diese Isolierung hält die Hitze fest, wenn die Triebwerke Schlag auf Schlag feuern.
Das ist wie bei einer Thermoskanne.
Sie hält den Tee warm.
Aber sie lässt eben auch keine Wärme heraus.
Der Schutz wird zur Falle.

Und noch etwas steht im Bericht.
Vor dem bemannten Flug hat niemand eine komplette Hundehütte unter den Wärmebedingungen eines echten Fluges getestet.
Mit allen Triebwerken, über den vollen Zyklus.
Geprüft wurden die Triebwerke einzeln.
Das Zusammenspiel in der Hitze kannte man nicht.
Ein Stück Kunststoff hält jetzt ein ganzes Raumschiff an der Station fest.

Am 27. Juli feuert Starliner an der Station die 27 Steuertriebwerke, die noch nutzbar sind.
Der Schub ist fast normal.
Für Boeing ist das genug.
Starliner kann die Crew zurückbringen, sagt das Unternehmen.
[RẼ] Die Ingenieure der NASA sehen das anders.
Das Teflon verformt sich nicht nach Plan.
Niemand kann vorhersagen, was es beim Bremsmanöver für den Rückflug tut.
Oder beim Abtrennen des Servicemoduls.
Zwei Lager, ein Datensatz.
Und am Ende muss jemand unterschreiben.

[KAPITEL: Der 24. August]
Wer entscheidet, und warum schickt niemand sofort einen Dragon?
24. August 2024, Johnson Space Center in Houston.
Die Spitze der NASA trifft sich zur Flight Readiness Review, der Prüfung der Flugbereitschaft.
Am Ende ist die Entscheidung einstimmig.
Starliner kommt zurück.
Ohne Besatzung.

Danach tritt NASA-Chef Bill Nelson vor die Presse.
Er erinnert an Challenger im Jahr 1986 und an Columbia im Jahr 2003, an die Lehren aus diesen Unglücken.
Dann sagt er, warum die beiden oben bleiben.

[O-TON o03]

Nach ihm spricht Steve Stich, der Leiter des Commercial-Crew-Programms der NASA.
Er bringt es auf einen Satz.

[O-TON o04]

Das ist die Antwort.
Nicht, weil man weiß, dass Starliner versagt.
Sondern, weil niemand sicher sagen kann, dass Starliner es nicht tut.
Bei einem Testflug mit zwei Menschen an Bord reicht das.

Boeing sitzt an diesem Tag nicht auf dem Podium.
Das Unternehmen hält sein Raumschiff weiter für sicher.
Aber Boeing beugt sich der Entscheidung.
Nach zehn Jahren Entwicklung fliegt das eigene Raumschiff leer nach Hause.

Für den Notfall gibt es da längst einen Plan.
An der Station hängt Crew Dragon Endeavour von Crew-8.
Müsste die Station geräumt werden, kämen Wilmore und Williams auf provisorische Plätze am Kabinenboden.
Unter die vier regulären Sitze.
Ihre blauen Boeing-Anzüge könnten sie dort nicht anschließen.
Sauerstoff, Kühlung, Funk: Die Stecker passen nicht zusammen.

[RẼ] Und ein leerer Dragon, der sofort startet, ist gar nicht nötig.
An der Station herrscht kein Notfall.
Wilmore und Williams werden Teil der regulären Stammbesatzung.
Nach Hause fliegen sie mit dem nächsten planmäßigen Wechsel, mit Crew-9.
Für Calypso heißt das, dass sie allein fliegt.
Und eine Woche später kommt aus ihrem Lautsprecher ein Geräusch.

[KAPITEL: Calypso fliegt allein]
31. August 2024.
Wilmore meldet sich bei der Bodenkontrolle.
Aus einem Lautsprecher in Starliner kommt ein Geräusch.
Er hält das Mikrofon daneben.

[O-TON o05]

Ein Sonar-Ping aus der angedockten Kapsel.
Die Aufnahme geht um die Welt.
Zwei Tage später kommt die Erklärung der NASA.
Eine Rückkopplung im Audiosystem zwischen Station und Starliner.
Harmlos.
[RẼ] Kein Geheimnis, nur eine Tonschleife.

6. September, 22:04 Uhr Weltzeit.
Calypso löst sich von der Station.
Niemand sitzt an Bord.
Sie entfernt sich mit einer Folge kurzer Zündungen, damit die Triebwerke nicht wieder überhitzen.
Von der Station aus begleitet Suni Williams den Abflug.

[O-TON o06]

Auf dem Heimweg wird ein Triebwerk am Servicemodul heißer als erwartet.
Die GPS-Navigation verliert zeitweise das Signal.
[RẼ] Und dann ein neuer, dritter Fehler, diesmal an der Kapsel selbst.
Eines ihrer zwölf Steuertriebwerke zündet nicht.
So einen Fehler hat man an diesen Triebwerken vorher nie gesehen.

7. September, 04:01 Uhr Weltzeit.
Drei Fallschirme, Airbags, Wüstensand.
Calypso landet sicher in White Sands, New Mexico.
Für ein Raumschiff, dem man nicht mehr traute, ist das eine saubere Landung.
Die Kapsel, die Suni Williams getauft hat, kommt heim.
[RẼ] Nur ohne sie.

Eine Woche später spricht Williams live von der Station mit Journalisten.
Sie klingt nicht wie jemand, der festsitzt.

[O-TON o07]

Kein Wort von Gefangenschaft.
Für Crew-9 heißt das: umplanen.
Zena Cardman und Stephanie Wilson werden aus der Mannschaft genommen.
Am 28. September startet Crew Dragon Freedom mit nur zwei Menschen.
Nick Hague von der NASA und Alexander Gorbunow von der russischen Raumfahrtbehörde Roscosmos.
Daneben zwei leere Sitze.
Und im Gepäck zwei SpaceX-Anzüge, nach Maß geschneidert für Wilmore und Williams.

Am 29. September dockt Freedom an.
Ab jetzt parkt der Heimweg direkt an der Station.

[PAUSE 1.0s]

Wenn ihr solche Geschichten bis zum letzten Dokument verfolgen wollt, abonniert Raumzeugen.

[KAPITEL: Neun Monate]
Sind die beiden jetzt gestrandet?
So steht es in vielen Schlagzeilen.
[RẼ] Der Alltag an Bord erzählt etwas anderes.
Frachter bringen regelmäßig Nachschub, Cygnus, Progress und Dragon.
Wilmore und Williams arbeiten als Teil der Stammbesatzung.
Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.

Schon am 22. September übernimmt Suni Williams das Kommando über die ISS, von Oleg Kononenko.
Es ist das zweite Mal in ihrer Laufbahn.
Sie behält es bis zum 7. März 2025.

Am 30. Januar 2025 steigen Williams und Wilmore gemeinsam aus der Station.
Fünf Stunden und 26 Minuten im freien Raum.
Danach hat Williams 62 Stunden und sechs Minuten Außeneinsatz hinter sich, verteilt auf neun Ausstiege.
Mehr als jede andere Frau.
Den alten Rekord hielt Peggy Whitson.

Im Februar 2025 spricht Wilmore in einem Fernsehinterview mit dem US-Sender CNN.
Sinngemäß sagt er, man fühle sich weder im Stich gelassen noch festgesteckt noch gestrandet.
Man solle die Erzählung ändern, in vorbereitet und entschlossen.
Gestrandet ist niemand, der einen Rückflug hat, eine Aufgabe und das Kommando über die Station.

Ein Teil dieser Arbeit läuft auch über Deutschland.
Im europäischen Labor Columbus arbeiten Wilmore und Williams wie jede ISS-Crew.
Betreut wird Columbus rund um die Uhr vom DLR-Kontrollzentrum in Oberpfaffenhofen bei München.
Auch Europas Astronautinnen und Astronauten fliegen über Plätze der amerikanischen Seite zur Station.
Solange Starliner keine Menschen fliegt, gehen all diese Plätze über Crew Dragon.
Alexander Gerst, Matthias Maurer, der Schweizer Marco Sieber, in der Reserve die Österreicherin Carmen Possnig.
Für sie alle zählt jeder Platz.

Neun Monate Arbeit – und erst nach der Landung kommt der Moment, der alles dreht.
Mitte März 2025 kommt Crew-10 an, die Ablösung.
Am 18. März um 21:57 Uhr Weltzeit wassert Freedom im Golf von Mexiko, vor Tallahassee in Florida.
Um die Kapsel schwimmen Delfine.

[O-TON o08]

286 Tage.
4.576 Erdumrundungen.
Rund 195 Millionen Kilometer.
Ein amerikanischer Rekord ist das aber nicht, Frank Rubio blieb 371 Tage.
Knapp zwei Wochen später sitzen die beiden in Houston vor der Presse.
Und der Kommandant sagt einen Satz, mit dem kaum jemand gerechnet hat.

[KAPITEL: Wer trägt die Schuld?]
31. März 2025, Johnson Space Center.
Die Frage liegt seit Monaten in der Luft.
Wer trägt die Schuld?
Viele erwarten einen Seitenhieb auf Boeing.
[RẼ] Wilmore beginnt woanders.

[O-TON o09]

Er fügt hinzu, er hätte Fragen stellen können.
Und die Antworten darauf hätten das Blatt wenden können.
Dann weitet er den Blick.

[O-TON o10]

[PAUSE 1.2s]

Ein Kommandant, der den Preis dieser Fehler selbst bezahlt hat, zeigt zuerst auf sich.
Merkt euch diesen Satz: Wir alle tragen das.
Fast ein Jahr später sagt die Spitze der NASA offiziell etwas sehr Ähnliches.

19. Februar 2026.
Die NASA veröffentlicht den Bericht ihres Untersuchungsteams.
NASA-Chef Jared Isaacman stuft den Flug als Type-A Mishap ein.
Das ist die höchste Stufe der NASA-Unfallklassifizierung.
Für einen Testflug ist das ein hartes Urteil.

Die Ermittler finden technische Ursachen, die Hitze, das Teflon, die Strömung.
Und sie finden Fehler in der Organisation.
Der Bericht beschreibt auch den Anflug vom 6. Juni.
Starliner verliert dort zeitweise die Steuerung in allen sechs Freiheitsgraden.
[RẼ] Damals, im Juni 2024, klang das noch harmloser.
Da war vor allem von abgeschalteten Triebwerken die Rede.
Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.

Isaacman schreibt dazu einen Satz, der beide Seiten nennt.
„Boeing hat Starliner gebaut – aber die NASA hat ihn abgenommen und zwei Astronauten ins All geschickt.“
Und weiter: Die NASA habe zugelassen, dass ein übergeordnetes Programmziel technische und operative Entscheidungen beeinflusst hat.
Das Ziel, zwei Anbieter für den Flug in den Orbit und zurück zu haben.
Besonders während und unmittelbar nach der Mission.
„Wir korrigieren diese Fehler.“

Da war dieses eine Leck vor dem Start – die Dichtung, die drin blieb.
Der Bericht macht daraus keinen einzelnen Schuldigen.
Er beschreibt eine Dichtung, eine Hundehütte und ein Ziel, das Entscheidungen mitbestimmt hat.
Wilmore sagt: wir alle.
Isaacman sagt: die NASA auch.
Zwei Seiten, ein Eingeständnis.

[KAPITEL: Nach heutigem Stand]
Und was wird aus Starliner?
Am 24. November 2025 ändern NASA und Boeing den Vertrag.
Statt sechs fest zugesagter Flüge sind es nur noch vier.
Der erste davon, Starliner-1, fliegt ohne Menschen, nur mit Fracht.
Boeing überarbeitet die Hitzeschutzwände in den Hundehütten, dazu Material und Bauform der Ventildichtungen.

Nach heutigem Stand startet Starliner-1 frühestens Anfang 2027, ohne Besatzung.
Der nächste Flug mit Menschen ist frühestens für 2028 geplant.
Um 2030 soll die ISS außer Dienst gehen.
Das Fenster für Starliner ist schmal.
Ob Boeing es nutzt, entscheidet sich nicht in Pressemitteilungen, sondern im Orbit.

Dass es bei genau solchen Modulen auch anders laufen kann, zeigt ein Blick nach Bremen.
Dort baut Airbus für die ESA das Servicemodul von Orion, mit 24 Steuertriebwerken aus Lampoldshausen.
Bei Artemis I arbeitet es wie geplant – bei völlig anderer Bauart, kein direkter Vergleich.

Für Butch Wilmore und Suni Williams war es der letzte Flug ins All.
Wilmore verlässt die NASA im August 2025, nach 25 Jahren.
Williams geht Ende Dezember 2025, nach 27 Jahren.
Insgesamt war sie 608 Tage im All.

Am 24. August 2024 haben andere für die beiden entschieden.
Hättet ihr Butch und Suni mit Starliner heimfliegen lassen, mit 27 funktionierenden Triebwerken und einer Vorhersage, der niemand ganz traute?
Und sollte Starliner 2028 wieder Menschen fliegen, oder wäre die NASA mit einem anderen Anbieter besser dran?

Sechster Juni 2024.
Ein Raumschiff hält, rund 200 Meter vor der Station.
Zwei Menschen an Bord, eine Hand am Steuer.
Gestrandet waren die beiden nie.
Über drei andere Astronauten auf einer anderen Raumstation erzählt man sich bis heute etwas viel Hartnäckigeres: einen Streik im All.


## facts.md
# facts.md: E012 Boeing Starliner & die ISS – wie aus 8 Tagen 286 wurden
Mọi con số, ngày, lời trích trong `script.de.md` phải có dòng ở đây. Giờ: **UTC** trừ khi ghi khác (EDT = UTC−4, MDT = UTC−6). Đơn vị trong lời đọc: hệ mét (A.1 mục 4); số gốc lbf/dặm chỉ ghi ở đây để đối chiếu.

**Mức**: `2+` = dòng có ≥ 2 mã nguồn khác nhau (ghi "độc lập" khi khác tổ chức); `1` = chỉ 1 nguồn (sổ lỗi 88: `facts_xcheck.py` tự liệt kê, người chấm soi kỹ; lời đọc không được viết mạnh hơn nguồn); `⚠` = có điều kiện, xem cột Dữ kiện (chỉ dùng như ghi, hoặc phải đối chiếu băng/bài gốc trước khi đưa vào ngoặc kép).
**Bố cục bảng**: cột Nguồn để **cuối dòng** vì `facts_xcheck.single_source()` đọc mã `[NGUỒN]` ở ô cuối; để Mức cuối thì máy không bắt được dòng một nguồn.
**Chưa có `promise.md`** (Bước 2 của cổng duyệt đầu tập: tiêu đề + hook thumbnail). Bảng này bám `status.yaml topic`; khi Sếp chốt tiêu đề thì soát lại con số trên tiêu đề với F12/F36.
**Sửa sau cổng fact-check v1 (2026-12-16, `qa/fact-check_v1.md`, 82/100)**: Q07 thay bằng nguyên văn thật họp báo 31/03/2025 (bỏ chuỗi hỏi-đáp chế); F32 sửa chủ thể thành đội NASA Crew-9; Q05 chuyển nguồn CNN (cấm O-Ton); Q02 bỏ ngoặc kép, chỉ diễn giải; F38 và M4 ghi ngày PIT 19/02/2026; F40 tách mốc cũ / lịch 2026; F13 "khoảng 18 lần"; F36 bỏ "36 lần" và lý giải múi giờ; F08 "ehemalige Testpiloten der US Navy"; thống nhất "Alexander Gorbunow".

## Nguồn
NASA, thông cáo (News Releases):
- [NASA-14-256] NASA Release 14-256 (16/09/2014), CCtCap: https://www.nasa.gov/news-release/nasa-chooses-american-companies-to-transport-u-s-astronauts-to-international-space-station/
- [NASA-20-071] NASA Release 20-071 (07/07/2020), kết thúc rà soát OFT-1: https://www.nasa.gov/news-release/nasa-and-boeing-complete-orbital-flight-test-reviews/
- [NASA-24-074] NASA Release 24-074 (05/06/2024), phóng CFT: https://www.nasa.gov/news-release/liftoff-nasa-astronauts-pilot-first-starliner-crewed-test-to-station/
- [NASA-24-103] NASA Release 24-103 (24/08/2024), quyết định Starliner về không người: https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/
- [NASA-24-108] NASA Release 24-108 (30/08/2024), đổi tổ bay Crew-9 (trang sứ mệnh): https://www.nasa.gov/mission/nasa-spacex-crew-9/ (cùng URL với [NASA-CREW9]: coi là một nguồn NASA, không tính hai nguồn độc lập)
- [NASA-24-111] NASA Release 24-111 (07/09/2024), Starliner hạ cánh không người: https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/
- [NASA-25-034] NASA Release 25-034 (18/03/2025), Crew-9 về: https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/
- [NASA-CONTRACT-2025] NASA Release (24/11/2025), sửa hợp đồng Commercial Crew với Boeing: https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/
- [NASA-PIT-2026] NASA Release (**19/02/2026**), báo cáo Program Investigation Team (PIT) về CFT, phân loại Type-A Mishap: https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/

NASA, blog và trang sứ mệnh:
- [NASA-CFTBLOG] NASA Boeing Crew Flight Test Blog (05-09/2024): https://blogs.nasa.gov/boeing-crew-flight-test/ (bài 24/05, 06/06, 25/07, 07/08, 06/09/2024; bài ghép nối: https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/boeing-starliner-docks-to-station-with-nasa-astronauts/)
- [NASA-CCBLOG] NASA Commercial Crew Program Blog (2021-2024): https://blogs.nasa.gov/commercialcrew/ (bài 25/05/2022, 01/06/2023)
- [NASA-CFT] NASA mission page Boeing Crew Flight Test + press kit / Reporter's Notebook + cập nhật chương trình 2026: https://www.nasa.gov/mission/boeing-crew-flight-test/
- [NASA-CREW9] NASA mission page Crew-9 (blog 28-29/09/2024, họp báo hậu sứ mệnh 31/03/2025 tại JSC): https://www.nasa.gov/mission/nasa-spacex-crew-9/
- [NASA-ISSBLOG] NASA Space Station Blog (22/09/2024, 13/09/2024, 30/01/2025): https://www.nasa.gov/blogs/spacestation/
- [NASA-YT] Kênh NASA (họp báo, phát sóng CFT/Crew-9; Public Domain): https://www.youtube.com/@NASA ; kho https://images.nasa.gov/ , https://plus.nasa.gov/

NASA, báo cáo giám sát:
- [NASA-OIG] NASA Office of Inspector General, báo cáo Commercial Crew (gồm IG-24-005): https://oig.nasa.gov/
- [NASA-ASAP] NASA Aerospace Safety Advisory Panel, báo cáo năm 2023, 2025/2026: https://www.nasa.gov/asap/

NASA, tiểu sử phi hành gia:
- [NASA-BIO-BW] Barry E. Wilmore: https://www.nasa.gov/people/barry-e-wilmore/
- [NASA-BIO-SW] Sunita L. Williams: https://www.nasa.gov/people/sunita-l-williams/

Boeing, ULA, báo chí:
- [BOEING-SEC] Boeing SEC Form 10-K / 10-Q (2024, 2025), các khoản lỗ trước thuế Starliner: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000012927
- [ULA-CFT] ULA CFT Mission Booklet (Atlas V N22), dẫn qua trang NASA CFT: https://www.nasa.gov/mission/boeing-crew-flight-test/
- [SPO] SpacePolicyOnline (24/08/2024), dẫn thông điệp Boeing: https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/
- [ARS] Eric Berger, Ars Technica, phỏng vấn Butch Wilmore (04/2025): https://arstechnica.com/space/ (**chưa mở được bài gốc, chưa có link bài cụ thể** → chỉ dùng làm diễn giải theo tóm tắt phỏng vấn, kèm PIT; cấm ngoặc kép nguyên văn cho tới khi đối chiếu bài gốc từng chữ)
- [CNN-AC360] CNN, *Anderson Cooper 360*, phỏng vấn Wilmore và Williams từ ISS (13/02/2025): https://www.cnn.com/ (**không phải Public Domain**: cấm dùng băng/hình làm O-Ton hay tư liệu; chỉ trích chữ/diễn giải ngắn, dẫn nguồn trong lời đọc, không chữ nguồn trên hình, luật cứng 14)

ESA / DLR / Đức:
- [DLR-COLCC] DLR, Columbus-Kontrollzentrum Oberpfaffenhofen: https://www.dlr.de/de/rb/institut/columbus-kontrollzentrum
- [ESA-COL] ESA, Columbus: https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Columbus
- [ESA-ESM] ESA, Orion European Service Module: https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/European_Service_Module
- [ESA-ESM-PROP] ESA, ESM Propulsion (ArianeGroup Lampoldshausen): https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/Propulsion
- [ESA-ASTRO] ESA, Astronauts (đội phi hành gia, đội dự bị): https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts
- [TUM-LRT] TU München, Lehrstuhl für Raumfahrttechnik (Ulrich Walter): https://www.asg.ed.tum.de/lrt/ (trang tổ chức, **không chứa lời bình Starliner cụ thể**, xem F46)

## Khóa mâu thuẫn nguồn
Năm chỗ raw.md mục 6 đánh dấu. Kịch bản và thẻ trên hình chỉ được dùng cách viết ở cột "Khóa".

| # | Chỗ lệch | Khóa | Dòng |
|---|---|---|---|
| M1 | Kế hoạch ban đầu: "about a week" / "minimum of eight days" / "8-14 days" | **Rund acht Tage an der ISS** (kế hoạch tối thiểu chính thức). Không viết "eine Woche", không viết "8 bis 14 Tage". Tổng phóng-đáp kế hoạch ~9-10 ngày chỉ ghi ở đây, lời không nêu | F12 |
| M2 | Tổng thời gian: 286 hay 287 ngày | **286 Tage** (14:52 UTC 05/06/2024 → 21:57 UTC 18/03/2025 = 286 ngày 7 giờ 5 phút; đổi sang giờ CET là 22:57 CET vẫn ngày 18/03/2025, vẫn 286 ngày). 287 không dùng. Đi kèm khóa: **4.576 Erdumrundungen**, **rund 195 Millionen Kilometer** (121.347.491 dặm). "Neun Monate" là làm tròn của 286 ngày (≈ 9,4 tháng), được dùng. Không nhân/chia tỉ lệ 286 với 8 (khác phạm vi: 8 ngày là thời gian ở ISS, 286 ngày là cả sứ mệnh) | F36 |
| M3 | Số vết rò heli: 1, 3 hay 5 | Theo mốc: **1** dưới đất (05/2024) → **+2** trên đường bay đêm 05→06/06 (= **3**) → **+1** sau ghép nối 06/06 (= 4) → **+1** tuần sau (= **5**). Không viết "fünf Lecks beim Start" | F11, F14, F14a, F14b |
| M4 | Mức nghiêm trọng 06/06/2024: thông cáo 06/2024 vs báo cáo PIT 19/02/2026 | Diễn biến kể theo **PIT 19/02/2026** (tạm mất khả năng điều khiển 6 bậc tự do, phải miễn trừ luật bay). Cách nói 06/2024 chỉ dùng làm **đối chứng** ("damals hieß es …"), không làm sự thật. Không gán cụm "phần mềm hơi nhạy" thành lời trích nguyên văn (raw.md không có câu gốc) | F15, F16, F16a, F38 |
| M5 | Lịch bay lại Starliner-1: 2025/2026 có người (nguồn 2024) vs 04/2026 (thông cáo 24/11/2025) vs không người đầu 2027 (lịch 2026) | **Starliner-1 ohne Besatzung, frühestens Anfang 2027** (nói rõ "nach heutigem Stand", vì tập đăng sau 12/2026). Tuyệt đối không dùng lịch 2025/2026 có người, không dùng mốc 04/2026 như mốc hiện hành, không nêu tên tổ bay cũ (Tingle, Fincke, Kutryk, Yui) như tổ bay Starliner hiện tại | F37, F37a, F40 |

## Dữ kiện
| Mã | Dữ kiện | Mức | Nguồn |
|---|---|---|---|
| F01 | 16/09/2014: NASA trao 2 hợp đồng giá cố định CCtCap: Boeing 4,2 tỷ USD (CST-100 Starliner), SpaceX 2,6 tỷ USD (Crew Dragon); mỗi hợp đồng gồm chứng nhận và tối đa 6 chuyến vận hành. Nguyên văn: "Boeing received $4.2 billion and SpaceX received $2.6 billion to certify their crew transportation systems and fly up to six operational missions." | 2+ | [NASA-14-256]; [NASA-OIG] |
| F02 | 20/12/2019 OFT-1 (không người): đồng hồ sứ mệnh (MET) lệch 11 giờ, tàu đốt nhiên liệu sai, không ghép nối được ISS; đáp sớm 22/12/2019. Nhóm rà soát độc lập NASA-Boeing đưa ra 80 khuyến nghị. Nguyên văn: "The review team identified 80 recommendations for NASA and Boeing to address prior to the second uncrewed flight test." | 2+ | [NASA-20-071]; [NASA-OIG] |
| F03 | 08/2021: OFT-2 hoãn ngay trước phóng vì 13 van chất oxy hóa trong hệ đẩy Module Dịch vụ bị kẹt (hơi ẩm + N₂O₄ → axit nitric ăn mòn) | 1 | [NASA-CCBLOG] |
| F04 | 19-25/05/2022 OFT-2: ghép nối ISS và đáp an toàn; 2 động cơ OMAC ngắt sớm khi vào quỹ đạo, trục trặc ở RCS và hệ làm mát lúc tiếp cận trạm | 1 | [NASA-CCBLOG] |
| F05 | 06/2023: chuyến có người dự kiến 07/2023 hoãn vô thời hạn: đai nối mềm (soft links) của hệ 3 dù chịu tải thấp hơn tính toán; băng keo P213 quấn bó dây có thể cháy trong điều kiện nhất định | 2+ | [NASA-CCBLOG]; [NASA-ASAP] |
| F06 | Hợp đồng giá cố định: nhà thầu tự gánh phần vượt chi. Đến đầu 2025 tổng lỗ trước thuế của Boeing cho Starliner vượt khoảng 2 tỷ USD → lời: "mehr als zwei Milliarden Dollar Verlust". Crew Dragon bay vận hành từ 2020 | 2+ (độc lập) | [BOEING-SEC]; [NASA-OIG] |
| F07 | Tàu CFT là Spacecraft 3 (đã bay OFT-1), được Suni Williams đặt tên „Calypso“ (12/2019) theo tàu nghiên cứu của Jacques-Yves Cousteau | 1 | [NASA-CFT] |
| F08 | Tổ bay CFT: chỉ huy Barry „Butch“ Wilmore (sinh 29/12/1962, 61 tuổi lúc phóng), phi công Sunita „Suni“ Williams (sinh 19/09/1965, 58 tuổi lúc phóng); **cả hai đều từng là phi công thử nghiệm Hải quân Mỹ** (sĩ quan US Navy) → lời: „ehemalige Testpiloten der US Navy“; với cả hai đây là chuyến bay vũ trụ thứ 3 | 2+ | [NASA-BIO-BW]; [NASA-BIO-SW] |
| F09 | Tên lửa ULA Atlas V N22 (không chóp tải, 2 tầng đẩy phụ nhiên liệu rắn, Centaur 2 động cơ RL10A-4-2). Chuyến chở người đầu tiên trên tên lửa họ Atlas kể từ Mercury-Atlas 9 của Gordon Cooper (05/1963), sau 61 năm | 2+ | [ULA-CFT]; [NASA-CFT] |
| F10 | Lần đếm ngược 06/05/2024 hủy khoảng 2 giờ trước phóng: van xả áp oxy lỏng trên tầng Centaur rung, kêu vo ve. 01/06/2024: máy tính mặt đất (Ground Launch Sequencer) tự dừng ở T−3 phút 50 giây | 1 | [NASA-CFTBLOG] |
| F11 | Sau lần hủy 06/05: phát hiện **1** vết rò heli nhỏ ở mặt bích dẫn tới một động cơ RCS của Module Dịch vụ. NASA và Boeing chấp nhận bay mà không tháo Module Dịch vụ thay gioăng. Nguyên văn: "Teams determined that Starliner could still fly safely even if that single helium leak rate grew to 100 times worse." So sánh "nhỏ cỡ cúc áo" là hình ảnh của raw.md, không phải số đo → lời được dùng như so sánh đời thường, không nêu mm | 1 ⚠ | [NASA-CFTBLOG] |
| F12 | Phóng từ SLC-41, Cape Canaveral Space Force Station, Florida: **14:52:15 UTC 05/06/2024** (10:52 EDT). Kế hoạch: **khoảng 8 ngày ở ISS** (khóa M1), về bằng dù + túi khí ở miền Tây nước Mỹ | 2+ | [NASA-24-074]; [NASA-25-034] |
| F13 | Hệ đẩy Starliner: Khoang lái (tái dùng) có 12 động cơ RCS hydrazine (~445 N / 100 lbf) dùng khi tái nhập; Module Dịch vụ (dùng một lần) có 20 động cơ OMAC (~6.670 N / 1.500 lbf) và 28 động cơ RCS của Aerojet Rocketdyne (~378 N / 85 lbf; MMH + MON-3/N₂O₄, nén heli), **phần lớn gom trong 4 hộp cách nhiệt lồi ra ngoài** gọi là „doghouses“. OMAC mạnh hơn RCS **khoảng 18 lần** (1.500/85 = 17,65) → lời: „rund 18-mal so stark“ | 2+ | [NASA-CFT]; [NASA-PIT-2026] |
| F14 | Đêm 05→06/06/2024 trên quỹ đạo: thêm **2** vết rò heli mới → tổng **3**; tổ bay đóng các van heli trong giờ ngủ để giữ áp | 1 | [NASA-CFTBLOG] |
| F14a | Sau ghép nối 06/06/2024: phát hiện vết rò thứ **4** | 1 | [NASA-CFTBLOG] |
| F14b | Tuần sau đó (06/2024): vết rò nhỏ thứ **5** → tổng cộng **5** điểm rò heli trên Module Dịch vụ trong sứ mệnh (khóa M3) | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F15 | 06/06/2024, lúc tiếp cận ISS: **5 trong 28** động cơ RCS của Module Dịch vụ lần lượt bị phần mềm phát hiện-cô lập lỗi (FDIR) ngắt vì lực đẩy/áp suất buồng đốt tụt. Hướng đặt của các động cơ này: lời không nêu hướng | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F16 | Mất liên tiếp động cơ làm suy giảm điều khiển **6 bậc tự do** (tiến-lùi, trái-phải, lên-xuống, chúc, liệng, lăn) trong vùng tiếp cận. Diễn giải (không ngoặc kép) theo tóm tắt phỏng vấn Eric Berger 04/2025 + PIT 19/02/2026: sau khi mất động cơ thứ hai, Wilmore rơi vào trạng thái **chỉ còn chịu được đúng một lỗi nữa** (single fault tolerance) trước khi mất điều khiển 6 bậc tự do; luật bay khi đó đòi lùi xa khỏi trạm, nên phải **miễn trừ luật bay để không phải rời trạm**; sau đó tàu **tạm mất điều khiển 6 bậc tự do**. Wilmore chuyển sang lái tay giữ tàu ở điểm chờ khoảng 200 m trước trạm; Houston gửi lệnh đốt thử xung ngắn; cứu lại **4 trong 5** động cơ, 1 động cơ tắt hẳn tới hết chuyến. Phần kỹ thuật lấy theo PIT; [ARS] chưa có link bài cụ thể → chỉ dùng diễn giải, không trích nguyên văn | 2+ (độc lập) ⚠ | [NASA-PIT-2026]; [ARS] |
| F16a | Khóa M4: cách trình bày tháng 06/2024 nhẹ hơn (nói tới động cơ bị ngắt, không nhấn mạnh mất điều khiển 6 bậc tự do); báo cáo PIT công bố 19/02/2026 xác nhận tạm mất điều khiển 6-DOF (06/2024 → 02/2026 = khoảng 1 năm 8 tháng). Lời: "Erst knapp zwei Jahre später steht es in einem offiziellen Bericht." | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F17 | Ghép nối tự động vào cổng hướng trước của Harmony (IDA-2) **17:34 UTC 06/06/2024** (13:34 EDT), 26 giờ 42 phút sau phóng; mở cửa sập 19:45 UTC. Trễ so với kế hoạch: raw.md ghi "73 phút" nhưng mốc mục tiêu 12:15 EDT → thực tế 13:34 EDT là khoảng 80 phút → lời chỉ nói "mehr als eine Stunde später als geplant" | 1 ⚠ | [NASA-CFTBLOG] |
| F18 | Module Dịch vụ không có lá chắn nhiệt, bị tách và cháy trong khí quyển trước khi khoang lái đáp → không thu hồi được phần cứng lỗi; vì vậy Starliner được giữ ở ISS suốt mùa hè 2024 để tái dựng lỗi trên mặt đất | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F19 | 07/2024, NASA White Sands Test Facility (New Mexico): một động cơ RCS cùng loại bay được bắn mô phỏng đúng chuỗi xung lúc bay lên ISS, kèm các kịch bản đốt rời quỹ đạo. Số liệu "hơn 1.000 xung", "5 kịch bản" chỉ một nguồn → lời nói "Hunderte Zündimpulse" hoặc không nêu số | 1 ⚠ | [NASA-CFTBLOG] |
| F20 | Cơ chế: xung RCS dày + nhiệt từ OMAC bên cạnh bị nhốt trong doghouse → con dấu poppet bằng Teflon (PTFE) trong van chất oxy hóa mềm, phồng, trồi biến dạng, bóp dòng N₂O₄; kèm dòng oxy hóa hai pha (hóa hơi, xâm thực). Nguyên văn PIT: "Proximate technical causes included two-phase oxidizer flow (vaporization and cavitation) and Teflon poppet extrusion in oxidizer valves restricting propellant flow under severe thermal environments." Ngưỡng "~200 °C" trong raw.md không có nguồn rõ → lời không nêu số độ | 2+ | [NASA-CFTBLOG]; [NASA-PIT-2026] |
| F20a | Nghịch lý doghouse: lớp cách nhiệt được làm để giữ ấm đường nhiên liệu trong lạnh vũ trụ, cùng lớp đó giữ lại nhiệt khi bắn xung dồn dập (so sánh đời thường: bình giữ nhiệt / nồi kín) | 1 | [NASA-PIT-2026] |
| F20b | Trước CFT chưa từng thử đốt tích hợp cả cụm doghouse đủ chu trình nhiệt như lúc bay thật (thử từng động cơ rời) | 1 | [NASA-PIT-2026] |
| F21 | 27/07/2024: bắn thử khi đang ghép ở trạm 27 động cơ RCS còn dùng được; lực đẩy gần bình thường. Boeing coi số liệu này là đủ để chở tổ bay về; kỹ sư NASA phản bác: biến dạng Teflon không dự đoán được cho lần đốt rời quỹ đạo và lúc tách Module Dịch vụ | 2+ | [NASA-CFTBLOG]; [NASA-24-103] |
| F22 | 07-09/2024: phương án sơ tán khẩn cấp trên Crew-8 Dragon (Endeavour) đang đậu ở trạm: chỗ nằm tạm cho Wilmore và Williams trên sàn khoang, dưới 4 ghế tiêu chuẩn. Chi tiết "đệm mút chở hàng, vị trí C5 và C7" chỉ một nguồn → lời nói "provisorische Plätze am Kabinenboden", không nêu C5/C7 | 1 ⚠ | [NASA-CCBLOG] |
| F23 | Bộ đồ trong khoang màu xanh của Boeing và bộ đồ trắng-đen của SpaceX dùng đầu nối dây rốn (oxy, làm mát, liên lạc) khác chuẩn, không cắm chéo được; Crew-9 mang lên 2 bộ đồ SpaceX may theo số đo hai người | 2+ | [NASA-24-103]; [NASA-CREW9] |
| F24 | 24/08/2024, Agency Flight Readiness Review ở Johnson Space Center (Houston): NASA quyết định Starliner về không người lái, Wilmore và Williams ở lại ISS. Bill Nelson nói quyết định là đồng thuận (unanimous) và nhắc bài học Challenger (1986) và Columbia (2003). Boeing vẫn cho rằng tàu đủ an toàn | 2+ (độc lập) | [NASA-24-103]; [SPO] |
| F25 | Boeing không có người phát biểu ở họp báo NASA 24/08/2024; Boeing ra thông điệp ủng hộ quyết định. Câu "I know this is not the decision we had hoped for…" gán cho Mark Nappi qua thư nội bộ: chỉ một nguồn thứ cấp → **không dùng làm lời trích**; lời chỉ nói "Boeing beugt sich der Entscheidung" | 1 ⚠ | [SPO] |
| F26 | 31/08/2024: Wilmore báo Houston tiếng lạ từ loa trong Starliner, đưa micro lại gần; Houston mô tả "pulsing noise, almost like a sonar ping"; tin lan khắp thế giới. NASA ngày 02/09/2024: hồi tiếp âm thanh (audio feedback) do cấu hình liên lạc giữa trạm và Starliner, vô hại | 2+ | [NASA-CFTBLOG]; [NASA-YT] |
| F27 | **22:04 UTC 06/09/2024** (18:04 EDT): Starliner tách khỏi Harmony không người, dùng chuỗi xung đốt ngắn ("breakout burn", raw.md: 12 xung) để rời trạm nhanh, giảm tải nhiệt cho RCS. Số "12" chỉ một nguồn → lời không nêu | 1 ⚠ | [NASA-CFTBLOG] |
| F28 | Trên đường về không người (06-07/09/2024): một động cơ RCS ở Module Dịch vụ nóng hơn dự kiến; **1 trong 12 động cơ RCS của Khoang lái hỏng** (không đánh lửa; lỗi chưa từng gặp trước đó); dẫn đường GPS mất tín hiệu tạm thời. Lời: "ein neuer, dritter Fehler – diesmal an der Kapsel selbst" (lỗi thứ 3 tính theo loại: rò heli → RCS Module Dịch vụ → RCS Khoang lái) | 2+ | [NASA-24-111]; [NASA-CFTBLOG] |
| F29 | Khoang lái bung 3 dù, túi khí, đáp ở White Sands Space Harbor (New Mexico) **04:01:35 UTC 07/09/2024** (22:01 MDT tối 06/09). **Sửa raw.md**: KHÔNG phải "khoang Mỹ đầu tiên đáp đất liền bằng túi khí" (Starliner OFT-1 đã đáp ở White Sands bằng túi khí năm 2019) → không dùng câu "đầu tiên" | 2+ | [NASA-24-111]; [NASA-20-071] |
| F30 | NASA không phóng riêng một Dragon rỗng đi đón: trạm không có tình huống khẩn cấp; đưa Wilmore và Williams vào biên chế Expedition 71/72 và vào chuyến luân phiên định kỳ Crew-9. Chi phí "hàng trăm triệu USD" là suy luận của raw.md → lời không nêu số | 2+ | [NASA-24-103]; [NASA-CREW9] |
| F31 | Zena Cardman (chỉ huy dự kiến) và Stephanie Wilson được rút khỏi Crew-9 (công bố khoảng 30/08/2024); Crew-9 (Dragon „Freedom“) phóng **28/09/2024** từ SLC-40 với 2 người: Nick Hague (NASA) và **Alexander Gorbunow** (Roscosmos; NASA viết dạng Latin là *Aleksandr Gorbunov*; kịch bản Đức, thẻ, phụ đề chỉ dùng „Alexander Gorbunow“), mang 2 ghế trống và 2 bộ đồ SpaceX; ghép nối ISS **29/09/2024**. Từ đây tàu đưa họ về đậu sẵn ở trạm | 2+ | [NASA-24-108]; [NASA-CREW9] |
| F32 | Trạm được tiếp tế đều (Cygnus NG-21 08/2024, Progress MS-28/29, SpaceX CRS-31 11/2024). **Đội NASA của Crew-9 (Nick Hague, Suni Williams và Butch Wilmore)** cùng góp vào **hơn 150 thí nghiệm** và **khoảng 900 giờ nghiên cứu** trong sứ mệnh (con số là của **cả ba người**, không riêng Wilmore và Williams; Gorbunow không tính trong con số này) → lời: „Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.“ Cấm viết "die beiden" làm chủ ngữ của con số này | 1 | [NASA-25-034] |
| F33 | 22/09/2024: Suni Williams nhận quyền chỉ huy ISS (Expedition 72) từ Oleg Kononenko, lần thứ hai bà làm chỉ huy ISS; giữ tới 07/03/2025 | 1 | [NASA-ISSBLOG] |
| F34 | 30/01/2025: Williams và Wilmore đi bộ ngoài trạm (US EVA 92) 5 giờ 26 phút. Tổng EVA của Williams lên 62 giờ 6 phút qua 9 lần, vượt kỷ lục nữ của Peggy Whitson (60 giờ 21 phút) | 2+ | [NASA-ISSBLOG]; [NASA-BIO-SW] |
| F35 | Crew-10 tới 16/03/2025. Crew-9 tách ISS 05:05 UTC 18/03/2025 với Hague, Gorbunow, Wilmore, Williams; đáp biển ngoài khơi Tallahassee (Florida, vịnh Mexico, tiếng Đức „Golf von Mexiko“) **21:57 UTC 18/03/2025** (17:57 EDT); đàn cá heo bơi quanh khoang | 2+ | [NASA-25-034]; [NASA-YT] |
| F36 | **286 ngày** (khóa M2), **4.576 vòng quỹ đạo**, 121.347.491 dặm = **khoảng 195,3 triệu km** → lời: „286 Tage, 4.576 Erdumrundungen, rund 195 Millionen Kilometer“. Không tính tỉ lệ so với kế hoạch 8 ngày (khác phạm vi, khóa M2). Không phải kỷ lục Mỹ: Frank Rubio 371 ngày (2022-2023) | 2+ | [NASA-25-034]; [NASA-BIO-SW] |
| F37 | **24/11/2025**: sửa hợp đồng: số chuyến vận hành cam kết của Boeing từ 6 xuống 4 (2 chuyến còn lại thành tùy chọn); Starliner-1 đổi thành chuyến **chở hàng không người lái** | 1 | [NASA-CONTRACT-2025] |
| F37a | **Mốc CŨ, không dùng trong lời**: thông cáo 24/11/2025 ghi Starliner-1 sớm nhất **04/2026** (fact-check v1 xác nhận); mốc này đã trượt (xem F40). Nguồn 2024 ghi 2025/2026 có người: cũng không dùng (khóa M5) | 1 | [NASA-CONTRACT-2025] |
| F38 | **19/02/2026**: NASA công bố báo cáo PIT về CFT; Giám đốc NASA Jared Isaacman xếp sự cố CFT là **Type-A Mishap** (mức nặng nhất trong phân loại sự cố của NASA). Độ dày "hơn 300 trang" và ngưỡng thiệt hại "≥ 2 triệu USD" trong raw.md chưa đối chiếu → lời chỉ nói "die höchste Stufe der NASA-Unfallklassifizierung", không nêu số trang/ngưỡng | 1 ⚠ | [NASA-PIT-2026] |
| F39 | Báo cáo PIT (19/02/2026): nguyên nhân tổ chức: mục tiêu chương trình "phải có hai nhà cung cấp" đã chi phối quyết định kỹ thuật và vận hành, nhất là trong và ngay sau sứ mệnh (xem Q08) | 1 | [NASA-PIT-2026] |
| F40 | **Lịch cập nhật NASA/Boeing 2026** (thay mốc cũ 04/2026 ở F37a): Boeing sửa vách nhiệt trong doghouse và vật liệu/kết cấu gioăng van oxy hóa; **Starliner-1 không người lái, mục tiêu đầu năm 2027 (sớm nhất 01/2027)** (khóa M5) → lời: „nach heutigem Stand frühestens Anfang 2027, ohne Besatzung“. Chuyến chở người tiếp theo sớm nhất 2028 (chỉ nói "frühestens 2028", là kế hoạch, không phải chắc chắn). ISS dự kiến ngừng khoảng 2030 | 2+ | [NASA-CFT]; [NASA-ASAP] |
| F41 | Với cả hai, CFT/Crew-9 là chuyến bay vũ trụ cuối cùng của sự nghiệp | 2+ | [NASA-BIO-BW]; [NASA-BIO-SW] |
| F41a | Butch Wilmore nghỉ hưu khỏi NASA **08/2025**, sau **25 năm** ở NASA | 1 | [NASA-BIO-BW] |
| F41b | Suni Williams nghỉ hưu, **hiệu lực 27/12/2025**, NASA **công bố 01/2026**, sau **27 năm** ở NASA; tổng **608 ngày** trong vũ trụ qua 3 chuyến bay | 1 | [NASA-BIO-SW] |
| F42 | Columbus (phòng thí nghiệm ESA trên ISS) được điều hành 24/7 từ Columbus-Kontrollzentrum (Col-CC) của DLR ở Oberpfaffenhofen gần München (Bayern). Wilmore và Williams làm việc trong Columbus như mọi tổ bay ISS: raw.md không có danh sách thí nghiệm cụ thể → lời nói chung ("auch im europäischen Labor Columbus, betreut aus Oberpfaffenhofen"), không bịa thí nghiệm | 2+ (độc lập) | [DLR-COLCC]; [ESA-COL] |
| F43 | Tàu Orion (Artemis) dùng Module Dịch vụ châu Âu (ESM) do ESA cung cấp, nhà thầu chính Airbus, lắp ráp ở Bremen | 2+ | [ESA-ESM]; [ESA-ESM-PROP] |
| F44 | Mỗi ESM có 24 động cơ điều khiển tư thế 220 N do ArianeGroup làm ở Lampoldshausen (Baden-Württemberg); ESM bay Artemis I (khoảng 25,5 ngày) và hoạt động theo kế hoạch. **Sửa raw.md**: không viết "không một lỗi nhỏ" và không kết luận "Đức làm tốt hơn" (thiết kế, môi trường nhiệt khác hẳn Starliner) → lời chỉ đặt đối chiếu: cùng loại bộ phận, NASA giao cho châu Âu. Linh kiện từ Thụy Sĩ/Áo (Beyond Gravity, Magna Steyr) trong raw.md không có nguồn → không dùng | 2+ ⚠ | [ESA-ESM-PROP]; [ESA-ESM] |
| F45 | ESA bay phi hành gia lên ISS qua suất ghế đối tác của phía Mỹ (USOS); khi Boeing chưa chở người, toàn bộ suất phía Mỹ đi bằng Crew Dragon. Phi hành gia vùng DACH: Alexander Gerst, Matthias Maurer (Đức), Marco Sieber (Thụy Sĩ, đội ESA 2022); Carmen Possnig (Áo) thuộc **đội dự bị** ESA. "Nút thắt ghế" (Sitzplatz-Engpass) là **suy luận** của raw.md, không có văn bản ESA nói thẳng → lời chỉ dùng dạng đặt câu hỏi/nhận định có rào ("jeder Platz zählt"), không khẳng định ai mất suất | 1 ⚠ | [ESA-ASTRO] |
| F46 | Ulrich Walter (TU München, bay STS-55/D-2 năm 1993) có bình luận Starliner trên truyền thông Đức, nhưng raw.md **không có câu gốc, ngày, kênh** → **KHÔNG dùng** lời bình hay ý của Walter trong kịch bản cho tới khi có nguồn cụ thể (bài/đoạn phát sóng có ngày) | 1 ⚠ không dùng | [TUM-LRT] |

## Lời trích nguyên văn & O-Ton
Phụ đề DE dịch sát nghĩa (`title-thumbnail-rules.md` K9). Dòng `⚠`: đối chiếu băng/bài gốc từng chữ trước cổng kịch bản; không khớp thì chỉ dùng diễn giải, không ngoặc kép. Câu trích dài phải cắt theo A.8 (5-20 giây mỗi đoạn tiếng gốc). Dấu "..." trong nguyên văn = có lược bỏ; hai phần hai bên dấu "..." khi dựng là **hai đoạn cắt riêng**, không ghép như câu liền.

| Mã | Người nói · ngày · hoàn cảnh | Nguyên văn (EN) | Phụ đề DE | Mức | Nguồn · O-Ton |
|---|---|---|---|---|---|
| Q01 | Butch Wilmore (chỉ huy CFT) · 06/06/2024 · qua vô tuyến ngay sau khi ghép nối ISS | "Nice to be attached to the big city in the sky." | „Schön, an der großen Stadt am Himmel angedockt zu sein.“ | 2+ | [NASA-CFTBLOG]; [NASA-YT] · OT02 |
| Q02 | Butch Wilmore · phỏng vấn Eric Berger 04/2025 (nhắc lại lúc tiếp cận 06/06/2024) | **KHÔNG trích nguyên văn** (chưa mở bài gốc). Chỉ diễn giải theo tóm tắt phỏng vấn + PIT 19/02/2026: sau động cơ thứ hai, tàu chỉ còn chịu được đúng một lỗi nữa trước khi mất điều khiển 6 bậc tự do (single fault tolerance); phải miễn trừ luật bay để không phải rời trạm; rồi tạm mất điều khiển 6 bậc tự do (xem F16) | Diễn giải trong lời (không ngoặc kép, không chữ trích trên hình): „Später erzählt Wilmore: Nach dem zweiten Ausfall trennte sie nur noch ein einziger weiterer Fehler vom Verlust der Steuerung in allen sechs Freiheitsgraden. Um nicht von der Station wegzumüssen, musste eine Flugregel ausgesetzt werden.“ | 1 ⚠ diễn giải | [ARS] · không băng, không ngoặc kép |
| Q03 | Bill Nelson (Giám đốc NASA) · 24/08/2024 · họp báo JSC Houston | "Spaceflight is risky, even at its safest and even at its most routine. And a test flight, by nature, is neither safe nor routine. The decision to keep Butch and Suni aboard the International Space Station and bring Boeing's Starliner home uncrewed is the result of our commitment to safety: our core value and our North Star." (raw.md bỏ "even at its" và "And": theo băng họp báo) | „Raumfahrt ist riskant – selbst dann, wenn sie am sichersten und am meisten Routine ist. Und ein Testflug ist von Natur aus weder sicher noch Routine. Die Entscheidung, Butch und Suni an Bord der Internationalen Raumstation zu lassen und Boeings Starliner ohne Besatzung zurückzuholen, ist das Ergebnis unseres Bekenntnisses zur Sicherheit: unser Grundwert und unser Polarstern.“ | 2+ ⚠ | [NASA-24-103]; [NASA-YT] · OT03 (dùng câu 2 + câu 3, ≤ 20 s) |
| Q04 | Steve Stich (Commercial Crew Program Manager, NASA) · 24/08/2024 · cùng họp báo | "The bottom line relative to bringing Starliner back is there was just too much uncertainty in the prediction of the thrusters." | „Unterm Strich: Für die Rückkehr mit Starliner gab es einfach zu viel Unsicherheit in der Vorhersage der Triebwerke.“ | 1 ⚠ | [NASA-YT] (họp báo 24/08/2024; trang [NASA-24-103]) · OT03 |
| Q05 | Butch Wilmore · **phỏng vấn CNN *Anderson Cooper 360*, 13/02/2025**, từ ISS | "We don't feel abandoned, we don't feel stuck, we don't feel stranded... Help us change the narrative. Let's change it to prepared and committed." | „Wir fühlen uns nicht im Stich gelassen, nicht festgesteckt, nicht gestrandet … Helft uns, die Erzählung zu ändern. Ändern wir sie in: vorbereitet und entschlossen.“ | 1 ⚠ | [CNN-AC360] · **KHÔNG phải Public Domain NASA: CẤM dùng làm băng [O-TON]**, cấm dùng hình CNN; chỉ trích chữ ngắn / diễn giải, lời đọc dẫn nguồn („in einem Interview mit dem US-Sender CNN“), không chữ nguồn trên hình (luật cứng 14) |
| Q06 | Suni Williams · 13/09/2024 · họp báo trực tuyến từ ISS, một tuần sau khi Starliner về không người | "This is my happy place. I love being up here in space." | „Das ist mein Glücksort. Ich liebe es, hier oben im All zu sein.“ | 2+ | [NASA-ISSBLOG]; [NASA-YT] · O-Ton (họp báo 13/09/2024) |
| Q07 | Butch Wilmore · **31/03/2025** · họp báo hậu sứ mệnh Crew-9, NASA Johnson Space Center, Houston | "I'll start with me. There were questions that I, as the commander of the spacecraft, that I should have asked, and I did not. At the time I didn't know I needed to, and maybe you could call that hindsight, but I'll start and point the finger and I'll blame me. I could have asked some questions and the answers to those questions could have turned the tide. ... Responsibility with Boeing? Yes. Responsibility with NASA? Yes. All the way up and down the chain. We all are responsible. We all own this." | „Ich fange bei mir an. Es gab Fragen, die ich als Kommandant des Raumschiffs hätte stellen sollen – und ich habe sie nicht gestellt. Damals wusste ich nicht, dass ich sie stellen musste, vielleicht nennt man das Weisheit im Nachhinein. Aber ich fange an, zeige mit dem Finger auf mich und gebe mir selbst die Schuld. Ich hätte Fragen stellen können, und die Antworten darauf hätten das Blatt wenden können. … Verantwortung bei Boeing? Ja. Verantwortung bei der NASA? Ja. Die ganze Kette rauf und runter. Wir alle sind verantwortlich. Wir alle tragen das.“ | 2+ ⚠ (băng) | [NASA-CREW9]; [NASA-YT] · O-Ton OT06b (băng họp báo NASA, PD): người chạy máy tìm mốc giây, nghe đối chiếu từng chữ để căn phụ đề. **Cấm** dựng lại chuỗi hỏi-đáp „Hat Boeing versagt? Ja … Habe ich versagt? Ja“ và cấm gán câu „Ich habe versagt“ cho Wilmore |
| Q08 | Jared Isaacman (Giám đốc NASA) · 19/02/2026 · thông cáo công bố báo cáo PIT | "While Boeing built Starliner, NASA accepted it and launched two astronauts to space... Beyond technical issues, it is clear that NASA permitted overarching programmatic objectives of having two providers capable of transporting astronauts to-and-from orbit, influence engineering and operational decisions, especially during and immediately after the mission. We are correcting those mistakes." | „Boeing hat Starliner gebaut – aber die NASA hat ihn abgenommen und zwei Astronauten ins All geschickt … Über die technischen Probleme hinaus ist klar: Die NASA hat zugelassen, dass das übergeordnete Programmziel, zwei Anbieter für den Flug in den Orbit und zurück zu haben, technische und operative Entscheidungen beeinflusst hat – besonders während und unmittelbar nach der Mission. Wir korrigieren diese Fehler.“ | 1 | [NASA-PIT-2026] · văn bản: trích bằng chữ trên hình (rút 1-2 câu) hoặc lời kể; O-Ton chỉ khi có video họp báo PD |

**Băng tiếng gốc (O-Ton, Public Domain NASA; khai ở `oton.yaml` bước 2a):**

| Mã | Khoảnh khắc | Câu nghe được (EN) → phụ đề DE | Mốc theo raw.md (người chạy máy đo lại) | Nguồn |
|---|---|---|---|---|
| OT01 | Phóng Atlas V N22, 05/06/2024 14:52:15 UTC | Lời bình phóng / tổ bay; chỉ dùng câu nghe rõ trên băng (raw.md ghi "Let's put some fire in this rocket", "Go Atlas, Go Centaur, Go Starliner": ⚠ đối chiếu băng) | luồng phát sóng ~03:59:10-04:00:30 | [NASA-YT] |
| OT02 | Ghép nối 06/06/2024 17:34 UTC | = Q01 | video "Starliner Docks to Station" ~00:45-01:35 | [NASA-YT]; [NASA-CFTBLOG] |
| OT03 | Họp báo 24/08/2024 | = Q03, Q04 | Nelson ~00:01:15-00:03:10 | [NASA-YT] |
| OT04 | Tiếng "sonar" 31/08/2024 | Wilmore: "There's a strange noise coming through the speaker… I don't know what's making it." → „Aus dem Lautsprecher kommt ein seltsames Geräusch … Ich weiß nicht, woher es kommt.“ · Houston: "It was kind of like a pulsing noise, almost like a sonar ping." → „Eine Art pulsierendes Geräusch, fast wie ein Sonar-Ping.“ ⚠ đối chiếu băng loop gốc; chỉ dùng bản thu NASA, không bản lồng nhạc của đài | đoạn trao đổi ~1:35 | [NASA-YT]; [NASA-CFTBLOG] |
| OT05 | Tách trạm 06/09/2024 22:04 UTC & chạm đất 07/09/2024 04:01:35 UTC | Williams: "She is on her way home…" → „Sie ist auf dem Weg nach Hause …“ · "Touchdown, Calypso" ⚠ đối chiếu băng | phát sóng tách trạm / hạ cánh | [NASA-YT]; [NASA-24-111] |
| OT06 | Đáp biển Crew-9 18/03/2025 21:57 UTC | câu xác nhận đáp biển trên luồng NASA (⚠ nguyên văn theo băng) → „Splashdown bestätigt – willkommen zu Hause, Crew-9.“ | luồng đáp biển | [NASA-YT]; [NASA-25-034] |
| OT06b | Họp báo hậu sứ mệnh Crew-9, 31/03/2025, JSC | **Chỉ Q07** (Q05 là CNN, không PD, không thuộc băng này). Cắt theo A.8 thành 2 đoạn ≤ 20 s: đoạn A "I'll start with me. There were questions … and I did not." (có thể kéo tới "… I'll blame me."); đoạn B "Responsibility with Boeing? Yes. … We all own this." ⚠ đo mốc giây và đối chiếu từng chữ trên băng | ~00:05:00-00:18:00 (đo lại) | [NASA-YT]; [NASA-CREW9] |

## Thực thể
Tên đúng như trong kịch bản Đức | loại. **Dạng gạch đầu dòng là bắt buộc**: `coverage.entities()` chỉ đọc dòng `- Tên | loại` (regex `^\s*[-*]\s*…\|`), không đọc dòng bảng `| … |`. Tên người (loại `người`) được nhắc trong kịch bản cần ảnh chân dung `P0x` trong `footage.yaml` (V9). Phi hành gia Roscosmos dùng dạng Đức „Alexander Gorbunow“ (dạng NASA: Aleksandr Gorbunov; xem F31).
- Butch Wilmore | người
- Suni Williams | người
- Bill Nelson | người
- Steve Stich | người
- Jared Isaacman | người
- Nick Hague | người
- Alexander Gorbunow | người
- Zena Cardman | người
- Stephanie Wilson | người
- Oleg Kononenko | người
- Peggy Whitson | người
- Frank Rubio | người
- Gordon Cooper | người
- Jacques-Yves Cousteau | người
- Alexander Gerst | người
- Matthias Maurer | người
- Marco Sieber | người
- Carmen Possnig | người
- Cape Canaveral | nơi
- Florida | nơi
- Houston | nơi
- White Sands | nơi
- New Mexico | nơi
- Tallahassee | nơi
- Golf von Mexiko | nơi
- Pazifik | nơi
- Oberpfaffenhofen | nơi
- München | nơi
- Bayern | nơi
- Bremen | nơi
- Lampoldshausen | nơi
- Baden-Württemberg | nơi
- Starliner | tàu
- Calypso | tàu
- Crew Dragon | tàu
- Endeavour | tàu
- Freedom | tàu
- ISS | tàu
- Harmony | tàu
- Columbus | tàu
- Atlas V | tàu
- Centaur | tàu
- Orion | tàu
- Cygnus | tàu
- Progress | tàu
- Mercury-Atlas 9 | sự việc
- OFT-1 | sự việc
- OFT-2 | sự việc
- Crew Flight Test | sự việc
- Crew-8 | sự việc
- Crew-9 | sự việc
- Crew-10 | sự việc
- Expedition 72 | sự việc
- Starliner-1 | sự việc
- Artemis I | sự việc
- Challenger | sự việc
- Columbia | sự việc
- Doghouse | vật
- Teflon | vật
- Helium | vật
- NASA | tổ chức
- Boeing | tổ chức
- SpaceX | tổ chức
- ULA | tổ chức
- Aerojet Rocketdyne | tổ chức
- Roscosmos | tổ chức
- ESA | tổ chức
- DLR | tổ chức
- Airbus | tổ chức
- ArianeGroup | tổ chức
- Ars Technica | tổ chức
- CNN | tổ chức

