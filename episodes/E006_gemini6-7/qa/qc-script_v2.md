# Báo cáo chấm cổng kịch bản (`qc-script`) — E006 (Gemini 6A & 7)

## 1. Đánh giá 7 hạng mục theo hướng dẫn vai

1. **Dữ kiện (`facts.md` & soi dòng đơn nguồn)**:
   - Toàn bộ ngày tháng, thứ trong tuần (Thứ Hai 25/10, Thứ Bảy 4/12, Chủ Nhật 12/12, Thứ Tư 15/12, Thứ Năm 16/12, 18/12/1965), tuổi nhân vật, mốc giờ, khoảng cách, lời trích và 3 đoạn `[O-TON]` (`o01`, `o02`, `o03` trong `oton.yaml`) đều khớp `facts.md`. Không có chi tiết nào thuộc mục `KHÔNG DÙNG` lọt vào kịch bản.
   - **Soi các dòng đơn nguồn** (`F07` „No joy“, `F12` Wendt „Oh, man, you are crazy!“, `F17` 136 t, `F22` „Fuel pressure is lowering“, `F23` Al Bean không hô, `F24` Stafford „seat of our pants“, `F27` Schirra „death or the ejection seat“, `F28` Stafford 1997 „two Roman candles“ / China Lake, `F33` họp báo 4 ngày, `F37` gương soi dưới đáy thùng, `F43` „for the third time, go“, `F48` định nghĩa hội ngộ của Schirra, `F63` Schirra đòi Wendt, `F68` Schirra 1998 bay vòng): tất cả đều bám sát dòng `facts.md`, có gắn nguồn/người nói đúng mức, **không có lỗi F (sổ lỗi 88)** nói mạnh hơn nguồn. Chỉ có 2 chỗ diễn đạt hơi rộng nhẹ ở `F13` và `F39` (xem bảng lỗi nhẹ).
2. **Lời hứa tiêu đề (`promise.md`)**:
   - **Trả lời trước mốc 75%**: Đạt rõ ràng tại **chương 3 („Eins Komma zwei Sekunden“)**, khoảng mốc **36–43%** của tập, bằng khối lập luận 3 ý cụ thể từ câu *„Was also hätte ein Zug am Ring bedeutet?“* (Erstens: >20 g, thương nặng; Zweitens: oxy nguyên chất 1,5 giờ, ghế chỉ thử với nitơ ở China Lake; Drittens: *„Nach dem Ausstieg per Schleudersitz wäre die Kapsel unbrauchbar gewesen. Gemini 7 aber hat an diesem Sonntag nur noch sechs Tage im Orbit… Ein Zug am Ring, und das erste Treffen im All hätte wohl nicht stattgefunden.“*) và nhắc lại một nhịp ở cuối ch05.
   - **Con số & từ khóa trong 60 giây đầu**: `136 Tonnen` (~6 s), `Gemini 6` + `Wally Schirra` + `Tom Stafford` (~11 s), `Eins Komma zwei Sekunden` (~29 s), `Ein Zug` (~39 s), `Zieht er?` (~49 s), `Gemini 7` (~55 s). Riêng câu hỏi đầy đủ của tiêu đề (*„Warum hätte ein einziger Zug an diesem Ring…“*) rơi vào chữ 119–135 (~60–64 s khi tính `[PAUSE 1.2s]` và số dài viết chữ), hơi sát mép 60 giây (lỗi nhẹ).
3. **Cấu trúc**:
   - Đúng kiểu **K1** (mở giữa biến cố 12/12, lùi về 25/10 rồi quay lại giải mã ở ch03 và lật ở ch04). Thang câu hỏi 4 bậc rõ ràng, không lặp chương, không kể một chuyện hai lần, các cài–trả (đồng hồ buồng lái, Guenter Wendt, chữ „Liftoff“) khép kín gọn.
4. **Đạo đức**:
   - Không có người chết trong sự kiện Gemini 6A/7; nhắc Apollo 1 đúng một câu trang trọng, không tả thi thể hay phát băng tử nạn. Không nhắc quá khứ Luftwaffe của Guenter Wendt theo đúng `brief.md` mục 6 và `facts.md` F65.
5. **Tiếng Đức**:
   - Tự nhiên, nhịp câu ngắn gọn (trung bình 8,2 chữ theo `qa/script_check.md`), dễ đọc thành tiếng, ngữ pháp và giống danh từ đúng. Có vài chỗ diễn đạt còn hơi mang dáng dịch hoặc dấu câu có thể gọt mượt hơn (bảng dưới) và một số từ tiếng Anh/tên riêng cần vào `core/lexicon.yaml`.
6. **Điều mới so với video tiếng Đức cùng đề**:
   - Đạt tốt theo `brief.md` mục 5: phân tích lỗi kép (phích cắm + nắp nhựa Baltimore thao tác bằng gương soi), gỡ huyền thoại „phích cắm cứu mạng“ bằng tài liệu NASA 1966 bên cạnh hồi tưởng của Stafford 1997, chi tiết Al Bean không hô „Liftoff“, rủi ro oxy nguyên chất/China Lake, và các móc DACH có nguồn (Guenter Wendt, VW Käfer, Hohner Trossingen).
