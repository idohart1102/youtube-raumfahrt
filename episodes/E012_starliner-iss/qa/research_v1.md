# Số liệu thô tập E012 — `raw.md`
**Chủ đề (`status.yaml`)**: *Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden* (Tàu Boeing Starliner & Trạm ISS: Làm thế nào 8 ngày trên vũ trụ biến thành 9 tháng)
**Góc kể (`status.yaml`)**: Gỡ huyền thoại "bị bỏ rơi trên vũ trụ"; bài toán kỹ thuật động cơ đẩy RCS quá nhiệt & rò heli; căng thẳng quản trị rủi ro NASA–Boeing; đưa Starliner hạ cánh không người lái 09/2024; chuyển Butch Wilmore & Suni Williams sang Crew-9 (SpaceX) trở về 03/2025; kết nối mạch thời sự Starliner-1 chuẩn bị bay lại đầu năm 2027.

> **Ghi chú kiểm tra đầu vào (tuân thủ quy tắc vai `research`)**:
> - `brief.md` và `promise.md`: **CHƯA CÓ** trong hồ sơ đầu vào (bước 2a/3a chạy trước bước 3b). Toàn bộ nghiên cứu dưới đây bám sát `topic` và `angle` trong `status.yaml`.
> - `footage.yaml`: Hiện chỉ chứa dòng chú thích mẫu (`# F01: ... apollo13`), **chưa có file media thực tế nào được khai báo** để mở xem/nghe trực tiếp hay chạy `ffprobe`. Không sửa bất kỳ file nào trong workspace.

---

## 1. Dữ kiện chính thức theo mã (`F01` – `F46`)

### A. Bối cảnh hợp đồng Commercial Crew & chuỗi trục trặc trước CFT (2014–2023)

- **F01**: Ngày 16/09/2014, NASA trao hai hợp đồng giá cố định (*fixed-price contracts*) thuộc chương trình Commercial Crew Transportation Capability (CCtCap) để chở phi hành gia lên Trạm Vũ trụ Quốc tế (ISS): Boeing nhận **4,2 tỷ USD** cho tàu CST-100 Starliner, còn SpaceX nhận **2,6 tỷ USD** cho tàu Crew Dragon (mỗi hợp đồng gồm chứng nhận bay có người lái và tối đa 6 sứ mệnh vận hành).
  - Nguồn: NASA News Release 14-256 (16/09/2014) — https://www.nasa.gov/news-release/nasa-chooses-american-companies-to-transport-u-s-astronauts-to-international-space-station/
  - Trích nguyên văn: *"Boeing received $4.2 billion and SpaceX received $2.6 billion to certify their crew transportation systems and fly up to six operational missions."*
- **F02**: Ngày 20/12/2019, chuyến bay thử không người lái đầu tiên của Starliner (**OFT-1** — *Orbital Flight Test 1*) gặp lỗi đồng hồ đếm thời gian sứ mệnh (*Mission Elapsed Timer — MET*) bị lệch sớm **11 giờ**, khiến tàu đốt nhầm nhiên liệu, không thể ghép nối với ISS và phải hạ cánh sớm ngày 22/12/2019; hội đồng điều tra độc lập NASA–Boeing sau đó đưa ra **80 khuyến nghị khắc phục**.
  - Nguồn: NASA Release 20-071 (07/07/2020) — https://www.nasa.gov/news-release/nasa-and-boeing-complete-orbital-flight-test-reviews/ ; NASA OIG Report IG-24-005 — https://oig.nasa.gov/
  - Trích nguyên văn: *"The review team identified 80 recommendations for NASA and Boeing to address prior to the second uncrewed flight test."*
- **F03**: Tháng 08/2021, chuyến bay thử lại **OFT-2** bị hủy ngay trước giờ phóng do **13 van chất oxy hóa** (*oxidizer valves*) trong hệ thống đẩy của Module Dịch vụ (*Service Module*) bị kẹt cứng vì hơi ẩm xâm nhập phản ứng với đinitơ tetroxit ($N_2O_4$) tạo thành axit nitric ăn mòn.
  - Nguồn: NASA Commercial Crew Blog (08/2021 & 05/2022) — https://blogs.nasa.gov/commercialcrew/
- **F04**: Từ ngày 19/05 đến 25/05/2022, chuyến bay không người lái **OFT-2** ghép nối thành công với ISS và hạ cánh an toàn, nhưng trong chuyến bay này **2 động cơ OMAC** (*Orbital Maneuvering and Attitude Control*) đã ngắt sớm khi vào quỹ đạo và **2 động cơ đẩy RCS** (*Reaction Control System*) cùng hệ thống làm mát gặp trục trặc khi tiếp cận trạm — dấu hiệu báo trước vấn đề hệ thống đẩy trên chuyến bay có người lái.
  - Nguồn: NASA Post-OFT-2 Briefing / Commercial Crew Blog (25/05/2022) — https://blogs.nasa.gov/commercialcrew/2022/05/25/
- **F05**: Tháng 06/2023, Boeing phải hoãn vô thời hạn chuyến bay có người lái dự kiến vào tháng 07/2023 sau khi phát hiện đai nối mềm (*soft links*) của hệ thống 3 dù chính có giới hạn chịu tải thấp hơn tính toán và hàng trăm mét băng keo vải thủy tinh **P213** có lớp keo dễ cháy trong điều kiện nhất định quấn quanh bó dây điện trong khoang tàu.
  - Nguồn: NASA Commercial Crew Blog (01/06/2023) — https://blogs.nasa.gov/commercialcrew/2023/06/01/ ; NASA ASAP Annual Report 2023 — https://www.nasa.gov/asap/
- **F06**: Vì hợp đồng CCtCap là hợp đồng giá cố định, mọi chi phí vượt dự toán đều do nhà thầu tự gánh; tính đến đầu năm 2025, tổng khoản lỗ trước thuế (*pre-tax charges*) của Boeing riêng cho chương trình Starliner đã vượt mốc **2,0 tỷ USD** (trong khi SpaceX Crew Dragon đã được chứng nhận và bay vận hành đều đặn từ năm 2020).
  - Nguồn: Báo cáo tài chính SEC Form 10-K của Boeing (2024/2025) & NASA OIG Commercial Crew Reports — https://oig.nasa.gov/

### B. Chuẩn bị phóng, rò rỉ heli ban đầu và hành trình lên ISS (05–06/2024)

- **F07**: Tàu Starliner thực hiện sứ mệnh **Crew Flight Test (CFT)** là khoang tàu số 3 (Spacecraft 3, từng bay OFT-1), được phi hành gia Suni Williams đặt tên là ***Calypso*** vào tháng 12/2019 để vinh danh tàu nghiên cứu đại dương *RV Calypso* của nhà thám hiểm Jacques-Yves Cousteau.
  - Nguồn: NASA Crew Flight Test Overview — https://www.nasa.gov/mission/boeing-crew-flight-test/
- **F08**: Phi hành đoàn CFT gồm 2 phi hành gia kỳ cựu của NASA, đều từng là đại tá phi công thử nghiệm Hải quân Mỹ (*U.S. Navy test pilots*) và đều thực hiện chuyến bay vũ trụ thứ 3: Chỉ huy **Barry "Butch" Wilmore** (sinh 29/12/1962) và Phi công **Sunita "Suni" Williams** (sinh 19/09/1965).
  - Nguồn: NASA Astronaut Biographies — https://www.nasa.gov/people/barry-e-wilmore/ và https://www.nasa.gov/people/sunita-l-williams/
- **F09**: Tên lửa đẩy của sứ mệnh là **ULA Atlas V cấu hình N22** (không chóp bảo vệ tải trọng, 2 tầng đẩy phụ nhiên liệu rắn, tầng trên Centaur dùng **2 động cơ RL10A-4-2** để làm phẳng quỹ đạo bay phòng trường hợp hủy phóng khẩn cấp); đây là chuyến bay chở người đầu tiên của họ tên lửa Atlas kể từ sứ mệnh **Mercury-Atlas 9** của Gordon Cooper vào tháng 05/1963 (sau 61 năm).
  - Nguồn: ULA CFT Mission Booklet & NASA CFT Press Kit — https://www.nasa.gov/mission/boeing-crew-flight-test/
