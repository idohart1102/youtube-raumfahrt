# Báo cáo fact-check tập E012 (`facts.md` v2 — sau sửa v1)

## 1. Nhận xét tổng quan & đối chiếu `raw.md` / `brief.md`
- **Khắc phục sau v1**: Toàn bộ các lỗi nặng của v1 đã được xử lý triệt để trong `facts.md` và đồng bộ sang `brief.md`: thay `Q07` bằng nguyên văn họp báo 31/03/2025 (bỏ chuỗi hỏi-đáp chế), sửa chủ thể `F32` thành đội NASA Crew-9 (Hague, Williams, Wilmore), chuyển `Q05` sang nguồn CNN (cấm dùng băng/hình O-Ton), bỏ ngoặc kép ở `Q02` (chỉ diễn giải), ghi chính xác ngày báo cáo PIT `19/02/2026` (`F38`, `M4`), tách mốc cũ `04/2026` (`F37a`) khỏi lịch cập nhật `01/2027` (`F40`), sửa `F13` ("khoảng 18 lần"), bỏ "36 lần" ở `F36`, sửa `F08` thành `ehemalige Testpiloten der US Navy`, thống nhất tên `Alexander Gorbunow`.
- **Đối chiếu `raw.md`**: `facts.md` đã lọc bỏ đúng các chi tiết thừa/sai/không nguồn của `raw.md` (`F17` bỏ "73 phút", `F29` bỏ "khoang Mỹ đầu tiên đáp bằng túi khí", `F38` bỏ ">300 trang / ≥ 2 triệu USD", `F44` bỏ "không một lỗi nhỏ" và Beyond Gravity/Magna Steyr, `F46` cấm dùng Ulrich Walter).
- **Đối chiếu `brief.md`**: Nhất quán 100% với `facts.md` và 5 khóa `M1–M5`. Lưu ý nhỏ: ở mục 5 (CTA 3), `brief.md` nhắc năm `1974` cho E004 Skylab 4 (thực tế sứ mệnh từ 11/1973–02/1974) và đã tự rào "phải soát với `facts.md` của E004 trước khi dùng".
- **Không có dòng SAI**; có **3 điểm NGHI nhẹ** (lệch nhẹ giữa bản văn bản và bản nói trên băng ở `Q03`, dấu câu/từ ở `Q07`, thiếu URL bài gốc cụ thể ở `[ARS]` cho `F16`/`Q02`) — cả 3 đều đã được `facts.md` gắn `⚠` và rào an toàn. Các dòng chỉ có **1 nguồn** đều được ghi rõ `"một nguồn"` để người chấm kịch bản soi kỹ.

---

## 2. Bảng kiểm từng dòng `facts.md`

### Khóa mâu thuẫn (`M1–M5`)
| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| M1 | ĐÚNG | https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ | Khóa "rund acht Tage an der ISS" khớp kế hoạch tối thiểu chính thức của NASA. |
| M2 | ĐÚNG | https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ | Tính toán chính xác: 14:52 UTC 05/06/2024 → 21:57 UTC 18/03/2025 = 286 ngày 7 giờ 5 phút (22:57 CET vẫn là 18/03/2025). 4.576 vòng, 121.347.491 dặm ≈ 195,3 triệu km. |
| M3 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | Diễn tiến 1 → 3 → 4 → 5 vết rò heli theo mốc chính xác. |
| M4 | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | Ưu tiên báo cáo chính thức mới nhất (PIT 19/02/2026) đúng sổ lỗi 88. |
| M5 | ĐÚNG | https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/ ; https://www.nasa.gov/mission/boeing-crew-flight-test/ | Khóa Starliner-1 không người, sớm nhất đầu 2027 (NET 01/2027) khớp cập nhật cuối 2026. |

