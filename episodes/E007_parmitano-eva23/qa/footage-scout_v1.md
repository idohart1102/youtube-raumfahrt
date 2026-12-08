### Báo cáo kiểm kê tư liệu — Tập E007 (`parmitano-eva23`)
- **Chủ đề:** Luca Parmitano – EVA-23 ngày 16/07/2013: Nước trong mũ bảo hộ ngoài ISS (Expedition 36, bộ đồ EMU 3011, cảnh báo bị bỏ qua từ EVA-22 ngày 09/07/2013, báo cáo NASA MIB 2014).
- **Nhóm độ dài:** 22–26 phút (mục tiêu ≥ 75% tư liệu thật ≈ 16,5–19,5 phút; cả 6 phút đầu ≥ 75%; ~200–400 cảnh không lặp).
- **Lưu ý phạm vi kiểm tra:** Hiện chưa có file media nào trong `media/raw/`, và phiên này không tải/xem/nghe trực tiếp file (chỉ tra cứu nguồn công khai). Các cột **Phút dùng được**, **độ dài thực tế** và **nhiễu băng / chữ đài TV** dưới đây là ước lượng sơ bộ, **chưa xem/nghe trực tiếp** — cần xác minh bằng `footage.py probe` và soi hình sau khi tải.
- **Băng tổ bay tử nạn:** **Không có** (`death_audio: false` cho toàn bộ tập, vì không có người tử nạn).

---

### Bảng kiểm kê nguồn tư liệu đề xuất

| Id đề xuất | Loại | Năm | Giấy phép | Link | Phút dùng được (ước) | Ghi chú |
|---|---|---|---|---|---|---|
| F01 | video | 2013 | Public Domain (NASA — Tầng A; kiểm mô tả loại tư liệu bên thứ ba) | `https://images.nasa.gov/` (API: `https://images-api.nasa.gov/search?q=Expedition+36+EVA+23+Parmitano&media_type=video`) | 8–12 phút | Kho chính video US EVA-23 (16/07/2013): camera mũ bảo hộ (helmet cam) của Chris Cassidy và camera ngoài ISS. **Chưa xem trực tiếp**; cần kiểm chữ đài NASA TV / thanh tiêu đề để crop nếu có. Bỏ tiếng nếu là bản dựng có nhạc. |
| F02 | video | 2013 | Public Domain (NASA — Tầng A) | `https://www.youtube.com/@NASAgovVideo` (tìm: *"Space Station Spacewalk Ended Early for Malfunction NASA"*, *"EVA 23: Lessons Learned"*, họp báo NASA 2013–2014) | 6–10 phút | Video chính thức của NASA Video / NASA Johnson về diễn biến hủy EVA-23 và giải trình kỹ thuật. **Chưa xem trực tiếp**; lưu `--write-info-json` làm bằng chứng; tắt tiếng gốc nếu có nhạc nền, chỉ giữ tiếng không-đất thật. |
| F03 | video | 2013 | Public Domain (NASA — Tầng A) | `https://images.nasa.gov/` (API: `https://images-api.nasa.gov/search?q=Expedition+36+EVA+22+July+9+2013&media_type=video`) | 5–8 phút | Video US EVA-22 (09/07/2013, kéo dài 6h07p) — bối cảnh cảnh báo bị bỏ qua 1 tuần trước EVA-23. Đúng thời đại 2013, cùng tổ bay Parmitano & Cassidy. **Chưa xem trực tiếp**. |
| F04 | video | 2013 | Public Domain (NASA — Tầng A) | `https://images.nasa.gov/` (API: `https://images-api.nasa.gov/search?q=Expedition+36+ISS+Earth&media_type=video`) | 4–6 phút | Cảnh quay ISS, khoang khí Quest Airlock, cánh tay Canadarm2 và Trái Đất từ Expedition 36 (2013) để làm cảnh chuyển, bối cảnh bóng tối Trái Đất (orbital night). **Chưa xem trực tiếp**. |
| F05 | audio | 2013 | Public Domain (NASA — Tầng A; **bắt buộc** kiểm `licenseurl` qua `archive.org/metadata/Expedition36`) | `https://archive.org/details/Expedition36` | 3–5 phút (trích đoạn O-Ton) | Băng tiếng gốc không-đất (Space-to-Ground `.wav`) của Expedition 36, gồm đoạn Parmitano báo nước sau đầu và Houston ra lệnh hủy EVA-23. **Chưa nghe trực tiếp**; cần kiểm độ rõ tiếng và lọc nhiễu. `death_audio: false`. |
| F06 | doc | 2014 | Public Domain (NASA — Tầng A) | `https://www.nasa.gov/sites/default/files/files/Suit_Water_Intrusion_Mishap_Investigation_Report.pdf` | 1–2 phút (trang tài liệu + ảnh/sơ đồ gốc có chuyển động camera) | Báo cáo chính thức NASA MIB (*ISS EVA Suit Water Intrusion High Visibility Close Call*, Case `S-2013-199-00005`). Nguồn dữ kiện gốc (`facts.md`) + ảnh thật bộ tách nước/lọc bị tắc của EMU 3011 + sơ đồ mạch nước làm mát. |
| F07 | image | 2013 | Public Domain (NASA — Tầng A) | `https://commons.wikimedia.org/wiki/Category:Luca_Parmitano` (ví dụ: `File:ISS-36_EVA-3_(h)_Luca_Parmitano.jpg`, `File:ISS-36_EVA-2_t_Luca_Parmitano.jpg`) & chuỗi `ISS036-E-*` trên `images.nasa.gov` | 2–3 phút (ảnh thật có pan/zoom) | Ảnh chụp thật độ phân giải cao trong khoang Quest trước EVA-23 và trên Canadarm2 trong EVA-22. Kiểm `extmetadata` từng file trên Commons trước khi tải. |
| F08 | doc / diagram | 2013–2018 | Public Domain (NASA — Tầng A) | `https://commons.wikimedia.org/wiki/File:Extravehicular_Mobility_Unit.svg`, `https://commons.wikimedia.org/wiki/File:Spacesuit_EMU_Extravehicular_Visor_Assembly_diagram.png`, `https://www.lpi.usra.edu/lunar/artemis/NASA-EMU-Data-Book-JSC-E-DAA-TN55224.pdf` | 1–2 phút (tham chiếu cho minh họa/sa bàn) | Sơ đồ cấu tạo bộ đồ EMU, mũ bảo hộ và hệ thống hỗ trợ sự sống (LSS). Dùng làm tài liệu gốc hoặc tham chiếu bắt buộc khi dựng sa bàn dòng nước rò rỉ trong mũ. |
| F09 | 3d-model | 2013+ | NASA 3D Resources (Tầng A; không dùng logo NASA, không ngụ ý bảo trợ) | `https://github.com/nasa/NASA-3D-Resources` (mô hình ISS & EMU) | 1–2 phút (minh họa/sa bàn — không tính vào sàn 75%) | Mô hình 3D chính thức của NASA để chụp PNG nền trong dựng sa bàn lộ trình quay về khoang Quest trong bóng tối Trái Đất. |
| F10 | video | 2013 | **Tầng B — CC BY-SA 3.0 IGO** (chỉ lấy mục ghi rõ CC; ghi công đầy đủ trong mô tả) | `https://www.esa.int` (tìm sứ mệnh *Volare* / *Luca Parmitano EVA 23* có nhãn `CC BY-SA 3.0 IGO`) | 1–3 phút (dự phòng, dùng clip ngắn) | Phỏng vấn Parmitano & Cassidy giải thích sự cố. **Cảnh báo:** loại ngay mọi mục ESA không ghi CC BY-SA 3.0 IGO (Tầng C). Bỏ tiếng nếu có nhạc. |

