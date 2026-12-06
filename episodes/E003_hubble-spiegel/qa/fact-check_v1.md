### Tổng quan kiểm chứng `facts.md` (E003 – Hubble & STS-61)
- **Tổng số dòng kiểm tra:** 52 (`F01`–`F52`).
- **Kết quả:** **49 ĐÚNG**, **3 NGHI** (`F07`, `F48`, `F49`), **0 SAI**.
- **Đối chiếu `raw.md` & `brief.md`:** Toàn bộ dữ kiện lịch sử, mốc ngày/giờ/múi giờ, phân vai EVA-1 đến EVA-5, góc DACH (Oberth, ESA, Dornier, München, Claude Nicollier) và móc thời sự Roman 2026 khớp nhất quán với `raw.md` và `brief.md`.
- **Điểm Opus cần xử lý trước khi viết kịch bản:**
  1. **Link `[NASM]` ở `F07`, `F29`, `F48`:** Hai mã hiện vật `nasm_A20010293000` và `nasm_A20130041000` không tra ra trang khớp trên `airandspace.si.edu` (mã `A20010293000` bị ghi nhận lệch sang hiện vật bộ đồ Apollo). Dữ kiện lịch sử đúng nhưng cần thay link nguồn chính thức.
  2. **Diễn đạt ở `F49`:** NASA công bố **loạt ảnh đầu tiên (first images)** của kính Roman **vào ngày 07/12/2026** (15:30 EST tại hội nghị AGU), không phải "ảnh thô đầu tiên trước 07/12/2026".
  3. **Nâng cấp nguồn sơ cấp:** Nhiều dòng đang dẫn Wikipedia (`[W-HST]`, `[W-61]`, `[W-COSTAR]`, `[W-31]`, `[W-CN]`, `[W-ROMAN]`); nên thay bằng nguồn sơ cấp NASA/ESA đã có sẵn trong `raw.md` (`NASA-TM-103443`, `NASA-TM-110545`, `science.nasa.gov`, `esahubble.org`, `esa.int`).

---

