# E008: ảnh và tài liệu bổ sung (2026-12-10)

Đã khai trong `footage.yaml`, file ở `media/raw/`. Tổng khoảng 26 MB. Không sửa `edl.json`.

| mã | file | nội dung thấy trong ảnh (đã mở xem) | năm | dùng cho mục nào |
|---|---|---|---|---|
| F120 | F120-Roman-primary-mirror-inspection-Bente-Eegholm.jpg (3840 px) | Gương chính 2,4 m nhìn rõ mặt gương, thanh đỡ gương phụ bọc đen, kỹ thuật viên áo phòng sạch soi gương, logo NASA Goddard phía sau | 2024 | 1: gương chính |
| F121 | F121-Roman-optics-system-primary-mirror-at-base.jpg (2048×2560, ảnh dọc) | Cả cụm quang học đang treo, gương chính ở đáy, ống chắn giữa, dây đỏ | 2024 | 1: gương chính |
| F122 | F122-NRO-headquarters-Chantilly-aerial-at-night.jpg (3600×2400) | Ảnh chụp đêm từ trên không: trụ sở NRO, bãi xe, xa lộ. CC0, Trevor Paglen | 2013 | 3: trụ sở NRO |
| F123 | F123-KH-8-GAMBIT-3-reconnaissance-satellite-in-museum.jpg (2569 px) | Vệ tinh trinh sát KH-8 GAMBIT-3 trưng ở bảo tàng Không quân Mỹ | 2016 | 3: vệ tinh trinh sát giải mật |
| F124 | F124-KH-8-GAMBIT-3-Agena-D-satellite-control-section.jpg (5380 px) | Cận cảnh khối điều khiển Agena D của KH-8: bình khí, dây, loa phụt xanh | 2016 | 3: vệ tinh trinh sát giải mật |
| F125 | F125-NASA-Administrator-Jim-Bridenstine-official-portrait.jpg | Chân dung chính thức Jim Bridenstine, cờ Mỹ, nền xanh | 2019 | 2: Bridenstine |
| F126 | F126-Julie-McEnery-talk-at-Kennedy-2026-07-21.jpg (bản ~large) | Julie McEnery đứng thuyết trình, slide "A Solar System", bục NASA | 2026 | 2: McEnery |
| F127 | F127-Julie-McEnery-on-panel-NASA-HQ-2026-06-05.jpg (bản ~large) | Ba người ngồi tọa đàm; McEnery là người **bên phải**, đang cầm micro nói | 2026 | 2: McEnery |
| F128 | F128-Roman-focal-plane-assembly-18-detectors.jpg (3840 px) | Khối mặt phẳng tiêu của WFI, 18 đầu dò ánh tím, tay kỹ thuật viên, logo Goddard | 2024 | 5: WFI; 6: cảm biến ảnh |
| F129 | F129-Roman-WFI-detector-array-engineering-test-unit.jpg (1333 px, dưới 1600) | 18 đầu dò xanh xếp 6×3. Đây là **bản thử kỹ thuật, không phải bản bay** | 2021 | 5: WFI |
| F130 | F130-AFTA-WFIRST-briefing-2013-02-14-NRO-gift.pdf | Bản thuyết trình NASA. Trang 2: "2012 NASA announces receipt of two 2.4m telescopes (June)". Trang 5: "NRO's Gift to NASA and Astrophysics" | 2013 | 4: hai kính NRO chuyển giao |
| F131 | F131-NASA-FY2026-budget-request-briefing-Roman-line-p20.pdf | Tài liệu đề xuất ngân sách NASA FY2026. Bìa ghi "Technical Supplement". Trang 20: "$157M to support final integration and testing of the Roman Space Telescope" | 2025 | 4: ngân sách FY2026 |

## Lưu ý trước khi dựng
- **F130, F131 là PDF, chưa dùng trực tiếp làm cảnh được** (cảnh `doc` cần file ảnh). Cần xuất trang ra PNG: F130 trang 5 (hoặc 2), F131 trang 20. Phiên này không đổi được: máy không có `pdftoppm`, lệnh `sips` không được duyệt (và `sips` chỉ xuất trang 1).
- **F130 trang 3** có ảnh thân kính ghi nguồn Exelis (nhà thầu): đừng dùng trang đó.
- **F131 là đề xuất chính thức (05/2025), không phải bản nháp rò rỉ (04/2025)** mà lời đọc ở ch05 kể. Tài liệu này vẫn cấp 157 triệu USD cho Roman, nên **không đặt nó dưới câu "Roman soll gestrichen werden" / "auf der Streichliste"**. Nó cũng giải được điểm còn ngờ F45 trong `facts.md`: Opus nên xem lại.
- **F123, F124** là vệ tinh KH-8 trong bảo tàng, không phải hai kính được tặng: nếu dùng thì khai `stand_in`, không để lời khẳng định đây là chúng.
- **F120, F121** là gương của Roman sau khi sửa lại (2024), không phải hiện trạng lúc NRO tặng (2012).

## Không lấy được hoặc đã bỏ
- Trang thông cáo NASA 20.05.2020 (đặt tên Roman) và trang tưởng niệm 2018: là trang web, không có PDF; chụp màn hình bằng Chrome chạy ẩn không được duyệt. Link thông cáo 2020: https://www.nasa.gov/news-release/nasa-telescope-named-for-mother-of-hubble-nancy-grace-roman/
- Ảnh WFI ở Ball Aerospace trên Wikimedia Commons (SVS14460): gắn nhãn PD nhưng mô tả ghi "Credit: Ball Aerospace" (nhà thầu), quyền chưa chắc nên không dùng. Vì vậy **chưa có ảnh bộ tản nhiệt**.
- Oliver Krause / PAM tại MPIA: tìm trên Commons không thấy ảnh có giấy phép rõ, bỏ.
- Nancy Grace Roman: không thêm, tập đã có F85 (thập niên 1960) và F40-F43 (2017).