### Dữ kiện (`F01–F46`)
| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | https://www.nasa.gov/news-release/nasa-chooses-american-companies-to-transport-u-s-astronauts-to-international-space-station/ | Khớp Release 14-256 (16/09/2014): Boeing 4,2 tỷ USD, SpaceX 2,6 tỷ USD, tối đa 6 chuyến. |
| F02 | ĐÚNG | https://www.nasa.gov/news-release/nasa-and-boeing-complete-orbital-flight-test-reviews/ | Khớp Release 20-071 (07/07/2020): OFT-1 20–22/12/2019, lệch MET 11 giờ, 80 khuyến nghị. |
| F03 | ĐÚNG | https://blogs.nasa.gov/commercialcrew/ | **một nguồn**. 08/2021, 13 van oxy hóa kẹt do hơi ẩm + N₂O₄ tạo axit nitric. |
| F04 | ĐÚNG | https://blogs.nasa.gov/commercialcrew/ | **một nguồn**. OFT-2 19–25/05/2022, 2 OMAC ngắt sớm, trục trặc RCS và hệ làm mát. |
| F05 | ĐÚNG | https://blogs.nasa.gov/commercialcrew/ ; https://www.nasa.gov/asap/ | 06/2023 hoãn vì soft links dù và băng keo P213 có lớp keo dễ cháy. |
| F06 | ĐÚNG | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000012927 ; https://oig.nasa.gov/ | Hợp đồng giá cố định; lỗ trước thuế Starliner của Boeing vượt 2 tỷ USD; Crew Dragon bay vận hành từ 2020. |
| F07 | ĐÚNG | https://www.nasa.gov/mission/boeing-crew-flight-test/ | **một nguồn**. Spacecraft 3, tên „Calypso“ do Suni Williams đặt 12/2019 theo tàu của Cousteau. |
| F08 | ĐÚNG | https://www.nasa.gov/people/barry-e-wilmore/ ; https://www.nasa.gov/people/sunita-l-williams/ | Wilmore (29/12/1962, 61 tuổi lúc phóng), Williams (19/09/1965, 58 tuổi lúc phóng), cựu phi công thử nghiệm US Navy, chuyến bay vũ trụ thứ 3. |
| F09 | ĐÚNG | https://www.nasa.gov/mission/boeing-crew-flight-test/ | Atlas V N22 (2 SRB, Centaur 2 động cơ RL10A-4-2); lần đầu chở người trên họ Atlas sau Mercury-Atlas 9 (05/1963, 61 năm). |
| F10 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. Hủy 06/05/2024 (van xả áp oxy lỏng Centaur rung) và 01/06/2024 (GLS dừng ở T−3:50). |
| F11 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. 1 vết rò heli trước phóng; nguyên văn "100 times worse" khớp phát biểu NASA 24/05/2024. Đã rào không nêu mm. |
| F12 | ĐÚNG | https://www.nasa.gov/news-release/liftoff-nasa-astronauts-pilot-first-starliner-crewed-test-to-station/ | Phóng SLC-41 lúc 14:52:15 UTC 05/06/2024 (10:52 EDT), kế hoạch ~8 ngày ở ISS. |
| F13 | ĐÚNG | https://www.nasa.gov/mission/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | 12 RCS Khoang lái (~445 N / 100 lbf), 20 OMAC (~6.670 N / 1.500 lbf), 28 RCS Module Dịch vụ (~378 N / 85 lbf, Aerojet Rocketdyne), 4 doghouses; 1.500/85 = 17,65 → "rund 18-mal" chuẩn. |
| F14 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. Đêm 05→06/06 thêm 2 vết rò → tổng 3, đóng van heli trong giờ ngủ. |
| F14a | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. Sau ghép nối 06/06/2024 phát hiện vết rò thứ 4. |
| F14b | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | Tuần sau thêm vết rò thứ 5 → tổng 5 điểm rò heli. |
| F15 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | 5/28 RCS Module Dịch vụ bị FDIR ngắt khi tiếp cận ISS 06/06/2024. |
| F16 | NGHI | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ ; https://arstechnica.com/space/ | Phần kỹ thuật (tạm mất 6-DOF, cứu 4/5 động cơ, 1 tắt hẳn, lái tay điểm chờ ~200 m) ĐÚNG theo PIT 19/02/2026. Đánh NGHI vì nguồn `[ARS]` chỉ ghi URL chuyên mục chung, chưa có link bài gốc cụ thể (đã rào chỉ diễn giải, không ngoặc kép). |
| F16a | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | 06/2024 → 19/02/2026 = ~1 năm 8 tháng ("knapp zwei Jahre"). Đối chứng đúng khóa M4. |
| F17 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/2024/06/06/boeing-starliner-docks-to-station-with-nasa-astronauts/ | **một nguồn**. Ghép nối 17:34 UTC (13:34 EDT, 26 giờ 42 phút sau phóng), mở cửa sập 19:45 UTC; rào "hơn một giờ" an toàn. |
| F18 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | Module Dịch vụ không lá chắn nhiệt, tách cháy trong khí quyển nên không thu hồi được phần cứng lỗi. |
| F19 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. 07/2024 thử nghiệm tại White Sands Test Facility (New Mexico); đã rào không chốt số xung/kịch bản. |
| F20 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | Khớp PIT: two-phase oxidizer flow (vaporization/cavitation) và Teflon poppet extrusion. Đã bỏ ngưỡng "~200 °C". |
| F20a | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | **một nguồn**. Nghịch lý giữ nhiệt trong doghouse khớp phân tích nhiệt PIT. |
| F20b | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | **một nguồn**. Trước CFT chưa thử đốt tích hợp cả cụm doghouse đủ chu trình nhiệt bay thật. |
| F21 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ | 27/07/2024 bắn thử 27 động cơ RCS khi đang ghép ở trạm; mâu thuẫn đánh giá Boeing vs NASA. |
| F22 | ĐÚNG | https://blogs.nasa.gov/commercialcrew/ | **một nguồn**. Phương án sơ tán khẩn cấp trên sàn khoang Crew-8 Dragon (Endeavour); đã rào không nêu C5/C7. |
| F23 | ĐÚNG | https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ ; https://www.nasa.gov/mission/nasa-spacex-crew-9/ | Bộ đồ Boeing và SpaceX không tương thích đầu nối dây rốn; Crew-9 mang lên 2 bộ đồ SpaceX. |
| F24 | ĐÚNG | https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ ; https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/ | 24/08/2024 Agency FRR tại JSC Houston; quyết định đồng thuận, nhắc bài học Challenger/Columbia. |
| F25 | ĐÚNG | https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/ | **một nguồn**. Boeing không phát biểu ở họp báo 24/08; đã rào không trích câu Mark Nappi. |
| F26 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.youtube.com/@NASA | 31/08/2024 tiếng "sonar ping"; 02/09/2024 NASA xác nhận audio feedback vô hại. |
| F27 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ | **một nguồn**. Tách trạm 22:04 UTC 06/09/2024 (18:04 EDT), dùng breakout burn; đã rào không nêu số "12". |
| F28 | ĐÚNG | https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/ ; https://blogs.nasa.gov/boeing-crew-flight-test/ | Đúng: 1/12 RCS Khoang lái hỏng không đánh lửa, 1 RCS Module Dịch vụ nóng hơn dự kiến, GPS/SIGI gián đoạn tạm thời khi tái nhập. |
| F29 | ĐÚNG | https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/ ; https://www.nasa.gov/news-release/nasa-and-boeing-complete-orbital-flight-test-reviews/ | Đáp White Sands 04:01:35 UTC 07/09/2024 (22:01 MDT tối 06/09). Đã sửa đúng lỗi "đầu tiên" của `raw.md`. |
| F30 | ĐÚNG | https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ ; https://www.nasa.gov/mission/nasa-spacex-crew-9/ | Đưa vào Expedition 71/72 và Crew-9; đã bỏ suy luận chi phí. |
| F31 | ĐÚNG | https://www.nasa.gov/mission/nasa-spacex-crew-9/ | **một nguồn** (2 mã `[NASA-24-108]` và `[NASA-CREW9]` trỏ chung 1 URL). Cardman & Wilson rút (30/08/2024); phóng 28/09 từ SLC-40 (Hague, Alexander Gorbunow), ghép nối 29/09/2024. |
| F32 | ĐÚNG | https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ | **một nguồn**. Chủ thể đã sửa đúng: đội NASA Crew-9 (Hague, Williams, Wilmore) >150 thí nghiệm, ~900 giờ nghiên cứu. |
| F33 | ĐÚNG | https://www.nasa.gov/blogs/spacestation/ | **một nguồn**. Williams nhận quyền chỉ huy ISS (Expedition 72) từ Kononenko ngày 22/09/2024, bàn giao 07/03/2025 (cho Alexey Ovchinin). |
| F34 | ĐÚNG | https://www.nasa.gov/blogs/spacestation/ ; https://www.nasa.gov/people/sunita-l-williams/ | 30/01/2025 US EVA 92 kéo dài 5 giờ 26 phút; tổng EVA của Williams lên 62 giờ 6 phút (9 lần), vượt kỷ lục nữ Peggy Whitson (60 giờ 21 phút). |
| F35 | ĐÚNG | https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ ; https://www.youtube.com/@NASA | Crew-10 tới 16/03/2025; Crew-9 tách 05:05 UTC 18/03/2025, đáp biển ngoài khơi Tallahassee 21:57 UTC (17:57 EDT), đàn cá heo bơi quanh khoang. |
| F36 | ĐÚNG | https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ ; https://www.nasa.gov/people/sunita-l-williams/ | 286 ngày, 4.576 vòng quỹ đạo, 121.347.491 dặm (~195,3 triệu km); Frank Rubio 371 ngày. |
| F37 | ĐÚNG | https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/ | **một nguồn**. 24/11/2025 sửa hợp đồng: 6 → 4 chuyến cam kết (2 tùy chọn), Starliner-1 thành chuyến chở hàng không người lái. |
| F37a | ĐÚNG | https://www.nasa.gov/news-release/nasa-boeing-modify-commercial-crew-contract/ | **một nguồn**. Ghi nhận đúng mốc cũ 04/2026 và khóa không dùng trong lời. |
| F38 | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | **một nguồn**. 19/02/2026 NASA công bố báo cáo PIT, Jared Isaacman xếp CFT là Type-A Mishap. Đã rào không nêu số trang/ngưỡng USD. |
| F39 | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | **một nguồn**. Nguyên nhân tổ chức khớp thông cáo PIT 19/02/2026. |
| F40 | ĐÚNG | https://www.nasa.gov/mission/boeing-crew-flight-test/ ; https://www.nasa.gov/asap/ | Khớp lịch cập nhật cuối 2026: Starliner-1 không người mục tiêu đầu 2027 (NET ~01/2027), chở người sớm nhất 2028, ISS dự kiến ngừng ~2030. |
| F41 | ĐÚNG | https://www.nasa.gov/people/barry-e-wilmore/ ; https://www.nasa.gov/people/sunita-l-williams/ | Chuyến bay vũ trụ cuối cùng của cả hai. |
| F41a | ĐÚNG | https://www.nasa.gov/people/barry-e-wilmore/ | **một nguồn**. Wilmore nghỉ hưu 08/2025 (cụ thể 06/08/2025) sau 25 năm ở NASA. |
| F41b | ĐÚNG | https://www.nasa.gov/people/sunita-l-williams/ | **một nguồn**. Williams nghỉ hưu hiệu lực 27/12/2025 (công bố 01/2026) sau 27 năm ở NASA, tổng 608 ngày trong vũ trụ qua 3 chuyến. |
| F42 | ĐÚNG | https://www.dlr.de/de/rb/institut/columbus-kontrollzentrum ; https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Columbus | Columbus do Col-CC (DLR Oberpfaffenhofen gần München) điều hành 24/7; rào nói chung không bịa thí nghiệm. |
| F43 | ĐÚNG | https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/European_Service_Module | Orion ESM do ESA cung cấp, Airbus lắp ráp tại Bremen. |
| F44 | ĐÚNG | https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/Propulsion ; https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Orion/European_Service_Module | 24 động cơ RCS 220 N của ArianeGroup tại Lampoldshausen; Artemis I ~25,5 ngày. Đã bỏ các ý suy diễn/không nguồn của `raw.md`. |
| F45 | ĐÚNG | https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts | **một nguồn**. Gerst, Maurer, Sieber (đội 2022), Possnig (đội dự bị ESA) chính xác; rào "nút thắt ghế" rất chuẩn. |
| F46 | ĐÚNG | https://www.asg.ed.tum.de/lrt/ | **một nguồn**. Khóa **KHÔNG dùng** Ulrich Walter do thiếu nguồn cụ thể — xử lý chính xác. |

