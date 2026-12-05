# E002: bảng phủ tư liệu theo đoạn lời (bước 2a, Opus xem, 2026-12-05)
- **Cách đọc mốc**: lấy từ ảnh ghép `qa/preview/<Id>.jpg`, mỗi ô 15 giây; ô thứ i ứng với giây i×15. Ảnh ghép không có mốc giờ in trên ảnh vì ffmpeg của máy thiếu bộ lọc drawtext.
- Mốc ở đây là **ước tính ±15 giây**. Pha 1 (`dung-tap`) phải chọn mốc cắt chính xác.
- Cổng ảnh ghép của GPT 6.2 sol chạy ở bước 4c, khi đã có `edl.json`, sau bước giọng.

## Tư liệu sau khi dọn
| Id | Nội dung dùng được | Khung hình | Ghi chú |
|---|---|---|---|
| F01 | Phim chính AEC "High Altitude Weapons Effects" (1962). Gồm: bản đồ Thái Bình Dương, Johnston, Thor trên bệ, quả cầu lửa, đồ họa từ trường, thẻ "D.O.D. Objectives", thẻ "Communications Blackout" ghi tên STAR FISH, KING FISH, BLUE GILL, thẻ "Beta Trapping", trực thăng vớt mảnh, biển báo phóng xạ | 1104×589 | Một số quả cầu lửa chưa rõ thuộc vụ nào: ghi "Symbolbild" nếu không khớp |
| F02 | USAF Dominic, in năm 1965, cảnh quay 1962. Đoạn Johnston và Thor khoảng 15:00-20:00 | 678×442 | Phần lớn là đảo Christmas (thả bom): **không** dùng cho Fishbowl |
| F04 | JTF-8 Johnston Island. Gồm: không ảnh Johnston, tổ phóng Douglas, Thor phóng đêm, Thor bị phá hủy trên trời (khoảng 7:15-9:45), **cháy trên bệ** (khoảng 10:00-10:45, Bluegill Prime), biển báo và tẩy xạ (khoảng 12:30-12:45) | 320×240 | Chỉ dùng trong khung hoặc khung ghép |
| F05 | Interim Report Starfish (0:00-7:45, Johnston, phóng đêm khoảng 4:00-4:45). Cực quang **có thẻ tên**: STAR FISH SAMOA (khoảng 7:15), MAUNA LOA (khoảng 10:30, nhìn từ Hawaii), TONGATAPU (khoảng 11:00). KING FISH và TIGHT ROPE có thẻ tên ở phần sau | 400×300 | Đúng vụ, đúng nơi: nguồn quý nhất của ch03 và ch04 |
| F07 | Thor IRBM 1956-1959: xưởng Douglas, phóng ở Cape Canaveral | 480×360 | Chỉ cho câu "Thor là tên lửa tầm trung", không gán là Johnston |
| F08 | Hoạt hình SRI/DNA: tầng điện ly, đường sức từ (khoảng 14:00-14:15), cực quang xanh, **đường dây và thiết bị điện** (khoảng 16:30-17:00) | 400×300 | Năm làm phim chưa chắc (dấu DNA, lập năm 1971): chỉ dùng như đồ họa giải thích |
| F12 | Hoạt hình: vệ tinh trong vùng bức xạ, đường truyền tín hiệu (khoảng 8:15-9:30) | 400×300 | Như F08 |
| F09 | Telstar: hoạt hình, pin Mặt Trời, quả cầu, **Delta phóng đêm** (0:45-1:15), phòng điều khiển, radome Andover (2:00-2:15), hình TV nhận được (2:30-2:45) | 640×480 | Tắt tiếng gốc |
| F10 | Kennedy họp báo truyền qua Telstar (0:15-1:00) | 1280×720 | Chỉ 0:00-1:15; tắt tiếng |
| F11, F13 | NASA 2016-2017: hoạt hình vành đai bức xạ, Trái Đất, vệ tinh | HD | Đồ họa hiện đại, chỉ dùng cho phần hôm nay và phần giải thích; bỏ logo Goddard ở cuối |
| A01 | Kennedy 26/07/1963: o01 (91,6 s, 15,6 s), o02 (1486,9 s, 9,0 s) | âm thanh | Lời nói kiểm theo American Presidency Project |
| ~~F06~~ | Đã loại và xóa: bản sao kém của F01 | | Ghi nhật ký ở log.md |

## Phủ theo 45 đoạn lời (`script.de.md`)
- **Có video đúng chủ đề: 35/45 đoạn.**
- **Có video mang tính minh họa ("Symbolbild"): 3/45 đoạn** (22, 31, 36).
- **Còn thiếu video: 7/45 đoạn** (7, 38, 39, 40, 41, 42, 43), tổng khoảng 136 giây lời.

