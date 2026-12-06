# Báo cáo chấm cổng kịch bản (`qc-script`) — E005 (Apollo 11)

## 1. Đánh giá theo 7 mục yêu cầu

1. **Dữ kiện (`facts.md`)**: Toàn bộ con số (26 tuổi, 24 tuổi, 11 ngày, 27 giây, 5 báo động, 6,6 km / 6,5 km, ~900 m, 64 km/h, 165 m, 60 m, 150 nhịp/phút, 800 Hz, 6.400 xung/giây, 13%, 350 kg, 45 giây, 400.000 người, 20:17 UTC / 21:17 MEZ), ngày tháng, tên riêng và lời trích trong [script.de.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/script.de.md) đều khớp với [facts.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/facts.md) và [oton.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/oton.yaml).
   - **Câu/chi tiết chưa ghi tường minh trong `facts.md`** (đều đúng lịch sử, chỉ thiếu dòng dẫn chứng trực tiếp trong `facts.md`):
     - Ch00 (`Zwei Männer stehen darin`) và Ch02 (`Die beiden Männer stehen`): tư thế đứng của phi hành gia trong tàu đổ bộ chưa ghi trong `facts.md`.
     - Ch01 (`der Astronaut Charlie Duke`): F54 chỉ ghi Duke là CAPCOM, chưa ghi chức danh phi hành gia.
     - Ch08 (`Laut Checkliste steht sein Schalter...`): F25 ghi tổ bay được huấn luyện như vậy do thông tin sai từ MIT, chưa nhắc tường minh từ "Checkliste" (danh mục kiểm).
   - Lưu ý nhỏ ở phần ghi chú trên dấu `---` (không đọc thành tiếng): dòng ghi chú viết `o02 („Give us a reading“)` nhưng trong `oton.yaml`, `o01` mới là câu này và 2 tiếng gốc trong 6 phút đầu là `o01` và `o10`.

2. **Lời hứa tiêu đề (`promise.md`) & con số trong 60 giây đầu**:
   - Tiêu đề đã chốt: *„Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“* (Apollo 11: chàng trai 26 tuổi đã nói „Go“ dù có báo động).
   - Con số của tiêu đề xuất hiện gọn trong 60 giây đầu (Ch00): `Apollo 11.` (~giây 5) và `Er heißt Steve Bales. Er ist 26 Jahre alt.` (~giây 40).
   - **Câu trả lời hứa trước mốc 75%**: Lời hứa được trả cụ thể tại **Ch04 `Zwölfhundertzwei`** (~mốc 50% kịch bản):
     - `„Solange es sich nicht wiederholt, ist es in Ordnung.“`
     - `Bales sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond. [O-TON o02] Vom ersten Alarm bis zum Go vergehen etwa 27 Sekunden.`
     - Tiếp nối hoàn chỉnh ở **Ch05 `Same Type`** (~60%) với báo động 1201 (`Garman ruft über die Sprechleitung: „Same type!“ ... [O-TON o04]`).

3. **Cấu trúc**:
   - Mở giữa cảnh rất tốt (đèn báo sáng, mã 1202, `[O-TON o01]` ngay ~giây 35), thang câu hỏi rõ, cú rẽ đều tay, không lặp chương, không kể một chuyện hai lần.
   - **Điểm cần chỉnh (nhẹ)**: Cuối đoạn 5 của **Ch06 (`Das Geröllfeld`)** có câu `Am Ende setzt er Eagle rund 60 Meter dahinter ab.` (Cuối cùng ông cho Eagle đáp xuống cách đó khoảng 60 mét) — câu này làm **lộ kết quả hạ cánh** ngay trước chương đỉnh điểm Ch07 (`Sechzig Sekunden`) và đảo ngược nhẹ mốc thời gian (Ch06 nhắc hố nhỏ lúc `102:44:25` và kết thúc hạ cánh, sang Ch07 lại quay về mốc nhiên liệu 8% lúc `102:43:58` rồi mới `Armstrong hat einen Platz gefunden`). Ngoài ra, đoạn gỡ huyền thoại nhiên liệu ở cuối Ch08 (`Der Schalter`) chuyển ý hơi đột ngột sau mạch công tắc radar (có thể tách bằng `[RẼ]` hoặc ghép về Ch09).
   - *(Tham khảo 6 tiêu chí kênh mẫu — áp bắt buộc từ E006)*: Mở giữa cảnh 9/10; Thang câu hỏi/cú rẽ 8/10; Nhân chứng/tiếng gốc ở cả 3 phần ba 9/10; Nhân vật sợi chỉ cảm xúc (Steve Bales) 9/10; Chạm khán giả DACH trong 3 phút đầu (`In Deutschland ist es kurz nach neun Uhr abends`) 8/10; Không liệt kê biên niên 9/10.