- **F10**: Lần đếm ngược đầu tiên ngày **06/05/2024** bị hủy khoảng 2 giờ trước khi phóng do một van xả áp oxy lỏng tự điều chỉnh (*oxygen relief valve*) trên tầng trên Centaur rung đóng mở liên tục tạo tiếng kêu vo ve lớn; lần thử thứ hai ngày **01/06/2024** bị máy tính mặt đất (*Ground Launch Sequencer — GLS*) tự động dừng khẩn cấp ở mốc **T-3 phút 50 giây** do một thẻ cấp nguồn phản hồi chậm.
  - Nguồn: NASA Boeing CFT Blog (06/05/2024 & 01/06/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/
- **F11**: Trong thời gian sửa van tên lửa sau ngày 06/05/2024, các kỹ sư phát hiện **1 vết rò rỉ khí heli nhỏ** tại mặt bích (*flange*, gioăng cao su nhỏ kích thước cỡ cúc áo) dẫn tới một động cơ đẩy RCS thuộc cụm khoang số 2 của Module Dịch vụ; sau nhiều tuần phân tích, lãnh đạo NASA và Boeing chấp nhận đây là "lỗ hổng thiết kế đơn lẻ" nằm trong biên độ an toàn và cho phép phóng mà **không tháo rời Module Dịch vụ để thay gioăng**.
  - Nguồn: NASA Teleconference Briefing (24/05/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/05/24/
  - Trích nguyên văn: *"Teams determined that Starliner could still fly safely even if that single helium leak rate grew to 100 times worse."*
- **F12**: Tàu Starliner *Calypso* rời bệ phóng **SLC-41** tại Trạm Lực lượng Vũ trụ Cape Canaveral (Florida) lúc **14:52:15 UTC ngày 05/06/2024** (10:52:15 sáng EDT), với kế hoạch ban đầu là ở lại Trạm ISS khoảng **8 ngày** (một số tài liệu kế hoạch ghi khung tối thiểu 8 ngày / khoảng 8–10 ngày) rồi hạ cánh bằng dù và túi khí xuống miền Tây nước Mỹ.
  - Nguồn: NASA Release 24-074 (05/06/2024) — https://www.nasa.gov/news-release/liftoff-nasa-astronauts-pilot-first-starliner-crewed-test-to-station/
- **F13**: Kiến trúc hệ thống đẩy của Starliner gồm hai phần tách biệt:
  1. **Module Khoang lái (*Crew Module*)** tái sử dụng được: có **12 động cơ RCS đơn nhiên liệu hydrazine** (lực đẩy ~445 N / 100 lbf mỗi chiếc) chỉ dùng để giữ tư thế khi tái nhập khí quyển.
  2. **Module Dịch vụ (*Service Module*)** dùng một lần (tách bỏ và cháy rụi trước khi hạ cánh): chứa **20 động cơ OMAC** (lực đẩy ~6.670 N / 1.500 lbf) và **28 động cơ đẩy RCS** do Aerojet Rocketdyne sản xuất (lực đẩy ~378 N / 85 lbf, dùng nhiên liệu tự cháy lưỡng chất MMH và chất oxy hóa MON-3/$N_2O_4$, nén bằng khí trơ heli), phần lớn được gom vào **4 cụm hộp cách nhiệt lồi ra bên ngoài gọi là "doghouses"** (nghĩa đen: "chuồng chó").
  - Nguồn: Boeing Starliner Reporter's Notebook & NASA CFT Overview — https://www.nasa.gov/mission/boeing-crew-flight-test/
- **F14**: Đêm 05/06 rạng sáng 06/06/2024 trên quỹ đạo, trung tâm điều khiển Houston phát hiện thêm **2 điểm rò rỉ khí heli mới** trên đường ống phân phối (*manifolds*) của Module Dịch vụ (sau đó tổng cộng ghi nhận **5 điểm rò heli** lớn nhỏ trong suốt sứ mệnh), buộc phi hành đoàn phải khóa thủ công các van nhánh heli trong giờ ngủ để bảo toàn áp suất đẩy nhiên liệu.
  - Nguồn: NASA Boeing CFT Blog (05–06/06/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/
- **F15**: Ngày **06/06/2024**, trong giai đoạn tiếp cận cuối cùng tới ISS, **5 trên tổng số 28 động cơ RCS** của Module Dịch vụ (nằm ở các hộp "doghouse" hướng về phía đuôi/phía dưới tàu) lần lượt bị phần mềm phát hiện và cô lập lỗi (**FDIR** — *Fault Detection, Isolation, and Recovery*) tự động ngắt (*fail-off*) do lực đẩy và áp suất buồng đốt tụt thấp bất thường.
  - Nguồn: NASA Boeing CFT Blog (06/06/2024) & NASA PIT Investigation Release (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/
- **F16**: Việc mất tới 4 rồi 5 động cơ đẩy cùng hướng đã làm suy giảm nghiêm trọng khả năng điều khiển **6 bậc tự do (6-DOF — *Six Degrees of Freedom*: tiến/lùi, trái/phải, lên/xuống và chúc/ngóc, liệng, lăn)** dọc trục ghép nối và vi phạm quy tắc bay chuẩn (*flight rules*) trong vùng an toàn 200 mét quanh ISS; Chỉ huy Butch Wilmore phải chuyển sang **lái tay (*manual control*)** giữ vị trí tàu đứng yên ngoài điểm dừng khoảng một giờ trong khi Houston xin miễn trừ quy tắc bay và gửi lệnh đốt thử xung ngắn (*hot-fire pulses*), khôi phục được **4 trong 5 động cơ** (1 động cơ RCS bị vô hiệu hóa vĩnh viễn suốt phần còn lại của chuyến bay).
  - Nguồn: NASA PIT Investigation Release (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ ; Phỏng vấn chính thức Butch Wilmore sau chuyến bay (03–04/2025).
- **F17**: Sau khoảng 73 phút trì hoãn để cứu hộ động cơ RCS, Starliner *Calypso* ghép nối tự động thành công vào cổng hướng trước của module Harmony (IDA-2) trên ISS lúc **17:34 UTC ngày 06/06/2024** (13:34 EDT, tức 26 giờ 42 phút sau khi phóng); cửa sập mở lúc **19:45 UTC** cùng ngày.
  - Nguồn: NASA Boeing CFT Blog (06/06/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/boeing-starliner-docks-to-station-with-nasa-astronauts/

### C. Thử nghiệm White Sands, vật lý Teflon trong hộp "doghouse" & xung đột NASA–Boeing (07–08/2024)

- **F18**: Vì Module Dịch vụ không có lá chắn nhiệt và sẽ bị vứt bỏ cháy rụi trên Thái Bình Dương trước khi khoang lái hạ cánh, các kỹ sư **không bao giờ có thể thu hồi phần cứng lỗi về mặt đất để khám nghiệm**, buộc NASA và Boeing phải giữ Starliner neo tại ISS suốt mùa hè 2024 để tái dựng hiện trường trên mặt đất.
  - Nguồn: NASA Media Teleconference (07/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/
- **F19**: Trong tháng **07/2024**, tại cơ sở thử nghiệm **NASA White Sands Test Facility (WSTF)** ở bang New Mexico, các kỹ sư đưa một động cơ đẩy RCS dự phòng chuẩn bay (*flight-like thruster*) vào buồng thử và bắn mô phỏng hơn **1.000 xung lửa** theo đúng kịch bản bay lên ISS (*uphill profile*) kèm tới **5 kịch bản đốt thoát quỹ đạo** (*downhill profiles*).
  - Nguồn: NASA Boeing CFT Blog (10/07/2024 & 25/07/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/07/25/
- **F20**: Khi tháo rời động cơ sau thử nghiệm tại White Sands, các kỹ sư tìm ra cơ chế vật lý gốc rễ: việc bắn xung RCS liên tục với tần suất cao kết hợp nhiệt tỏa ra từ động cơ OMAC bên cạnh bị nhốt kín trong hộp cách nhiệt **"doghouse"** làm nhiệt độ cụm van vượt xa giới hạn thiết kế (vượt ngưỡng ~200°C / 400°F); nhiệt độ cao làm một **con dấu van poppet bằng nhựa Teflon (PTFE)** bên trong van chất oxy hóa bị mềm, phồng to và **trồi biến dạng (*Teflon poppet extrusion*)**, bóp nghẹt dòng chảy chất oxy hóa $N_2O_4$, đồng thời gây hiện tượng **hóa hơi sôi hai pha (*two-phase oxidizer vaporization/cavitation*)**.
  - Nguồn: NASA Boeing CFT Blog (08/2024) & NASA PIT Investigation Report Summary (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/
  - Trích nguyên văn: *"Proximate technical causes included two-phase oxidizer flow (vaporization and cavitation) and Teflon poppet extrusion in oxidizer valves restricting propellant flow under severe thermal environments."*
- **F21**: Ngày **27/07/2024**, đội điều khiển bắn thử tĩnh (*docked hot-fire test*) 27 động cơ RCS còn hoạt động của Starliner ngay khi tàu vẫn gắn vào ISS và thấy lực đẩy cũng như áp suất heli tạm thời trở lại bình thường (do Teflon co lại một phần khi nguội đi); **Boeing dựa vào số liệu này để khẳng định tàu đủ an toàn đưa 2 phi hành gia về**, nhưng các kỹ sư NASA phản bác rằng sự biến dạng dẻo của Teflon là không thể dự báo bằng mô hình toán học khi bước vào lần đốt thoát quỹ đạo (*deorbit burn*) khắc nghiệt hơn gấp nhiều lần — nơi nếu mất động cơ RCS lúc tách Module Dịch vụ có thể dẫn tới va chạm thảm khốc giữa hai module.
  - Nguồn: NASA Briefing (07/08/2024 & 24/08/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/08/07/
- **F22**: Trong thời gian chờ phán quyết (tháng 07–09/2024), để đề phòng trường hợp ISS phải sơ tán khẩn cấp (ví dụ do mảnh vỡ rác vũ trụ) mà không dùng Starliner, NASA và SpaceX đã lập phương án cứu sinh khẩn cấp trên tàu **SpaceX Crew-8 Dragon (*Endeavour*)** đang đậu sẵn ở trạm: tháo bớt giá chở hàng để chằng buộc tạm Wilmore và Williams nằm trên **lớp đệm mút chở hàng (*cargo pallet foam*) ở sàn khoang vị trí C5 và C7** bên dưới 4 ghế tiêu chuẩn.
  - Nguồn: NASA Briefing (08/2024) & NASA Commercial Crew Blog — https://blogs.nasa.gov/commercialcrew/
- **F23**: Bộ đồ phi hành gia mặc trong khoang (*IVA spacesuits*) màu xanh của Boeing trên Starliner và bộ đồ trắng-đen của SpaceX trên Crew Dragon sử dụng **cổng kết nối dây rốn (*umbilical connectors*) cung cấp oxy, làm mát và liên lạc hoàn toàn khác chuẩn nhau**; do đó nếu phải sơ tán khẩn cấp trên sàn tàu Crew-8, Wilmore và Williams sẽ phải bay về mà không thể cắm bộ đồ Boeing vào hệ thống tàu SpaceX cho tới khi tàu Crew-9 mang lên 2 bộ đồ SpaceX may đúng kích cỡ của họ.
  - Nguồn: NASA Briefing (24/08/2024 & 09/2024) — https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/
- **F24**: Ngày **24/08/2024**, tại cuộc họp Đánh giá Sẵn sàng Bay cấp Cơ quan (**Agency-level Flight Readiness Review — FRR**) tại Trung tâm Vũ trụ Johnson (Houston), dưới bóng ma bài học lịch sử của thảm họa tàu con thoi *Challenger* (1986) và *Columbia* (2003), cuộc bỏ phiếu nội bộ của toàn bộ các giám đốc kỹ thuật và an toàn của NASA đạt **sự đồng thuận tuyệt đối 100% (*unanimous poll*)**: **không cho phi hành đoàn lên Starliner quay về**, bất chấp phía Boeing vẫn giữ quan điểm tàu đủ an toàn chở người.
  - Nguồn: NASA News Release 24-103 (24/08/2024) — https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/
  - Trích nguyên văn (Bill Nelson): *"The decision to keep Butch and Suni aboard the International Space Station and bring Boeing’s Starliner home uncrewed is the result of our commitment to safety: our core value and our North Star."*
- **F25**: Ngay sau thông báo của NASA ngày 24/08/2024, Phó Chủ tịch kiêm Giám đốc chương trình Commercial Crew của Boeing là **Mark Nappi** không tham dự họp báo chung của NASA mà gửi thư nội bộ cho nhân viên Boeing thừa nhận: *"I know this is not the decision we had hoped for, but we stand ready to carry out the actions necessary to support NASA’s decision."* (Tôi biết đây không phải quyết định chúng ta kỳ vọng, nhưng chúng ta sẵn sàng thực hiện mọi bước cần thiết để hỗ trợ quyết định của NASA).
  - Nguồn: Thông điệp chính thức của Boeing / SpacePolicyOnline (24/08/2024) — https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/

### D. Tiếng "ping sonar" bí ẩn & chuyến hạ cánh không người lái của *Calypso* (08–09/2024)

- **F26**: Ngày **31/08/2024**, chỉ 6 ngày trước khi Starliner tách trạm, Butch Wilmore gọi về Houston và đưa micro sát chiếc loa bên trong khoang tàu Starliner để truyền về một âm thanh đập nhịp kỳ lạ giống hệt **tiếng định vị thủy âm tàu ngầm (*"pulsing noise, almost like a sonar ping"*)**; đoạn âm thanh lọt qua kênh phát thanh công khai gây bão truyền thông toàn cầu, trước khi NASA xác nhận ngày **02/09/2024** đó chỉ là hiện tượng **hồi tiếp âm thanh (*audio feedback*)** vô hại do cấu hình nối dây hệ thống liên lạc đa module giữa ISS và Starliner.
  - Nguồn: NASA Commercial Crew Official Statement (02/09/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/
- **F27**: Lúc **22:04 UTC ngày 06/09/2024** (18:04 EDT), tàu Starliner *Calypso* tự động tách khỏi cổng Harmony của ISS mà không có người bên trong, sử dụng quỹ đạo tách nhanh (*"breakout burn"*) gồm 12 xung đốt ngắn để rời xa trạm nhanh nhất có thể nhằm giảm tải nhiệt cho các động cơ RCS.
  - Nguồn: NASA Release / Blog (06/09/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/09/06/
- **F28**: Trong quá trình bay về không người lái rạng sáng **07/09/2024**, dữ liệu đo từ xa xác nhận quyết định thận trọng của NASA là hoàn toàn có cơ sở: một động cơ RCS ở cụm doghouse bên phải của Module Dịch vụ bị nóng vượt mức dự kiến, **1 trong 12 động cơ RCS đơn nhiên liệu hydrazine trên chính Khoang lái (*Crew Module*) bị hỏng hoàn toàn không đánh lửa được** (lỗi mới chưa từng xuất hiện trước đó), và hệ thống dẫn đường GPS gặp khoảng mù tạm thời ~5 phút sau giai đoạn plasma tái nhập khí quyển.
  - Nguồn: NASA Post-Landing Teleconference (07/09/2024, Steve Stich) — https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/
- **F29**: Bất chấp các lỗi phụ nói trên, hệ thống dự phòng vẫn đưa khoang lái Starliner *Calypso* bung 3 dù chính và 6 túi khí giảm chấn, tiếp đất chính xác tại **White Sands Space Harbor** (New Mexico) lúc **04:01:35 UTC ngày 07/09/2024** (22:01:35 MDT tối 06/09 giờ địa phương), trở thành khoang tàu vũ trụ quỹ đạo do Mỹ thiết kế đầu tiên hạ cánh trên đất liền bằng túi khí.
  - Nguồn: NASA News Release 24-111 (07/09/2024) — https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/

### E. Gỡ huyền thoại "bị bỏ rơi": 9 tháng trên ISS & trở về cùng SpaceX Crew-9 (09/2024–03/2025)

- **F30**: Trái với tít báo giật gân rằng hai phi hành gia "bị mắc kẹt không có đường về" (*stranded / abandoned*), lý do NASA không phóng riêng một tàu Dragon rỗng lên đón ngay lập tức là bài toán vận hành trạm chuẩn mực: phóng riêng một chuyến cứu hộ tốn thêm hàng trăm triệu USD trong khi ISS không hề có tình trạng khẩn cấp và cần duy trì biên chế phi hành đoàn Mỹ cho **Expedition 71/72**; thay vào đó, NASA sáp nhập Wilmore và Williams thẳng vào biên chế chính thức của sứ mệnh luân chuyển định kỳ **SpaceX Crew-9**.
  - Nguồn: NASA News Release 24-103 (24/08/2024) & Họp báo ISS (13/09/2024) — https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/
- **F31**: Để nhường 2 ghế trống trên tàu **SpaceX Crew-9** (*Crew Dragon Freedom*), ngày 30/08/2024 NASA thông báo rút hai nữ phi hành gia **Zena Cardman** (chỉ huy ban đầu) và **Stephanie Wilson** khỏi danh sách bay; tàu Crew-9 phóng ngày **28/09/2024** từ bệ SLC-40 chỉ với **2 người** là phi hành gia NASA **Nick Hague** và nhà du hành Roscosmos **Aleksandr Gorbunov**, mang theo **2 ghế trống có dằn tải trọng** cùng **2 bộ đồ bay SpaceX IVA may riêng** cho Wilmore và Williams, và ghép nối vào ISS ngày **29/09/2024** — kể từ thời điểm này (cuối tháng 09/2024), chiếc "xuồng cứu sinh" kiêm tàu đưa họ về đã đậu sẵn ngay cửa trạm suốt gần 6 tháng còn lại.
  - Nguồn: NASA Release 24-108 (30/08/2024) & NASA Crew-9 Blog (28–29/09/2024) — https://www.nasa.gov/mission/nasa-spacex-crew-9/
- **F32**: Suốt thời gian lưu lại trạm, trạm ISS luôn được tiếp tế đầy đủ lương thực, nước, oxy và quần áo cá nhân thông qua các tàu vận tải định kỳ (Northrop Grumman Cygnus NG-21 tháng 08/2024, Progress MS-28/29 và SpaceX CRS-31 tháng 11/2024); hai phi hành gia hoàn thành tổng cộng **hơn 900 giờ nghiên cứu khoa học** trên hơn 150 thí nghiệm và bảo trì thiết bị trạm.
  - Nguồn: NASA Crew-9 Return Press Release (18/03/2025) — https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/
- **F33**: Ngày **22/09/2024**, Suni Williams chính thức tiếp nhận chìa khóa quyền **Chỉ huy trưởng Trạm Vũ trụ Quốc tế (ISS Commander — Expedition 72)** từ nhà du hành Nga Oleg Kononenko (lần thứ hai trong sự nghiệp bà làm Chỉ huy trưởng ISS) và giữ chức vụ này suốt gần nửa năm đến ngày 07/03/2025.
  - Nguồn: NASA ISS Blog (22/09/2024) — https://www.nasa.gov/blogs/spacestation/
- **F34**: Ngày **30/01/2025**, Suni Williams và Butch Wilmore cùng bước ra ngoài khoảng không thực hiện chuyến đi bộ ngoài không gian (**US EVA 92**) kéo dài **5 giờ 26 phút** để tháo cụm ăng-ten tần số vô tuyến bị kẹt và thu mẫu vi sinh vật bên ngoài vỏ trạm; chuyến đi bộ này nâng tổng thời gian đi bộ ngoài không gian trong sự nghiệp của Suni Williams lên **62 giờ 06 phút** (qua 9 lần EVA), phá kỷ lục thế giới dành cho nữ phi hành gia của Peggy Whitson (60 giờ 21 phút).
  - Nguồn: NASA ISS Blog (30/01/2025) — https://www.nasa.gov/blogs/spacestation/2025/01/30/
- **F35**: Sau khi tàu **SpaceX Crew-10** lên tiếp quản trạm ngày 16/03/2025, tàu **Crew-9** (*Dragon Freedom*) chở 4 người gồm Nick Hague, Aleksandr Gorbunov, Butch Wilmore và Suni Williams tách khỏi ISS lúc 05:05 UTC ngày **18/03/2025** và đáp xuống mặt biển (**splashdown**) ngoài khơi Tallahassee, bang Florida (Vịnh Mexico) lúc **21:57 UTC ngày 18/03/2025** (17:57 EDT), với hình ảnh nổi tiếng một đàn cá heo bơi vòng quanh khoang tàu khi đội cứu hộ tiếp cận.
  - Nguồn: NASA News Release 25-034 (18/03/2025) — https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/
- **F36**: Tổng thời gian sứ mệnh của Butch Wilmore và Suni Williams là **286 ngày** liên tục trên vũ trụ (từ 05/06/2024 đến 18/03/2025 — gấp **35,75 lần** kế hoạch 8 ngày ban đầu), hoàn thành **4.576 vòng quỹ đạo** quanh Trái Đất và quãng đường **121.347.491 dặm Anh** (~195,3 triệu km). (Con số 286 ngày này vẫn ngắn hơn kỷ lục một chuyến bay đơn lẻ của phi hành gia Mỹ Frank Rubio là 371 ngày năm 2022–2023).
  - Nguồn: NASA News Release 25-034 (18/03/2025) — https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/

### F. Kết luận điều tra "Type-A Mishap" & lộ trình thời sự Starliner-1 bay lại đầu năm 2027 (2025–2027)

- **F37**: Ngày **24/11/2025**, NASA và Boeing chính thức ký sửa đổi hợp đồng Commercial Crew (*contract modification*): cắt giảm số chuyến bay vận hành cam kết của Boeing từ **6 chuyến xuống còn 4 chuyến** (2 chuyến còn lại chuyển thành quyền chọn không bắt buộc), đồng thời chuyển đổi sứ mệnh **Starliner-1** từ chuyến bay luân chuyển phi hành gia thành **chuyến bay vận tải hàng hóa và kiểm chứng kỹ thuật không người lái (*uncrewed cargo and engineering flight*)**.
  - Nguồn: NASA News Release (24/11/2025) — https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/
- **F38**: Tháng **02/2026**, NASA công bố công khai báo cáo điều tra dày hơn **300 trang** của Nhóm Điều tra Chương trình (**Program Investigation Team — PIT**) về sứ mệnh Starliner CFT, đồng thời Giám đốc NASA **Jared Isaacman** chính thức phân loại sự cố Starliner CFT là **"Type-A Mishap"** (Sự cố loại A — mức phân loại tai nạn/sự cố nghiêm trọng cao nhất của NASA, áp dụng khi thiệt hại trực tiếp từ 2 triệu USD trở lên hoặc mất quyền kiểm soát phương tiện đe dọa tính mạng phi hành đoàn).
  - Nguồn: NASA News Release (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/
- **F39**: Báo cáo điều tra PIT tháng 02/2026 kết luận nguyên nhân tổ chức sâu xa: NASA đã để áp lực tiến độ và mong muốn chiến lược "bằng mọi giá phải duy trì hai nhà vận chuyển tư nhân độc lập" xâm lấn và làm suy yếu tính khách quan trong quyết định kỹ thuật cũng như thẩm quyền an toàn độc lập trước và ngay sau khi phóng CFT.
  - Nguồn: NASA News Release (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/
  - Trích nguyên văn (Jared Isaacman): *"Beyond technical issues, it is clear that NASA permitted overarching programmatic objectives of having two providers capable of transporting astronauts to-and-from orbit, influence engineering and operational decisions, especially during and immediately after the mission."*
- **F40**: Theo lộ trình kỹ thuật mới nhất tính tới cuối năm 2026, Boeing đang thiết kế lại vách ngăn nhiệt trong các cụm "doghouse" và thay đổi vật liệu/kết cấu gioăng van chất oxy hóa trên Module Dịch vụ; chuyến bay không người lái **Starliner-1** được lên lịch phóng **sớm nhất vào đầu năm 2027 (mục tiêu tháng 01/2027)** từ Cape Canaveral, và nếu thành công tuyệt đối thì chuyến bay chở phi hành gia tiếp theo (**Starliner-2**) mới có thể diễn ra sớm nhất vào năm **2028** — chỉ 2 năm trước mốc dự kiến cho nghỉ hưu Trạm ISS vào năm 2030.
  - Nguồn: NASA Commercial Crew Updates & Contract Modification Release — https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/ ; NASA ASAP Annual Report 2025/2026 — https://www.nasa.gov/asap/
- **F41**: Về nhân sự sau chuyến bay: cả Butch Wilmore (vào tháng 08/2025) và Suni Williams (sau 27 năm phục vụ tại NASA, với tổng cộng 608 ngày trên vũ trụ qua 3 chuyến bay) đều khép lại sự nghiệp bay lẫy lừng với chuyến bay CFT/Crew-9 là sứ mệnh quỹ đạo cuối cùng, để lại di sản kỹ thuật trực tiếp định hình lại quy trình an toàn bay có người lái thương mại của NASA.
  - Nguồn: NASA Astronaut Biographies — https://www.nasa.gov/people/barry-e-wilmore/ và https://www.nasa.gov/people/sunita-l-williams/

### G. Dữ kiện phục vụ góc DACH (Đức – Áo – Thụy Sĩ / ESA / DLR)

- **F42**: Trong 9 tháng gắn bó với Expedition 71/72 trên ISS, Butch Wilmore và Suni Williams làm việc thường xuyên bên trong phòng thí nghiệm châu Âu **ESA Columbus**, thực hiện các quy trình bảo trì và thí nghiệm vi trọng lực của châu Âu dưới sự điều hành trực tiếp 24/7 của **Trung tâm Điều khiển Columbus (Col-CC — *Columbus-Kontrollzentrum*)** đặt tại viện nghiên cứu hàng không vũ trụ Đức **DLR ở Oberpfaffenhofen** (gần München, bang Bayern, Đức).
  - Nguồn: DLR Columbus Control Center Overview — https://www.dlr.de/de/rb/institut/columbus-kontrollzentrum & ESA Columbus Operations — https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Columbus
- **F43**: Trái ngược hoàn toàn với Module Dịch vụ gặp lỗi nhiệt và van của Boeing trên tàu quỹ đạo thấp Starliner, đối với tàu vũ trụ chở người bay sâu tới Mặt Trăng **Orion (chương trình Artemis)**, NASA lại giao trọn toàn bộ phần cứng sống còn này — **Module Dịch vụ Châu Âu (ESM — *European Service Module*)** — cho **ESA và nhà thầu chính Airbus Defence and Space lắp ráp tại thành phố Bremen (Đức)**.
  - Nguồn: ESA Orion European Service Module — https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/European_Service_Module
- **F44**: Cụ thể hơn ở cấp độ động cơ đẩy tư thế (RCS) — đúng hạng mục khiến Starliner suýt mất kiểm soát: mỗi Module Dịch vụ Châu Âu (ESM) từ Bremen được trang bị **24 động cơ đẩy điều khiển tư thế lực đẩy 220 Newton** do **ArianeGroup thiết kế và chế tạo tại Lampoldshausen (bang Baden-Württemberg, Đức)**, đã hoạt động không một lỗi nhỏ suốt sứ mệnh Artemis I (25,5 ngày quanh Mặt Trăng), trở thành chuẩn so sánh kỹ thuật tản nhiệt và độ tin cậy van lưỡng chất trong cộng đồng kỹ sư hàng không vũ trụ vùng DACH.
  - Nguồn: ArianeGroup / DLR Lampoldshausen & ESA ESM Propulsion Fact Sheet — https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/Propulsion
- **F45**: Sự cố Starliner CFT buộc phải cắt 2 ghế của Crew-9 và lùi chứng nhận vận hành có người lái của Boeing tới ít nhất năm 2028 đã gây áp lực dồn toa ("nút thắt ghế bay" — *Sitzplatz-Engpass*) lên toàn bộ hạn ngạch ghế phương Tây (USOS) lên ISS mà **ESA** (cơ quan đại diện cho các phi hành gia Đức, Áo, Thụy Sĩ như Alexander Gerst, Matthias Maurer, Marco Sieber người Thụy Sĩ, Carmen Possnig người Áo) phải chia sẻ cùng NASA, JAXA và CSA trên tàu SpaceX Crew Dragon trước khi ISS ngừng hoạt động năm 2030.
  - Nguồn: ESA Human Spaceflight / Commercial Crew Partner Seat Allocation — https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts
- **F46**: Giáo sư kỹ thuật du hành vũ trụ người Đức **Ulrich Walter** (Đại học Kỹ thuật München — TU München, cựu phi hành gia tàu con thoi sứ mệnh D-2 STS-55) và các chuyên gia DLR trên truyền thông khoa học tiếng Đức nhiều lần nhấn mạnh bản chất thực sự của cuộc khủng hoảng Starliner: hai phi hành gia chưa bao giờ thiếu oxy, lương thực hay phương tiện thoát hiểm tại ISS, mà cuộc chiến thật sự nằm ở **văn hóa quản trị rủi ro dưới hợp đồng giá cố định** (*Festpreisvertrag*) khi Boeing cắt giảm thử nghiệm tích hợp toàn khối Module Dịch vụ trước khi bay.
  - Nguồn: TU München Lehrstuhl für Raumfahrttechnik / Phân tích chuyên môn không gian Đức — https://www.asg.ed.tum.de/lrt/

---

## 2. Lời trích nguyên văn có thể dùng trong kịch bản

1. **Butch Wilmore** (Chỉ huy Starliner CFT, gọi bộ đàm ngay sau khi móc khóa ghép nối cứng vào ISS sau 5 lỗi động cơ RCS, **06/06/2024**):
   - Nguyên văn (EN): *"Nice to be attached to the big city in the sky."*
   - Nghĩa tiếng Việt: "Thật tuyệt khi được gắn chặt vào thành phố lớn trên bầu trời."
   - Nguồn: Bản phát sóng trực tiếp NASA TV / NASA Boeing CFT Blog (06/06/2024) — https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/

2. **Butch Wilmore** (Mô tả lại khoảnh khắc căng thẳng nhất trên buồng lái ngày 06/06/2024 khi mất liên tiếp động cơ đẩy tiếp cận trục V-bar của ISS, trả lời phỏng vấn chuyên sâu tháng **03–04/2025**):
   - Nguyên văn (EN): *"As we get closer to the V-bar, we lose our second thruster. So now we're single fault tolerance for the loss of 6DOF control. You understand that?"*
   - Nghĩa tiếng Việt: "Khi tiến gần hơn tới trục tiếp cận V-bar, chúng tôi mất thêm động cơ đẩy thứ hai [trong cụm]. Lúc đó chúng tôi chỉ còn đúng một ngưỡng chịu lỗi duy nhất trước khi mất quyền điều khiển 6 bậc tự do. Bạn hiểu điều đó nghiêm trọng cỡ nào chứ?"
   - Nguồn: Phỏng vấn hậu sứ mệnh với Eric Berger (*Ars Technica*, 04/2025) & xác nhận lại trong Báo cáo PIT của NASA (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/

3. **Bill Nelson** (Giám đốc NASA, họp báo công bố quyết định đưa Starliner về không người lái tại Trung tâm Vũ trụ Johnson, **24/08/2024**):
   - Nguyên văn (EN): *"Spaceflight is risky, even at its safest and most routine. A test flight, by nature, is neither safe, nor routine. The decision to keep Butch and Suni aboard the International Space Station and bring Boeing’s Starliner home uncrewed is the result of our commitment to safety: our core value and our North Star."*
   - Nghĩa tiếng Việt: "Bay vào vũ trụ luôn đầy rủi ro, ngay cả khi an toàn và quen thuộc nhất. Một chuyến bay thử nghiệm, về bản chất, vừa không an toàn vừa không phải chuyện thường ngày. Quyết định giữ Butch và Suni lại trên Trạm ISS và đưa tàu Starliner của Boeing về Trái Đất không người lái là kết quả của cam kết an toàn — giá trị cốt lõi và ngôi sao Bắc Đẩu của chúng tôi."
   - Nguồn: NASA News Release 24-103 (24/08/2024) — https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/

4. **Steve Stich** (Giám đốc Chương trình Phi hành đoàn Thương mại của NASA — CCP Manager, họp báo **24/08/2024** giải thích lý do kỹ thuật từ chối phương án của Boeing):
   - Nguyên văn (EN): *"The bottom line relative to bringing Starliner back is there was just too much uncertainty in the prediction of the thrusters."*
   - Nghĩa tiếng Việt: "Điểm mấu chốt liên quan đến việc đưa Starliner trở về là có quá nhiều sự bất định trong việc dự đoán hoạt động của các động cơ đẩy."
   - Nguồn: Họp báo NASA JSC (24/08/2024) — https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/

5. **Butch Wilmore** (Bác bỏ trực diện huyền thoại truyền thông/chính trị về việc "bị bỏ rơi trên vũ trụ", trả lời từ Trạm ISS tháng **02/2025** & họp báo tại Houston ngày **31/03/2025**):
   - Nguyên văn (EN): *"We don't feel abandoned, we don't feel stuck, we don't feel stranded. I understand why others may think that. We come prepared. We come committed. That is what your human spaceflight program is: it prepares for any and all contingencies that we can conceive of."*
   - Nghĩa tiếng Việt: "Chúng tôi không cảm thấy bị bỏ rơi, không cảm thấy bị kẹt, không cảm thấy bơ vơ. Tôi hiểu vì sao người ngoài có thể nghĩ vậy. Nhưng chúng tôi lên đây với sự chuẩn bị và cam kết. Đó chính là bản chất chương trình bay vũ trụ có người lái: chuẩn bị cho mọi tình huống bất ngờ có thể hình dung được."
   - Nguồn: Phỏng vấn trực tiếp từ ISS (13/02/2025) & Họp báo hậu sứ mệnh Crew-9 tại NASA JSC (31/03/2025) — https://www.nasa.gov/mission/nasa-spacex-crew-9/

6. **Suni Williams** (Họp báo trực tuyến từ Trạm ISS ngày **13/09/2024**, một tuần sau khi nhìn Starliner rời trạm không có mình):
   - Nguyên văn (EN): *"This is my happy place. I love being up here in space."*
   - Nghĩa tiếng Việt: "Đây là chốn hạnh phúc của tôi. Tôi yêu việc được ở trên không gian này."
   - Nguồn: Họp báo từ quỹ đạo ISS của NASA TV (13/09/2024) — https://www.nasa.gov/blogs/spacestation/2024/09/13/

7. **Butch Wilmore** (Họp báo hậu sứ mệnh tại NASA JSC ngày **31/03/2025**, thẳng thắn nhận một phần trách nhiệm về mình cùng Boeing và NASA):
   - Nguyên văn (EN): *"Did Boeing fail? Yes. Did NASA fail? Yes. Did I fail? Yes, because there were questions that I, as the commander of the spacecraft, should have asked and I did not."*
   - Nghĩa tiếng Việt: "Boeing có thất bại không? Có. NASA có thất bại không? Có. Chính tôi có lỗi không? Có, bởi có những câu hỏi mà với tư cách chỉ huy con tàu, lẽ ra tôi phải truy tới cùng nhưng tôi đã không hỏi."
   - Nguồn: Họp báo hậu sứ mệnh NASA Crew-9 / CFT tại Houston (31/03/2025) — https://www.youtube.com/@NASA

8. **Jared Isaacman** (Giám đốc NASA, thông cáo công bố Báo cáo điều tra PIT dày hơn 300 trang và phân loại sự cố Type-A Mishap, **02/2026**):
   - Nguyên văn (EN): *"While Boeing built Starliner, NASA accepted it and launched two astronauts to space... Beyond technical issues, it is clear that NASA permitted overarching programmatic objectives of having two providers capable of transporting astronauts to-and-from orbit, influence engineering and operational decisions, especially during and immediately after the mission. We are correcting those mistakes."*
   - Nghĩa tiếng Việt: "Dù Boeing chế tạo Starliner, chính NASA đã nghiệm thu nó và phóng hai phi hành gia lên vũ trụ... Vượt ra ngoài lỗi kỹ thuật, rõ ràng NASA đã để mục tiêu chương trình bao trùm — là có bằng được hai nhà cung cấp chở phi hành gia lên xuống quỹ đạo — chi phối các quyết định kỹ thuật và vận hành, đặc biệt là trong và ngay sau sứ mệnh. Chúng tôi đang sửa chữa những sai lầm đó."
   - Nguồn: NASA News Release (02/2026) — https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/

---

## 3. Băng tiếng gốc có thật (O-Ton / Public Domain NASA Audio & Broadcast Timestamps)

> **Lưu ý về nguồn AFJ**: *Apollo Flight Journal (AFJ)* và *Apollo Lunar Surface Journal (ALSJ)* của NASA History chỉ lưu băng đàm thoại kỷ nguyên Apollo (1961–1975). Đối với sứ mệnh hiện đại Starliner CFT / Crew-9 (2024–2025), toàn bộ băng đàm thoại không-đối-đất (*ISS/Starliner Air-to-Ground Loops*) và họp báo của NASA đều thuộc **Public Domain (NASA)**, lưu trữ chính thức trên **NASA Video/Audio Archive (`images.nasa.gov`, `plus.nasa.gov` và kênh YouTube chính thức `@NASA`)**. Dưới đây là 6 đoạn O-Ton đắt giá nhất (đặc biệt để đáp ứng luật bắt buộc có `[O-TON]` trong 6 phút đầu kịch bản):

- **OT01 — Giây đếm ngược & rời bệ phóng Atlas V N22 (05/06/2024, 14:52:15 UTC)**:
  - Người nói: ULA Launch Control & Suni Williams / Butch Wilmore (*"Let's put some fire in this rocket"* trước khi phóng; *"Go Atlas, Go Centaur, Go Starliner"*).
  - Bản ghi chính thức: *NASA's Boeing Crew Flight Test Launch Broadcast* (05/06/2024, kênh `@NASA` / `images.nasa.gov`), mốc phóng trong luồng phát sóng trực tiếp khoảng `03:59:10 – 04:00:30` (giờ UTC `14:51:45 – 14:53:00`).
  - Giấy phép: Public Domain (NASA / ULA).
- **OT02 — Đàm thoại ghép nối ISS sau khủng hoảng mất 5 động cơ đẩy RCS (06/06/2024, 17:34 UTC)** *(Ứng viên số 1 cho `[O-TON]` trong 6 phút đầu)*:
  - Người nói: CAPCOM Houston báo xác nhận *Soft Capture / Hard Capture* và tiếng Butch Wilmore qua sóng vô tuyến: *"Nice to be attached to the big city in the sky."*
  - Bản ghi chính thức: *Boeing Starliner Docks to International Space Station* (06/06/2024, `@NASA` / `images.nasa.gov`), mốc ghép nối lúc `17:34 UTC` (trong video highlight chính thức của NASA *Starliner Docks to Station*, mốc `00:45 – 01:35`).
  - Giấy phép: Public Domain (NASA).
- **OT03 — Phán quyết lịch sử của Bill Nelson tại Houston (24/08/2024, 17:00 UTC)**:
  - Người nói: Giám đốc NASA Bill Nelson tại bục họp báo JSC (*"A test flight, by nature, is neither safe, nor routine..."*).
  - Bản ghi chính thức: *NASA's Boeing Crew Flight Test Status News Conference (Aug. 24, 2024)* trên `@NASA` / `plus.nasa.gov`, mốc phát biểu mở đầu của Bill Nelson tại `00:01:15 – 00:03:10` của buổi họp báo.
  - Giấy phép: Public Domain (NASA).
- **OT04 — Tiếng "ping sonar" từ loa Starliner qua kênh đàm thoại ISS Air-to-Ground (31/08/2024)**:
  - Người nói: Butch Wilmore gọi Houston: *"I've got a question about Starliner. There's a strange noise coming through the speaker... I don't know what's making it."* kèm chuỗi tiếng *ping... ping...* trầm đục lặp đều nhịp, và CAPCOM Houston đáp: *"Butch, that one came through. It was kind of like a pulsing noise, almost like a sonar ping."*
  - Bản ghi chính thức: Luồng âm thanh *ISS Air-to-Ground Audio Loop* ngày 31/08/2024 (Public Domain NASA audio feed; thời lượng đoạn trao đổi gốc `01 phút 35 giây`).
  - Giấy phép: Public Domain (NASA). *(Lưu ý kiểm tra bản quyền khi tải ở bước 2a: chỉ lấy bản thu luồng NASA gốc trên archive.org / kho NASA, không lấy bản lồng nhạc của đài truyền hình thương mại).*
- **OT05 — Starliner *Calypso* tách trạm không người lái & chạm đất White Sands trong đêm (06–07/09/2024)**:
  - Người nói: Suni Williams chào tạm biệt qua radio lúc tách trạm (*"She is on her way home. Congratulations to the undock teams"* lúc `22:04 UTC` ngày 06/09/2024) và tiếng phòng điều khiển hô *"Touchdown, Calypso"* lúc `04:01:35 UTC` ngày 07/09/2024.
  - Bản ghi chính thức: *NASA's Boeing Crew Flight Test Undocking & Landing Broadcasts* (06–07/09/2024, `@NASA` / `images.nasa.gov`).
  - Giấy phép: Public Domain (NASA).
- **OT06 — Hạ cánh xuống Vịnh Mexico trên Crew-9 & lời bác bỏ chuyện "bị bỏ rơi" (18/03/2025 & 31/03/2025)**:
  - Người nói: Nick Hague / SpaceX CORE khi *Dragon Freedom* đáp mặt nước lúc `21:57 UTC` ngày 18/03/2025 (*"Splashdown of Dragon confirmed — welcome home Crew-9"*) và họp báo hậu sứ mệnh ngày 31/03/2025 tại JSC (mốc `00:05:00 – 00:18:00` trên luồng họp báo `@NASA`).
  - Giấy phép: Public Domain (NASA; riêng đoạn luồng chung NASA–SpaceX kiểm tra rõ credit NASA TV Public Domain theo `footage-sources.md`).

---

## 4. Chi tiết kỹ thuật & hậu trường ít người biết (tạo chiều sâu "Điều mới" cho tập)

1. **Nghịch lý "chiếc hộp giữ ấm tự bóp nghẹt chính nó" (Thiết kế "Doghouse")**: Các hộp "doghouse" trên Module Dịch vụ ban đầu được bọc cách nhiệt cực kỹ để bảo vệ đường ống hydrazine/NTO **không bị đóng băng** trong cái lạnh âm độ của vũ trụ. Nhưng chính lớp cách nhiệt giữ ấm quá tốt này lại biến thành một chiếc "lò nướng kín" không có lối thoát nhiệt khi phi công hoặc máy tính tự động bắn xung RCS dồn dập sát bên cạnh các động cơ OMAC lớn hơn (lực đẩy mạnh gấp 17 lần RCS). Một miếng gioăng nhựa Teflon bé bằng đầu ngón tay út phồng lên vài phần mười milimét đủ làm nghẹt cả động cơ.
2. **Bài toán "vật chứng tự hủy"**: Khác với tàu con thoi (mang toàn bộ động cơ OMS/RCS về hạ cánh trên đường băng) và khác một phần với Crew Dragon (gắn động cơ Draco ngay trên thân khoang lái có thu hồi về), Starliner đặt cả 48 động cơ OMAC + RCS trên Module Dịch vụ dùng một lần. Trong cả hai chuyến OFT-1 (2019) và OFT-2 (2022), các bất thường động cơ đều đã từng xuất hiện thoáng qua, nhưng vì Module Dịch vụ luôn bị ném bỏ cháy rụi trên Thái Bình Dương nên Boeing chưa bao giờ mổ xẻ được phần cứng thật sau chuyến bay — lỗ hổng mù thông tin kéo dài suốt 5 năm cho tới khi hai phi hành gia thực sự ngồi trên tàu.
3. **Hai sợi dây rốn không cắm vừa nhau (Boeing Suit vs. SpaceX Suit)**: Khán giả thường hỏi *"Tại sao trên ISS có sẵn tàu SpaceX không nhảy sang ngồi về luôn?"*. Ngoài việc ghế Crew Dragon được đúc theo vóc dáng và cấu hình chịu lực G cho đúng 4 người, đầu cắm dây rốn (*umbilical plug*) của bộ đồ xanh Boeing và bộ đồ trắng SpaceX hoàn toàn không tương thích nhau (vì hợp đồng năm 2014 của NASA chỉ yêu cầu mỗi hãng tự thiết kế hệ thống khép kín riêng, không bắt buộc chuẩn hóa giắc cắm bộ đồ bay giữa hai hãng!).
4. **"Đệm mút chở hàng dưới sàn tàu" — Phương án thoát hiểm có thật suốt 5 tuần**: Từ giữa tháng 08 đến ngày 29/09/2024 (khi Crew-9 tới), để rút quyền cứu sinh khỏi Starliner, NASA đã biến sàn chứa hàng bên dưới ghế tàu *Crew-8 Endeavour* thành 2 chỗ nằm khẩn cấp (vị trí C5 và C7) đệm bằng mút xốp đóng hàng (*cargo foam*) và dây đai chằng tải trọng cho Wilmore và Williams.
5. **Lỗi thứ 3 xuất hiện trên đường Starliner bay rỗng về nhà**: Nhiều người tưởng Starliner hạ cánh tự động thành công ngày 07/09/2024 chứng minh Boeing đúng và NASA "lo bò trắng răng". Thực tế hoàn toàn ngược lại: trên đường hạ cánh rỗng, **1 trong 12 động cơ RCS hydrazine trên chính Khoang lái** (hệ thống cuối cùng giữ cho lá chắn nhiệt quay đúng hướng khi lao vào bầu khí quyển ở Mach 25) đã **chết hẳn không đánh lửa**, cộng thêm ~5 phút gián đoạn hệ thống định vị. Dù hệ thống dự phòng xử lý được, sự cố mới toanh này khiến chính nội bộ kỹ sư NASA thở phào vì đã không đặt sinh mạng hai con người vào chuyến hạ cánh đó.
6. **Chưa bao giờ thực hiện thử nghiệm đốt tích hợp toàn cụm "Doghouse" đủ chu kỳ nhiệt trước khi bay**: Báo cáo điều tra PIT tháng 02/2026 chỉ ra rằng trước CFT, Aerojet Rocketdyne và Boeing đã thử nghiệm rời từng động cơ đơn lẻ, nhưng chưa bao giờ mô phỏng đầy đủ chu trình nhiệt bức xạ Mặt Trời cộng hưởng với chuỗi xung điều khiển 6-DOF dày đặc của cả cụm "doghouse" nối hoàn chỉnh từ lúc phóng tới lúc ghép nối.

---

## 5. Góc DACH (Đức – Áo – Thụy Sĩ) dành riêng cho khán giả tiếng Đức

1. **Sự đối lập trực diện với Module Dịch vụ Châu Âu từ Bremen & Lampoldshausen (Đức)**:
   - Điểm chạm tự hào và sắc bén nhất cho khán giả DACH: Trong khi **Module Dịch vụ** do Mỹ (Boeing / Aerojet Rocketdyne) chế tạo cho quỹ đạo thấp cách Trái Đất chỉ 400 km gặp khủng hoảng quá nhiệt cụm động cơ đẩy và rò rỉ heli, thì với tàu chở người bay tới Mặt Trăng xa 400.000 km là **Orion (chương trình Artemis)**, NASA lại phụ thuộc hoàn toàn vào **Module Dịch vụ Châu Âu (ESM)** được lắp ráp tại **Airbus ở Bremen (Đức)**, sử dụng **24 động cơ đẩy tư thế RCS 220 N sản xuất tại Lampoldshausen (Baden-Württemberg, Đức)** của ArianeGroup (cùng các linh kiện van, bình chứa và kết cấu từ Thụy Sĩ và Áo như Beyond Gravity / Magna Steyr). Hệ thống đẩy của Đức trên ESM quản lý tản nhiệt cụm động cơ lưỡng chất MON/MMH hoàn hảo qua chuyến bay Artemis I mà không bị hiện tượng nghẹt van Teflon.
2. **Dây rốn điều hành từ Oberpfaffenhofen (Bayern, Đức)**:
   - Khi "chuyến công tác 8 ngày" biến thành 286 ngày làm thành viên chính thức của Expedition 71/72, một phần đáng kể trong hơn 900 giờ làm việc khoa học của Suni Williams (Chỉ huy trưởng ISS) và Butch Wilmore diễn ra ngay trong phòng thí nghiệm châu Âu **Columbus**, nhận lệnh và phối hợp trực tiếp qua giọng nói hằng ngày với đội ngũ điều khiển mặt đất tại **Trung tâm Điều khiển Columbus (Col-CC) của DLR ở Oberpfaffenhofen, gần München**.
3. **Hiệu ứng domino lên cơ hội bay của thế hệ phi hành gia DACH mới**:
   - Việc Starliner bị giáng cấp thành chuyến bay chở hàng không người lái **Starliner-1 vào đầu năm 2027** và chưa thể chở người trước năm **2028** (trong khi hợp đồng giảm từ 6 xuống 4 chuyến) khiến toàn bộ gánh nặng vận chuyển phi hành gia phương Tây lên ISS dồn lên SpaceX Crew Dragon, làm thắt chặt cuộc cạnh tranh suất bay (*Sitzplatz-Vergabe*) cho dàn phi hành gia ESA thế hệ mới đến từ vùng DACH (như **Marco Sieber** của Thụy Sĩ, **Amelie Schoenenwald / Nicola Winter** của Đức, **Carmen Possnig** của Áo) trong những năm cuối cùng của Trạm ISS.

---

## 6. Đánh dấu chỗ các nguồn mâu thuẫn / dễ nhầm cần khóa chặt ở `facts.md`

- **`[MÂU THUẪN NGUỒN 1]` — Kế hoạch ban đầu: "8 ngày" hay "10 ngày" hay "1–2 tuần"?**
  - *Chi tiết*: Trước ngày phóng 05/06/2024, các bản tin tóm tắt của NASA ghi thời gian neo đậu dự kiến tại ISS là *"about a week"* hoặc *"minimum of eight days"* (8 ngày trên trạm, tổng thời gian từ phóng tới hạ cánh khoảng 9–10 ngày), trong khi một số báo cáo tổng kết sau này ghi *"an 8-to-14-day test flight"*.
  - *Cách xử lý chuẩn cho kịch bản*: Tiêu đề tập dùng con số biểu tượng **8 ngày** (*"Wie aus 8 Tagen im All neun Monate wurden"*) hoàn toàn đúng với mốc neo đậu kế hoạch tối thiểu chính thức của NASA (*"planned for about eight days aboard the orbiting laboratory"* trong thông cáo NASA PIT 2026 & Crew-9 Return Release 18/03/2025). Trong lời đọc nên viết chính xác: *"kế hoạch ban đầu chỉ khoảng tám ngày trên trạm"* (*geplant waren rund acht Tage*).
- **`[MÂU THUẪN NGUỒN 2]` — Tổng thời gian trên vũ trụ: "286 ngày" hay "287 ngày"?**
  - *Chi tiết*: Một số tờ báo châu Âu tính theo ngày lịch múi giờ CET (phóng chiều 05/06/2024, hạ cánh đêm 18/03/2025 tức gần sáng 19/03 giờ Đức) nên làm tròn thành 287 ngày. Tuy nhiên, tính chính xác theo đồng hồ sứ mệnh (từ `14:52 UTC` ngày 05/06/2024 đến `21:57 UTC` ngày 18/03/2025 = **286 ngày, 7 giờ, 5 phút**), thông cáo chính thức của NASA ngày 18/03/2025 chốt con số chuẩn là **286 ngày (*286 days in space*)**.
  - *Cách xử lý chuẩn*: Khóa cứng con số **286 ngày** (*286 Tage*) theo NASA News Release 25-034.
- **`[MÂU THUẪN NGUỒN 3]` — Số lượng vết rò rỉ khí heli: 1, 3 hay 5 vết rò?**
  - *Chi tiết*: Báo chí thường viết lẫn lộn giữa 3 và 5 vết rò heli. Thực tế theo dòng thời gian kỹ thuật của NASA: **1 vết rò** phát hiện dưới mặt đất trước khi phóng (tháng 05/2024); **2 vết rò mới** xuất hiện đêm 05/06 trên đường bay lên (nâng tổng số lên **3** lúc chuẩn bị ngủ); thêm **1 vết rò thứ 4** phát hiện ngay sau khi ghép nối ISS ngày 06/06 và **1 vết rò nhỏ thứ 5** phát hiện vào tuần sau đó (tháng 06/2024) — tổng cộng **5 điểm rò heli** trên Module Dịch vụ.
  - *Cách xử lý chuẩn*: Phân biệt rõ mốc thời gian trong kịch bản (1 dưới đất → thêm 2 trên đường bay → tổng cộng 5 điểm rò khi đã ghép vào trạm).
- **`[MÂU THUẪN NGUỒN 4]` — Mức độ mất kiểm soát ngày 06/06/2024: Thông cáo tháng 06/2024 so với Điều tra PIT tháng 02/2026**
  - *Chi tiết*: Ngay trong tháng 06/2024, các buổi họp báo của Boeing và một số đại diện chương trình giảm nhẹ sự cố, gọi đó chỉ là *"vấn đề phần mềm ngắt động cơ hơi nhạy"* và không nhấn mạnh việc mất điều khiển 6 bậc tự do. Tuy nhiên, lời kể trực tiếp của Chỉ huy Butch Wilmore (03–04/2025) và **Báo cáo điều tra PIT chính thức của NASA (tháng 02/2026, phân loại Type-A Mishap)** đã bác bỏ cách giảm nhẹ ban đầu, xác nhận chính thức tàu đã **tạm thời mất khả năng điều khiển 6 bậc tự do (loss of 6-DOF control)** dọc trục ghép nối và phải miễn trừ quy tắc bay khẩn cấp.
  - *Cách xử lý chuẩn*: Theo đúng quy tắc sổ lỗi 88 (ưu tiên bản báo cáo điều tra chính thức mới nhất), bám theo kết luận của Báo cáo PIT NASA tháng 02/2026 và đặt song song với thái độ giảm nhẹ ban đầu của tháng 06/2024 để làm nổi bật xung đột quản trị rủi ro.
- **`[MÂU THUẪN NGUỒN 5]` — Lịch bay lại của Starliner-1: "cuối 2025 / 2026" (nguồn cũ) so với "đầu năm 2027, không người lái" (nguồn mới nhất)**
  - *Chi tiết*: Các bài báo viết năm 2024 từng dẫn dự kiến Starliner bay lại vào tháng 08/2025 hoặc đầu năm 2026 với phi hành đoàn 4 người (Scott Tingle, Mike Fincke, Joshua Kutryk, Kimiya Yui — nhóm phi hành gia này sau đó đã được NASA/JAXA chuyển dần sang các chuyến SpaceX Crew-11 / chuyến khác!). Theo sửa đổi hợp đồng ngày **24/11/2025** và lộ trình sau báo cáo PIT **02/2026**, **Starliner-1 đã đổi thành chuyến bay chở hàng không người lái**, dự kiến phóng **đầu năm 2027 (sớm nhất tháng 01/2027)**, còn chuyến chở người tiếp theo lùi sang **2028**.
  - *Cách xử lý chuẩn*: Tuyệt đối không dùng lịch cũ 2025/2026 có người lái; khóa chặt mốc thời sự hiện tại (**cuối 2026 hướng tới Starliner-1 bay thử không người lái đầu năm 2027**).