| Đoạn | Chương | Nội dung | Tư liệu dự kiến | Trạng thái |
|---|---|---|---|---|
| 1-3 | ch00 | Honolulu, tên lửa, đầu đạn, vệ tinh ngày mai | F05 Mauna Loa (bầu trời Hawaii), F04 hoặc F05 phóng đêm, F01 bản đồ, F09 quả cầu Telstar | ĐẠT |
| 4 | ch00 | Tin 11/2026 | F13, F11 (Trái Đất và vành đai hôm nay, có nhãn hiện đại) | ĐẠT (video hiện đại) |
| 5 | ch00 | Câu nói rõ giọng tổng hợp | F01 hoặc F05 cảnh lưu trữ | ĐẠT |
| 6 | ch01 | Liên Xô thử lại 1961 | F01 hoặc F02 mở đầu (bản đồ, máy bay) | ĐẠT (gián tiếp) |
| 7 | ch01 | Tsar Bomba 50 Mt | Không có phim Liên Xô hợp pháp | **THIẾU**: thẻ số liệu hoặc đồ họa |
| 8 | ch01 | Kennedy 03/1962, Dominic | F10 Kennedy (07/1962, cùng năm, không nói ngày), F02 | ĐẠT |
| 9-10 | ch01 | Fishbowl, câu hỏi radar, thử 1958 | F01 thẻ "D.O.D. Objectives" (khoảng 5:45-6:15), thẻ Teak, Orange, Yucca 1958 (khoảng 4:45), radar | ĐẠT |
| 11-12 | ch02 | Johnston, xa dân, ban đêm, máy quay | F04, F01 không ảnh Johnston, F07 Thor, F01 máy quay | ĐẠT |
| 13-15 | ch02 | Bluegill mất dấu, Starfish vỡ ở giây 59, plutonium, thợ lặn | F04 Thor phá hủy trên trời (khoảng 7:15-9:45), F01 trực thăng, biển, mảnh trên bãi (khoảng 13:30-14:15) | ĐẠT |
| 16-17 | ch02-ch03 | Starfish Prime phóng, 27 tên lửa đo, tàu Liên Xô | F05 Interim Report (phóng đêm), F01 tên lửa đo, tàu | ĐẠT |
| 18-19 | ch03 | Ánh sáng ở Hawaii, Kwajalein | F05 STAR FISH MAUNA LOA, cực quang | ĐẠT (đúng vụ) |
| 20-21 | ch03 | Đèn đường, EMP | F01 thẻ "Communications Blackout – STAR FISH" (khoảng 16:30), F08 hoạt hình đường dây | ĐẠT |
| 22 | ch04 | Vợ chồng Neff ở New Zealand | F01 bản đồ Thái Bình Dương (Samoa, Tonga), F05 Tongatapu | Symbolbild (không có cảnh New Zealand) |
| 23-24 | ch04 | Cực quang, đường sức từ | F05 Samoa và Tongatapu, F08 đường sức (khoảng 14:00) | ĐẠT |
| 25-26 | ch04 | Vành đai nhân tạo, bài học | F01 thẻ "Beta Trapping" (khoảng 19:00), F11, F13 | ĐẠT |
| 27-29 | ch05 | Telstar phóng, Andover, 23/07, Kennedy | F09 (phóng, radome, TV), F10 Kennedy | ĐẠT (đúng vụ) |
| 30 | ch05 | Telstar hỏng | F12 hoạt hình vệ tinh trong bức xạ, F09 hoạt hình | ĐẠT (hoạt hình) |
| 31 | ch05 | Ariel 1, TRAAC, Transit | F12 hoạt hình vệ tinh | Symbolbild (chưa có hình riêng từng vệ tinh) |
| 32 | ch06 | Bluegill Prime cháy bệ, tẩy xạ | F04 cháy bệ (khoảng 10:00-10:45), biển báo và tẩy xạ (khoảng 12:30-12:45) | ĐẠT (đúng vụ) |
| 33-35 | ch06 | Urraca, Bluegill lần 4, Kingfish từ Oahu, Longmire | F05 thẻ KING FISH và cảnh nổ, F01 thẻ BLUE GILL | ĐẠT |
| 36 | ch06 | Liên Xô K-3 trên Kazakhstan | F08 hoạt hình đường dây (khoảng 16:30-17:00) cộng bản đồ | Symbolbild |
| 37 | ch06 | Biển và đất liền | F01 biển hoặc bản đồ | ĐẠT |
| 38 | ch07 | Vụ thử cuối 11/1962, đàm phán | F05 thẻ TIGHT ROPE và cảnh nổ (Tightrope) | ĐẠT cho câu đầu; đàm phán **THIẾU** |
| 39-41 | ch07 | Kennedy 26/07/1963 (o01, o02), ký 05/08/1963 | Ảnh Nhà Trắng (phạm vi công cộng, Commons, kiểm khi dựng), tiếng A01 | **THIẾU video**: ảnh tĩnh |
| 42 | ch07 | Hiệp ước Không gian 1967, Điều IV | Thẻ chữ Điều IV; ảnh UN Photo **không** dùng (có bản quyền) | **THIẾU**: đồ họa |
| 43 | ch07 | 2024, 2026 | Không có phim hợp pháp (không dùng tin truyền hình) | **THIẾU**: đồ họa hoặc F13 |
| 44 | ch07 | Hơn 10.000 vệ tinh | F11, F13 | ĐẠT (hiện đại) |
| 45 | ch07 | Telstar vẫn bay | F09 hoạt hình Telstar | ĐẠT |