7. **Minh bạch AI**:
   - Lời đọc **không có bất kỳ câu nào** báo AI (giọng tổng hợp, ảnh AI). Đạt tuyệt đối.

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| Hook (đoạn cuối, chữ 108–135): *„Über ihnen kreist… Warum hätte ein einziger Zug an diesem Ring die NASA das erste Treffen im All kosten können?“* | Nhẹ | Câu hỏi tiêu đề kết thúc ở chữ 135; tính thêm `[PAUSE 1.2s]` và số viết chữ (*neunzehnhundertfünfundsechzig*, *hundertsechsunddreißig*), đoạn này có nguy cơ trôi qua ~62–64 s, sát/vượt mốc 60 giây đầu. | Rút gọn 6–8 chữ ở đoạn 2–4 hoặc rút `[PAUSE 1.2s]` xuống `[PAUSE 0.8s]`, ví dụ gộp câu cuối đoạn 4–5: *„Über ihnen kreist seit fast acht Tagen ihr Ziel: Gemini 7. Warum hätte ein Zug an diesem Ring die NASA das erste Treffen im All gekostet?“* |
| Ch01: *„Ein Radar der Air Force verfolgt danach etwas, das wie rund fünf Teile aussieht.“* | Nhẹ | Cụm *„wie rund fünf Teile“* hơi cứng do dịch sát tiếng Anh (*what appeared to be about five pieces*). | *„Ein Radar der Air Force verfolgt danach etwas, das nach rund fünf Trümmerteilen aussieht.“* (hoặc *„etwa fünf einzelne Teile“*) |
| Ch02: *„Nach rund 45 Stunden darf Lovell seinen als Erster ausziehen. Nach langem Streit am Boden später auch Borman.“* | Nhẹ | (1) *„seinen“* quy chiếu ngược về danh từ số nhiều *„Druckanzüge“* ở câu trước, nghe qua loa hơi lỏng; (2) *„Streit“* hơi nặng hơn `facts.md` F13 („sau tranh luận“). | *„Nach rund 45 Stunden darf Lovell seinen Anzug als Erster ausziehen. Nach langen Diskussionen am Boden später auch Borman.“* |
| Ch03: *„Stafford sagt später, sie hätten es im Hosenboden gemerkt: Wir sind nicht abgehoben.“* | Nhẹ | *„im Hosenboden gemerkt“* hơi mang dáng dịch (*tell in the seat of our pants*); tiếng Đức tự nhiên hơn với động từ *spüren* (đổi câu trước để tránh lặp từ). | *„Oben in der Kapsel bemerken auch Schirra und Stafford keine Bewegung. Stafford sagt später, sie hätten es im Hosenboden gespürt: Wir sind nicht abgehoben.“* |
| Ch04: *„Nach der späteren Auswertung noch bevor die Rakete die Rampe hätte verlassen dürfen.“* | Nhẹ | *„verlassen dürfen“* dễ nghe như „được phép rời bệ“ thay vì cơ cấu nhả chốt bệ phóng (`facts.md` F39: *freigegeben worden wäre*). | *„Nach der späteren Auswertung noch bevor die Rakete von der Rampe freigegeben worden wäre.“* |
| Ch04: *„Der Stecker hat die beiden also nicht allein vor einem Fehlstart bewahrt.“* | Nhẹ | Từ *„allein“* ngụ ý phích cắm vẫn góp phần cứu họ khỏi phóng hỏng, hơi chệch nhẹ với ý ngay trước đó (`F39`: không có phích cắm thì nắp nhựa vẫn làm hệ thống tắt máy kịp). | *„Der Stecker war also gar nicht der eigentliche Retter.“* (hoặc *„Der Stecker hat die beiden also nicht einfach gerettet.“*) |
| Ch05: *„Es ist Gemini 7, die Kapsel spiegelt die Sonne, aus rund hundert Kilometern.“* | Nhẹ | Nối hai mệnh đề chính bằng dấu phẩy (comma splice), dễ làm TTS đọc liền hơi thiếu điểm nhấn. | *„Es ist Gemini 7. Die Kapsel spiegelt die Sonne – aus rund hundert Kilometern Entfernung.“* |
| Ch06: *„Borman liest Mark Twain, ‚Roughing It‘. Lovell liest ‚Drums along the Mohawk‘. Unterwegs haben die beiden aus Houston eine Durchsage gehört, auf die sie stolz sein können.“* | Nhẹ | Nhịp chuyển từ việc đọc sách (2 ngày cuối) sang `[O-TON o03]` (mốc phá kỷ lục diễn ra trước đó trong chuyến bay) hơi đột ngột dù đã dùng đúng thì Perfekt. | *„Borman liest Mark Twain, ‚Roughing It‘. Lovell liest ‚Drums along the Mohawk‘. Schon Tage zuvor haben die beiden aus Houston eine Durchsage gehört, auf die sie stolz sein können.“* |

---

## 3. Đề xuất mục kiểm/thêm cho `core/lexicon.yaml` (phòng lỗi TTS Konrad)

