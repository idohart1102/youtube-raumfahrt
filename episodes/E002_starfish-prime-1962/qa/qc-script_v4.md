# Báo cáo chấm kịch bản (`qc-script`) — E002 Starfish Prime 1962

## 1. Bảng lỗi và đề xuất chỉnh sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch01: „Der Film der Einsatzgruppe nennt noch eine letzte Frage.“ & ch02: „Der Abschlussfilm der Einsatzgruppe beschreibt, was dann geschieht.“ | Nhẹ | **Sắc thái tiếng Đức DACH**: từ *Einsatzgruppe* với khán giả Đức/Áo/Thụy Sĩ gắn rất nặng với các đội tử thần SS thời Quốc xã, không dùng để dịch *Joint Task Force 8* (JTF-8). | „Der Film des Einsatzverbands nennt noch eine letzte Frage.“ / „Der Abschlussfilm des Einsatzverbands beschreibt, was dann geschieht.“ |
| ch06: „Über Kasachstan lagen Leitungen, Städte und Kraftwerke.“ | Nhẹ | **Lỗi giới từ/ngữ nghĩa tiếng Đức**: *Über Kasachstan* nghĩa là „ở phía trên Kazakhstan“ (trên không), không hợp với đường dây, thành phố và nhà máy điện. | „In Kasachstan lagen darunter Leitungen, Städte und Kraftwerke.“ (hoặc: „Unter der Explosion in Kasachstan lagen Leitungen, Städte und Kraftwerke.“) |
| ch00: „Und am nächsten Tag soll in Florida ein kleiner Satellit starten.“ | Nhẹ | **Mơ hồ mốc ngày do lệch múi giờ**: câu mở đầu ghi *Sonntagabend, der 8. Juli 1962* (giờ Honolulu), nên *am nächsten Tag* dễ khiến người nghe hiểu là 9/7, trong khi ch05 ghi *Dienstag, 10. Juli 1962* (dù thực tế chỉ cách ~24 giờ vì ở Florida lúc đó đã là sáng sớm 9/7). | „Und rund vierundzwanzig Stunden später soll in Florida ein kleiner Satellit starten.“ |
| ch06: „Im Oktober gelingt Bluegill endlich, im vierten Anlauf.“ | Nhẹ | **Hụt mạch kể**: trước đó kịch bản mới nhắc lần 1 (ch02, 2/6) và lần 2 (ch06, 25/7), rồi nhảy thẳng sang *im vierten Anlauf* (lần thứ tư) mà không giải thích lần thứ ba (và `facts.md` cũng chưa nêu Bluegill Double Prime). | „Im Oktober gelingt Bluegill endlich.“ (hoặc bổ sung lần 3 vào `facts.md` rồi viết: „Nach einem weiteren Fehlschlag gelingt Bluegill im Oktober endlich, im vierten Anlauf.“) |
| ch05: „Zum ersten Mal sehen Menschen in Europa eine Sendung aus Amerika, in dem Moment, in dem sie passiert.“ | Nhẹ | **Tiếng Đức chưa tự nhiên**: động từ *passieren* (xảy ra) đi với danh từ *Sendung* (chương trình phát sóng) hơi gượng. | „Zum ersten Mal sehen Menschen in Europa eine Sendung aus Amerika – genau in dem Moment, in dem sie entsteht.“ (hoặc: „… genau in dem Augenblick, in dem die Bilder aufgenommen werden.“) |
| ch03: „Am Ende ist der halbe Osthimmel dunkelrot.“ | Nhẹ | **Khớp `facts.md`**: F18 chỉ ghi „bầu trời phía đông đỏ rực“, chưa nêu chi tiết „một nửa“ (*halbe*) hay sắc „đỏ sẫm“ (*dunkelrot*). | „Am Ende leuchtet der Osthimmel rot.“ (hoặc bổ sung trích nguyên văn báo cáo Quick Look vào F18). |
| ch03: „Viele ihrer eigenen Messgeräte gehen über den Messbereich hinaus.“ | Nhẹ | **Hơi dịch sát tiếng Anh** (*went off-scale*), đọc thành tiếng kém tự nhiên. | „Viele ihrer eigenen Messgeräte stoßen an ihre Grenzen und schlagen über die Skala aus.“ (hoặc: „… sind sofort überlastet.“) |
| ch04: „Das Ehepaar betreut ein Fotometer, ein Gerät, das das schwache Leuchten des Himmels misst.“ | Nhẹ | (1) Cụm *das das* liền nhau dễ vấp nhịp khi TTS đọc. (2) Chi tiết *Das Ehepaar* có trong `brief.md` nhưng `facts.md` F20 chưa ghi rõ chữ „vợ chồng“. | „Das Ehepaar betreut ein Fotometer, ein Messgerät für das schwache Leuchten des Himmels.“ (và bổ sung „vợ chồng“ vào F20). |
| `oton.yaml` o05 (phụ đề): „Das Radar der Flugsicherung verlor die Spur…“ | Nhẹ | *Flugsicherung* trong tiếng Đức thường chỉ kiểm soát không lưu dân sự; *range safety tracking radar* nên dịch theo hướng an toàn bãi phóng/đường bay. | „Das Sicherheitsradar der Startanlage verlor die Spur…“ (hoặc: „Das Überwachungsradar der Flugsicherheit verlor die Spur…“) |

