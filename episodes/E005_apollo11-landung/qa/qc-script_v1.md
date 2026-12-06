# Báo cáo kiểm kịch bản (qc-script – Neon High) – Tập E005

## 1. Đánh giá theo 7 mục hướng dẫn

1. **Dữ kiện (`facts.md`)**: Phần lớn mốc thời gian, con số, quy đổi và lời trích khớp tốt với `facts.md`. Tuy nhiên có **5 lỗi nặng** (sai sự thật so với `facts.md`/lịch sử, lời trích và thoại không có nguồn trong `facts.md`, và nhầm đại từ ở khoảnh khắc nói „Go“) cùng vài chi tiết nhỏ chưa có căn cứ trong `facts.md` (liệt kê đủ ở bảng lỗi dưới).
2. **Lời hứa tiêu đề (`promise.md`)**:
   - Tiêu đề đã duyệt: *„Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“* (Apollo 11: chàng trai 26 tuổi đã nói „Go“ dù có báo động).
   - **Con số trong 60 giây đầu**: *„Er ist 26 Jahre alt.“* (anh ấy 26 tuổi) nằm ở khoảng chữ thứ 120 cộng 4,8 giây O-Ton/ngắt nghỉ (~58–60 giây, sát mép 60 giây — nên rút nhẹ mở đầu 1–2 câu để lọt chắc dưới 55 giây). Lưu ý cụm *„Apollo 11“* chưa xuất hiện trong 60 giây đầu (tới `ch03` mới nhắc lần đầu); nên gọi tên *Apollo 11* ngay ở `ch00` hoặc đầu `ch02`.
   - **Trả lời hứa trước mốc 75%**: Đạt về vị trí — lời hứa được trả ở **`ch04` (~42–47% kịch bản)** qua đoạn: *„Für Garman heißt das: Solange der Alarm nicht ständig kommt, fliegt der Computer weiter… [Bales] sagt: Go. Kranz gibt es weiter an Duke. Und Duke funkt zum Mond.“* kèm `[O-TON o02]` (*„Wir sind Go bei diesem Alarm.“*). Tuy nhiên chính câu trả lời hứa đang bị lỗi đại từ *„Er sagt: Go.“* (đại từ *„Er“* trỏ ngược về Garman thay vì Steve Bales).
3. **Cấu trúc**: Rất chắc tay. Mở ngay giữa cảnh báo động 1202 (5 phút sau khi đánh lửa); thang câu hỏi 8 bậc nối tiếp mượt; cú rẽ đều tay (1202 lần 2 → 1201 → bãi đá West Crater → đếm ngược nhiên liệu → ống nhiên liệu đóng băng sau khi đáp → lỗi 800 Hz đã biết từ LM-1 → gỡ huyền thoại nhiên liệu và anh hùng đơn độc); không lặp chương. Chỉ vướng chỗ lặp/mâu thuẫn nhỏ trong `ch03` (ai đề xuất cài lỗi mô phỏng) và khớp đầu vào của `[O-TON o04]` ở `ch05`.
4. **Đạo đức**: Đạt tuyệt đối. Không có người tử nạn trong sứ mệnh; nhắc việc mất của Margaret Hamilton và Jack Garman trang trọng; không dính yếu tố Quốc xã; không đổ lỗi cho Armstrong về công tắc radar (nêu rõ đánh giá của Paul Fjeld theo F25).
5. **Tiếng Đức & kiểm lại cảnh báo máy (`qa/script_check.md`)**:
   - **Xác nhận cảnh báo A.9**: Câu *„Er merkt: Sie sind zu früh dran.“* (Anh ấy nhận ra: họ đến sớm hơn dự kiến) ở `ch02` dùng *„Sie“* với nghĩa đại từ **„họ“** (Armstrong và Aldrin), viết hoa đúng chính tả vì mở đầu mệnh đề độc lập sau dấu hai chấm — **không phải** lỗi xưng hô „Sie“ với khán giả.
   - Văn phong tiếng Đức nói chung tự nhiên, câu ngắn gọn (trung bình 7,6 chữ), dễ đọc thành tiếng. Có một vài chỗ dịch sát tiếng Anh (*„Computeralarm, der überhaupt schiefgehen kann“*), lặp từ (*„abgebrochen… abgebrochen“*), lệch thì sau câu báo Garman đã mất, từ tiếng Anh xen kẽ (*„Contact light“*, *„Oh, my god“*), cách viết giờ/số dễ khiến TTS đọc sai (*„20.17 Uhr“*, *„Saturn V“*, lẫn *„1202“* và *„Zwölfhundertzwei“*), và phụ đề `o06` trộn mét với feet/giây.
