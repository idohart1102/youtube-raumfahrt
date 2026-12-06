Dưới đây là báo cáo kiểm kê tư liệu cho tập **E003_hubble-spiegel** (*Hubble: gương mài sai và chuyến sửa STS-61 (12/1993)*, nhóm độ dài **15–20 phút**, mục tiêu ≥75% tư liệu thật tức khoảng **12–15 phút** hình sạch, ~200–400 cảnh không lặp).

> **Lưu ý xác minh:** Hiện thư mục tập chưa có file media cục bộ (`footage.yaml` đang trống). Các mục dưới đây được tìm và đối chiếu qua tìm kiếm web trên các kho Tầng A/B theo `docs/footage-sources.md`. Độ dài chính xác, tình trạng nhiễu băng/chữ đài TV và thẻ giấy phép cụ thể trên từng file **chưa xem/nghe trực tiếp** — cần xác minh bằng `ffprobe` và soi hình ở bước tải (`footage.py`).
>
> **Cờ tử nạn (`death_audio`):** Tập kể về STS-31 (1990) và STS-61 (1993), cả hai chuyến đều an toàn, **không có băng ghi âm tổ bay tử nạn** (không có mục nào bị đánh dấu CẤM vì lý do này).

---

### Bảng kiểm kê nguồn tư liệu đề xuất

