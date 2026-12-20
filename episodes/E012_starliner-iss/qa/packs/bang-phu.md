# Gói phiên Opus: bang-phu · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **15,747 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Thêm: episodes/E012_starliner-iss/qa/footage_summary.md | 1,868 |  |
| Đề đã duyệt | 261 |  |
| Kịch bản | 8,222 |  |
| Danh mục cảnh tóm tắt theo nguồn | 0 | chưa có |
| Tư liệu tóm tắt | 2,059 |  |
| Ứng viên hình mở | 195 |  |
| Bảng phủ hiện tại | 2,472 |  |
| Thực thể (facts.md) | 670 |  |

## Thêm: episodes/E012_starliner-iss/qa/footage_summary.md
# Tóm tắt kho tư liệu E012 (52 mục, 100% HD 720p/1080p)
| ID | Loại | Năm | Độ dài (s) | Res | Tiêu đề |
|---|---|---|---:|---|---|
| F01 | video | 2024 | 862 | 1280x720 | Starliner CFT Docking Day Highlights |
| F02 | video | 2024 | 81 | 1920x1080 | Starliner CFT Launch Broadcast Highlights |
| F03 | video | 2024 | 1866 | 1280x720 | Starliner CFT Isolated Launch Views |
| F04 | video | 2024 | 179 | 1920x1080 | Starliner CFT Mission Overview |
| F05 | video | 2024 | 213 | 1920x1080 | Starliner CFT Rollout Drone |
| F06 | video | 2024 | 88 | 1920x1080 | Starliner CFT Rollout Wilmore Williams |
| F07 | video | 2024 | 2074 | 1280x720 | Starliner CFT Training Resource Reel |
| F08 | video | 2019 | 182 | 1920x1080 | Starliner Service Module Hot Fire Test |
| F09 | video | 2019 | 46 | 1920x1080 | Starliner Crew Service Module Mate Broll |
| F10 | video | 2019 | 1859 | 1280x720 | Starliner OFT-1 Launch ISO Broll |
| F11 | video | 2019 | 615 | 1280x720 | Starliner OFT-1 Landing White Sands |
| F12 | video | 2022 | 415 | 1920x1080 | Starliner OFT-2 Rollout to SLC-41 |
| F13 | video | 2022 | 1018 | 1280x720 | Starliner OFT-2 Docking to ISS |
| F14 | video | 2024 | 660 | 1280x720 | NASA Starliner Status News Conference Aug 24 2024 |
| F15 | video | 2024 | 2650 | 1280x720 | Starliner CFT Uncrewed Undocking Sept 6 2024 |
| F16 | video | 2024 | 420 | 1280x720 | Starliner CFT Reentry and Landing Sept 7 2024 |
| F17 | video | 2024 | 361 | 1280x720 | Wilmore and Williams ISS Research Broll |
| F18 | video | 2025 | 159 | 1920x1080 | Crew-9 Scientific Mission Highlight |
| F19 | video | 2025 | 178 | 1920x1080 | Space to Ground Suni Williams EVA Record |
| F20 | video | 2024 | 86 | 1920x1080 | SpaceX Crew-9 Launch Highlights |
| F21 | video | 2024 | 1107 | 1920x1080 | SpaceX Crew-9 Isolated Launch Views |
| F22 | video | 2025 | 1658 | 1280x720 | SpaceX Crew-10 Flight Day 2 Highlights |
| F24 | video | 2025 | 360 | 1280x720 | Crew-9 Post-Flight News Conference Mar 31 2025 |
| F25 | video | 2023 | 110 | 1920x1080 | Orion Artemis II ESM Media Day Broll |
| F26 | video | 2023 | 796 | 1920x1080 | Artemis II ESM Solar Panel Testing |
| F27 | video | 2024 | 2504 | 1280x720 | NASA Astronauts Wilmore and Williams News Conference From ISS (Sept 13 2024 |
| F28 | video | 2024 | 133 | 1920x1080 | Boeing Starliner CFT Docking to ISS Highlights (NASA TV feed) |
| F29 | video | 2024 | 180 | 1280x720 | NASA Boeing CFT Rendezvous and Docking (04:30-04:33 slice for O-Ton o01) |
| A01 | audio | 2024 | 89 |  | NASA ISS Air-to-Ground Audio: Starliner pulsing noise (Aug 31 2024) |
| D01 | doc | 2026 | 0 |  | NASA Starliner CFT Propulsion Anomalies Investigation Report (Feb 19 2026) |
| I01 | image | 2024 | 0 |  | Boeing Starliner Approaches ISS (June 6 2024) |
| I02 | image | 2024 | 0 |  | Boeing Starliner Approaches ISS angle 2 (June 6 2024) |
| I03 | image | 2024 | 0 |  | Boeing Starliner Docked to ISS Harmony Port (June 2024) |
| I04 | image | 2024 | 0 |  | NASA Boeing CFT Liftoff Atlas V (June 5 2024) |
| I05 | image | 2024 | 0 |  | Starliner CFT Recovery at White Sands (Sept 2024) |
| I06 | image | 2025 | 0 |  | Suni Williams Expedition 72 Spacewalk (Jan 2025) |
| I07 | image | 2024 | 0 |  | Starliner at Harmony Port (July 2024) |
| I08 | image | 2024 | 0 |  | CFT Crew Portrait Suni Williams and Butch Wilmore |
| I14 | image | 2023 | 0 |  | Boeing CFT Crew Module Mate to Service Module (Jan 2023) |
| I15 | image | 2023 | 0 |  | Boeing CFT Service Module close-up (Jan 2023) |
| I16 | image | 2024 | 0 |  | Starliner CFT Undocking from ISS (Sept 6 2024) |
| I17 | image | 2024 | 0 |  | Expedition 72 Crew Portrait (Oct 2024) |
| I19 | image | 2025 | 0 |  | SpaceX Crew-9 Splashdown (March 18 2025) |
| P01 | image | 2024 | 0 |  | Butch Wilmore aboard ISS (June 2024) |
| P02 | image | 2024 | 0 |  | Suni Williams aboard ISS (Nov 2024) |
| P03 | image | 2021 | 0 |  | NASA Administrator Bill Nelson Official Portrait |
| P04 | image | 2024 | 0 |  | Steve Stich NASA Commercial Crew Manager |
| P05 | image | 2024 | 0 |  | SpaceX Crew-9 Astronaut Nick Hague Portrait |
| P06 | image | 2026 | 0 |  | NASA Administrator Jared Isaacman (2026) |
| P07 | image | 2024 | 0 |  | Alexander Gorbunow (iss072e098007) |
| P08 | image | 2024 | 0 |  | Zena Cardman (jsc2024e022261_alt) |
| P09 | image | 2019 | 0 |  | Stephanie Wilson (NHQ201907110001) |
| P10 | image | 2022 | 0 |  | Oleg Kononenko (jsc2023e052791) |
| P11 | image | 2001 | 0 |  | Peggy Whitson (KSC-02pd0637) |
| P12 | image | 2020 | 0 |  | Frank Rubio (NHQ202009160009) |
| P13 | image | 1964 | 0 |  | Gordon Cooper (s64-31847) |
| P14 | image | 2013 | 0 |  | Alexander Gerst (jsc2013e069169) |
| P15 | image | 2020 | 0 |  | Matthias Maurer (jsc2020e056158_alt) |
| P16 | image | 2024 | 0 |  | Marco Sieber (NHQ202404150015) |
| P17 | image | 1972 | 0 |  | Jacques-Yves Cousteau (1972, ref only) |
| F14b | video | 2024 | 480 | 1280x720 | NASA Starliner Status News Conference Aug 24 2024 (Opening 00:00-08:00, Nel |
| F23 | video | 2025 | 600 | 1280x720 | NASA SpaceX Crew-9 Re-Entry and Splashdown (March 18 2025, 01:05-01:15) |
| F30 | video | 2025 | 180 | 1280x720 | NASA SpaceX Crew-9 Splashdown Dolphins Recovery (March 18 2025, 01:33:30-01 |

## Đề đã duyệt
- topic: Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden
- angle: Gỡ huyền thoại bị bỏ rơi trên vũ trụ; bài toán kỹ thuật động cơ đẩy RCS quá nhiệt & rò heli, căng thẳng quản trị rủi ro NASA-Boeing, đưa Starliner hạ cánh không người lái 09/2024, chuyển Butch Wilmore & Suni Williams sang Crew-9 (SpaceX) trở về 03/2025, kết nối mạch thời sự Starliner-1 chuẩn bị bay lại đầu năm 2027
- length_group: 22-26
- skin: raumzeugen
- title_approved: Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte
- title_approved_by: Sếp, 2026-12-17 (qua MrBeast); PA#1 vidIQ 83; khuôn K5; PA1 T4 (200 M / STARLINER / STEUERUNG WEG?), PA2 T2 (DIESE BOX / WAR SCHULD?)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Kịch bản
# E012 Skript (Deutsch)
<!-- Phần trên dòng --- là ghi chú cho người làm (sổ tay A.11), máy không đọc. -->
- Bản v5 (2026-12-17, Opus 5.5 Medium, vai `sua-kich-ban`): sửa gộp đủ 12 hàng lỗi nhẹ của `qa/qc-script_v1.md` vào bản v4.
  - Hàng 1: thêm câu móc „acht Tage → 286 Tagen, nicht mit Boeing“ thành đoạn riêng ngay trước Nhịp 1. Đoạn này chỉ có 1 con số. Đoạn „Geplant sind…“ cũ ở Haltepunkt viết lại, bỏ số để không lặp.
  - Hàng 2 & 7: phá chuỗi mở đoạn bằng trạng ngữ thời gian ở Festpreis và Calypso. Chữ *Handwerker* giờ chỉ còn 1 lần.
  - Các hàng còn lại sửa theo phiếu: statt untersucht, đại từ es ở White Sands, Wilmore und Williams ở Thermoskanne, harmlos, Sinngemäß, Nhịp 2, câu 28 chữ, „schreibt Isaacman zum Schluss“, Nhịp 3.
- Bản v4: Opus 5.5 Medium viết lại từ đầu ngày 2026-12-17, theo space-studio-core v1.6.0. Gồm CTA 3 nhịp v6.0, chuẩn 100% Native Spoken Documentary German (v1.4.0), Cinema Storytelling L0–L7 và Anti-AI DE AI-01..AI-15 (v1.5.0). Không chép câu nào từ `script.de.v3-backup.md`.
- **Độ dài:** em đếm tay được khoảng 2.750 chữ lời đọc. Cộng khoảng 93 s O-Ton và 1,2 s nghỉ, tổng khoảng 22,7 phút. Máy phải xác nhận lại trong khung 2.700–3.000 chữ.
- **Kiểu cấu trúc (A.6):** K3 Câu hỏi lớn, dạng điều tra gỡ huyền thoại „gestrandet / im Stich gelassen“.
  - Hook mở giữa cảnh tiếp cận trong khoảng 93 chữ đầu: rund 200 Meter, 5 von 28 động cơ tắt, Wilmore lái tay.
  - Tiếp theo là câu móc lời hứa của tiêu đề, khoảng chữ 94–112: acht Tage → 286 Tage, nicht mit Boeing.
  - Nhịp 1 nằm ở khoảng chữ 113–130 (khoảng 0:49–0:57), sau đó vào thẳng chương đầu.
- **L0, mốc ngày:** chỉ đọc thành lời 4 mốc ngày lịch:
  - 6. Juni 2024: tiếp cận ISS.
  - 24. August 2024: NASA quyết định.
  - 18. März 2025: đáp biển.
  - 19. Februar 2026: báo cáo PIT.
  - Mọi mốc phụ đổi thành khoảng cách tương đối, và từ v5 phần lớn được đẩy vào giữa câu (damals, noch im selben Monat, Einen Tag vor dem Anflug, Sieben Wochen nach dem Andocken, eine Woche nach der Entscheidung, Knapp fünf Wochen vor der Landung, fünf Monate nach der Rückkehr…).
  - Không câu nào mở bằng ngày. Không đọc giờ đồng hồ, không có vùng realtime.
- **Thang câu hỏi:**
  1. Haltepunkt: vì sao động cơ tắt ngay trước đích. Trả ở Beweise và Thermoskanne.
  2. Haltepunkt: vì sao NASA không đưa tổ bay về bằng Boeing. Trả ở Thermoskanne và Einstimmig (o04 Stich, khoảng 58%, trước mốc 75%).
  3. Thermoskanne: động cơ có trụ được đường về không. Trả ở Einstimmig.
- **Cài trước → trả sau:**
  - #1: „knapp zwei Jahre danach ein offizieller Bericht“ (Haltepunkt) → PIT, 6 bậc tự do, „Damals hieß es“ ở chương Verantwortung (F16, F16a, F38, khóa M4).
  - #2: „gestrandete Astronauten“ (Haltepunkt) → CNN, chỉ diễn giải, ở Neun Monate (Q05).
  - #3: Williams đặt tên Calypso (Festpreis) → „ist zurück, nur ohne sie“ (Calypso fliegt allein) → „nach Hause gebracht hat sie keiner von beiden“ (chương cuối).
  - #4: bộ đồ xanh Boeing không cắm được vào SpaceX (Einstimmig) → 2 bộ đồ may đo mang lên bằng Freedom.
  - #5: „vier Kästen“ (Haltepunkt) → Hundehütten (Beweise) → nghịch lý bình giữ nhiệt (Thermoskanne).
  - Vòng mở phụ: tiếng lạ từ loa (Haltepunkt) → o05 tiếng „sonar“.
- **L5, kiểu kết chương luân phiên:**

| Chương | Kiểu kết |
|---|---|
| Haltepunkt | (a) vật |
| Festpreis | (c) sự thật |
| Leck | (a) vật |
| Beweise | (c) sự thật |
| Thermoskanne | (a) vật |
| Einstimmig | (b) o04 |
| Calypso | (a) vật |
| Neun Monate | (b) o08 |
| Verantwortung | (c) lời Isaacman |
| Nach heutigem Stand | Nhịp 3 |

- **CTA v6.0:**
  - Nhịp 1: ngay sau câu móc, mệnh lệnh ngôi du, 18 chữ, duy nhất 1 lần nhắc đăng ký.
  - Nhịp 2: sau o10 và [PAUSE 1.2s], khoảng 83% thời lượng ước tính. Một câu hỏi ngôi du, đã sửa nghĩa: tự trách vì *không* hỏi. Không nhắc bình luận.
  - Nhịp 3: khoảng 36 chữ cuối, gồm lời mời Comment và Like nối lại câu hỏi Nhịp 2, rồi dấu ấn kênh chung (cta_brand v1.6.1, không nhắc tên kênh chính xác). Không cầu nối End Screen, không lời chào.
- **Xưng hô:** du ở 3 chỗ: Nhịp 1 „abonnier“, Nhịp 2 „Hättest du“, Nhịp 3 „Schreib … ob du … lass“. Không có ihr/euch gọi người xem, không có Sie ngài.
- **O-Ton:**
  - o01 (Haltepunkt, khoảng 1:40) và o02 (Leck, khoảng 5:45) đều trong 6 phút đầu.
  - o03–o10 theo đúng thứ tự `oton.yaml`.
  - Q02 và Q05 chỉ diễn giải. Q08 gồm lời kể và 1 câu trích thông cáo của Isaacman trong ngoặc kép.
- **Góc DACH:**
  - Neun Monate: Columbus / Oberpfaffenhofen, suất ghế ESA nói có rào „zählt damit jeder Platz“ (F42, F45).
  - Nach heutigem Stand: Orion ESM Bremen / Lampoldshausen, chỉ đặt đối chiếu (F43, F44).
  - Không nhắc Ulrich Walter, không nhắc Possnig.
- **Điều mới của tập:**
  - Báo cáo PIT và mức Type-A (F38, Q08).
  - Cơ chế Teflon và nghịch lý doghouse (F20, F20a, F20b).
  - Bằng chứng tự cháy và thử lại ở White Sands (F18, F19).
  - Lời nhận trách nhiệm của Wilmore (Q07).
  - Hậu cần: bộ đồ, chỗ nằm tạm trên sàn Endeavour, 2 ghế trống (F22, F23, F31).
  - Hợp đồng giảm từ 6 xuống 4 chuyến; Starliner-1 không người, sớm nhất đầu 2027 (F37, F40).
- **Lexicon cần soát trước TTS:**
  - „Atlas V“ đọc „Atlas fünf“, „Artemis I“ đọc „Artemis eins“.
  - Soát thêm Isaacman, Hague, Gorbunow, Stich, Type-A Mishap, Doghouses, Oberpfaffenhofen, Crew-8/-9/-10 (bảng mục 6 trong phiếu chấm).
- ⚠ **Trước cổng:** o02, o05, o06, o08, o09, o10 phải đối chiếu từng chữ trên băng (facts OT01, OT04–OT06b).
- **Thí nghiệm (hiến pháp Điều 6):** không.

---
Rund zweihundert Meter vor der Internationalen Raumstation hängt ein Raumschiff im All und kommt nicht mehr weiter.
Es ist Boeings Starliner, der an diesem 6. Juni 2024 im Auftrag der NASA zum ersten Mal Menschen zur ISS bringt.
Kommandant Butch Wilmore hat auf Handsteuerung umgeschaltet und hält die Kapsel auf ihrem Haltepunkt.

Am Servicemodul schaltet die Bordsoftware ein Steuertriebwerk nach dem anderen ab, weil der Schub einbricht.
Fünf von achtundzwanzig sind inzwischen weg, und mit jedem Ausfall schrumpft der Spielraum für den Piloten.
Gehorcht die Kapsel nicht mehr, verlangen die Flugregeln den Rückzug von der Station, ohne anzudocken.

Geplant waren rund acht Tage an der Station.
Tatsächlich kehren Wilmore und seine Pilotin erst nach 286 Tagen zurück – und nicht mit Boeing.

Wie es so weit kommen konnte, steht heute in den Akten – abonnier diesen Kanal, dann gehen wir sie zusammen durch.

[KAPITEL: Der Haltepunkt]

In Houston suchen die Flugleiter nach einem Ausweg, während Wilmore die Kapsel ruhig hält.
Sie schicken kurze Testimpulse an die abgeschalteten Triebwerke, um sie wieder zum Zünden zu bringen.
Vier der fünf springen wieder an, das letzte bleibt bis zum Ende des Fluges aus.

Mit mehr als einer Stunde Verspätung dockt Starliner schließlich an der Station an.
Über Funk klingt Wilmore danach fast beiläufig.

[O-TON o01]

An Bord ist auch Pilotin Suni Williams.
Dieselbe Kapsel sollte die beiden nach gut einer Woche wieder nach Hause bringen.
Daraus werden mehr als neun Monate, und heim fliegen sie in einer Kapsel von SpaceX.

Was in diesen Minuten vor der Station genau passiert, hält erst knapp zwei Jahre danach ein offizieller Bericht fest.
Wilmore erzählt später, dass sie nach dem zweiten Ausfall nur noch ein einziger weiterer Fehler vom Verlust der Steuerung trennte.
Damit Starliner nicht von der Station wegmusste, wurde eine Flugregel ausgesetzt.

Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All zurückgelassen.
Aus einem Lautsprecher an Bord dringt später sogar ein Geräusch, über das man rund um den Globus rätselt.

Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Ziel die Triebwerke?
Weshalb holt die NASA ihre Crew danach nicht mit Boeing zurück?
Die Spur führt zu vier Kästen am Servicemodul und zu einem Vertrag, der zehn Jahre älter ist.

[KAPITEL: Der Festpreis]

Die NASA sucht damals Raumschiffe, die Astronauten zur ISS bringen, und vergibt dafür gleich zwei Aufträge.
Boeing erhält 4,2 Milliarden Dollar, der jüngere Konkurrent SpaceX 2,6 Milliarden.
Beide Verträge haben einen festen Preis.
Wird es teurer, zahlt die Firma die Differenz selbst, wie ein Handwerker, der einen Pauschalpreis zugesagt hat.

Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr um elf Stunden falsch.
Die Kapsel verbrennt Treibstoff zur falschen Zeit und verfehlt die Station.
Ein Prüfteam von NASA und Boeing listet danach 80 Empfehlungen auf.

Suni Williams tauft diese Kapsel noch im selben Monat.
Sie nennt sie Calypso, nach dem Forschungsschiff von Jacques-Yves Cousteau.
Dieselbe Kapsel soll Jahre später mit Menschen fliegen.

Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Antrieb fest.
Feuchtigkeit hat mit dem Oxidator Salpetersäure gebildet, und die Säure hat die Ventile angegriffen.
Die Station erreicht die Kapsel erst im Jahr darauf, mit Störungen an Triebwerken und an der Kühlung.

Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen weniger Last aushalten als berechnet.
Zudem kann ein Klebeband um die Kabelbündel unter bestimmten Bedingungen brennen.
Der erste Crewflug wird auf unbestimmte Zeit verschoben.

[RẼ]
Bei SpaceX fliegen da schon seit 2020 Astronauten im regulären Dienst.
Boeing dagegen bucht bis Anfang 2025 mehr als zwei Milliarden Dollar Verlust auf Starliner.
Jede weitere Verzögerung geht auf Boeings eigene Rechnung.

Kein einziger Mensch ist bis zum Sommer 2024 mit einem Starliner ins All geflogen.

[KAPITEL: Ein akzeptiertes Leck]

Butch Wilmore ist 61 Jahre alt, Suni Williams 58.
Beide sind ehemalige Testpiloten der US Navy, und für beide ist es der dritte Flug ins All.
Wilmore führt als Kommandant, Williams fliegt als Pilotin.

Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Menschen an Bord seit Gordon Cooper, 61 Jahre zuvor.
Zwei Anläufe brechen trotzdem ab, bevor sie überhaupt abhebt.

Beim ersten Versuch summt ein Ventil an der Oberstufe.
Beim zweiten stoppt ein Bodencomputer den Countdown knapp vier Minuten vor dem Start.

Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliumleck am Servicemodul, an einem Flansch zu einem Steuertriebwerk.
Helium drückt dort den Treibstoff zu den Düsen.
NASA und Boeing entscheiden, das Modul nicht zu zerlegen und mit dem Leck zu fliegen.
Nach ihrer Rechnung bliebe Starliner sogar dann sicher, wenn das Leck hundertmal schlimmer würde.
Die Dichtung bleibt, wo sie ist, und mit ihr das Leck.

[RẼ]
Einen Tag vor dem Anflug hebt die Atlas V in Cape Canaveral ab, beim dritten Versuch.

[O-TON o02]

In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf, jetzt sind es drei.
Während der Schlafphase bleiben die Heliumventile geschlossen, damit der Druck hält.

Nach dem Andocken finden die Teams ein viertes Leck, eine Woche darauf ein fünftes.
An der Station hängt nun ein Raumschiff, das an mehreren Stellen Druckgas verliert und dessen Triebwerke im Anflug ausgefallen sind.
Calypso hat angedockt, und an ihrem Servicemodul sitzen vier Kästen, in die im Orbit niemand hineinschauen kann.

[KAPITEL: Beweise, die verglühen]

Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbauen und auf den Prüfstand legen.
Bei Starliner geht das nicht, denn das Servicemodul hat keinen Hitzeschild.
Vor der Landung trennt es sich von der Kapsel und verglüht in der Atmosphäre, samt allen defekten Teilen.
Was dort versagt, kann niemand ausbauen – die Ingenieure müssen es am Boden nachstellen.
Calypso bleibt den Sommer über angedockt, damit sich jeder Befund vom Boden noch im Orbit gegenprüfen lässt.

Das Servicemodul trägt achtundzwanzig kleine Steuertriebwerke für feine Korrekturen.
Zwölf weitere sitzen an der Kapsel selbst und arbeiten erst beim Wiedereintritt.

Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so stark wie ein kleines.
Die meisten Düsen stecken gebündelt in Kästen, die außen am Modul hervorstehen.
Die Ingenieure nennen sie Doghouses, Hundehütten.

[RẼ]
Auf dem NASA-Testgelände White Sands in New Mexico spannen Techniker ein baugleiches Flugtriebwerk in einen Prüfstand.
Sie feuern es mit derselben Impulsfolge, die Starliner beim Anflug auf die Station durchlaufen hat, Hunderte Zündimpulse hintereinander.
Wilmore und Williams warten derweil an Bord der Station auf das Ergebnis.

In der Wüste passiert dasselbe wie im Orbit.
Der Schub des Testtriebwerks bricht ein, so wie vor der Station.
Der Ausfall lässt sich am Boden wiederholen, nur die Ursache steckt noch irgendwo in der Hundehütte.

[KAPITEL: Die Thermoskanne]

Die Ingenieure finden sie in einem Ventil, das den Oxidator in jedes Triebwerk lässt.
Darin sitzt eine kleine Dichtung aus Teflon.
Feuern die Düsen dicht hintereinander, staut sich die Hitze, und die Dichtung wird weich.
Sie quillt auf, wird aus ihrer Form gedrückt und verengt den Weg für den Treibstoff.
Zugleich verdampft ein Teil des Oxidators in der Leitung, und Gasblasen stören den Fluss.

Die Hundehütten sind isoliert, damit die Leitungen in der Kälte des Alls warm bleiben.
Beim Dauerfeuer hält dieselbe Isolierung die Wärme fest, wie eine Thermoskanne, die nichts mehr herauslässt.
Die großen Triebwerke direkt daneben heizen den Kasten zusätzlich auf.

Vor dem Flug hatte man die Düsen einzeln getestet.
Eine komplette Hundehütte mit allen Hitzezyklen eines echten Anflugs hat vor dem Start niemand im Ganzen geprüft.
Halten die Triebwerke den Heimweg aus?

[RẼ]
Sieben Wochen nach dem Andocken zünden die Teams die Triebwerke direkt an der Station.
Bis auf eines laufen alle Steuertriebwerke, und ihr Schub liegt fast im Normalbereich.
Boeing hält das für ausreichend, um die Crew mit Calypso heimzubringen.

Die Ingenieure der NASA widersprechen, weil sich das Verhalten der Teflondichtungen nicht vorhersagen lässt.
Unklar bleibt, wie die Ventile beim Bremsmanöver vor dem Wiedereintritt reagieren und beim Abtrennen des Servicemoduls.
Bei diesen Manövern gibt es keine Station mehr, an der man warten und neu zünden könnte.
Mit Wilmore und Williams an Bord gäbe es in diesem Moment keinen zweiten Versuch.

Am Harmony-Modul hängt Calypso, startklar nach Ansicht von Boeing, für die NASA ein ungelöstes Rätsel.

[KAPITEL: Einstimmig]

In Houston kommt die Führung der NASA am 24. August 2024 zur letzten Prüfung der Flugbereitschaft zusammen.
Die Runde entscheidet, dass Starliner ohne Besatzung zurückfliegt.
Wilmore und Williams bleiben an der ISS.
NASA-Chef Bill Nelson nennt die Entscheidung einstimmig und erinnert an Challenger und Columbia, die beiden verlorenen Shuttles.

[O-TON o03]

Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Entscheidung.
Auf dem Podium der Pressekonferenz sitzt an diesem Tag niemand von Boeing.
Für den Heimflug müssten die Triebwerke mehrmals zünden, ohne Station in der Nähe und mit Menschen an Bord.
Bewiesen ist kein Defekt, der diesen Flug gefährdet, ausschließen kann ihn aber auch niemand.

Für den Notfall hat die Station längst einen Plan.
Müsste sie geräumt werden, stiegen Wilmore und Williams in die angedockte Crew Dragon Endeavour von Crew-8.
Für sie gibt es dort nur provisorische Plätze am Kabinenboden, unter den regulären Sitzen.
Ihre blauen Boeing-Anzüge passen nicht an die Anschlüsse von SpaceX, weder für Sauerstoff noch für Kühlung.

Eine leere Dragon als Rettungsboot hinaufzuschicken, hält die NASA nicht für nötig, weil an Bord kein Notfall herrscht.
Stattdessen werden Wilmore und Williams Teil der Stammbesatzung und fliegen mit der nächsten regulären Mission heim, Crew-9.

Steve Stich, der das Commercial-Crew-Programm der NASA leitet, fasst die Abwägung in einem Satz zusammen.

[O-TON o04]

[KAPITEL: Calypso fliegt allein]

Wilmore hört eine Woche nach der Entscheidung ein seltsames Geräusch aus einem Lautsprecher in Starliner.
Er hält das Mikrofon näher heran, damit Houston mithören kann.

[O-TON o05]

Die Aufnahme geht um die Welt, und im Netz blühen die Spekulationen.
Die NASA gibt zwei Tage später Entwarnung: Es war nur eine harmlose Rückkopplung in der Sprechverbindung zwischen Station und Starliner.
Für Wilmore und Williams ändert die Aufregung nichts, ihr Heimweg steht längst fest.

[RẼ]
Calypso legt wenige Tage danach ohne Besatzung von der Station ab.
Eine Folge kurzer Zündstöße bringt sie rasch auf Abstand, damit sich die Steuertriebwerke nicht wieder aufheizen.
Suni Williams sieht ihr von der Station aus nach.

[O-TON o06]

Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwartet.
Dann zündet eines der zwölf Steuertriebwerke der Kapsel gar nicht, ein Fehler, den bis dahin niemand kannte.
Für kurze Zeit verliert die Navigation auch das GPS-Signal.
Es ist ein neuer, dritter Fehler, diesmal an der Kapsel selbst.
Mit genau diesen Düsen hätte Calypso beim Wiedereintritt auch eine Crew stabil halten müssen.

Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme.
Airbags fangen den Aufprall ab, und Calypso landet sicher in White Sands.
Die Kapsel, der Suni Williams ihren Namen gegeben hat, ist zurück, nur ohne sie.

Aus dem All meldet sich Williams eine Woche später in einer Pressekonferenz selbst zu Wort.

[O-TON o07]

Für den Rückflug muss die NASA nun zwei Plätze auf der nächsten regulären Mission freimachen.
Zena Cardman und Stephanie Wilson, beide bereits für Crew-9 eingeteilt, bleiben am Boden.
Die Dragon Freedom startet Ende September mit nur zwei Astronauten, Nick Hague und dem Kosmonauten Alexander Gorbunow.

Freedom dockt am Tag danach an der Station an.
In der Kabine warten zwei leere Sitze und zwei SpaceX-Anzüge, maßgeschneidert für Wilmore und Williams.

[KAPITEL: Neun Monate]

Kurz vor dem Start von Crew-9 übernimmt Suni Williams das Kommando über die ISS, zum zweiten Mal in ihrer Laufbahn.
Oleg Kononenko übergibt ihr die Station, und sie behält das Kommando bis in den März.

Frachter aus den USA und aus Russland versorgen die Station in regelmäßigen Abständen.
Zusammen mit Nick Hague kommt das NASA-Team von Crew-9 auf mehr als 150 Experimente und rund 900 Stunden Forschung.

Im Winter steigen Williams und Wilmore gemeinsam aus, für fast fünfeinhalb Stunden im offenen All.
Danach hat Williams insgesamt 62 Stunden bei Außeneinsätzen verbracht, mehr als jede andere Frau.
Den bisherigen Rekord hielt Peggy Whitson.

Auch im europäischen Labor Columbus arbeiten die beiden, betreut rund um die Uhr vom DLR-Kontrollzentrum in Oberpfaffenhofen bei München.
Europas Astronauten erreichen die Station über Plätze der amerikanischen Seite.
Solange Boeing keine Menschen fliegt, laufen alle diese Plätze über Crew Dragon.
Für Alexander Gerst, Matthias Maurer oder den Schweizer Marco Sieber zählt damit jeder Platz.

[RẼ]
Knapp fünf Wochen vor der Landung spricht Wilmore mit dem US-Sender CNN über die Schlagzeilen von den Gestrandeten.
Im Interview widerspricht er klar: Sie fühlten sich nicht im Stich gelassen, säßen nicht fest und seien nicht gestrandet.
Man solle die Geschichte anders erzählen, mit den Worten vorbereitet und entschlossen.
Die Schlagzeilen vom Sommer passen längst nicht mehr zu dem, was an Bord passiert.

Mitte März trifft mit Crew-10 die Ablösung ein.
Zwei Tage später legt Freedom mit Hague, Gorbunow, Wilmore und Williams ab.
Vor der Küste von Tallahassee im Golf von Mexiko wassert die Kapsel am 18. März 2025, und Delfine ziehen ihre Kreise um sie.

[O-TON o08]

[KAPITEL: Die Verantwortung]

286 Tage liegen hinter Wilmore und Williams, dazu 4.576 Erdumrundungen.

Sie haben rund 195 Millionen Kilometer zurückgelegt, und doch ist das kein amerikanischer Rekord, denn Frank Rubio blieb länger oben.

Knapp zwei Wochen nach der Landung tritt Wilmore im Johnson Space Center in Houston vor die Presse.
Als es um die Verantwortung geht, beginnt er nicht bei Boeing.

[O-TON o09]

Er hätte Fragen stellen können, sagt er, und die Antworten darauf hätten das Blatt wenden können.
Dann zieht er den Kreis weiter.

[O-TON o10]

[PAUSE 1.2s]

Hättest du als Kommandant die unbequemen Fragen gestellt, die Wilmore im Nachhinein vermisst – oder den Fachleuten am Boden vertraut?

Mit dem Bericht vom 19. Februar 2026 stuft NASA-Chef Jared Isaacman den Flug als Type-A Mishap ein, die höchste Stufe der NASA-Unfallklassifizierung.
Die Einstufung gilt einem Flug, von dem alle Beteiligten wohlbehalten zurückkamen.
Als technische Ursachen nennt der Bericht verformte Teflondichtungen und Oxidator, der in heißen Leitungen verdampfte.

Darin steht auch, was vor der Station geschah, denn Starliner hatte vorübergehend die Steuerung in allen sechs Freiheitsgraden verloren.
Damals hieß es nur, einige Triebwerke seien abgeschaltet worden.
Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.

Dann richtet Isaacman den Blick auf die eigene Behörde.
Der NASA sei es wichtig gewesen, zwei Anbieter für Flüge ins All zu haben.
Die Behörde habe zugelassen, dass dieses Ziel Entscheidungen zu Technik und Betrieb beeinflusste, vor allem während und direkt nach der Mission.

Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abgenommen und zwei Astronauten damit ins All geschickt.
Wilmore zeigt auf sich selbst, Isaacman auf seine Behörde, und beide nennen Boeing.
„Wir korrigieren diese Fehler“, schreibt Isaacman zum Schluss.

[KAPITEL: Nach heutigem Stand]

Für Boeing schlägt sich der Flug im Vertrag nieder.
Im Herbst nach der Wasserung kürzt die NASA die fest zugesagten Starliner-Flüge von sechs auf vier.
Die beiden gestrichenen Flüge bleiben nur noch als Option im Vertrag.
Der nächste Starliner soll nur noch Fracht bringen, ohne Menschen an Bord.

Boeing verbessert den Hitzeschutz in den Hundehütten und ändert Material und Aufbau der Ventildichtungen.
Nach heutigem Stand startet Starliner-1 frühestens Anfang 2027, ohne Besatzung.
Erst dieser Flug muss zeigen, dass die neuen Dichtungen halten.

Menschen könnte die Kapsel frühestens 2028 wieder fliegen, so sieht es der Plan vor.
Um 2030 soll die ISS außer Dienst gehen, und das Zeitfenster für Starliner an der Station wird schmal.

[RẼ]
Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Orion-Kapsel der NASA.
Airbus montiert es in Bremen, die 24 Lageregelungstriebwerke liefert ArianeGroup aus Lampoldshausen.
Beim Flug Artemis I arbeitete das Modul nach Plan.
Vergleichen lassen sich beide kaum, weil Bauweise und Hitzebelastung verschieden sind, und doch hat die NASA dieses Bauteil Europa anvertraut.

Für Butch Wilmore und Suni Williams war es der letzte Flug ihrer Laufbahn.
Wilmore verlässt die NASA fünf Monate nach der Rückkehr, nach 25 Jahren.

Williams geht zum Jahresende 2025 in den Ruhestand, nach 27 Jahren und insgesamt 608 Tagen im All.
Sie hat Calypso getauft, er hat sie geflogen, nach Hause gebracht hat sie keiner von beiden.

Die Protokolle jener Minuten vor der Station stehen heute im Bericht der NASA.
Rund zweihundert Meter vor dem Ziel hat Wilmore die Kapsel damals von Hand gehalten, bis sie andocken durfte.

Schreib in die Kommentare, ob du diese Fragen gestellt hättest – und lass ein Like da.
Wir waren nicht dabei. Aber die Protokolle waren es — und genau die holen wir hier auf dem Kanal wieder ans Licht.


## Tư liệu tóm tắt
| Mã | Tên | Năm | Loại | Giấy phép |
|---|---|---|---|---|
| F01 | Starliner CFT Docking Day Highlights | 2024 | video | Public Domain (NASA) |
| F02 | Starliner CFT Launch Broadcast Highlights | 2024 | video | Public Domain (NASA) |
| F03 | Starliner CFT Isolated Launch Views | 2024 | video | Public Domain (NASA) |
| F04 | Starliner CFT Mission Overview | 2024 | video | Public Domain (NASA) |
| F05 | Starliner CFT Rollout Drone | 2024 | video | Public Domain (NASA) |
| F06 | Starliner CFT Rollout Wilmore Williams | 2024 | video | Public Domain (NASA) |
| F07 | Starliner CFT Training Resource Reel | 2024 | video | Public Domain (NASA) |
| F08 | Starliner Service Module Hot Fire Test | 2019 | video | Public Domain (NASA) |
| F09 | Starliner Crew Service Module Mate Broll | 2019 | video | Public Domain (NASA) |
| F10 | Starliner OFT-1 Launch ISO Broll | 2019 | video | Public Domain (NASA) |
| F11 | Starliner OFT-1 Landing White Sands | 2019 | video | Public Domain (NASA) |
| F12 | Starliner OFT-2 Rollout to SLC-41 | 2022 | video | Public Domain (NASA) |
| F13 | Starliner OFT-2 Docking to ISS | 2022 | video | Public Domain (NASA) |
| F14 | NASA Starliner Status News Conference Aug 24 2024 | 2024 | video | Public Domain (NASA) |
| F15 | Starliner CFT Uncrewed Undocking Sept 6 2024 | 2024 | video | Public Domain (NASA) |
| F16 | Starliner CFT Reentry and Landing Sept 7 2024 | 2024 | video | Public Domain (NASA) |
| F17 | Wilmore and Williams ISS Research Broll | 2024 | video | Public Domain (NASA) |
| F18 | Crew-9 Scientific Mission Highlight | 2025 | video | Public Domain (NASA) |
| F19 | Space to Ground Suni Williams EVA Record | 2025 | video | Public Domain (NASA) |
| F20 | SpaceX Crew-9 Launch Highlights | 2024 | video | Public Domain (NASA) |
| F21 | SpaceX Crew-9 Isolated Launch Views | 2024 | video | Public Domain (NASA) |
| F22 | SpaceX Crew-10 Flight Day 2 Highlights | 2025 | video | Public Domain (NASA) |
| F24 | Crew-9 Post-Flight News Conference Mar 31 2025 | 2025 | video | Public Domain (NASA) |
| F25 | Orion Artemis II ESM Media Day Broll | 2023 | video | Public Domain (NASA) |
| F26 | Artemis II ESM Solar Panel Testing | 2023 | video | Public Domain (NASA) |
| F27 | NASA Astronauts Wilmore and Williams News Conference From IS | 2024 | video | Public Domain (NASA) |
| F28 | Boeing Starliner CFT Docking to ISS Highlights (NASA TV feed | 2024 | video | Public Domain (NASA) |
| F29 | NASA Boeing CFT Rendezvous and Docking (04:30-04:33 slice fo | 2024 | video | Public Domain (NASA) |
| A01 | NASA ISS Air-to-Ground Audio: Starliner pulsing noise (Aug 3 | 2024 | audio | Public Domain (NASA) |
| D01 | NASA Starliner CFT Propulsion Anomalies Investigation Report | 2026 | doc | Public Domain (NASA) |
| I01 | Boeing Starliner Approaches ISS (June 6 2024) | 2024 | image | Public Domain (NASA) |
| I02 | Boeing Starliner Approaches ISS angle 2 (June 6 2024) | 2024 | image | Public Domain (NASA) |
| I03 | Boeing Starliner Docked to ISS Harmony Port (June 2024) | 2024 | image | Public Domain (NASA) |
| I04 | NASA Boeing CFT Liftoff Atlas V (June 5 2024) | 2024 | image | Public Domain (NASA) |
| I05 | Starliner CFT Recovery at White Sands (Sept 2024) | 2024 | image | Public Domain (NASA) |
| I06 | Suni Williams Expedition 72 Spacewalk (Jan 2025) | 2025 | image | Public Domain (NASA) |
| I07 | Starliner at Harmony Port (July 2024) | 2024 | image | Public Domain (NASA) |
| I08 | CFT Crew Portrait Suni Williams and Butch Wilmore | 2024 | image | Public Domain (NASA) |
| I14 | Boeing CFT Crew Module Mate to Service Module (Jan 2023) | 2023 | image | Public Domain (NASA) |
| I15 | Boeing CFT Service Module close-up (Jan 2023) | 2023 | image | Public Domain (NASA) |
| I16 | Starliner CFT Undocking from ISS (Sept 6 2024) | 2024 | image | Public Domain (NASA) |
| I17 | Expedition 72 Crew Portrait (Oct 2024) | 2024 | image | Public Domain (NASA) |
| I19 | SpaceX Crew-9 Splashdown (March 18 2025) | 2025 | image | Public Domain (NASA) |
| P01 | Butch Wilmore aboard ISS (June 2024) | 2024 | image | Public Domain (NASA) |
| P02 | Suni Williams aboard ISS (Nov 2024) | 2024 | image | Public Domain (NASA) |
| P03 | NASA Administrator Bill Nelson Official Portrait | 2021 | image | Public Domain (NASA) |
| P04 | Steve Stich NASA Commercial Crew Manager | 2024 | image | Public Domain (NASA) |
| P05 | SpaceX Crew-9 Astronaut Nick Hague Portrait | 2024 | image | Public Domain (NASA) |
| P06 | NASA Administrator Jared Isaacman (2026) | 2026 | image | Public Domain (NASA) |
| P07 | Alexander Gorbunow (iss072e098007) | 2024 | image | Public Domain (NASA) |
| P08 | Zena Cardman (jsc2024e022261_alt) | 2024 | image | Public Domain (NASA) |
| P09 | Stephanie Wilson (NHQ201907110001) | 2019 | image | Public Domain (NASA) |
| P10 | Oleg Kononenko (jsc2023e052791) | 2022 | image | Public Domain (NASA) |
| P11 | Peggy Whitson (KSC-02pd0637) | 2001 | image | Public Domain (NASA) |
| P12 | Frank Rubio (NHQ202009160009) | 2020 | image | Public Domain (NASA) |
| P13 | Gordon Cooper (s64-31847) | 1964 | image | Public Domain (NASA) |
| P14 | Alexander Gerst (jsc2013e069169) | 2013 | image | Public Domain (NASA) |
| P15 | Matthias Maurer (jsc2020e056158_alt) | 2020 | image | Public Domain (NASA) |
| P16 | Marco Sieber (NHQ202404150015) | 2024 | image | Public Domain (NASA) |
| P17 | Jacques-Yves Cousteau (1972, ref only) | 1972 | image | Public Domain (Wikimedia Commons, ref on |
| F14b | NASA Starliner Status News Conference Aug 24 2024 (Opening 0 | 2024 | video | Public Domain (NASA) |
| F23 | NASA SpaceX Crew-9 Re-Entry and Splashdown (March 18 2025, 0 | 2025 | video | Public Domain (NASA) |
| F30 | NASA SpaceX Crew-9 Splashdown Dolphins Recovery (March 18 20 | 2025 | video | Public Domain (NASA) |

## Ứng viên hình mở
# Ứng viên hình mở: cảnh mở là hình ấn tượng nhất, có tính hook nhất; chuyển cảnh đầu trong 5,0–6,5 s (v5.9 từ E008, nhường chỗ thẻ hook HeroCard ≤ 7,0 s; E002-E007 cũ là 5-8 s). Opus lập ở bước kịch bản (B3), 8-12 ứng viên:
# cảnh danh mục có điểm "dep" cao, ảnh tĩnh, hoặc khung minh họa. GPT 6.2 sol xếp hạng: gpt_review.py hook <mã> → qa/hook_rank.json.
# Tiêu chí: nét, bố cục mạnh, sức gợi đúng chuyện, không chữ phim gốc, không cảnh tử nạn (luật cứng 5).
candidates:
  # - {id: h1, src: F05, in: 255.0, dur: 4, note: "Thor rời bệ ban đêm"}


## Bảng phủ hiện tại
# Bảng phủ tư liệu theo đoạn lời (E012)
Tư liệu: `F05 7:15-7:45; F01 1:02-1:10` hoặc `I02`. Loại: đúng / đứng thay / thiếu. Cách điền: đầu file `core/scripts/coverage.py`.

| Đoạn | Lời (đầu đoạn) | Tư liệu | Loại | Ghi chú |
|---|---|---|---|---|
| ch00_1 | Rund zweihundert Meter vor der Internationalen Raumstation hängt ein R… |  |  |  |
| ch00_2 | Am Servicemodul schaltet die Bordsoftware ein Steuertriebwerk nach dem… |  |  |  |
| ch00_3 | Geplant waren rund acht Tage an der Station. Tatsächlich kehren Wilmor… |  |  |  |
| ch00_4 | Wie es so weit kommen konnte, steht heute in den Akten – abonnier dies… |  |  |  |
| ch01_1 | In Houston suchen die Flugleiter nach einem Ausweg, während Wilmore di… |  |  |  |
| ch01_2 | Mit mehr als einer Stunde Verspätung dockt Starliner schließlich an de… |  |  |  |
| ch01_3 | An Bord ist auch Pilotin Suni Williams. Dieselbe Kapsel sollte die bei… |  |  |  |
| ch01_4 | Was in diesen Minuten vor der Station genau passiert, hält erst knapp … |  |  |  |
| ch01_5 | Bald melden Schlagzeilen weltweit zwei gestrandete Astronauten, im All… |  |  |  |
| ch01_6 | Warum versagen an einem neuen Raumschiff ausgerechnet kurz vor dem Zie… |  |  |  |
| ch02_1 | Die NASA sucht damals Raumschiffe, die Astronauten zur ISS bringen, un… |  |  |  |
| ch02_2 | Schon beim ersten Testflug ohne Besatzung Ende 2019 geht die Borduhr u… |  |  |  |
| ch02_3 | Suni Williams tauft diese Kapsel noch im selben Monat. Sie nennt sie C… |  |  |  |
| ch02_4 | Noch auf der Startrampe sitzen im Sommer 2021 gleich 13 Ventile im Ant… |  |  |  |
| ch02_5 | Die nächsten Mängel stecken in den Fallschirmen, deren Verbindungen we… |  |  |  |
| ch02_6 |  Bei SpaceX fliegen da schon seit 2020 Astronauten im regulären Dienst… |  |  |  |
| ch02_7 | Kein einziger Mensch ist bis zum Sommer 2024 mit einem Starliner ins A… |  |  |  |
| ch03_1 | Butch Wilmore ist 61 Jahre alt, Suni Williams 58. Beide sind ehemalige… |  |  |  |
| ch03_2 | Die Atlas V unter ihnen ist die erste Rakete ihrer Familie mit Mensche… |  |  |  |
| ch03_3 | Beim ersten Versuch summt ein Ventil an der Oberstufe. Beim zweiten st… |  |  |  |
| ch03_4 | Nach dem ersten Abbruch entdecken die Teams außerdem ein kleines Heliu… |  |  |  |
| ch03_5 |  Einen Tag vor dem Anflug hebt die Atlas V in Cape Canaveral ab, beim … |  |  |  |
| ch03_6 | In der ersten Nacht im Orbit tauchen zwei neue Heliumlecks auf, jetzt … |  |  |  |
| ch03_7 | Nach dem Andocken finden die Teams ein viertes Leck, eine Woche darauf… |  |  |  |
| ch04_1 | Bei einem Flugzeug würden Techniker das defekte Triebwerk jetzt ausbau… |  |  |  |
| ch04_2 | Das Servicemodul trägt achtundzwanzig kleine Steuertriebwerke für fein… |  |  |  |
| ch04_3 | Daneben hat das Modul zwanzig große Triebwerke, jedes rund 18-mal so s… |  |  |  |
| ch04_4 |  Auf dem NASA-Testgelände White Sands in New Mexico spannen Techniker … |  |  |  |
| ch04_5 | In der Wüste passiert dasselbe wie im Orbit. Der Schub des Testtriebwe… |  |  |  |
| ch05_1 | Die Ingenieure finden sie in einem Ventil, das den Oxidator in jedes T… |  |  |  |
| ch05_2 | Die Hundehütten sind isoliert, damit die Leitungen in der Kälte des Al… |  |  |  |
| ch05_3 | Vor dem Flug hatte man die Düsen einzeln getestet. Eine komplette Hund… |  |  |  |
| ch05_4 |  Sieben Wochen nach dem Andocken zünden die Teams die Triebwerke direk… |  |  |  |
| ch05_5 | Die Ingenieure der NASA widersprechen, weil sich das Verhalten der Tef… |  |  |  |
| ch05_6 | Am Harmony-Modul hängt Calypso, startklar nach Ansicht von Boeing, für… |  |  |  |
| ch06_1 | In Houston kommt die Führung der NASA am 24. August 2024 zur letzten P… |  |  |  |
| ch06_2 | Boeing hält seine Kapsel weiterhin für sicher, beugt sich aber der Ent… |  |  |  |
| ch06_3 | Für den Notfall hat die Station längst einen Plan. Müsste sie geräumt … |  |  |  |
| ch06_4 | Eine leere Dragon als Rettungsboot hinaufzuschicken, hält die NASA nic… |  |  |  |
| ch06_5 | Steve Stich, der das Commercial-Crew-Programm der NASA leitet, fasst d… |  |  |  |
| ch07_1 | Wilmore hört eine Woche nach der Entscheidung ein seltsames Geräusch a… |  |  |  |
| ch07_2 | Die Aufnahme geht um die Welt, und im Netz blühen die Spekulationen. D… |  |  |  |
| ch07_3 |  Calypso legt wenige Tage danach ohne Besatzung von der Station ab. Ei… |  |  |  |
| ch07_4 | Auf dem Rückweg läuft ein Triebwerk am Servicemodul heißer als erwarte… |  |  |  |
| ch07_5 | Über New Mexico öffnen sich spät am Abend Ortszeit drei Fallschirme. A… |  |  |  |
| ch07_6 | Aus dem All meldet sich Williams eine Woche später in einer Pressekonf… |  |  |  |
| ch07_7 | Für den Rückflug muss die NASA nun zwei Plätze auf der nächsten regulä… |  |  |  |
| ch07_8 | Freedom dockt am Tag danach an der Station an. In der Kabine warten zw… |  |  |  |
| ch08_1 | Kurz vor dem Start von Crew-9 übernimmt Suni Williams das Kommando übe… |  |  |  |
| ch08_2 | Frachter aus den USA und aus Russland versorgen die Station in regelmä… |  |  |  |
| ch08_3 | Im Winter steigen Williams und Wilmore gemeinsam aus, für fast fünfein… |  |  |  |
| ch08_4 | Auch im europäischen Labor Columbus arbeiten die beiden, betreut rund … |  |  |  |
| ch08_5 |  Knapp fünf Wochen vor der Landung spricht Wilmore mit dem US-Sender C… |  |  |  |
| ch08_6 | Mitte März trifft mit Crew-10 die Ablösung ein. Zwei Tage später legt … |  |  |  |
| ch09_1 | 286 Tage liegen hinter Wilmore und Williams, dazu 4.576 Erdumrundungen… |  |  |  |
| ch09_2 | Sie haben rund 195 Millionen Kilometer zurückgelegt, und doch ist das … |  |  |  |
| ch09_3 | Knapp zwei Wochen nach der Landung tritt Wilmore im Johnson Space Cent… |  |  |  |
| ch09_4 | Er hätte Fragen stellen können, sagt er, und die Antworten darauf hätt… |  |  |  |
| ch09_5 | Hättest du als Kommandant die unbequemen Fragen gestellt, die Wilmore … |  |  |  |
| ch09_6 | Mit dem Bericht vom 19. Februar 2026 stuft NASA-Chef Jared Isaacman de… |  |  |  |
| ch09_7 | Darin steht auch, was vor der Station geschah, denn Starliner hatte vo… |  |  |  |
| ch09_8 | Dann richtet Isaacman den Blick auf die eigene Behörde. Der NASA sei e… |  |  |  |
| ch09_9 | Boeing habe Starliner gebaut, räumt er ein, doch die NASA habe ihn abg… |  |  |  |
| ch10_1 | Für Boeing schlägt sich der Flug im Vertrag nieder. Im Herbst nach der… |  |  |  |
| ch10_2 | Boeing verbessert den Hitzeschutz in den Hundehütten und ändert Materi… |  |  |  |
| ch10_3 | Menschen könnte die Kapsel frühestens 2028 wieder fliegen, so sieht es… |  |  |  |
| ch10_4 |  Ein Servicemodul voller Steuertriebwerke baut auch Europa, für die Or… |  |  |  |
| ch10_5 | Für Butch Wilmore und Suni Williams war es der letzte Flug ihrer Laufb… |  |  |  |
| ch10_6 | Williams geht zum Jahresende 2025 in den Ruhestand, nach 27 Jahren und… |  |  |  |
| ch10_7 | Die Protokolle jener Minuten vor der Station stehen heute im Bericht d… |  |  |  |
| ch10_8 | Schreib in die Kommentare, ob du diese Fragen gestellt hättest – und l… |  |  |  |


## Thực thể (facts.md)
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
