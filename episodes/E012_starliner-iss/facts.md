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
