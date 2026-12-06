# HANDOFF E005 – bước 3 (kịch bản + bảng phủ), 2026-12-06
- Nhánh `ep/E005-apollo11-landung`, core_ver f00c3ef9ec7a (luồng v4 + bỏ KAPITEL). Chưa có edl/cache/giọng.
- Tiêu đề Sếp chốt: „Apollo 11: Der 26-Jährige, der trotz Alarm „Go“ sagte“. Thumbnail: P1 „ALARM 1202“ / P2 „ABBRUCH ODER WEITER?“ chờ Sếp chọn (goi-dang/thumb-chon.md); KHÔNG giao thumbnail.
- facts.md 74 dòng, cổng facts ĐẠT 95. script_check ĐẠT (~22 phút). Cấu trúc: hồi tưởng buổi mô phỏng 05/07 đặt sau báo động 1202 (ch03).
- oton.yaml o01-o10 (F03 HQ-194 + F06 NASA Mission Audio Day 5). Luật mới 656cd8e: đánh dấu `otons.<id>.speaker: true` cho tối đa 3 lời then chốt khi lập edl (đề xuất o02 Duke „We're Go on that alarm“, o08 Armstrong „The Eagle has landed“, o09 Duke „…turn blue“). Cần merge main + upgrade-core trước kế hoạch cảnh.
- hook.yaml: GPT xếp hạng h2 (F01 31:59, hố bầu dục) hạng 1.
- Bảng phủ: máy ĐẠT ở bản trước (75%), GPT còn SAI ở câu nêu tên Bales/Garman/Houston; bản hiện tại máy 68% vì chuyển các dòng đó sang minh họa → CHỜ MRBEAST QUYẾT (xem tin báo).
- Danh mục cảnh qa/shots.json (F01-F05, F07). F02 và F03 33-43 phút là phòng phóng KSC (không dùng cho Houston). F07 có cảnh Goddard (2:03-2:10). F05 4:08-5:01 là phòng phục dựng 2019 (không dùng). Phát F01 (6 khung/giây) ở tốc độ thực khi dựng để đủ phim hạ cánh.
- Từ điển phát âm E005 đã thêm vào core/lexicon.yaml (chưa thử).
