# Báo cáo kiểm duyệt kịch bản (`qc-script`) — Tập E002 (Starfish Prime 1962)

Tài liệu đã đọc trực tiếp trong phiên: `docs/qc-checklist.md`, `docs/review-brief.md`, `qa/script_check.md`, `promise.md`, `brief.md`, `facts.md`, `oton.yaml`, `script.de.md`. Không phát sinh lỗi chặn hay lỗi nặng.

---

## 1. Bảng lỗi và đề xuất sửa

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| ch00: *„Und am nächsten Tag soll in Florida ein kleiner Satellit starten.“* | Nhẹ | Câu đầu mở bằng *8. Juli 1962* (giờ Honolulu), sang ch05 lại ghi *Dienstag, 10. Juli 1962* ở Florida. Dù khoảng cách thực là ~23,5 giờ (do lệch múi giờ), cụm *„am nächsten Tag“* (ngày hôm sau) dễ khiến người nghe khựng giữa ngày 8/7 và 10/7. | *„Und rund vierundzwanzig Stunden später soll in Florida ein kleiner Satellit starten.“* (Và khoảng 24 giờ sau, ở Florida, một vệ tinh nhỏ sẽ phóng.) |
| ch00: *„In ihrer Spitze sitzt ein Atomsprengkopf mit 1,4 Megatonnen.“* | Nhẹ | Ngay sau đoạn tiếng gốc `[O-TON o03]` tiếng Anh dài 8,7 giây, đại từ *„ihrer“* (của nó) đứng hơi xa danh từ tiếng Đức *„Rakete“* (tên lửa), người chỉ nghe tiếng khó bắt quy chiếu ngay. | *„In der Spitze dieser Rakete sitzt ein Atomsprengkopf mit 1,4 Megatonnen.“* (Trên đầu tên lửa này gắn một đầu đạn hạt nhân 1,4 megaton.) |
| ch03: *„Am Ende ist der halbe Osthimmel dunkelrot.“* | Nhẹ | *„der halbe Osthimmel“* nghĩa là một nửa của riêng bầu trời phía đông (chỉ 1/4 bầu trời), hơi lệch F18 (*bầu trời phía đông đỏ rực* / nửa phía đông của bầu trời); *„dunkelrot“* (đỏ sẫm) cũng trầm hơn *đỏ rực*. | *„Am Ende leuchtet die östliche Hälfte des Himmels tiefrot.“* (Cuối cùng, cả nửa phía đông bầu trời rực lên màu đỏ thẫm.) |
| ch03: *„Viele ihrer eigenen Messgeräte gehen über den Messbereich hinaus.“* | Nhẹ | Mang âm hưởng dịch sát tiếng Anh (*went off-scale*), chưa thật tự nhiên trong tiếng Đức nói. | *„Viele ihrer eigenen Messgeräte schlagen bis zum Anschlag aus.“* (Nhiều thiết bị đo của chính họ vọt kịch kim.) |
| ch04: *„ein Gerät, das das schwache Leuchten des Himmels misst.“* | Nhẹ | Hai chữ *„das das“* đứng liền nhau dễ gây vấp nhịp khi TTS đọc thành tiếng. | *„ein Gerät, mit dem sich das schwache Leuchten des Himmels messen lässt.“* (một thiết bị dùng để đo ánh sáng yếu của bầu trời.) |
| ch04: *„Das ist die erste Antwort auf unsere Frage.“* | Nhẹ | Nêu *„die erste Antwort“* (câu trả lời thứ nhất) nhưng ch05 không đánh số *„zweite Antwort“* (câu trả lời thứ hai), hơi treo kỳ vọng cấu trúc. | *„Das ist erst der erste Teil der Antwort auf unsere Frage.“* (Đó mới chỉ là phần đầu của câu trả lời cho câu hỏi của chúng ta.) |
| ch05: *„Zum ersten Mal sehen Menschen in Europa eine Sendung aus Amerika, in dem Moment, in dem sie passiert.“* | Nhẹ | Trong tiếng Đức, *„eine Sendung“* (chương trình truyền hình) không tự nhiên khi đi với *„passiert“* (xảy ra — dịch sát *as it happens*). | *„Zum ersten Mal sehen Menschen in Europa eine Sendung aus Amerika – genau in dem Moment, in dem sie entsteht.“* (hoặc *„…Bilder aus Amerika, genau in dem Moment, in dem sie live gesendet werden.“*) |
| ch06: *„In dieser Pause wird ein geplanter Versuch gestrichen.“* | Nhẹ | F33 trong `facts.md` chỉ ghi vụ Urraca bị hủy *sau Starfish*, không xác định chính xác là trong kỳ nghỉ 82 ngày (*In dieser Pause*). | *„Nach Starfish Prime wird ein geplanter Versuch gestrichen.“* (Sau Starfish Prime, một vụ thử theo kế hoạch bị hủy bỏ.) |
| ch06: *„Im Oktober gelingt Bluegill endlich, im vierten Anlauf.“* | Nhẹ | Đúng dữ kiện F51 (lần thứ tư), nhưng kịch bản mới kể 2 lần hỏng (ch02 và đầu ch06) rồi nhảy ngay sang lần thứ tư nên hơi hẫng nhịp. | *„Im Oktober gelingt Bluegill endlich – erst im vierten Anlauf.“* (Đến tháng 10, Bluegill cuối cùng cũng thành công – phải tới tận lần thử thứ tư.) |
| ch06: *„Wie groß die Schäden waren, erfahren westliche Forscher erst nach dem Ende der Sowjetunion.“* | Nhẹ | F34 ghi cụ thể là *giới khoa học Mỹ*, nên dùng sát hơn thay vì mở rộng thành *westliche Forscher* (nhà khoa học phương Tây). | *„Wie groß die Schäden waren, erfahren amerikanische Forscher erst nach dem Ende der Sowjetunion.“* (Thiệt hại lớn tới mức nào, các nhà nghiên cứu Mỹ chỉ biết sau khi Liên Xô tan rã.) |
| ch06: *„Über Kasachstan lagen Leitungen, Städte und Kraftwerke.“* | Nhẹ | Lỗi giới từ/logic: *„Über Kasachstan“* nghĩa là *trên bầu trời Kazakhstan*; đường dây, thành phố và nhà máy điện không nằm *trên bầu trời* mà nằm *dưới vụ nổ, trên mặt đất Kazakhstan*. | *„In Kasachstan lagen unter der Explosion Leitungen, Städte und Kraftwerke.“* (Còn ở Kazakhstan, bên dưới vụ nổ là đường dây, thành phố và nhà máy điện.) |