- **Ưu tiên cao (rất dễ đọc sai)**:
  - `Guenter Wendt` → ép đọc „Günter Wendt“ (viết `ue` dễ bị đọc thành *Gu-en-ter*).
  - `Spirit of ’76` → tránh đọc *„Spirit of sechsundsiebzig“*; chốt rõ cách đọc tiếng Anh.
  - `China Lake` → tránh đọc chữ *China* kiểu Đức (*Chi-na*); đọc kiểu Anh *„Tschaina Leik“*.
  - `USS Wasp` → tránh đọc *„Uss Wasp“*; đọc *„Ju-es-es Wosp“*.
  - `BEAT ARMY` → chữ in hoa toàn bộ dễ bị TTS đánh vần từng ký tự (*B-E-A-T*).
  - `Titan II`, `Gemini 6A` → khóa cách đọc số La Mã (*„Titan zwei“*) và chữ cái (*„Dschemini sechs Ah“*) cho nhất quán cả tập.
- **Ưu tiên trung bình (nên rà ở bước giọng)**: `Pad Leader`, `Agena`, `No joy`, `McDonnell`, `Jim Lovell`, `Liftoff`, `Al Bean`, `Cape`, `Aerojet`, `Baltimore`, `Martin`, `Little Lady`, `Mark Twain`, `Roughing It`, `Drums along the Mohawk`, `Skylab`, `Mercury`.

---

## 4. Chấm 6 tiêu chí kênh mẫu (luồng v4)

| # | Tiêu chí kênh mẫu (`docs/review-brief.md`) | Điểm | Nhận xét ngắn |
|---|---|---|---|
| 1 | Mở giữa cảnh, câu hỏi lớn rõ trong 60 giây đầu | **8/10** | Mở ngay giây đánh lửa 12/12 rất sắc; chỉ cần gọn vài chữ để câu hỏi tiêu đề chắc chắn nằm trong 60 s. |
| 2 | Thang câu hỏi và cú rẽ đều tay (không quá 2–3 phút thiếu điều mới) | **9/10** | Cú rẽ dày, mượt qua từng chương (Agena vỡ → dùng Gemini 7 → 1,2 s → lỗi kép Baltimore → 30 cm → Jingle Bells). |
| 3 | Giọng điều tra quanh nhân chứng (tiếng gốc/tài liệu gốc ở mỗi phần ba) | **8/10** | Có `o01` (phần ba 1, ~3,4 phút), biên bản/hồ sơ NASA + lời nhân chứng Stafford/Schirra dày ở phần ba 2, `o02` + `o03` ở phần ba 3. |
| 4 | Một nhân vật làm sợi chỉ cảm xúc, được dừng lại kể | **8/10** | Wally Schirra giữ trục cảm xúc rõ (từ bình tĩnh không kéo ghế tới 30 cm và Apollo 7), cộng tuyến nhân vật phụ Guenter Wendt xuyên suốt ch01–03–07. |
| 5 | Chạm khán giả Đức/Áo/Thụy Sĩ trong 3 phút đầu | **9/10** | Guenter Wendt (Berlin) xuất hiện ngay đầu ch01 (~1:30), nối tự nhiên sang VW Käfer (ch02) và Hohner/Trossingen (ch06), đều có nguồn. |
| 6 | Không kể liệt kê biên niên ở giữa tập | **8/10** | Giữa tập (ch03–ch04) dựng theo trục kịch tính–điều tra và gỡ huyền thoại, không bị liệt kê ngày giờ khô cứng. |

*(Không có tiêu chí nào dưới 6/10.)*

---

## 5. Bảng điểm theo `docs/qc-checklist.md` (mục „Kịch bản“)

| Mục | Điểm tối đa | Điểm đạt | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 20 | **19** | Khớp toàn bộ dữ kiện và đơn nguồn; trừ 1 đ nhẹ cho sắc thái từ ở F13/F39 |
| Lời hứa tiêu đề trả trước 75%; con số tiêu đề trong 60 s đầu | 15 | **14** | Trả ở ~36–43% rất rõ; trừ 1 đ nhẹ do câu hỏi cuối hook hơi sát mép 60 s |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 20 | **19** | Chặt chẽ, không lặp; trừ 1 đ nhẹ cho cầu nối sang `o03` ở ch06 |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | **10** | Sạch, tôn trọng Apollo 1, đúng ranh giới luật cứng 6 |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 20 | **18** | Tự nhiên, ngắn gọn; trừ 2 đ nhẹ cho vài chỗ gọt diễn đạt & dấu câu |
| Điều mới so với video tiếng Đức cùng đề | 10 | **10** | Lỗi kép, gỡ huyền thoại bằng tài liệu NASA, Al Bean, China Lake, góc DACH |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | **5** | Không có câu báo AI nào |
| **Tổng** | **100** | **95** | **0 lỗi nặng, 8 lỗi nhẹ (tùy chọn gọt trước TTS)** |

KẾT LUẬN: ĐẠT; ĐIỂM: 95; LỖI NẶNG: 0