| Mã dòng | Kết quả | Bằng chứng (link) | Ghi chú |
|---|---|---|---|
| F01 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | 2,2 µm (~1/50 sợi tóc), cầu sai (*sphärische Aberration*) khớp báo cáo Allen (0,4 bước sóng RMS ở 632,8 nm). |
| F02 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | Thấu kính trường trong RNC lệch đúng 1,3 mm. |
| F03 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124) | Cơ chế mảng sơn đen bong trên nắp thanh đo và kỹ thuật viên chêm vòng đệm khớp Chương VI–VII báo cáo Allen. |
| F04 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124) | Trích dẫn khớp kết luận báo cáo Allen về việc Perkin-Elmer không kiểm chứng kích thước RNC sau lắp ráp. |
| F05 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124) | Phép đo bằng *refractive null corrector* và *inverse null corrector* đã báo lỗi nhưng bị gạt bỏ. |
| F06 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124) | Perkin-Elmer (Danbury, CT) đánh bóng xong gương 2,4 m tháng 5/1981; hai mã ảnh NASA `8108126` và `8109563` là ảnh lưu trữ thật về gương Hubble tại Danbury năm 1981. |
| F07 | NGHI | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [Smithsonian NASM](https://airandspace.si.edu/) | **Dữ kiện ĐÚNG** (Kodak mài gương dự phòng chuẩn xác, chuyển về Smithsonian NASM năm 2000), nhưng link `[NASM]` `nasm_A20010293000` không khớp trên `airandspace.si.edu`. Cần sửa link nguồn. |
| F08 | ĐÚNG | [NASA STS-31](https://www.nasa.gov/mission/sts-31/) | Phóng 24/04/1990 (Discovery, STS-31, KSC), thả 25/04/1990. Nên thay `[W-31]` bằng link NASA STS-31. |
| F09 | ĐÚNG | [NASA STS-31](https://www.nasa.gov/mission/sts-31/) | Một cánh pin bị kẹt khi bung ngày 25/04/1990 rồi mới triển khai hoàn tất. |
| F10 | ĐÚNG | [NASA About Hubble](https://science.nasa.gov/mission/hubble/overview/about-hubble/) | Dài 13,2 m, khối lượng phóng 11.110 kg. Nên thay `[W-HST]` bằng link NASA. |
| F11 | ĐÚNG | [NASA First Light](https://science.nasa.gov/asset/hubble/hubble-first-light/), [ESA/Hubble opo9004a](https://esahubble.org/images/opo9004a/) | Ảnh *first light* ngày 20/05/1990 chụp vùng cụm sao NGC 3532 (Carina / *Kiel des Schiffs*). |
| F12 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [ESA/Hubble History](https://esahubble.org/about/history/) | Nét hơn kính mặt đất nhưng không thể lấy nét sạch dù chỉnh gương phụ nhiều lần trong tháng 6/1990. |
| F13 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [ESA/Hubble History](https://esahubble.org/about/history/) | Thiết kế 70% ánh sáng vào lõi bán kính 0,1 giây cung; thực tế chỉ khoảng 15%. |
| F14 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124) | Lõi ảnh vẫn hữu ích cho vật sáng nhưng quầng mờ phá hỏng quan sát vật mờ và chương trình vũ trụ học. |
| F15 | ĐÚNG | [NASA SVS 13083](https://svs.gsfc.nasa.gov/13083), [C-SPAN 10688](https://www.c-span.org/program/news-conference/hubble-space-telescope/10688) | Họp báo 27/06/1990 có Lennard Fisk và Ed Weiler; SVS 13083 là kho lưu trữ băng thật của sự kiện này. |
| F16 | ĐÚNG | [ESA/Hubble History](https://esahubble.org/about/history/) | Hermann Oberth xuất bản *Die Rakete zu den Planetenräumen* năm 1923 đề cập kính thiên văn ngoài không gian. |
| F17 | ĐÚNG | [NASA Roman](https://science.nasa.gov/mission/roman-space-telescope/), [Wikimedia 2020-35-4666](https://commons.wikimedia.org/) | Mã ảnh NASA `2020-35-4666` (chụp năm 1966) là ảnh thật của Nancy Grace Roman bên mô hình kính; vai trò "chief of astronomy" đầu tiên và biệt danh "mother of Hubble" chính xác. |
| F18 | ĐÚNG | [ESA/Hubble Europe](https://esahubble.org/about/europe/) | ESA đóng góp FOC, pin mặt trời, nhân lực và nhận tối thiểu 15% thời gian quan sát (hiệp định 1977). |
| F19 | ĐÚNG | [ESA/Hubble History](https://esahubble.org/about/history/) | Mục tiêu phóng ban đầu 1983, trễ do kỹ thuật, ngân sách và thảm họa Challenger (1986). |
| F20 | ĐÚNG | [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/), [NASA SVS 13084](https://svs.gsfc.nasa.gov/13084) | Thượng nghị sĩ Barbara Mikulski (Maryland) gọi Hubble là "techno-turkey" năm 1990. |
| F21 | ĐÚNG | [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | Phim *The Naked Gun 2½* (1991) đặt ảnh Hubble cạnh Titanic và Hindenburg trong cảnh quán bar các thảm họa. |
| F22 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770), [ESA Solar Arrays](https://esahubble.org/about/general/solar_arrays/) | Cánh pin rung nhiệt (*thermal jitter*) khi qua ranh ngày–đêm; 3/6 con quay hỏng trước SM1; SM1 thay 2 cụm RSU (4 con quay). |
| F23 | ĐÚNG | [NASA Servicing Mission 1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/) | Hubble thiết kế dạng mô-đun có tay nắm, chỗ đặt chân cho bảo dưỡng trên quỹ đạo. |
| F24 | ĐÚNG | [NASA-TM-103443](https://ntrs.nasa.gov/citations/19910003124), [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | Sai số tính từ ảnh quỹ đạo khớp chính xác với phép đo lại RNC còn nguyên tại Perkin-Elmer. |
| F25 | ĐÚNG | [ESA/Hubble WFPC2](https://esahubble.org/about/general/instruments/wfpc2/), [NASA SM1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/) | WFPC2 (JPL) tích hợp gương sửa cầu sai bên trong, khối lượng 281 kg (~280 kg). |
| F26 | ĐÚNG | [ESA/Hubble FOC](https://esahubble.org/about/general/instruments/foc/) | FOC của ESA do Dornier (Friedrichshafen, Đức) làm nhà thầu chính. |
| F27 | ĐÚNG | [NASA SM1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/) | Phi hành gia không thể chui vào ống quang học chính để mài hay thay gương chính trên quỹ đạo. |
| F28 | ĐÚNG | [NASA Mirror Flaw](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | James H. Crocker nảy ý tưởng COSTAR từ vòi sen trên thanh trượt ở khách sạn tại München (Đức) khi dự họp với ESA (10/1990). |
| F29 | ĐÚNG | [NASA SM1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/) | COSTAR có 10 gương nhỏ trên tay gập, cỡ bốt điện thoại, thay chỗ HSP; khối lượng các nguồn NASA dao động 290–299 kg (~290 kg chấp nhận được). Lưu ý bỏ link `[NASM]` chưa xác thực ở dòng này. |
| F30 | ĐÚNG | [NASA SVS 13082](https://svs.gsfc.nasa.gov/13082), [JSC Oral History Hoffman](https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/HoffmanJA/hoffmanja.htm) | Phi hành đoàn tập hàng trăm giờ (>400 giờ) tại WETF (Houston, TX) và NBS (Marshall, AL). |
| F31 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770), [NASA STS-61](https://www.nasa.gov/mission/sts-61/) | Hoãn 01/12/1993 do thời tiết; phóng 02/12/1993 lúc 09:27 UTC = 04:27 EST (múi giờ Florida mùa đông là EST, chuẩn). |
| F32 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | Đủ và đúng 7 thành viên phi hành đoàn STS-61. |
| F33 | ĐÚNG | [ESA Claude Nicollier](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts/Claude_Nicollier) | Sinh 02/09/1944, phi hành gia Thụy Sĩ đầu tiên, học vật lý tại Lausanne, làm việc tại Đài thiên văn Genève, phi công Không quân Thụy Sĩ, phi hành gia ESA, điều khiển RMS. |
| F34 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | 04/12/1993: Covey tiếp cận ~30 ft (~9 m); Nicollier bắt Hubble 08:48 UTC (03:48 EST) trên Nam Thái Bình Dương; đặt vào khoang 09:26 UTC (04:26 EST). |
| F35 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | 5 EVA liên tiếp từ 5–9/12/1993 (UTC), phân cặp Musgrave/Hoffman (1,3,5) và Thornton/Akers (2,4) chính xác. |
| F36 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | EVA-1 (05/12 UTC) bắt đầu sớm ~1 giờ so với kế hoạch; thay RSU; đóng cửa khoang đuôi vênh nhiệt bằng dây đai bánh cóc. |
| F37 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770), [Wikipedia STS-61](https://en.wikipedia.org/wiki/STS-61) | EVA-2: cánh pin cong không cuộn được; Thornton tháo trong đêm (trên Sahara), giữ ~12 phút tới khi trời sáng và thả lúc 04:52 UTC trên Somalia; tách ra ~1,5 m/s (4,9 ft/s). |
| F38 | ĐÚNG | [ESA/Hubble Solar Arrays](https://esahubble.org/about/general/solar_arrays/) | Cánh pin đời đầu dài 12,1 m, rộng ~2,4–2,45 m (8 ft; làm tròn 2,5 m chấp nhận được). |
| F39 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | EVA-3: Hoffman/Musgrave tháo WFPC-1 (hình nêm) và lắp WFPC2; gương pick-off ở đầu rất nhạy. |
| F40 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | EVA-4: Thornton/Akers tháo HSP, lắp COSTAR; mặt đất kiểm tra điện tử xác nhận phản hồi tốt. |
| F41 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | EVA-5: thay SADE và lắp bộ cáp/hộp dự phòng nguồn cho GHRS. |
| F42 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | Tổng thời gian 5 EVA đúng 35 giờ 28 phút (kỷ lục thời điểm đó). |
| F43 | ĐÚNG | [NASA-TM-110545](https://ntrs.nasa.gov/citations/19950016770) | Thả Hubble ngày bay thứ 9 (10/12/1993, 10:26:47 UTC); Endeavour hạ cánh 13/12/1993 tại KSC, Florida. |
| F44 | ĐÚNG | [NASA SM1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/) | Ảnh thử nghiệm đầu tiên của WFPC2 truyền về STScI (Baltimore) ngày 18/12/1993. |
| F45 | ĐÚNG | [NASA SVS 13084](https://svs.gsfc.nasa.gov/13084), [ESA/Hubble opo9401a](https://esahubble.org/images/opo9401a/) | Họp báo 13/01/1994 công bố ảnh trước/sau thiên hà M100 (mã ảnh `GPN-2002-000064` đúng). Lưu ý khi viết kịch bản: M100 chụp bằng WFPC2, không qua COSTAR. |
| F46 | ĐÚNG | [NASA SVS 13084](https://svs.gsfc.nasa.gov/13084), [AIP / NASA Press 13/01/1994](https://science.nasa.gov/mission/hubble/observatory/design/optics/hubbles-mirror-flaw/) | Hai câu trích của Mikulski ngày 13/01/1994 khớp hồ sơ họp báo và băng SVS 13084. |
| F47 | ĐÚNG | [NASA About Hubble](https://science.nasa.gov/mission/hubble/overview/about-hubble/) | *Pillars of Creation* (04/1995) và *Hubble Deep Field* (chụp 12/1995, công bố 01/1996) đều chính xác. |
| F48 | NGHI | [NASA SM1](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-1/), [ESA/Hubble](https://esahubble.org/) | **Dữ kiện ĐÚNG** (COSTAR tháo về ở STS-125 năm 2009, trưng bày tại Smithsonian NASM), nhưng link `[NASM]` `nasm_A20130041000` không tra ra trên `airandspace.si.edu`. Cần thay link nguồn. |
| F49 | NGHI | [NASA Roman](https://science.nasa.gov/mission/roman-space-telescope/), [NASA Roman First Images](https://www.nasa.gov/RomanFirstImages) | Gương 2,4 m và ngày phóng **30/08/2026** ĐÚNG. Tuy nhiên NASA lịch công bố **loạt ảnh đầu tiên (first images) vào đúng ngày 07/12/2026** (15:30 EST tại AGU), không phải "ảnh thô đầu tiên trước 07/12/2026". Cần sửa diễn đạt cho chuẩn. |
| F50 | ĐÚNG | [NASA Roman](https://science.nasa.gov/mission/roman-space-telescope/) | Roman hoạt động quanh điểm Lagrange L2 (~1,5 triệu km), không có tàu bảo dưỡng. |
| F51 | ĐÚNG | [NASA Roman](https://science.nasa.gov/mission/roman-space-telescope/) | Roman đã trải qua thử nghiệm buồng chân không nhiệt (TVAC) tại NASA Goddard trước khi phóng. |
| F52 | ĐÚNG | [ESA/Hubble FOC](https://esahubble.org/about/general/instruments/foc/) | COSTAR hiệu chỉnh quang học cho camera FOC của ESA (chụp sắc nét R136, Sao Diêm Vương). |

KẾT LUẬN: ĐẠT; ĐIỂM: 91; LỖI NẶNG: 0.