4. **Đạo đức**:
   - Không có người tử nạn trong sự kiện, không dính Quốc xã.
   - Nhắc việc Jack Garman (2016) và Margaret Hamilton (30/09/2026) qua đời trang trọng; không đổ lỗi cho Armstrong về công tắc radar; tôn vinh công sức tập thể.

5. **Tiếng Đức & đề xuất cho `core/lexicon.yaml`**:
   - Văn phong tiếng Đức tự nhiên, giàu nhịp tài liệu, câu ngắn dễ đọc thành tiếng (trung bình 7,7 chữ/câu). Cảnh báo của máy A.9 ở `Er merkt: Sie sind zu früh dran.` là đại từ ngôi thứ 3 số nhiều ("họ") viết hoa sau dấu hai chấm, không phải xưng hô "Sie" với khán giả — hợp lệ.
   - Có 1 lỗi quy chiếu đại từ (`einer von ihnen` ở Ch00 chưa có danh từ chỉ người số nhiều đứng trước), 1 cách diễn đạt hơi gượng (`halb in die Hand`), 1 câu trích hơi dài (32 chữ ở Ch09), và vài lỗi chính tả/nhất quán nhỏ (chi tiết ở bảng dưới).
   - **Đề xuất bổ sung/kiểm thử cho [core/lexicon.yaml](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/core/lexicon.yaml)** (đã đối chiếu các mục hiện có trong file; ưu tiên thử ở cổng giọng):
     - `the Trench: de Trentsch` (Ch01: lexicon hiện mới có `Trench`, chưa có `the` tiếng Anh đứng trước).
     - `Steve: Stief` (Ch09 đứng riêng: lexicon hiện chỉ có `Steve Bales`, đứng riêng dễ bị đọc kiểu Đức).
     - `Jack: Dschäck` (Ch09 đứng riêng: lexicon hiện chỉ có `Jack Garman`, cần thử để tránh đọc thành `Jakk` hay `Tscheck`).
     - `Armstrong: Armstrong` (kiểm đồng nhất khi đứng riêng vì lexicon hiện chỉ có `Neil Armstrong` và `Armstrongs`).
     - `Kennedy Space Center: Kennedy Spehs Senter` (Ch02, chưa có trong lexicon).
     - `Rendezvous-Radar` (Ch08, từ mượn gốc Pháp ghép Đức — nên nghe thử ở cổng giọng).
     - `Go` (xuất hiện 9 lần — nên kiểm độ nhất quán khi đứng trong ngoặc kép `„Go“` và cuối câu).
     - Lưu ý soi mốc giờ `20:17 Uhr`, `21:17 Uhr` (Ch07) và số `2.000`, `6.400` ở cổng giọng.

