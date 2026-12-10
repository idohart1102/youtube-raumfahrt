# Lỗi plan_lint cần sửa của ch09 (giờ tập = giây tuyệt đối)

- ch09_s06: đoạn F12 1380.5+6.4 s nguồn không nằm trọn trong một cảnh danh mục đã mô tả (vắt qua điểm cắt của phim gốc, hoặc chưa mô tả)
- ch09_s07: đoạn F12b 4.8+5.5 s nguồn không nằm trọn trong một cảnh danh mục đã mô tả (vắt qua điểm cắt của phim gốc, hoặc chưa mô tả)
- ch09_s14: đoạn F24 109.1+4.1 s nguồn không nằm trọn trong một cảnh danh mục đã mô tả (vắt qua điểm cắt của phim gốc, hoặc chưa mô tả)
- ch09_s17: cảnh tài liệu phải có focus phóng ≥ 2.2 bắt đầu trong 1.5 s đầu (đẩy vào dòng được kể; tờ nhỏ giữa nền đen là hình chết) (rà khuôn mẫu M7)
- ảnh F104 dùng 2 lần (ch08_s07, ch09_s16): mỗi ảnh tĩnh hoặc sa bàn chỉ 1 lần cả tập (sổ lỗi 41; thật cần thì ghi reuse_ok)
- ch09_s14 và ch01_s09: dùng chồng đoạn F24 112.4s (luật 1; nếu thật cần thì ghi reuse_ok kèm lý do)
- ch09_s07 và ch09_s08: dùng chồng đoạn F12b 10.2s (luật 1; nếu thật cần thì ghi reuse_ok kèm lý do)
- ch09_s06 và ch09_s07: hình gần như trùng (100% khung): hai bản sao của cùng cuộn phim, hoặc phim gốc tự lặp cú máy ở mốc khác (luật 1; E001 Mặt Trăng F01/F02, E002 vòng khói F01 3 lần); đổi một cảnh hoặc ghi reuse_ok (có GPT xác nhận)
- ch09_s06 và ch09_s08: hình gần như trùng (100% khung): hai bản sao của cùng cuộn phim, hoặc phim gốc tự lặp cú máy ở mốc khác (luật 1; E001 Mặt Trăng F01/F02, E002 vòng khói F01 3 lần); đổi một cảnh hoặc ghi reuse_ok (có GPT xác nhận)

## Cảnh báo liên quan
- ch09_s01: không đọc được img/subj_telescope_tube.png để kiểm va chạm chữ ↔ vật (v5.9): chạy prep_assets.py rồi plan_lint lại
- ch09_s01: không đọc được img/subj_telescope_tube.png để kiểm va chạm chữ ↔ vật (v5.9): chạy prep_assets.py rồi plan_lint lại
- ch09_s02: không đọc được img/subj_telescope_tube.png để kiểm va chạm chữ ↔ vật (v5.9): chạy prep_assets.py rồi plan_lint lại
- ch09_s04: không đọc được img/subj_telescope_tube.png để kiểm va chạm chữ ↔ vật (v5.9): chạy prep_assets.py rồi plan_lint lại
- ch09_s09: không đọc được img/subj_telescope_covered.png để kiểm va chạm chữ ↔ vật (v5.9): chạy prep_assets.py rồi plan_lint lại

## Thời lượng hiện tại từng cảnh (s)
ch09_s01=7.2 ch09_s02=13.9 ch09_s03=2.8 ch09_s04=8.1 ch09_s05=4.5 ch09_s06=6.4 ch09_s07=5.5 ch09_s08=3.1 ch09_s09=17.4 ch09_s10=6.5 ch09_s11=7.3 ch09_s12=1.8 ch09_s13=2.9 ch09_s14=4.1 ch09_s15=5.3 ch09_s16=5.6 ch09_s17=5.8 ch09_s18=4.5 ch09_s19=6.5 ch09_s20=22.4

## Đoạn/ảnh CHƯƠNG KHÁC đã dùng (không được dùng lại, kể cả chồng giây)
F01: 2101-2108, 2161-2169, 2033-2040, 100-108, 535-537, 1838-1844, 1830-1836, 1783-1790, 1870-1876, 1799-1804, 573-579, 46-48, 41-46, 35-40, 1053-1061, 2208-2215, 2260-2266, 897-901, 618-626, 973-979, 905-911, 1220-1225, 1227-1231, 2153-2159, 2113-2118, 520-524, 711-714, 666-668, 1885-1893, 2247-2251, 2253-2258
F01a: 6-19, 19-21, 0-5
F01b: 7-22
F01c: 6-21
F04: 30-34, 119-124, 70-77, 98-101, 275-281, 140-144, 42-55, 181-184, 377-384
F06a: 0-5, 5-18
F07: 72-74
F08: 76-80
F09: 7-10
F10: 7-12
F101: ảnh
F102: ảnh
F103: ảnh
F104: ảnh
F105: ảnh
F106: ảnh
F108: ảnh
F110: ảnh
F12a: 31-37, 18-31, 5-17
F16: 52-53, 56-58, 64-68, 69-74, 26-30, 44-47, 18-21, 22-26, 31-36
F17: 53-54, 56-57, 58-60
F22: 358-359
F23: 91-96, 40-43, 53-57, 82-86, 45-49, 62-66, 31-34, 22-26, 29-31, 97-101
F24: 70-72, 64-67, 43-46, 179-183, 172-176, 146-149, 166-170, 90-93, 105-108, 160-164, 138-140, 76-78, 34-38, 112-115, 143-146, 132-134, 184-185, 159-160, 120-122, 101-105, 116-118, 149-151, 186-187, 188-192, 39-40, 72-76, 84-88, 47-49, 62-64, 24-29, 29-32, 41-43, 51-55, 157-158, 56-58, 68-70
F25: 93-95, 79-82, 45-47, 47-49, 30-34, 97-99, 23-25, 73-75, 87-91, 77-79, 75-77, 55-57, 91-93, 53-55, 61-63, 37-41, 49-52, 27-29
F26: 20-23, 143-146, 15-17, 129-133, 34-38, 136-138, 153-157, 134-136, 54-56, 77-79, 166-168, 30-32, 138-141, 148-152, 48-52, 168-171, 93-96, 100-105, 44-47, 56-58, 97-100, 60-68, 162-165, 116-119, 90-92, 112-115, 25-27, 68-72, 80-83, 84-87, 120-123, 124-128, 72-75
F27: 97-103, 73-77, 234-237, 104-108, 48-54, 301-308, 126-133, 118-123, 168-174, 181-189, 133-137, 140-143, 111-116, 90-95, 197-203, 154-158, 161-166, 212-218, 220-226, 227-234, 293-298, 189-197, 204-212, 242-245, 317-323
F28: 76-82
F29: 11-17, 88-94, 68-72, 94-100, 6-10, 56-64, 1-5
F30: 0-4
F31: 93-96
F40: ảnh
F41: ảnh
F43: ảnh
F45: ảnh
F46: ảnh
F47: ảnh
F48: ảnh
F52: ảnh
F56: ảnh
F62: ảnh
F63: ảnh
F64: ảnh
F66: ảnh
F69: ảnh
F72: ảnh
F74: ảnh
F75: ảnh
F82: ảnh
F84: ảnh
F85: ảnh