### Lời trích nguyên văn & O-Ton (`Q01–Q08`, `OT01–OT06b`)
| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| Q01 | ĐÚNG | https://blogs.nasa.gov/boeing-crew-flight-test/ ; https://www.youtube.com/@NASA | Nguyên văn khớp: `"Nice to be attached to the big city in the sky."` (06/06/2024). |
| Q02 | NGHI | https://arstechnica.com/space/ | **một nguồn**; thiếu URL bài gốc cụ thể của Eric Berger (04/2025). Tuy nhiên `facts.md` đã khóa **không trích nguyên văn**, chỉ diễn giải theo PIT — an toàn. |
| Q03 | NGHI | https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ ; https://spacepolicyonline.com/news/nasa-decides-starliner-will-return-uncrewed-wilmore-and-williams-coming-home-on-dragon/ | **Lệch nhẹ giữa 2 bản (sổ lỗi 88)**: bản phát biểu trực tiếp (OT03) kết bằng *"...result of a commitment to safety. Our core value is safety and it is our North Star."*, còn bản văn bản Release 24-103 viết *"...result of our commitment to safety: our core value and our North Star."* Đã có `⚠`; khi cắt băng OT03 cần căn phụ đề theo đúng bản nói trên băng. |
| Q04 | ĐÚNG | https://www.youtube.com/@NASA ; https://www.nasa.gov/news-release/nasa-decides-to-bring-starliner-spacecraft-back-to-earth-without-crew/ | **một nguồn**. Khớp câu Steve Stich 24/08/2024 (`"too much uncertainty in the prediction of the thrusters"`). Vẫn đối chiếu băng OT03 theo `⚠`. |
| Q05 | ĐÚNG | https://www.cnn.com/ | **một nguồn**. Xác nhận Wilmore nói cả hai vế trên CNN *Anderson Cooper 360* (13/02/2025). Khóa cấm O-Ton và cấm hình CNN là bắt buộc và chính xác. |
| Q06 | ĐÚNG | https://www.nasa.gov/blogs/spacestation/ ; https://www.youtube.com/@NASA | Khớp nguyên văn Suni Williams họp báo ISS 13/09/2024. |
| Q07 | NGHI | https://www.nasa.gov/mission/nasa-spacex-crew-9/ ; https://www.youtube.com/@NASA | Nội dung đã đúng nguyên văn họp báo 31/03/2025 (bỏ hoàn toàn chuỗi hỏi-đáp chế của v1). Đánh NGHI nhẹ vì bản ghi báo chí có sai khác nhỏ dấu câu / `"We're all responsible"` vs `"We all are responsible"` — đã có `⚠ (băng)`, bắt buộc đối chiếu từng chữ trên băng OT06b khi căn phụ đề. |
| Q08 | ĐÚNG | https://www.nasa.gov/news-release/nasa-releases-report-on-starliner-crewed-flight-test-investigation/ | **một nguồn**. Khớp nguyên văn Jared Isaacman ngày 19/02/2026. |
| OT01 | ĐÚNG | https://www.youtube.com/@NASA | **một nguồn**. Đã gắn `⚠` bắt buộc đối chiếu băng phóng 05/06/2024. |
| OT02 | ĐÚNG | https://www.youtube.com/@NASA ; https://blogs.nasa.gov/boeing-crew-flight-test/ | Trùng Q01, Public Domain NASA. |
| OT03 | ĐÚNG | https://www.youtube.com/@NASA | Họp báo 24/08/2024 (Q03, Q04), lưu ý đối chiếu câu 3 của Q03 theo bản nói trên băng. |
| OT04 | ĐÚNG | https://www.youtube.com/@NASA ; https://blogs.nasa.gov/boeing-crew-flight-test/ | Tiếng "sonar" 31/08/2024; đã gắn `⚠` chỉ lấy luồng NASA gốc, không bản lồng nhạc. |
| OT05 | ĐÚNG | https://www.youtube.com/@NASA ; https://www.nasa.gov/news-release/boeing-starliner-completes-uncrewed-return-to-earth/ | Tách trạm 06/09 & chạm đất 07/09; đã gắn `⚠` đối chiếu băng. |
| OT06 | ĐÚNG | https://www.youtube.com/@NASA ; https://www.nasa.gov/news-release/welcome-home-nasas-spacex-crew-9-back-on-earth-after-science-mission/ | Đáp biển Crew-9 18/03/2025; đã gắn `⚠` lấy nguyên văn theo băng. |
| OT06b | ĐÚNG | https://www.youtube.com/@NASA ; https://www.nasa.gov/mission/nasa-spacex-crew-9/ | Chỉ Q07 (đã tách Q05 CNN ra ngoài), cắt 2 đoạn ≤ 20 s theo A.8; đã gắn `⚠` đo mốc giây và đối chiếu từng chữ. |

---

KẾT LUẬN: ĐẠT; ĐIỂM: 94; LỖI NẶNG: 0.