---

### Đánh giá: Đủ hay thiếu?

- **Kết luận: ĐỦ tư liệu thật để đạt chuẩn ≥ 75%** cho tập 22–26 phút (cả tập lẫn 6 phút đầu), **không cần xin hạ sàn tư liệu (`floor_override`)**.
- **Lý do:**
  1. Sự kiện diễn ra năm 2013 trên ISS — thời kỳ HD của NASA TV và camera mũ bảo hộ — nên kho video thật (`F01`–`F04`) và ảnh thật chuỗi `ISS036-E-*` (`F07`) rất dày, ước tính trên **23–36 phút** video/ảnh gốc hợp pháp, đủ cắt 200–400 cảnh không lặp.
  2. Có sẵn băng tiếng gốc không-đất (`F05`) và báo cáo điều tra NASA MIB 2014 (`F06`) chứa ảnh chụp cận cảnh linh kiện hỏng (bộ tách nước bị tắc), giúp phần phân tích kỹ thuật vẫn giữ được tỷ lệ tư liệu thật cao.
  3. Phần **~25% minh họa/sa bàn** (nước tích tụ trong mũ ở trạng thái không trọng lực, đường đi của nước từ vòng làm mát vào lỗ thông khí, lộ trình mò mẫm trong bóng tối về khoang Quest) có sẵn sơ đồ gốc (`F08`) và mô hình 3D NASA (`F09`) làm tham chiếu đúng chi tiết.
- **Việc cần làm ngay ở bước tải (`tu-lieu`):**
  1. Gọi API `images-api.nasa.gov` tải trực tiếp các bản `~orig` / `~large.mp4` sạch (ưu tiên hơn bản phát sóng YouTube có chữ đài NASA TV).
  2. Kiểm `archive.org/metadata/Expedition36` xác nhận `licenseurl` là Public Domain trước khi tải băng tiếng gốc `F05`, và xác định chính xác mốc giờ (GMT ngày 16/07/2013) của EVA-23.
  3. Tuyệt đối **không lấy** bản re-upload từ kênh bên thứ ba trên YouTube hay mục ESA không có nhãn `CC BY-SA 3.0 IGO`.