---

## 2. Đối chiếu từng tiêu chí

1. **Dữ kiện (`facts.md` & `oton.yaml`)**: Khớp tốt. Toàn bộ mốc ngày giờ (08/07 Hawaii – 09/07 UTC, 10/07, 23/07, 23/11, 21/02/1963, 22/10/1962, 05/08 & 10/10/1963, 10/1967, 02 & 04/2024, 11/2026), con số (1.450 km, 1,4 Mt, ~90 lần Hiroshima, 400 km, 59 giây, 250 mảnh, 27 tên lửa đo, 13 phút 41 giây, 2.600 km, 90 phút, 300 đèn đường, 5–10 giây, 12 phút, 77 kg, 3.600 pin, 53 m, ≥6 vệ tinh, 82 ngày, 300 kt/290 km, 570 km, 1.000 km, >10.000 vệ tinh), nhân vật (vợ chồng Neff, Conrad Longmire) và 5 đoạn tiếng gốc (`o01`–`o05`) đều có nguồn khớp trong `facts.md` và `oton.yaml`. Chỉ có 3 chi tiết diễn đạt lệch nhẹ sắc thái đã nêu ở bảng trên.
2. **Lời hứa tiêu đề (`promise.md`)**:
   - **60 giây đầu**: Đã có đủ năm *1962* (*8. Juli 1962*, giờ Hawaii theo đúng quy ước múi giờ), *1,4 Megatonnen* và *400 Kilometer* trong 106 chữ đầu + `[O-TON o03]` 8,7 giây (tổng ~58 giây).
   - **Trả lời hứa trước mốc 75%**: Câu hỏi của tiêu đề (*„Was uns Starfish Prime schon 1962 gezeigt hat“* — điều Starfish Prime đã cho ta thấy từ năm 1962) được trả dần từ ch03 (ánh sáng Hawaii/Kwajalein, EMP Honolulu) và chốt trực tiếp cuối ch04 ở mốc **~57,6%** (1.214/2.108 chữ) bằng cụm: *„Das ist die erste Antwort auf unsere Frage. Eine Atomexplosion im All reicht weit über den Explosionsort hinaus. Sie trifft Stromleitungen und Funkverbindungen, die fast 1.500 Kilometer entfernt sind. Sie bringt den Himmel bis auf die andere Seite der Erde zum Leuchten. Und sie hinterlässt etwas, das man nicht sieht. Etwas, das bleibt.“* Toàn bộ hệ quả vệ tinh chết (Telstar 1 và ít nhất 6 vệ tinh) cũng hoàn tất cuối ch05 ở mốc **~70,3%** (1.483/2.108 chữ), đều trước mốc 75%. Phần kết nối về hiệp ước 1963/1967 và tin 2026 giữ đúng ranh giới khách quan.
