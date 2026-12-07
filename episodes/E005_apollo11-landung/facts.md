# facts.md: E005 Apollo 11 – Landeanflug und Alarme 1202/1201
Mọi con số, ngày, lời trích trong `script.de.md` phải có dòng ở đây.
- **Giờ**: GET (Ground Elapsed Time, giờ tính từ lúc phóng) theo bản ghi ALSJ; UTC khi ghi rõ. Tây Đức năm 1969 dùng MEZ = UTC+1 (chưa có giờ mùa hè).
- Phóng: 16/07/1969 13:32:00 UTC = GET 000:00:00.

Nguồn chính:
- [ALSJ] Apollo Lunar Surface Journal, "The First Lunar Landing" (bản ghi + chú thích Eric Jones, Paul Fjeld; NASA): https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html
- [GAR] NASA JSC Oral History Project, John R. Garman, phỏng vấn 27/03/2001 (Kevin Rusnak): https://www.nasa.gov/wp-content/uploads/2025/07/garmanjr-3-27-01.pdf
- [EYL] Don Eyles, "Tales from the Lunar Module Guidance Computer" (AAS 04-064, 2004): http://www.klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm
- [NIX] Richard Nixon, Remarks at a Dinner in Los Angeles Honoring the Apollo 11 Astronauts, 13/08/1969, American Presidency Project: https://www.presidency.ucsb.edu/documents/remarks-dinner-los-angeles-honoring-the-apollo-11-astronauts
- [WB] Wikipedia "Steve Bales" (dẫn Murray & Cox 1989, Nixon 1969): https://en.wikipedia.org/wiki/Steve_Bales
- [WG] Wikipedia "Jack Garman": https://en.wikipedia.org/wiki/Jack_Garman ; NASA "Apollo Era Hero John 'Jack' Garman Dies" (2016): https://www.nasa.gov/image-feature/apollo-era-hero-john-jack-garman-dies
- [MR] Apollo 11 Mission Report (MSC-00171, 11/1969), qua [ALSJ] (fig. trang 9-24)
- [A11] NASA, Apollo 11 mission overview: https://www.nasa.gov/mission/apollo-11/
- [KOOS] NASA Oral History Project, Richard Koos (Simulation Supervisor), phỏng vấn 24/08/2023: https://www.nasa.gov/wp-content/uploads/2025/08/koosrh-8-24-23.pdf
- [MITN] MIT News, „Margaret Hamilton, computing pioneer, dies“ (10/2026): https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007