6. **Điều mới so với video tiếng Đức cùng đề**: Rất thuyết phục (góc phòng sau Houston, buổi mô phỏng cuối 05/07/1969 + phỏng vấn lịch sử miệng 2023 của Richard Koos, cuộn băng phòng sau của Lynn Dunseith, lỗi lệch pha 800 Hz từ LM-1 ngốn 13% năng lực máy, gỡ huyền thoại nhiên liệu 45 giây và „mô phỏng một mình cứu cuộc hạ cánh“, ống nhiên liệu đóng băng gần 1 giờ sau khi đáp, móc thời sự Margaret Hamilton mất 30/09/2026, bài phát biểu „Stop / Wait / Go“ của Nixon).
7. **Minh bạch AI**: Đạt tuyệt đối — toàn bộ phần lời đọc (sau dòng `---`) không có bất kỳ câu hay từ nào báo AI (giọng tổng hợp hay ảnh AI).

---

## 2. Bảng lỗi chi tiết

| Dòng/câu | Mức | Lỗi | Sửa thành (tiếng Đức) |
|---|---|---|---|
| `ch02`: „Armstrong will wissen, ob man das auch unten sieht. Ja, kommt die Antwort.“ (Armstrong muốn biết ở dưới có thấy không. Có, câu trả lời vang lên.) | **Nặng** | Đoạn thoại này **không có trong `facts.md`** (F11 chỉ ghi Aldrin báo „Delta-H is minus 2,900“, F12 sang ngay báo động 1202). | Xóa hai câu này, nối thẳng: „Aldrin meldet die Zahl nach Houston. Und genau in diesem Moment leuchtet die Warnlampe auf.“ (Aldrin báo con số về Houston. Và đúng lúc đó đèn cảnh báo bật sáng.) |
| `ch03`: „Garman hilft ihnen dabei. Er schlägt vor, einmal einen Computeralarm einzubauen.“ + „Einer seiner Leute will unbedingt noch einen Computerfehler einbauen. Koos fragt nach: Bist du sicher, dass das keinen Abbruch auslöst? Der Mann ist sich sicher.“ | **Nặng** | Cả chi tiết Garman đề xuất lẫn lời trích của Koos (*„Bist du sicher…“*) **không có căn cứ trong `facts.md`** (F29, F62–F64), vi phạm Luật cứng 11 (mọi lời trích phải có nguồn trong `facts.md`); ngoài ra hai đoạn liền kề tự mâu thuẫn (trước nói Garman đề xuất, sau lại nói người của Koos nằng nặc đòi cài). | Bỏ hai câu về Garman đề xuất và đoạn đối thoại chưa có nguồn của Koos; sửa bám sát F29 & F62: „Die Ausbilder denken sich Fehler aus. Es ist die letzte Simulation einer Mondlandung vor dem echten Flug. Der Chef der Simulation heißt Richard Koos. Mitten im Anflug meldet der simulierte Bordcomputer einen Programmalarm.“ |
| `ch04`: „Er sagt: Go.“ (sau đoạn chủ ngữ là Garman) | **Nặng** | **Nhầm chủ thể ở điểm then chốt trả lời hứa tiêu đề**: đoạn trước chủ ngữ là *Garman*, khiến „Er“ đọc lên thành Garman nói „Go“ cho Kranz thay vì **Steve Bales** (chàng trai 26 tuổi trong tiêu đề). | „Bales sagt: Go.“ (hoặc „Bales meldet an Kranz: Go.“) |
| `ch06`: „In der Ausbildung haben sie ihn West Crater genannt.“ (Trong quá trình huấn luyện họ gọi nó là West Crater.) | **Nặng** | **Sai sự thật và không có trong `facts.md`** (F37, F39, F70): Eagle bay lố vùng đáp dự kiến 6,6 km nên tổ bay không huấn luyện trên hố này; tên „West Crater“ được đặt sau sứ mệnh, không phải trong huấn luyện. | „Später bekommt er den Namen West Crater.“ (Sau này nó được đặt tên là West Crater.) |
| `ch08`: „Sie kommt von den Ingenieuren, die die Software geschrieben haben.“ (Câu trả lời đến từ các kỹ sư đã viết phần mềm.) | **Nặng** | **Sai sự thật, trái trực tiếp `facts.md` F50**: F50 ghi nguyên nhân do **nhóm phần cứng** tại MIT Instrumentation Lab tìm ra, không phải nhóm viết phần mềm. | „Sie kommt vom Hardware-Team am MIT.“ (hoặc „Sie kommt von den Hardware-Ingenieuren am MIT.“) |
| `ch00`: „Er ist 26 Jahre alt.“ (vị trí ~58–60 giây) & thiếu tên „Apollo 11“ | Nhẹ | Con số `26` sát mép 60 giây đầu; tên „Apollo 11“ tới tận `ch03` mới xuất hiện lần đầu. | Rút nhẹ 1–2 câu mở đầu hoặc ghép gọn „Apollo 11“ ngay đầu `ch00` (vd: „Eine Mondfähre namens Eagle, Teil von Apollo 11, sinkt auf den Mond zu.“) để „26 Jahre alt“ lọt chắc dưới 55 giây. |
| `ch01`: „und flüstern über eine eigene Sprechleitung.“ (và thì thầm qua đường dây thoại riêng) | Nhẹ | Từ *„flüstern“* (thì thầm) hơi lệch thực tế và chọi với cảnh Garman hét *„Same type!“* ở `ch05`. | „Sie hören mit, rechnen nach und sprechen über eine eigene Leitung direkt mit ihrem Kollegen.“ |
| `ch02`: „16. Juli 1969, Cape Kennedy in Florida.“ | Nhẹ | Lệch nhẹ so với `facts.md` F01 và danh sách thực thể (*Kennedy Space Center*, bệ 39A). | „16. Juli 1969, Kennedy Space Center in Florida.“ |
| `ch02`, `ch04`, `ch05`: viết lẫn số `1202` / `1201` với chữ `Zwölfhundertzwei` / `Zwölfhunderteins`; `ch02`: `Saturn V` | Nhẹ | TTS tiếng Đức dễ đọc `1202` thành *„eintausendzweihundertzwei“* (không nhất quán với *„zwölfhundertzwei“*) và đọc `Saturn V` thành *„Saturn Fau“* thay vì *„Saturn fünf“*. | Thống nhất viết chữ „zwölfhundertzwei“ / „zwölfhunderteins“ (hoặc khai từ điển phát âm) và viết „Saturn fünf“ (hoặc thêm `Saturn V` vào `lexicon.yaml`). |
| `ch03`: „Nicht die Leute im Nebenraum. Für sie war es ein Spiel.“ | Nhẹ | Ý „với họ đó là trò chơi“ không có trong `facts.md` F29 (F29 chỉ ghi *„it scared everybody to death“*). | Bỏ hai câu này, giữ: „Garman erinnert sich später, dass dieser Moment alle zu Tode erschreckt hat – vor allem den Flugdirektor.“ |
| `ch03`: „Ich will, dass ihr jeden möglichen Computeralarm aufschreibt, der überhaupt schiefgehen kann.“ | Nhẹ | Dịch sát tiếng Anh (*alarm that can go wrong*), tiếng Đức nghe gượng vì „báo động“ không thể „schiefgehen“ (hỏng/trục trặc). | „Ich will, dass ihr jeden möglichen Computeralarm aufschreibt – für alles, was überhaupt schiefgehen kann.“ (hoặc „…der überhaupt auftreten kann.“) |
| `ch05`: „Und Duke gibt es an die Crew. [O-TON o04]“ | Nhẹ | Câu dẫn chỉ giới thiệu phần Duke truyền cho tổ bay, nhưng clip `o04` trong `oton.yaml` bắt đầu bằng tiếng Aldrin và Armstrong gọi „1201“ trước rồi mới tới Duke. | Dẫn mở rộng cho cả đoạn trao đổi: „Über Funk geht es in Sekunden hin und her.“ hoặc cắt điểm vào `o04` sang đúng câu của Duke (*„Roger. 1201-Alarm…“*). |
| `ch07`: „Contact light.“ (ngay sau `[O-TON o07]`) | Nhẹ | Lặp nguyên cụm tiếng Anh ngay sau O-Ton đã phát chính chữ „Contact light“ (phụ đề „Kontaktlicht“), và dễ làm TTS tiếng Đức đọc gượng. | Bỏ câu „Contact light.“ (nối thẳng sang „Das Triebwerk geht aus.“) hoặc đổi thành „Kontaktlicht.“ |
| `ch07`: „Es ist 20.17 Uhr Weltzeit. In Deutschland ist es 21.17 Uhr an einem Sonntagabend.“ | Nhẹ | Dùng dấu chấm (`20.17`) dễ khiến TTS đọc thành „zwanzig Punkt siebzehn“; chuẩn Đức dùng dấu hai chấm hoặc viết chữ khi đưa qua TTS. | „Es ist 20:17 Uhr Weltzeit. In Deutschland ist es 21:17 Uhr an einem Sonntagabend.“ (hoặc viết chữ cho TTS: „zwanzig Uhr siebzehn“, „einundzwanzig Uhr siebzehn“). |
| `oton.yaml` (`o06`, dùng ở `ch07`): „Zwölf Meter, zweieinhalb runter. Wirbeln etwas Staub auf.“ | Nhẹ | Trộn hai hệ đơn vị trong cùng một câu phụ đề: *„Zwölf Meter“* (đổi từ 40 feet sang mét) nhưng *„zweieinhalb runter“* vẫn giữ số gốc 2,5 feet/giây (~0,8 m/s). | „Vierzig Fuß, zweieinhalb runter. Wirbeln etwas Staub auf.“ (hoặc đổi đồng bộ: „Zwölf Meter, knapp ein Meter pro Sekunde runter. Wirbeln etwas Staub auf.“) |
| `ch09`: „Hätte Steve abgebrochen, hätten sie vielleicht abgebrochen.“ | Nhẹ | Lặp từ *„abgebrochen“* hai lần nghe nặng, và về nghĩa Steve là người *hô* hủy chứ không trực tiếp hủy tàu. | „Hätte Steve Abbruch gerufen, hätten sie die Landung vielleicht abgebrochen.“ |
| `ch09`: „Oh, my god.“ + „Garman glaubt, er wollte danach allen sagen, dass das Go eine Teamleistung war.“ | Nhẹ | Câu cảm thán tiếng Anh dễ bị giọng Đức đọc lệch ngữ điệu; vế *„er wollte danach allen sagen…“* chưa có trong `facts.md` F36. | „…und sagt nur: ‚Oh mein Gott.‘ Denn das Go war keine Einzelentscheidung, sondern Teamarbeit.“ |
| `ch10`: „Er stirbt 2016, mit 72 Jahren. Seine handgeschriebene Liste hat er aufgehoben. Eine Kopie, wie er sagt, noch immer unter einer Plastikfolie.“ | Nhẹ | Lệch thì/logic: vừa nói Garman mất năm 2016 xong câu kế tiếp lại dùng hiện tại *„wie er sagt, noch immer…“* (như ông ấy nói, vẫn còn…), và F31 chỉ ghi ông giữ một bản sao, không nói bản sao còn dưới tấm nhựa. | „Seine handgeschriebene Liste hat er aufgehoben. Eine Kopie behielt er noch Jahrzehnte später.“ |