6. **Điều mới so với video tiếng Đức cùng đề**:
   - Đạt đầy đủ các góc mới theo [brief.md](file:///Users/admin/orca/workspaces/8.%20niche%20Raumfahrt/leatherjacket/episodes/E005_apollo11-landung/brief.md): buổi mô phỏng cuối 05/07/1969 và lời Richard Koos (2023), kênh thoại phòng sau và cuộn băng Lynn Dunseith, lỗi lệch pha 800 Hz biết từ LM-1 nhưng không sửa (13% năng lực máy), sự cố đóng băng ống nhiên liệu sau hạ cánh, gỡ huyền thoại nhiên liệu ~45 giây và gỡ huyền thoại Bales quyết một mình, móc Margaret Hamilton 30/09/2026 và bài phát biểu Nixon „Stop / Wait / Go“.

7. **Minh bạch AI**:
   - Không có bất kỳ câu hay từ nào báo AI (giọng tổng hợp, ảnh AI) trong toàn bộ lời đọc.

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Ch00: „Die Antwort muss aus Houston kommen. Für diesen Alarm ist einer von ihnen zuständig.“ | Nhẹ | Đại từ „ihnen“ (họ) không có danh từ số nhiều chỉ người ở câu trước („Houston“ là địa danh số ít), gây hụt quy chiếu khi nghe. | `Die Antwort muss aus Houston kommen – aus dem Kontrollzentrum. Für diesen Alarm ist dort ein einziger Mann zuständig.` |
| Ch02: „Eine Saturn fünf hebt ab.“ | Nhẹ | Tên tên lửa viết thường „fünf“ chưa chuẩn chính tả tên riêng tiếng Đức; `core/lexicon.yaml` đã có sẵn mục `Saturn V: Saturn Fünf`. | `Eine Saturn V hebt ab.` |
| Ch03: „Zwölfhundertzwei oder zwölfhunderteins, so genau weiß Koos es später nicht mehr.“ | Nhẹ | Thiếu nhất quán viết hoa danh từ hóa mã báo động (`Zwölfhunderteins` ở Ch05 viết hoa). | `Zwölfhundertzwei oder Zwölfhunderteins, so genau weiß Koos es später nicht mehr.` |
| Ch04 (`2000 Wörtern`) & Ch08 (`6400 Zählimpulse`) | Nhẹ | Thiếu nhất quán dấu chấm phân tách hàng nghìn so với Ch10 (`400.000 Menschen`), dễ làm TTS đọc lệch nhịp số. | `rund 2.000 Wörtern` / `bis zu 6.400 Zählimpulse` |
| Ch06: „Er nimmt die Steuerung halb in die Hand.“ | Nhẹ | Cụm „halb in die Hand nehmen“ nghe hơi gượng kiểu dịch nghĩa đen với người Đức (dễ gợi nghĩa „nửa vời“ hơn là „bán tự động“). | `Er übernimmt die Steuerung teilweise selbst.` |
| Ch06: „Am Ende setzt er Eagle rund 60 Meter dahinter ab.“ | Nhẹ | Lộ kết quả hạ cánh trước đỉnh điểm Ch07 (`Sechzig Sekunden`) và đảo ngược nhẹ mốc thời gian (Ch06 ở `102:44:25`, Ch07 lùi lại `102:43:58` rồi mới tìm chỗ đáp). | Bỏ câu này ở Ch06; gộp ý sang Ch07: `Armstrong hat einen Platz gefunden. Rund 60 Meter hinter dem kleinen Krater – glatt, ohne große Steine.` |
| Ch08: „Die dreißig Sekunden, die Duke ansagt, zählen bis zu jener Grenze, ab der Armstrong noch zwanzig Sekunden zum Landen hätte.“ | Nhẹ | Lệch thì nhẹ giữa hiện tại (`ansagt`, `zählen`) với câu đánh giá quá khứ ngay sau (`ergab`, `waren`). | `Die dreißig Sekunden, die Duke ansagte, zählten bis zu jener Grenze, ab der Armstrong noch zwanzig Sekunden zum Landen hatte.` |
| Ch09: „Später sagt er über Garman: ‚Ehrlich gesagt hat Jack, der diese Dinge auswendig kannte, schon „Das ist okay“ gesagt, bevor ich mich überhaupt erinnern konnte, zu welcher Gruppe der Alarm gehört.‘“ | Nhẹ | Câu 32 chữ có mệnh đề chèn + trích dẫn lồng, hơi nặng hơi khi đọc thành tiếng bằng TTS. | `Später sagt er über Garman: „Ehrlich gesagt kannte Jack diese Dinge auswendig. Er hat schon ‚Das ist okay‘ gesagt, bevor ich mich überhaupt erinnern konnte, zu welcher Gruppe der Alarm gehört.“` |
| Ch00/Ch02 (`stehen`), Ch01 (`Astronaut`), Ch08 (`Checkliste`) | Nhẹ | 3 chi tiết nền đúng lịch sử nhưng chưa được ghi tường minh bằng chữ trong `facts.md` (không cần sửa lời đọc, chỉ bổ sung nhanh vào `facts.md` nếu muốn kín 100%). | *(Giữ nguyên câu tiếng Đức; bổ sung ghi chú vào `facts.md`.)* |

---

## 3. Bảng điểm (`docs/qc-checklist.md` — mục Kịch bản)

| Mục | Điểm đạt / Tối đa | Ghi chú |
|---|---|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 19 / 20 | Số, ngày, tên, lời trích khớp 100%; 3 chi tiết nền đúng lịch sử chưa ghi tường minh trong `facts.md` |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 / 15 | „Apollo 11“ và „26 Jahre“ trong 60s đầu; trả lời hứa rõ ở Ch04 (~50%) và Ch05 (~60%) |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 17 / 20 | Khung K2 rất tốt; trừ lỗi nhẹ lộ kết quả hạ cánh cuối Ch06 trước Ch07 và chuyển ý cuối Ch08 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 / 10 | Chuẩn mực, công bằng với phi hành đoàn và đội mặt đất |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 17 / 20 | Tự nhiên, nhịp đẹp; trừ lỗi quy chiếu `einer von ihnen`, cụm `halb in die Hand`, câu trích dài và chính tả nhỏ |
| Điều mới so với video tiếng Đức cùng đề | 10 / 10 | Nhiều góc và tư liệu sâu mà video tiếng Đức phổ biến chưa khai thác |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 / 5 | Sạch hoàn toàn |
| **Tổng** | **93 / 100** | **0 lỗi nặng**, 9 lỗi nhẹ (nên sửa nhanh 2 mục `einer von ihnen` và câu lộ kết quả Ch06 trước khi chạy TTS) |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