## Kết luận của Opus
- Tỉ lệ video ước tính khoảng 85% (khoảng 2,3 phút trong khoảng 17 phút là ảnh tĩnh hoặc đồ họa). Đạt luật 1, không cần ảnh AI.
- Phim thô gốc vượt xa nhu cầu:
  - Chỉ riêng đoạn đúng chủ đề ở F01, F04, F05 và F09 đã có hơn 100 cảnh 2-5 giây không lặp.
  - Tập 15-20 phút cần khoảng 150-250 cảnh.
- Cần làm ở Pha 1:
  - Tìm ảnh tĩnh phạm vi công cộng: Kennedy ký Hiệp ước cấm thử 07/10/1963 (Nhà Trắng); Ariel 1, TRAAC, Transit (NASA, Hải quân).
  - Mốc cắt chính xác.
  - Nhãn "Symbolbild" cho đoạn 22, 31, 36 và cho các quả cầu lửa chưa rõ thuộc vụ nào.

## Bài học E001: kế hoạch hình 6 phút đầu (2026-12-05, sau khi sửa kịch bản, bản 17,2 phút)
| Mốc (ước) | Đoạn lời | Hình dự kiến | Loại |
|---|---|---|---|
| 0:00-0:24 | Honolulu 8/7/1962, sân thượng, đảo, tên lửa vừa phóng | F05 STAR FISH MAUNA LOA (bầu trời Hawaii), F01 bản đồ Thái Bình Dương (khoảng 0:15-0:30), F05 phóng đêm (khoảng 4:00-4:45) | video |
| 0:24-0:33 | **o03** tiếng gốc F05 („Starfish Prime was ready…“) | Chính đoạn F05 250-259 s (Thor rời bệ) | video + tiếng gốc |
| 0:33-1:00 | 1,4 Mt, 400 km, vệ tinh ngày mai | F01 quả cầu sáng Starfish (giây 420), F09 quả cầu Telstar (khoảng 0:30) | video |
| 1:00-1:42 | Tin 11/2026; „ein kurzer Hinweis“ | F13, F11 (NASA hiện đại, vành đai và Trái Đất); không dùng hình đài truyền hình | video hiện đại |
| 1:42-2:54 | Liên Xô thử lại, Kennedy 1962, Dominic, Fishbowl, câu hỏi radar | F02 (máy bay, chuẩn bị 1962), F01 thẻ „D.O.D. Objectives“ (khoảng 5:45-6:15), radar F01 | video |
| 2:54-3:01 | **o04** tiếng gốc F05 („How feasible…“) | F05 127-134 s (đúng đoạn phim) | video + tiếng gốc |
| 3:01-3:17 | Thử 1958 | F01 thẻ Teak, Orange, Yucca (khoảng 4:45) | video |
| 3:17-4:18 | Johnston, xa dân, ban đêm, Bluegill phóng, radar mất dấu | F04 không ảnh Johnston, F07 Thor, F04 tổ phóng Douglas (khoảng 8:00) | video |
| 4:18-4:29 | **o05** tiếng gốc F04 (Bluegill bị phá hủy) | F04 458-469 s (Thor bị phá hủy trên trời) | video + tiếng gốc |
| 4:29-5:22 | Starfish hỏng ở giây 59, plutonium, thợ lặn, „Prime“ | F04 khoảng 7:15-9:45, F01 trực thăng, mảnh vỡ trên bãi (khoảng 13:30-14:15) | video |

- **Tỉ lệ 6 phút đầu: khoảng 100% video chuyển động, 0 ảnh tĩnh.**
  - Đoạn Tsar Bomba (đoạn duy nhất thiếu video ở phút thứ 2) đã bỏ khỏi kịch bản.
  - Các đoạn thiếu video còn lại (hiệp ước 1963, 1967, tin 2024-2026) đều ở chương 7, sau phút 14.
- **Không lặp đoạn tư liệu** trong 6 phút đầu: quả cầu F01 giây 420 dùng một lần ở 0:33-1:00; thumbnail lấy cùng khung là chuyện khác, không tính.
- **Tiếng gốc** ở 0:24, 2:54, 4:18 (trước đây tiếng gốc đầu tiên ở 14:45).