---

## 3. Đề xuất mục cho `core/lexicon.yaml` (phòng TTS Konrad đọc sai)

Cần kiểm tra/thêm các mục sau trước khi chạy TTS:
- **Tên riêng & địa danh tiếng Anh**: `Eagle`, `Neil Armstrong`, `Buzz Aldrin`, `Michael Collins`, `Steve Bales`, `Ottumwa`, `Iowa`, `Jack Garman`, `Gene Kranz`, `Charlie Duke`, `Richard Koos`, `Margaret Hamilton`, `Paul Fjeld`, `Lynn Dunseith`.
- **Viết tắt, số, thuật ngữ Anh**: `GUIDO` (đọc kiểu NASA *Gai-do*, tránh đánh vần từng chữ), `Capcom`, `the Trench`, `MIT` (chốt thống nhất đọc Đức *Em-I-Te* hay Anh *Em-Ei-Ti*), `Saturn V` (đọc *Saturn fünf*, tránh đọc *Saturn Fau*), `Same type`, `West Crater` (hoặc Việt hóa tiếng Đức *West-Krater*), `1202` (*zwölfhundertzwei*), `1201` (*zwölfhunderteins*), `20:17 Uhr` / `21:17 Uhr`.

---

## 4. Chấm điểm theo `docs/qc-checklist.md` (mục Kịch bản)

