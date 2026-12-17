# Gói phiên Opus: brief · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **1,910 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 176 |  |
| raw.md tóm tắt | 1,734 |  |
| Danh sách nghi gộp (Neon + GPT) | 0 | chưa có |
| brief.md hiện tại | 0 | chưa có |
| facts.md hiện tại | 0 | chưa có |

## Đề đã duyệt
- topic: Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden
- angle: Gỡ huyền thoại bị bỏ rơi trên vũ trụ; bài toán kỹ thuật động cơ đẩy RCS quá nhiệt & rò heli, căng thẳng quản trị rủi ro NASA-Boeing, đưa Starliner hạ cánh không người lái 09/2024, chuyển Butch Wilmore & Suni Williams sang Crew-9 (SpaceX) trở về 03/2025, kết nối mạch thời sự Starliner-1 chuẩn bị bay lại đầu năm 2027
- length_group: 22-26
- skin: raumzeugen
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## raw.md tóm tắt
# Số liệu thô tập E012 — `raw.md`
> **Ghi chú kiểm tra đầu vào (tuân thủ quy tắc vai `research`)**:
---
## 1. Dữ kiện chính thức theo mã (`F01` – `F46`)
### A. Bối cảnh hợp đồng Commercial Crew & chuỗi trục trặc trước CFT (2014–2023)
- **F01**: Ngày 16/09/2014, NASA trao hai hợp đồng giá cố định (*fixed-price contracts*) thuộc chương trình Commercial Crew Transportation Capability (CCtCap) để chở phi hành gia lên Trạm Vũ trụ Quốc tế (ISS): Boeing nhận **4,2 tỷ USD** cho
### B. Chuẩn bị phóng, rò rỉ heli ban đầu và hành trình lên ISS (05–06/2024)
- **F07**: Tàu Starliner thực hiện sứ mệnh **Crew Flight Test (CFT)** là khoang tàu số 3 (Spacecraft 3, từng bay OFT-1), được phi hành gia Suni Williams đặt tên là ***Calypso*** vào tháng 12/2019 để vinh danh tàu nghiên cứu đại dương *RV Ca
### C. Thử nghiệm White Sands, vật lý Teflon trong hộp "doghouse" & xung đột NASA–Boeing (07–08/2024)
- **F18**: Vì Module Dịch vụ không có lá chắn nhiệt và sẽ bị vứt bỏ cháy rụi trên Thái Bình Dương trước khi khoang lái hạ cánh, các kỹ sư **không bao giờ có thể thu hồi phần cứng lỗi về mặt đất để khám nghiệm**, buộc NASA và Boeing phải giữ
### D. Tiếng "ping sonar" bí ẩn & chuyến hạ cánh không người lái của *Calypso* (08–09/2024)
- **F26**: Ngày **31/08/2024**, chỉ 6 ngày trước khi Starliner tách trạm, Butch Wilmore gọi về Houston và đưa micro sát chiếc loa bên trong khoang tàu Starliner để truyền về một âm thanh đập nhịp kỳ lạ giống hệt **tiếng định vị thủy âm tàu 
### E. Gỡ huyền thoại "bị bỏ rơi": 9 tháng trên ISS & trở về cùng SpaceX Crew-9 (09/2024–03/2025)
- **F30**: Trái với tít báo giật gân rằng hai phi hành gia "bị mắc kẹt không có đường về" (*stranded / abandoned*), lý do NASA không phóng riêng một tàu Dragon rỗng lên đón ngay lập tức là bài toán vận hành trạm chuẩn mực: phóng riêng một c
### F. Kết luận điều tra "Type-A Mishap" & lộ trình thời sự Starliner-1 bay lại đầu năm 2027 (2025–2027)
- **F37**: Ngày **24/11/2025**, NASA và Boeing chính thức ký sửa đổi hợp đồng Commercial Crew (*contract modification*): cắt giảm số chuyến bay vận hành cam kết của Boeing từ **6 chuyến xuống còn 4 chuyến** (2 chuyến còn lại chuyển thành qu
### G. Dữ kiện phục vụ góc DACH (Đức – Áo – Thụy Sĩ / ESA / DLR)
- **F42**: Trong 9 tháng gắn bó với Expedition 71/72 trên ISS, Butch Wilmore và Suni Williams làm việc thường xuyên bên trong phòng thí nghiệm châu Âu **ESA Columbus**, thực hiện các quy trình bảo trì và thí nghiệm vi trọng lực của châu Âu 
---
## 2. Lời trích nguyên văn có thể dùng trong kịch bản
1. **Butch Wilmore** (Chỉ huy Starliner CFT, gọi bộ đàm ngay sau khi móc khóa ghép nối cứng vào ISS sau 5 lỗi động cơ RCS, **06/06/2024**):
2. **Butch Wilmore** (Mô tả lại khoảnh khắc căng thẳng nhất trên buồng lái ngày 06/06/2024 khi mất liên tiếp động cơ đẩy tiếp cận trục V-bar của ISS, trả lời phỏng vấn chuyên sâu tháng **03–04/2025**):
3. **Bill Nelson** (Giám đốc NASA, họp báo công bố quyết định đưa Starliner về không người lái tại Trung tâm Vũ trụ Johnson, **24/08/2024**):
4. **Steve Stich** (Giám đốc Chương trình Phi hành đoàn Thương mại của NASA — CCP Manager, họp báo **24/08/2024** giải thích lý do kỹ thuật từ chối phương án của Boeing):
5. **Butch Wilmore** (Bác bỏ trực diện huyền thoại truyền thông/chính trị về việc "bị bỏ rơi trên vũ trụ", trả lời từ Trạm ISS tháng **02/2025** & họp báo tại Houston ngày **31/03/2025**):
6. **Suni Williams** (Họp báo trực tuyến từ Trạm ISS ngày **13/09/2024**, một tuần sau khi nhìn Starliner rời trạm không có mình):
7. **Butch Wilmore** (Họp báo hậu sứ mệnh tại NASA JSC ngày **31/03/2025**, thẳng thắn nhận một phần trách nhiệm về mình cùng Boeing và NASA):
8. **Jared Isaacman** (Giám đốc NASA, thông cáo công bố Báo cáo điều tra PIT dày hơn 300 trang và phân loại sự cố Type-A Mishap, **02/2026**):
---
## 3. Băng tiếng gốc có thật (O-Ton / Public Domain NASA Audio & Broadcast Timestamps)
> **Lưu ý về nguồn AFJ**: *Apollo Flight Journal (AFJ)* và *Apollo Lunar Surface Journal (ALSJ)* của NASA History chỉ lưu băng đàm thoại kỷ nguyên Apollo (1961–1975). Đối với sứ mệnh hiện đại Starliner CFT / Crew-9 (2024–2025), toàn bộ băng
- **OT01 — Giây đếm ngược & rời bệ phóng Atlas V N22 (05/06/2024, 14:52:15 UTC)**:
---
## 4. Chi tiết kỹ thuật & hậu trường ít người biết (tạo chiều sâu "Điều mới" cho tập)
1. **Nghịch lý "chiếc hộp giữ ấm tự bóp nghẹt chính nó" (Thiết kế "Doghouse")**: Các hộp "doghouse" trên Module Dịch vụ ban đầu được bọc cách nhiệt cực kỹ để bảo vệ đường ống hydrazine/NTO **không bị đóng băng** trong cái lạnh âm độ của vũ 
---
## 5. Góc DACH (Đức – Áo – Thụy Sĩ) dành riêng cho khán giả tiếng Đức
1. **Sự đối lập trực diện với Module Dịch vụ Châu Âu từ Bremen & Lampoldshausen (Đức)**:
---
## 6. Đánh dấu chỗ các nguồn mâu thuẫn / dễ nhầm cần khóa chặt ở `facts.md`
- **`[MÂU THUẪN NGUỒN 1]` — Kế hoạch ban đầu: "8 ngày" hay "10 ngày" hay "1–2 tuần"?**