| Mã | Dữ kiện | Nguồn |
|---|---|---|
| F01 | Apollo 11 phóng ngày 16/07/1969 từ Kennedy Space Center (bệ 39A) bằng Saturn V; tổ bay Neil Armstrong (chỉ huy), Edwin „Buzz“ Aldrin (phi công tàu đổ bộ), Michael Collins (phi công khoang chỉ huy) | [A11] |
| F02 | Tàu đổ bộ tên „Eagle“, khoang chỉ huy tên „Columbia“; Collins ở lại quỹ đạo Mặt Trăng | [A11]; [ALSJ] |
| F03 | Ngày 20/07/1969: lệnh „Go for powered descent“ của CAPCOM Charlie Duke (GET 102:28:08, phải chuyển qua Collins vì mất liên lạc) | [ALSJ] 102:28:08-102:28:51 |
| F04 | Đánh lửa động cơ hạ cánh (PDI) GET 102:33:11 („Ignition“) | [ALSJ] |
| F05 | Chạm đất („Contact Light“) GET 102:45:40, tức 20/07/1969 20:17:40 UTC = 21:17 MEZ; từ đánh lửa tới chạm đất khoảng 12,5 phút | [ALSJ]; phép tính 13:32:00 + 102:45:40 |
| F06 | „Houston, Tranquility Base here. The Eagle has landed.“ – Armstrong, GET 102:45:58 | [ALSJ] |
| F07 | Duke trả lời: „Roger, Twan... Tranquility. We copy you on the ground. You got a bunch of guys about to turn blue. We're breathing again. Thanks a lot.“ (102:46:06) | [ALSJ] |
| F08 | Liên lạc với Eagle chập chờn nhiều lần trong lúc hạ cánh; Houston nhiều lần mất dữ liệu, phải nhờ Collins chuyển lời | [ALSJ] 102:18:25, 102:22:37, 102:33:41, 102:37:35 |
| F09 | Armstrong thấy các mốc trên mặt đất qua sớm: „We went by the three-minute point early. We're (going to land) long.“ (102:36:11) | [ALSJ] |
| F10 | Eagle hạ cánh dài khoảng 6,6 km so với điểm dự kiến; khoảng 0,6 km do Armstrong lái tay vượt bãi đá quanh West Crater | [ALSJ] chú thích 102:36:21 |
| F11 | Radar hạ cánh bắt sóng: Aldrin báo „Delta-H is minus 2,900“ (chênh lệch độ cao giữa radar và máy tính 2.900 ft) (102:38:11); Armstrong: „Houston, (I hope) you're looking at our Delta-H.“ – Duke: „That's affirmative.“ (102:38:21-25) | [ALSJ] |
| F12 | Báo động đầu tiên: Armstrong „Program Alarm“ (102:38:26), „It's a 1202“ (102:38:30) | [ALSJ] |
| F13 | Armstrong: „Give us a reading on the 1202 Program Alarm.“ (102:38:42) – tổ bay không biết mã này nghĩa là gì | [ALSJ]; [GAR] |
| F14 | Duke: „We're Go on that alarm.“ (102:38:53), khoảng 27 giây sau báo động đầu | [ALSJ]; phép tính |
| F15 | Aldrin: „Same alarm, and it appears to come up when we have a 16/68 up.“ (102:39:14) – báo động 1202 thứ hai | [ALSJ] |
| F16 | Duke: „Eagle, Houston. You're Go for landing.“ (102:42:08) | [ALSJ] |
| F17 | Báo động 1201: Aldrin „Program Alarm... 1201“ (102:42:19); Duke „Roger. 1201 alarm. We're Go. Same type. We're Go.“ (102:42:25) | [ALSJ] |
| F18 | Trong lúc hạ cánh máy tính quá tải tổng cộng 5 lần (bốn 1202, một 1201) | [ALSJ] chú thích 102:35:38; [EYL] |
| F19 | 1202 = Executive không còn „core set“ trống (bộ nhớ cho tác vụ); 1201 = không còn „VAC area“ trống; máy gọi BAILOUT, khởi động lại phần mềm, xóa tác vụ thừa và nạp lại tác vụ quan trọng | [EYL]; [GAR] |
| F20 | Nguyên nhân: công tắc radar hẹn gặp (rendezvous radar) ở vị trí SLEW/AUTO thay vì LGC; hai nguồn điện xoay chiều 800 Hz đồng bộ tần số nhưng không đồng pha, nên bộ chuyển đổi gửi xung đếm vô nghĩa tới 6.400 xung/giây mỗi trục | [EYL]; [ALSJ] chú thích 102:35:38 |
| F21 | Các xung này lấy khoảng 13% thời gian tính toán của máy tính | [EYL] |
| F22 | Lỗi lệch pha 800 Hz đã được phát hiện khi thử LM-3 (tàu đổ bộ của Apollo 9, bay có người tháng 3/1969) ở bãi phóng, được ghi lại nhưng không sửa. **Sửa 2026-12-07**: bản AAS 04-064 trên klabs.org (2004) ghi „LM-1“, nhưng bản Eyles tự sửa trên doneyles.com/LM/Tales.html ghi „launch site testing of LM-3“ và „the case he had seen during LM-3 systems testing“ (George Silver); lấy bản tác giả sửa. Lời đọc 17:33 „Bei Tests der allerersten Mondfähre“ và ảnh I38 (LM-1, 17:29,6-17:39,1) theo bản cũ, sai; video đã giao kho, không dựng lại (MrBeast quyết) | [EYL] bản doneyles.com |
| F23 | Máy tính hạ cánh có 2K word bộ nhớ ghi được (RAM) và 36K word bộ nhớ cố định | [EYL] |
| F24 | Garman: máy tính chạy chu kỳ 2 giây; ở đoạn cuối hạ cánh chuyển sang chu kỳ 1 giây; khi quá tải, „instead of calculating once a second, every once in a while it's calculating every second and a half“ – chậm hơn chút nhưng ổn định | [GAR] tr. 22-24 |
| F25 | Có tranh luận sau chuyến bay về việc ai sai ở công tắc radar; Fjeld cho rằng tổ bay được huấn luyện như thế do thông tin sai từ MIT, không phải lỗi của Armstrong; Paul Fjeld là người đóng góp chú thích (Journal Contributor) của Apollo Lunar Surface Journal | [ALSJ] chú thích 102:35:38 |
| F26 | Steve Bales sinh 07/10/1942 ở Ottumwa (Iowa); 26 tuổi khi Apollo 11 hạ cánh; vào NASA 12/1964; trực sứ mệnh đầu tiên (Gemini 10) năm 23 tuổi | [WB]; [NIX] („a young man, 26 years of age“) |
| F27 | Bales là sĩ quan dẫn đường (GUIDO) ở hàng đầu (Trench) phòng điều khiển MOCR; quyết định „Go“ hay hủy đối với báo động máy tính thuộc trách nhiệm của ông | [WB]; [ALSJ] 102:38:53 chú thích |
| F28 | Jack Garman sinh 11/09/1944 ở Oak Park (Illinois), 24 tuổi lúc hạ cánh; chuyên gia máy tính ở phòng hỗ trợ (back room), mất 20/09/2016 ở tuổi 72 | [WG] |
| F29 | Buổi mô phỏng ngày 05/07/1969, 11 ngày trước khi phóng (Garman năm 2001 nhớ nhầm là tháng 5 hoặc 6/1969), trong một buổi diễn tập mô phỏng có báo động máy tính, Bales hô hủy hạ cánh – không cần thiết; „it scared everybody to death“; Garman: „Those of us in the back room didn't think anything of it“; Garman nhớ đã giúp đội mô phỏng nghĩ ra lỗi („I clearly recall helping them come up with a couple of semi-fatal computer errors“) | [GAR] tr. 21; [WG]; [MON] Monash Lens 17/07/2019 https://lens.monash.edu/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible ; Smithsonian Air & Space „Troubleshooting 101“ https://www.smithsonianmag.com/air-space-magazine/troubleshooting-101-1201-actually-and-1202-too-111339271/ |
| F30 | Gene Kranz (Flight Director) sau đó: „I want you all to write down every single possible computer alarm that can possibly go wrong.“ | [GAR] tr. 21 |
| F31 | Garman viết tay danh sách mọi mã báo động và cách xử lý, đặt dưới tấm nhựa trên bàn; năm 2001 ông kể: „I still have a copy of it. It's handwritten, under a piece of plastic“ | [GAR] tr. 22; [WG] |
| F32 | Khi báo động đến, Bales hỏi „What is it?“; Garman tra danh sách và nói trên kênh thoại phòng sau: „As long as it doesn't reoccur, it's fine.“ | [GAR] tr. 24 |
| F33 | Lần báo động sau, Garman hét „Same type!“, Bales lặp lại, rồi CAPCOM lặp lại („Boom, boom, boom, going up“) | [GAR] tr. 25; [ALSJ] 102:42:25 |
| F34 | Bales sau này: „Quite frankly, Jack, who had these things memorized said, 'that's okay', before I could even remember which group it was in.“ | [WB] (dẫn Murray & Cox, Apollo: The Race to the Moon, 1989) |
| F35 | Garman: „If Steve had called an abort, they might well have aborted. It's questionable.“ | [GAR] tr. 25 |
| F36 | Phòng phía trước không nghe được kênh phòng sau; sau khi hạ cánh Lynn Dunseith nghe băng ghi kênh phòng sau và nói „Oh, my god“; Garman nghĩ Dunseith đi ra để nói đó là công của cả đội („to point out that it's a team effort“) | [GAR] tr. 25-26 |
| F37 | 102:41:35 chương trình P64 bắt đầu; Eagle dựng thẳng dần; Armstrong thấy máy tính đang đưa tàu vào vùng đá (West Crater) | [ALSJ] |
| F38 | Armstrong: „Pretty rocky area.“ (102:43:10) | [ALSJ] |
| F39 | Armstrong và Aldrin (Preliminary Science Report): „This crater was later identified as one we had informally called West Crater during our prelaunch training.“ West Crater đường kính khoảng 165 m; bãi đá quanh có tảng 2-3 m, đủ để làm hỏng tàu | [ALSJ] chú thích 102:42:32, 102:43:42 |
| F40 | Armstrong giữ tàu nghiêng ít (khoảng 6°) để bay vượt West Crater; tốc độ ngang 58 ft/s (khoảng 64 km/h) | [ALSJ] 102:43:26 và chú thích |
| F41 | Armstrong: „Okay, how's the fuel?“ – Aldrin: „Eight percent.“ (102:43:58-102:44:00) | [ALSJ] |
| F42 | Đèn báo nhiên liệu (Quantity light) sáng 102:44:31 ở 5,6% nhiên liệu, khởi đầu đếm ngược 94 giây tới mốc „Bingo“: hạ cánh trong 20 giây hoặc hủy | [ALSJ] chú thích Fjeld 102:44:45 |
| F43 | Duke: „60 seconds“ (102:45:02), „30 seconds“ (102:45:31) – thời gian còn lại tới mốc Bingo; chạm đất 9 giây sau lệnh „30 seconds“ | [ALSJ]; phép tính |
| F44 | Aldrin: „40 feet, down 2 1/2. Picking up some dust.“ (102:45:17) | [ALSJ] |
| F45 | Phân tích sau chuyến bay: còn khoảng 770 pound nhiên liệu, đủ khoảng 45 giây (gồm khoảng 20 giây cho hủy) – không phải „vài giây“ như thường kể | [ALSJ] chú thích 102:45:40; [MR] |
| F46 | Nhịp tim Armstrong lúc chạm đất 150 nhịp/phút, cao nhất trong các chỉ huy Apollo | [ALSJ] chú thích |
| F47 | Garman: ngay sau báo động, „for us, it was over“ – phòng điều khiển chỉ còn xem; ông nhớ câu bụi của Aldrin: „My god, this is the real thing.“; về câu „dust“: „we'd never heard that before“ trong hàng trăm buổi mô phỏng | [GAR] tr. 25 |
| F48 | 13/08/1969 (bữa tiệc ở Los Angeles), Bales thay mặt cả đội điều khiển nhận Group Achievement Award; Nixon: „when the computers seemed to be confused and when he could have said 'Stop,' or when he could have said 'Wait,' said 'Go.'“; các phi hành gia nhận Huân chương Tự do | [NIX]; [WB] |
| F49 | Garman sau này: các nhân viên máy tính tưởng báo động „can't happen“; không ai biết nguyên nhân cho tới khoảng một ngày sau | [GAR] tr. 24 |
| F50 | Nguyên nhân được tìm ra ở MIT Instrumentation Lab, phòng thí nghiệm thiết kế máy tính; Garman: „the hardware guys figured out the problem up at the Instrumentation Lab“ | [GAR] tr. 26; [EYL] |
| F51 | 20/07/1969 là Chủ nhật; ở Tây Đức lúc chạm đất là khoảng 21:17 tối (MEZ) | phép tính từ F05; lịch |
| F52 | Lúc báo động 1201: Armstrong „3000 at 70“ (3.000 ft ≈ 900 m, hạ 70 ft/s) 102:42:13; „2000 at 50“ (≈ 600 m) 102:42:24 | [ALSJ] |
| F53 | 2.900 ft ≈ 880 m; 58 ft/s ≈ 64 km/h; 770 pound ≈ 350 kg | quy đổi |
| F54 | Kranz là Flight Director ca hạ cánh; Duke là CAPCOM (người duy nhất nói chuyện với tổ bay) | [ALSJ]; [GAR] |
| F55 | Garman mô tả chu kỳ 2 giây: như đi trên phố mà cứ 2 giây mới mở mắt nhìn một lần | [GAR] tr. 22 |
| F56 | Nixon nói Bales nhận giải „for the whole 400,000“ người đã góp phần vào chương trình | [NIX] |
| F57 | 2K word × 16 bit (15 bit + chẵn lẻ) ≈ 4 KB; ảnh điện thoại thường 3-5 MB ≈ gấp khoảng 1.000 lần | [EYL] F23; quy đổi |
| F58 | Apollo 11 vào quỹ đạo Mặt Trăng ngày 19/07/1969 | [A11] |
| F59 | Cha Bales là lao công trường học, mẹ là thợ làm đẹp; sau này Bales làm Phó giám đốc Điều hành (Deputy Director of Operations) ở JSC | [WB] |
| F60 | Garman về sau là lãnh đạo cấp cao của NASA („former senior NASA executive“) | [WG] |
| F61 | „Contact Light“: đèn báo khi que dò dưới chân đáp chạm mặt Trăng; Armstrong tắt động cơ ngay sau (102:45:43) | [ALSJ] |
| F62 | Buổi mô phỏng hô hủy là buổi mô phỏng hạ cánh CUỐI CÙNG trước Apollo 11; người phụ trách mô phỏng (SimSup) Richard Koos; báo động „1202, or 1201“; Bales hô hủy; Kranz rất không vui; Koos hỏi người cài lỗi: „Are you sure this is not going to cause an abort?“ – người đó khăng khăng |  [KOOS] tr. 11-12 (Garman [GAR] nhớ tháng 5 hoặc 6) |
| F63 | Koos ở buổi rút kinh nghiệm: „You had two cues, and you didn't use them.“ – máy tính dự phòng AGS và máy chính khớp nhau, bình thường; báo động chương trình là dấu hiệu duy nhất | [KOOS] tr. 12 |
| F64 | Không còn thời gian mô phỏng lại; Bales, Garman và người của MIT soạn luật nhiệm vụ cho các báo động trước ngày bay | [KOOS] tr. 12 |
| F65 | Koos: có người „mistakenly“ cho rằng buổi mô phỏng đã cứu cuộc hạ cánh; Armstrong vẫn tiếp tục hạ vì Eagle bay tốt; mô phỏng giúp đội hiểu rõ báo động, tránh nhầm lẫn giữa tổ bay và mặt đất | [KOOS] tr. 13-14 |
| F66 | Mã 500: Aldrin báo „we got a 500 alarm early in the program“ (102:26:55), rồi „That wasn't an alarm; that was a code.“; mã nhóm 500 dành cho chức năng liên quan radar | [ALSJ] 102:26:55-102:27:09 |
| F67 | Margaret Hamilton lãnh đạo nhóm kỹ thuật phần mềm ở MIT Instrumentation Lab; phần mềm ưu tiên, tắt tác vụ không cần để giữ tác vụ quan trọng; mất 30/09/2026, 90 tuổi | [MITN] |
| F68 | „Stay for T1“ (102:47:06-12): Houston quyết rằng không cần cất cánh ngay; tổ bay vẫn chuẩn bị cất cánh phòng khi cần trong lúc Houston xem kỹ hệ thống | [ALSJ] |
| F69 | Sau khi xả áp, nhiên liệu kẹt trong ống bị đóng băng, chặn đường tới động cơ còn nóng; áp suất trong ống tăng gần một giờ, mặt đất lo lắng; cuối cùng tự thông | [ALSJ] chú thích Fjeld 102:47 |
| F70 | Armstrong (sau chuyến bay): „My guess is that the outer northeast slope of West Crater is where it was taking us.“ | [ALSJ] chú thích 102:42:32 |
| F71 | Armstrong: „Gonna be right over that crater“ (102:44:25) – hố nhỏ khoảng 60 m phía đông chỗ đáp, gọi là Little West Crater; Aldrin: „Ease her down“ (102:43:52) | [ALSJ] |
| F72 | Ban đầu Eagle bay úp (cửa sổ nhìn xuống mặt Trăng), tổ bay theo dõi mốc địa hình (landmark tracking); 102:36:46 Armstrong „Rolling over“ – lật ngửa, khoảng 3,5 phút sau đánh lửa; 102:38:04 radar hạ cánh bắt sóng; 102:38:20 Aldrin „Got the Earth straight out our front window.“ | [ALSJ] |
| F73 | Giảm lực đẩy theo kế hoạch ở 6 phút 25 giây sau đánh lửa (Duke „6 plus 25, throttle down“ 102:39:01); Aldrin 102:39:38 „You can feel it in here when it throttles down. Better than the (stationary) simulator.“ | [ALSJ] |
| F74 | Báo động đầu 102:38:26 GET = 20/07/1969 20:10:26 UTC = 21:10 MEZ (Tây Đức, không giờ mùa hè) → „kurz nach neun Uhr abends“ | phép tính từ F01 (phóng 13:32:00 UTC) và F12 |
| F75 | Sau P64, Armstrong chuyển sang điều khiển bán tự động (P66): ông lái hướng và tư thế, máy tính giữ ga theo tốc độ hạ ông đặt | [ALSJ] chú thích 102:43:22 („Neil takes over manual control, going into P66“, theo Mission Report Table 5-I) và chú thích Fjeld về Att Hold |
| F76 | Trong pha cuối, Aldrin liên tục đọc độ cao, tốc độ hạ và tốc độ tiến cho Armstrong (vd „600 feet, down at 19“, „4 forward“) – ông nhìn đồng hồ, Armstrong nhìn ra ngoài | [ALSJ] 102:43:07-102:45:32 |

## Thực thể
- Apollo 11 | sự việc
- Eagle | vật
- Columbia | vật
- Saturn V | vật
- Neil Armstrong | người
- Buzz Aldrin | người
- Michael Collins | người
- Steve Bales | người
- Jack Garman | người
- Gene Kranz | người
- Charlie Duke | người
- Richard Nixon | người
- Houston | nơi
- Mission Control | nơi
- West Crater | nơi
- Meer der Ruhe | nơi
- Tranquility Base | nơi
- Ottumwa | nơi
- Iowa | nơi
- MIT | nơi
- Los Angeles | nơi
- Kennedy Space Center | nơi