3. **Cấu trúc**: Mở giữa cảnh tốt (sân thượng khách sạn ở Honolulu, nối sớm bằng `[O-TON o03]`). Thang 5 câu hỏi rõ, cú rẽ `[RẼ]` đặt đúng điểm chuyển, hai dây cài trước–trả sau (vệ tinh nhỏ ở Florida → Telstar; ánh sáng không từ Mặt Trời → *„ein Lichtstrahl in der Dunkelheit“* của Kennedy) khéo và trọn vẹn. Không lặp chương, không kể một chuyện hai lần.
4. **Đạo đức**: Không có cảnh tử vong hay phô trương nỗi đau; nhắc 2 quân nhân bị tổn thương võng mạc rất chừng mực. Đề tài không dính Quốc xã. Tin 2026 nêu rõ *„laut Medienberichten“* (theo các bài báo), *„Was davon stimmt, wissen wir heute nicht“* (hôm nay ta chưa biết điều gì đúng), *„Moskau bestreitet es“* (Moskva bác bỏ).
5. **Tiếng Đức & đề xuất `core/lexicon.yaml`**: Ngữ pháp, giống danh từ, chia thì (Präsens xuyên suốt, Konjunktiv I chuẩn tường thuật) và nhịp câu đọc thành tiếng rất tốt; cần chỉnh các câu có mùi dịch Anh hoặc lỗi giới từ ở bảng mục 1.
   - **Đề xuất kiểm tra / bổ sung vào `core/lexicon.yaml` cho giọng Konrad**:
     - Tên chiến dịch / thử nghiệm tiếng Anh: `Starfish Prime` (tránh đọc *Prime* kiểu Đức và *St* thành *Scht*), `Fishbowl`, `Bluegill`, `Kingfish`, `Urraca`.
     - Địa danh tiếng Anh / Thái Bình Dương: `Johnston` (tránh đọc *J* kiểu Đức), `Kwajalein`, `Kauai`, `Oahu`, `Christchurch` (tránh *Ch* thành âm vòm miệng Đức), `Cape Canaveral`, `Andover`, `Maine` (rất dễ bị đọc nhầm thành *Mai-ne*).
     - Tên vệ tinh / tên riêng / từ ghép: `Telstar` (tránh đọc *Telschtar*), `Thor` / `Thor-Raketen` (giữ nhất quán một cách đọc), `Van-Allen-Gürtel`, `Conrad Longmire` (tránh đọc *Long-mi-re*), `Samuel` / `Ruth Neff`, `Ariel 1`.
     - Viết tắt & số có dấu chấm/phẩy: `AT&T` (ký tự `&` dễ bị đọc lệch), `TRAAC`, `Transit 4B`, `US-` (`US-Militärs`, `US-Bundesstaat`, `US-Senat`), `UN-Sicherheitsrat`, cùng các số `1,4`, `1.450`, `2.600`, `1.500`, `3.600`, `1.000` (kiểm tránh đọc kiểu Anh ở bước giọng).
6. **Điều mới so với video tiếng Đức cùng đề**: Rất rõ so với MythenWelt và KosmoWissen nhờ hai lần hỏng trước Starfish Prime (kèm plutonium trên Johnston), vụ cháy bệ Bluegill Prime và hủy Urraca, đường dây Telstar gắn với Kennedy, nhân chứng vợ chồng Neff ở New Zealand, thử nghiệm K-3 trên Kazakhstan, đường nối tới Điều IV 1967 và tin 2026, hoàn toàn dùng phim lưu trữ thật.
7. **Minh bạch AI (từ E002)**: Đoạn lưu ý ở cuối mở đầu chỉ nhắc nguồn lưu trữ và nguồn số liệu; toàn bộ lời đọc không có bất kỳ câu nào nhắc đến AI, giọng tổng hợp hay ảnh AI. Đạt luật.

---

## 3. Chấm điểm theo `docs/qc-checklist.md`

| Mục | Tối đa | Điểm | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | 18 | Không sai sự thật; trừ nhẹ 3 chỗ lệch sắc thái nguồn (F18, F33, F34). |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 15 | 15 | Đủ 1962, 1,4 Mt, 400 km trong ~58 giây đầu; trả câu hỏi chính ở ~57,6% và vệ tinh ở ~70,3%. |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | 19 | Cấu trúc chặt, cài trước–trả sau đẹp; trừ nhẹ 2 mối nối nhỏ ở ch04 và ch06. |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Tôn trọng, khách quan, trung lập ở tin 2026. |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | 16 | Văn phong tốt; trừ 4 điểm cho lỗi giới từ *Über Kasachstan*, vài cụm dịch sát tiếng Anh và cụm *das das*. |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Đủ toàn bộ góc mới đã cam kết trong `brief.md`. |
| Lời đọc không có câu nào báo AI: giọng tổng hợp, ảnh AI (từ E002) | 5 | 5 | Tuân thủ tuyệt đối. |
| **Tổng** | **100** | **93** | **0 lỗi nặng, 11 lỗi nhẹ** |

KẾT LUẬN: ĐẠT; ĐIỂM: 93; LỖI NẶNG: 0