*(Ghi chú thêm rất nhỏ cho `facts.md`: ch06 có 2 chi tiết đúng lịch sử nhưng cụ thể hơn câu chữ hiện có trong `facts.md` — „Der Sicherheitsoffizier“ ở F32 và „In dieser Pause“ cho việc hủy Urraca ở F33; ch00 có „Ende November 2026“ trong khi ngày 23/11 nằm ở F44 nội bộ còn F43 ghi „11/2026“. Nên đồng bộ nhẹ `facts.md` nếu muốn kín 100%.)*

---

## 2. Nhận xét chi tiết theo 7 tiêu chí

1. **Dữ kiện (`facts.md`)**: Toàn bộ số liệu cốt lõi (ngày giờ UTC/Hawaii, 400 km, 1,4 Mt, ~90 lần Hiroshima, 1.450 km, 2.600 km, 27 tên lửa đo, 300 đèn đường, 250 mảnh plutonium, Telstar 88 cm/77 kg/3.600 pin/53 m, các mốc 10/7 – 23/7 – 23/11 – 21/2/1963, ≥6 vệ tinh, 82 ngày, 300 kt / 290 km / 570 km / 1.000 km ở Kazakhstan, các mốc hiệp ước 1963/1967, tin 2024–2026, >10.000 vệ tinh) và 5 đoạn `oton.yaml` đều có nguồn và khớp `facts.md`. Không có câu nào bịa dữ kiện.
2. **Lời hứa (`promise.md`) & 60 giây đầu**:
   - **60 giây đầu**: đủ cả 3 mốc số của lời hứa — *8. Juli 1962* (~2 giây), *1,4 Megatonnen* (~37 giây), *400 Kilometer* (~51 giây, tính cả `o03` 8,7 giây).
   - **Trả lời hứa trước mốc 75%**:
     - Phần thấy được (chớp sáng, cực quang, 300 đèn đường, báo động, cắt vi ba Kauai) trả ở **ch03** (~30%–43,5%).
     - Phần không thấy được (cực quang New Zealand, vành đai bức xạ nhân tạo) và **câu chốt trả lời hứa trực tiếp** nằm ở cuối **ch04** (mốc **~57,6%**, chữ 1.214/2.108): *„Das ist die erste Antwort auf unsere Frage. Eine Atomexplosion im All reicht weit über den Explosionsort hinaus. Sie trifft Stromleitungen und Funkverbindungen, die fast 1.500 Kilometer entfernt sind. Sie bringt den Himmel bis auf die andere Seite der Erde zum Leuchten. Und sie hinterlässt etwas, das man nicht sieht. Etwas, das bleibt.“*
     - Vệ tinh chết (Telstar 1, Ariel 1, TRAAC, Transit 4B) hoàn tất ở cuối **ch05** (**~70,4%**), vẫn dưới mốc 75%.
     - Nối hiệp ước 1963/1967 và tin 2026 ở ch07, đúng `promise.md`.