| Mục | Điểm đạt | Tối đa | Ghi chú |
|---|---:|---:|---|
| Dữ kiện khớp `facts.md`, không câu nào thiếu căn cứ | 10 | 20 | 5 lỗi nặng về dữ kiện/nguồn trích/nhầm chủ thể + 3 chi tiết nhỏ chưa có trong `facts.md` |
| Lời hứa của tiêu đề được trả trước mốc 75%; con số của tiêu đề có trong 60 giây đầu | 12 | 15 | Trả ở ~45% (`ch04`), số 26 sát mép 60s; trừ điểm vì câu trả lời hứa bị lỗi đại từ „Er sagt: Go.“ |
| Cấu trúc: mở giữa cảnh, thang câu hỏi, cú rẽ, không lặp chương | 18 | 20 | Rất chặt và cuốn; trừ nhẹ chỗ lặp/mâu thuẫn ở `ch03` và đầu vào `o04` ở `ch05` |
| Đạo đức: tôn trọng người chết; phê phán khi dính Quốc xã | 10 | 10 | Sạch, tôn trọng, công bằng với tổ bay |
| Tiếng Đức tự nhiên, đọc thành tiếng trôi chảy | 16 | 20 | Tự nhiên, nhịp đẹp; trừ vài câu dịch sát, lặp từ, lệch thì ở `ch10` và định dạng số/giờ cho TTS |
| Điều mới so với video tiếng Đức cùng đề | 10 | 10 | Rất giàu góc nhìn và tư liệu mới so với mặt bằng tiếng Đức |
| Lời đọc không có câu nào báo AI (từ E002) | 5 | 5 | Không có câu báo AI nào |
| **Tổng cộng** | **81** | **100** | |

*(Tham khảo thêm 6 tiêu chí kênh mẫu — áp chính thức từ E006: 1. Mở giữa cảnh & câu hỏi lớn 9/10; 2. Thang câu hỏi & cú rẽ 9/10; 3. Giọng điều tra quanh nhân chứng 8,5/10; 4. Nhân vật làm sợi chỉ cảm xúc 8/10; 5. Chạm khán giả DACH trong 3 phút đầu 8/10; 6. Không liệt kê biên niên 9/10 — nền kịch bản rất tốt, chỉ cần sửa 5 lỗi nặng dữ kiện/đại từ ở trên là đạt chuẩn cao.)*

KẾT LUẬN: KHÔNG ĐẠT; ĐIỂM: 81; LỖI NẶNG: 5