| Id đề xuất | Loại | Năm | Giấy phép | Link | Phút dùng được (ước) | Ghi chú |
|---|---|---|---|---|---|---|
| **F01** | video | 1993 | Public Domain (NASA SVS — cần kiểm mục "unless otherwise noted", **bỏ nhạc nền**) | https://svs.gsfc.nasa.gov/13082 | ~6–8 phút | *Hubble Archive - Servicing Mission 1, STS-61*. B-roll lưu trữ chất lượng cao: tập luyện, 5 chuyến EVA, phòng điều khiển, lắp COSTAR & WFPC2. Chưa xem trực tiếp để đo độ dài/nhiễu băng. |
| **F02** | video | 1993 | Public Domain (NASA — cần kiểm `licenseurl` qua API archive.org) | https://archive.org/details/STS-61 | ~8–12 phút | Bộ tư liệu NASA *STS-61* trên Internet Archive (phóng Endeavour, bắt Hubble bằng tay máy RMS, các chuyến EVA, hạ cánh). Cần soi chữ đài NASA Select / viền đen 4:3 và tắt tiếng nhạc nếu có. |
| **F03** | video | 1990 | Public Domain (NASA/MSFC — cần kiểm `licenseurl` qua API archive.org) | https://archive.org/details/MSFC-9013799 | ~1–2 phút | Phóng *Discovery* STS-31 (24/04/1990) đưa Hubble lên quỹ đạo. Dùng cho phần mở đầu/bối cảnh phóng 1990. Chưa xem trực tiếp. |
| **F04** | video / audio (O-Ton) | 1993 / phỏng vấn sau | Public Domain (NASA SVS — **bỏ nhạc nền**) | https://svs.gsfc.nasa.gov/14352 | ~1–2 phút | Phỏng vấn & tư liệu phi hành gia Kathy Thornton (thành viên EVA STS-61). Lưu ý năm quay phỏng vấn mới hơn 1993 (nếu dùng cảnh phỏng vấn hiện đại không ghép vào lời kể năm 1993). |
| **F05** | video / audio (O-Ton) | 1993 / phỏng vấn sau | Public Domain (NASA SVS — **bỏ nhạc nền**) | https://svs.gsfc.nasa.gov/14382 | ~1–2 phút | Phỏng vấn & tư liệu phi hành gia Story Musgrave (Payload Commander STS-61). Tương tự F04: tách bạch cảnh lưu trữ 1993 với cảnh phỏng vấn sau này. |
| **F06** | video | 1993 / sau | Public Domain (NASA SVS — **bỏ nhạc nền**) | https://svs.gsfc.nasa.gov/13177 | ~1–2 phút | *Hubble Tool Time Mini-Series (SM1)*: giới thiệu các dụng cụ chuyên dụng chế tạo riêng cho chuyến sửa STS-61. |
| **F07** | video (mô phỏng) | 2024–2026 | Public Domain (NASA SVS — **bỏ nhạc nền**) | https://svs.gsfc.nasa.gov/15072 | ~0,5–1 phút | *Roman and Hubble Space Telescope Mirror Comparison Turntables*. Mô phỏng 360° so sánh gương 2,4 m của Hubble và kính **Nancy Grace Roman** — khớp trực tiếp với móc Roman ở cuối tập. |
| **F08** | image | 1979 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Hubble_mirror_polishing.jpg | ~0,2 phút | Ảnh mài gương chính Hubble tại nhà máy Perkin-Elmer (Danbury, Connecticut). |
| **F09** | image | 1979–1981 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Hubble_Space_Telescope_Primary_Mirror_(27712253493).jpg | ~0,2 phút | Ảnh gương chính 2,4 m của Hubble trong giai đoạn chế tạo/kiểm tra. |
| **F10** | image | ~1980 | Public Domain (NASA/Smithsonian qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Hubble_Space_Telescope_Backup_Mirror.jpg | ~0,15 phút | Gương dự phòng do Kodak mài (đúng chuẩn, nhưng không được lắp lên tàu). |
| **F11** | image / sơ đồ | 1993 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Mechanism_of_COSTAR.JPG | ~0,2 phút | Ảnh phần cứng cơ cấu COSTAR ("cặp kính" sửa cận). |
| **F12** | image / sơ đồ | 1993 | Kiểm `extmetadata` trên Commons (PD hoặc CC BY-SA) | https://commons.wikimedia.org/wiki/File:COSTAR_optics.png | ~0,2 phút | Sơ đồ quang học COSTAR (dùng tham chiếu hoặc dựng lại bằng đồ họa/Remotion cho khớp bộ áo kênh). |
| **F13** | image | 1993 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Astronaut_Claude_Nicollier_at_the_Remote_Manipulator_System_Controls_on_Aft_Flight_Deck_(28049532641).jpg | ~0,25 phút | **Claude Nicollier** (phi hành gia Thụy Sĩ / ESA) điều khiển cánh tay robot RMS trên khoang lái sau của Endeavour trong STS-61. |
| **F14** | image | 1993 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Astronaut_Hoffman_held_the_Hubble_Space_Telescope_WF_PC1_during_the_STS-61_mission_9400368.jpg | ~0,2 phút | Phi hành gia Jeffrey Hoffman cầm cụm camera WFPC1 trong chuyến EVA STS-61. |
| **F15** | image | 1993 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Fish-eye_View_of_the_Hubble_Space_Telescope_and_Earth_(28051099871).jpg | ~0,2 phút | Toàn cảnh góc rộng (fish-eye) Hubble trong khoang hàng Endeavour trên nền Trái Đất (STS-61). Ứng viên mạnh cho cảnh mở / hook. |
| **F16** | image | 1993–1994 | Public Domain (NASA qua Commons — kiểm `extmetadata`) | https://commons.wikimedia.org/wiki/File:Hubble_Images_of_M100_Before_and_After_Mirror_Repair_-_GPN-2002-000064.jpg | ~0,3 phút | Ảnh kinh điển so sánh thiên hà **M100 trước và sau khi sửa gương** — bằng chứng trực quan nhất cho cú lật của tập. |

---

### Đánh giá đủ hay thiếu

- **Tổng ước lượng hiện có:** ~18–25 phút video tư liệu thật (chủ yếu tập trung ở F01, F02, F03, F04–F07) cộng 9 ảnh/sơ đồ lịch sử chất lượng cao. Về **lượng**, nguồn cốt lõi đã **đủ nền tảng** để đạt mức ≥75% tư liệu thật cho tập 15–20 phút (cần 12–15 phút).
- **Các khoảng trống cần bổ sung ngay ở bước 2a (khi gọi API `images-api.nasa.gov` và kiểm trực tiếp):**
  1. **Video phóng STS-61 & clip tách riêng từng chuyến EVA (1–5):** Nên truy vấn trực tiếp `https://images-api.nasa.gov/search?q=STS-61&media_type=video` và `q=STS-31&media_type=video` để lấy thêm các clip NASA gốc (JSC/KSC/GSFC) sạch chữ đài, tránh phụ thuộc hoàn toàn vào 1–2 cuộn tổng hợp.
  2. **Tư liệu giai đoạn 1990 (phát hiện gương lỗi, họp báo NASA, làn sóng chế giễu):** Hiện bảng trên mới có ảnh mài gương (F08–F10) và phóng STS-31 (F03), **chưa có video họp báo NASA tháng 6/1990** hoặc cảnh phòng điều khiển STScI nhận ảnh mờ đầu tiên. Cần tìm thêm trên `images.nasa.gov` / `archive.org` (lưu ý không dùng bản tin CBS/NBC/AP thuộc Tầng C).
  3. **Băng tiếng gốc (O-Ton) không-đất STS-61:** Chưa tìm được file audio tách riêng có URL trực tiếp qua tìm kiếm web. Ở bước 2a cần nghe thử F01/F02 xem có đoạn tiếng không-đất sạch (không nhạc nền, không thuyết minh đè) lúc Claude Nicollier bắt Hubble hoặc lúc lắp COSTAR hay không.
  4. **Phần minh họa kỹ thuật (thuộc quỹ ≤25%):** Lỗi **Reflective Null Corrector** (vòng đệm lệch 1,3 mm khiến mép gương bị mài phẳng hơn 2,2 micron) và cơ chế **quang sai cầu / COSTAR** không có phim quay thật; cần lên kế hoạch dựng minh họa bằng code/Remotion (và sa bàn trước mốc 2:00 theo luật v3).