3. **Cấu trúc**: Mở ngay giữa cảnh (tiệc sân thượng Honolulu đêm 8/7/1962 + `o03` ở ~24 giây). Thang câu hỏi 5 bậc (K3) đi lên rõ ràng, các cú rẽ `[RẼ]` đặt đúng điểm, hai đường cài–trả (vệ tinh Florida → Telstar còn bay trên quỹ đạo; ánh sáng không từ Mặt Trời → *Lichtstrahl* của Kennedy) kết nối rất chắc. Không lặp chương, không kể một chuyện hai lần. Chỉ có một điểm hụt nhỏ ở ch06 khi nhảy sang *im vierten Anlauf*.
4. **Đạo đức**: Tập không có người tử vong; sự cố 2 quân nhân tổn thương võng mạc (ch06) kể chừng mực, tôn trọng. Không dính đề tài Quốc xã. Phần tin 2024–2026 giữ trung lập báo chí (*laut Medienberichten*, *könnte*, *Was davon stimmt, wissen wir heute nicht. Moskau bestreitet es.*), không giật gân.
5. **Tiếng Đức & TTS**: Nhịp câu rất tốt cho giọng đọc Konrad (trung bình 8,0 chữ/câu, chỉ 1 câu ≥20 chữ, dùng *ihr/euch* nhất quán, Konjunktiv I/II chuẩn). Cần sửa 2 lỗi lớn nhất về sắc thái/ngữ nghĩa (*Einsatzgruppe* → *Einsatzverband*; *Über Kasachstan lagen…*) và vài chỗ diễn đạt nhỏ trước khi chạy giọng.
   - **Đề xuất bổ sung vào [lexicon.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/pollock/core/lexicon.yaml)** (đã đối chiếu các mục hiện có):
     - `AT&T: Ei-Ti-änd-Ti` (hoặc `A-Te-und-Te` — ký tự `&` rất dễ làm TTS vấp)
     - `Maine: Mejn` (rất dễ bị Đức hóa thành „Mai-ne“)
     - `TRAAC: Träck` (viết tắt chữ hoa, dễ bị đọc sai thành „Trahk“ hoặc đánh vần)
     - `Transit 4B: Transit Vier-Be`
     - `Kwajalein: Kwadschalein` (dễ bị đọc theo mặt chữ thành „Kwa-ja-lein“)
     - `Longmire: Longmaier` (dễ bị Đức hóa thành „Long-mi-re“)
     - `Christchurch: Kraist-tschörtsch`
     - `UN-Sicherheitsrat: U-En-Sicherheitsrat` (`UN` chưa có trong lexicon, dễ đọc thành „Un-“)
     - Cần nghe kiểm thêm khi chạy bước `giong`: `US-Militärs` / `US-Bundesstaat` / `US-Senat` (lexicon mới có `USA`, chưa có tiền tố `US-`), `Kauai`, `Oahu`, `Andover`, `Cape Canaveral`, `Van-Allen-Gürtel`, `Bluegill`, `Urraca`, `Samuel`, `Ruth`.
6. **Điều mới**: Đủ cả 5 lớp giá trị mới nêu trong `brief.md` so với MythenWelt và KosmoWissen (2 lần hỏng đầu & plutonium trên đảo Johnston + cháy bệ Bluegill Prime/hủy Urraca; bi kịch Telstar gắn với Kennedy; cực quang tới New Zealand và vợ chồng Neff; vụ K-3 của Liên Xô trên Kazakhstan; đường nối thẳng tới Điều IV Hiệp ước Không gian 1967 và tin 2026), hoàn toàn dùng tư liệu lưu trữ thật.
7. **Quy định về câu báo AI (từ E002)**:
   - Kịch bản **không có** bất kỳ câu hay từ nào nhắc đến giọng tổng hợp hay ảnh AI — **đúng luật hiện hành** trong `docs/qc-checklist.md`, `docs/review-brief.md` và hiến pháp/`AGENTS.md` (Sếp chốt 2026-12-05, áp dụng từ E002).
   - **Lưu ý lệch công cụ**: `qa/script_check.md` (máy A.9 báo lỗi chặn *thiếu câu nói rõ giọng tổng hợp*) và mục 7 trong phần `HƯỚNG DẪN VAI` vẫn đang dùng luật cũ trước 2026-12-05. Theo `docs/review-brief.md` („nếu lệch với hiến pháp thì hiến pháp thắng“), chấm theo luật mới (5/5 điểm) và kiến nghị cập nhật `script_check.py` cũng như prompt vai `qc-script` cho đồng bộ từ E002.

---

## 3. Bảng điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm đạt | Tối đa |
|---|---|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 18 | 20 |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 19 | 20 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 16 | 20 |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 |
| **Tổng** | **93** | **100** |

*(Khuyến nghị sửa nhanh các lỗi nhẹ ở bảng mục 1 — đặc biệt `Einsatzgruppe`, `Über Kasachstan lagen…`, `am nächsten Tag` và `im vierten Anlauf` — rồi thêm các mục từ điển phát âm trước khi chuyển sang bước tạo giọng `giong`.)*

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
