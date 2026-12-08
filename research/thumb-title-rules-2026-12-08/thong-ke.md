# Bảng thống kê kèm kiểm định (máy tạo, phụ lục của report.md)

- Fisher exact hai phía; q = Benjamini-Hochberg **trong từng bảng** (m in ở đầu bảng; chưa hiệu chỉnh xuyên bảng: kết quả chỉ đạt ở 1 bảng là thăm dò).
- Cảm xúc lần 1 (không mù) chỉ in để tham khảo, **không** đưa vào BH.
- 'MU' = mã hóa lại mù (W3 + L trộn ngẫu nhiên, che nhóm; 3 nhãn: kỳ thú / sốc-nguy hiểm / trung tính); chỉ có cho W3 và L nên bảng D không có dòng MU.
- '(ảnh có chữ)' = tỷ lệ tính trên ảnh có chữ.
- 'TD từ xung đột (gồm nhãn thảm họa)' là tập cha của 'TD nhãn thảm họa'.
- Cột co_so (data.csv) tính mọi con số trên ảnh, kể cả nhãn nhỏ; thumb_so_tu chỉ đếm chữ chính.


## A. Chính: W3 n=17 vs L n=42
(chỉ ảnh có chữ) chu stakes: 7/16 vs 24/38 p=0.235
(chỉ ảnh có chữ) chu lap tieu de: 3/16 vs 8/38 p=1.000
(chỉ ảnh có chữ) so tren thumb: 6/16 vs 21/38 p=0.372
(tham khảo, ngoài BH) lần 1 không mù: tò mò+bí ẩn+kỳ thú 11/17 vs 4/42; sốc+nguy hiểm 4/17 vs 20/42
BH trên m=23 phép so
| Đặc điểm | W3 | L | p Fisher | q (BH) |
|---|---|---|---|---|
| MU: kỳ thú (mã mù) | 9/17 (53%) | 9/42 (21%) | 0.028 | 0.16 |
| MU: sốc/nguy hiểm (mã mù) | 3/17 (18%) | 23/42 (55%) | 0.011 | 0.16 |
| thumb <=4 tu | 13/17 (76%) | 30/42 (71%) | 0.759 | 0.89 |
| chu stakes (ảnh có chữ) | 7/16 (44%) | 24/38 (63%) | 0.235 | 0.58 |
| chu lap tieu de (ảnh có chữ) | 3/16 (19%) | 8/38 (21%) | 1.000 | 1.00 |
| nguon cgi | 8/17 (47%) | 19/42 (45%) | 1.000 | 1.00 |
| mat nguoi | 3/17 (18%) | 17/42 (40%) | 0.132 | 0.43 |
| ghép/chia đôi | 2/17 (12%) | 11/42 (26%) | 0.310 | 0.65 |
| số trên thumb (ảnh có chữ) | 6/16 (38%) | 21/38 (55%) | 0.372 | 0.68 |
| đỏ | 7/17 (41%) | 15/42 (36%) | 0.770 | 0.89 |
| màu chủ đạo cam | 6/17 (35%) | 8/42 (19%) | 0.197 | 0.57 |
| màu chủ đạo vàng | 0/17 (0%) | 11/42 (26%) | 0.024 | 0.16 |
| logo/tên kênh | 7/17 (41%) | 7/42 (17%) | 0.087 | 0.33 |
| TD có số | 7/17 (41%) | 25/42 (60%) | 0.254 | 0.58 |
| TD câu hỏi | 3/17 (18%) | 5/42 (12%) | 0.678 | 0.89 |
| TD hai vế | 10/17 (59%) | 21/42 (50%) | 0.578 | 0.83 |
| TD nhãn thảm họa | 3/17 (18%) | 12/42 (29%) | 0.516 | 0.83 |
| TD từ xung đột (gồm nhãn thảm họa) | 3/17 (18%) | 20/42 (48%) | 0.042 | 0.19 |
| TD lõi <=55 | 7/17 (41%) | 22/42 (52%) | 0.567 | 0.83 |
| TD lõi 45-70 | 9/17 (53%) | 22/42 (52%) | 1.000 | 1.00 |
| TD tên trong 40 ký tự | 13/17 (76%) | 30/42 (71%) | 0.759 | 0.89 |
| TD IN HOA | 5/17 (29%) | 2/42 (5%) | 0.017 | 0.16 |
| đề chết chóc | 5/17 (29%) | 19/42 (45%) | 0.382 | 0.68 |

## B. Bỏ video âm mưu/UFO/giải thích chung/tin tức: W3 bỏ ngoài thể loại n=11 vs L bỏ ngoài thể loại n=42
(chỉ ảnh có chữ) chu stakes: 7/10 vs 24/38 p=1.000
(chỉ ảnh có chữ) chu lap tieu de: 2/10 vs 8/38 p=1.000
(chỉ ảnh có chữ) so tren thumb: 5/10 vs 21/38 p=1.000
(tham khảo, ngoài BH) lần 1 không mù: tò mò+bí ẩn+kỳ thú 6/11 vs 4/42; sốc+nguy hiểm 4/11 vs 20/42
BH trên m=23 phép so
| Đặc điểm | W3 bỏ ngoài thể loại | L bỏ ngoài thể loại | p Fisher | q (BH) |
|---|---|---|---|---|
| MU: kỳ thú (mã mù) | 6/11 (55%) | 9/42 (21%) | 0.056 | 0.36 |
| MU: sốc/nguy hiểm (mã mù) | 3/11 (27%) | 23/42 (55%) | 0.175 | 0.58 |
| thumb <=4 tu | 9/11 (82%) | 30/42 (71%) | 0.706 | 1.00 |
| chu stakes (ảnh có chữ) | 7/10 (70%) | 24/38 (63%) | 1.000 | 1.00 |
| chu lap tieu de (ảnh có chữ) | 2/10 (20%) | 8/38 (21%) | 1.000 | 1.00 |
| nguon cgi | 7/11 (64%) | 19/42 (45%) | 0.327 | 0.75 |
| mat nguoi | 1/11 (9%) | 17/42 (40%) | 0.075 | 0.36 |
| ghép/chia đôi | 1/11 (9%) | 11/42 (26%) | 0.421 | 0.88 |
| số trên thumb (ảnh có chữ) | 5/10 (50%) | 21/38 (55%) | 1.000 | 1.00 |
| đỏ | 5/11 (45%) | 15/42 (36%) | 0.728 | 1.00 |
| màu chủ đạo cam | 6/11 (55%) | 8/42 (19%) | 0.049 | 0.36 |
| màu chủ đạo vàng | 0/11 (0%) | 11/42 (26%) | 0.094 | 0.36 |
| logo/tên kênh | 2/11 (18%) | 7/42 (17%) | 1.000 | 1.00 |
| TD có số | 3/11 (27%) | 25/42 (60%) | 0.090 | 0.36 |
| TD câu hỏi | 2/11 (18%) | 5/42 (12%) | 0.626 | 1.00 |
| TD hai vế | 6/11 (55%) | 21/42 (50%) | 1.000 | 1.00 |
| TD nhãn thảm họa | 3/11 (27%) | 12/42 (29%) | 1.000 | 1.00 |
| TD từ xung đột (gồm nhãn thảm họa) | 3/11 (27%) | 20/42 (48%) | 0.313 | 0.75 |
| TD lõi <=55 | 4/11 (36%) | 22/42 (52%) | 0.501 | 0.96 |
| TD lõi 45-70 | 5/11 (45%) | 22/42 (52%) | 0.745 | 1.00 |
| TD tên trong 40 ký tự | 10/11 (91%) | 30/42 (71%) | 0.257 | 0.74 |
| TD IN HOA | 3/11 (27%) | 2/42 (5%) | 0.054 | 0.36 |
| đề chết chóc | 5/11 (45%) | 19/42 (45%) | 1.000 | 1.00 |

## C. W3 chỉ kênh nhỏ: W3 kênh <100K n=9 vs L n=42
(chỉ ảnh có chữ) chu stakes: 6/8 vs 24/38 p=0.694
(chỉ ảnh có chữ) chu lap tieu de: 1/8 vs 8/38 p=1.000
(chỉ ảnh có chữ) so tren thumb: 4/8 vs 21/38 p=1.000
(tham khảo, ngoài BH) lần 1 không mù: tò mò+bí ẩn+kỳ thú 7/9 vs 4/42; sốc+nguy hiểm 1/9 vs 20/42
BH trên m=23 phép so
| Đặc điểm | W3 kênh <100K | L | p Fisher | q (BH) |
|---|---|---|---|---|
| MU: kỳ thú (mã mù) | 6/9 (67%) | 9/42 (21%) | 0.013 | 0.10 |
| MU: sốc/nguy hiểm (mã mù) | 0/9 (0%) | 23/42 (55%) | 0.003 | 0.06 |
| thumb <=4 tu | 7/9 (78%) | 30/42 (71%) | 1.000 | 1.00 |
| chu stakes (ảnh có chữ) | 6/8 (75%) | 24/38 (63%) | 0.694 | 0.91 |
| chu lap tieu de (ảnh có chữ) | 1/8 (12%) | 8/38 (21%) | 1.000 | 1.00 |
| nguon cgi | 4/9 (44%) | 19/42 (45%) | 1.000 | 1.00 |
| mat nguoi | 2/9 (22%) | 17/42 (40%) | 0.455 | 0.86 |
| ghép/chia đôi | 1/9 (11%) | 11/42 (26%) | 0.666 | 0.91 |
| số trên thumb (ảnh có chữ) | 4/8 (50%) | 21/38 (55%) | 1.000 | 1.00 |
| đỏ | 4/9 (44%) | 15/42 (36%) | 0.711 | 0.91 |
| màu chủ đạo cam | 4/9 (44%) | 8/42 (19%) | 0.188 | 0.62 |
| màu chủ đạo vàng | 0/9 (0%) | 11/42 (26%) | 0.177 | 0.62 |
| logo/tên kênh | 2/9 (22%) | 7/42 (17%) | 0.651 | 0.91 |
| TD có số | 3/9 (33%) | 25/42 (60%) | 0.268 | 0.71 |
| TD câu hỏi | 2/9 (22%) | 5/42 (12%) | 0.592 | 0.91 |
| TD hai vế | 5/9 (56%) | 21/42 (50%) | 1.000 | 1.00 |
| TD nhãn thảm họa | 1/9 (11%) | 12/42 (29%) | 0.417 | 0.86 |
| TD từ xung đột (gồm nhãn thảm họa) | 1/9 (11%) | 20/42 (48%) | 0.064 | 0.37 |
| TD lõi <=55 | 2/9 (22%) | 22/42 (52%) | 0.147 | 0.62 |
| TD lõi 45-70 | 6/9 (67%) | 22/42 (52%) | 0.487 | 0.86 |
| TD tên trong 40 ký tự | 8/9 (89%) | 30/42 (71%) | 0.417 | 0.86 |
| TD IN HOA | 4/9 (44%) | 2/42 (5%) | 0.006 | 0.07 |
| đề chết chóc | 2/9 (22%) | 19/42 (45%) | 0.277 | 0.71 |

## D. W kênh nhỏ mọi tuổi: W kênh nhỏ (mọi tuổi) n=30 vs L n=42
(chỉ ảnh có chữ) chu stakes: 6/13 vs 24/38 p=0.338
(chỉ ảnh có chữ) chu lap tieu de: 3/13 vs 8/38 p=1.000
(chỉ ảnh có chữ) so tren thumb: 4/13 vs 21/38 p=0.199
(tham khảo, ngoài BH) lần 1 không mù: tò mò+bí ẩn+kỳ thú 15/30 vs 4/42; sốc+nguy hiểm 2/30 vs 20/42
BH trên m=21 phép so
| Đặc điểm | W kênh nhỏ (mọi tuổi) | L | p Fisher | q (BH) |
|---|---|---|---|---|
| thumb <=4 tu | 26/30 (87%) | 30/42 (71%) | 0.157 | 0.30 |
| chu stakes (ảnh có chữ) | 6/13 (46%) | 24/38 (63%) | 0.338 | 0.51 |
| chu lap tieu de (ảnh có chữ) | 3/13 (23%) | 8/38 (21%) | 1.000 | 1.00 |
| nguon cgi | 8/30 (27%) | 19/42 (45%) | 0.141 | 0.30 |
| mat nguoi | 9/30 (30%) | 17/42 (40%) | 0.458 | 0.64 |
| ghép/chia đôi | 3/30 (10%) | 11/42 (26%) | 0.131 | 0.30 |
| số trên thumb (ảnh có chữ) | 4/13 (31%) | 21/38 (55%) | 0.199 | 0.35 |
| đỏ | 5/30 (17%) | 15/42 (36%) | 0.110 | 0.30 |
| màu chủ đạo cam | 8/30 (27%) | 8/42 (19%) | 0.567 | 0.74 |
| màu chủ đạo vàng | 2/30 (7%) | 11/42 (26%) | 0.059 | 0.30 |
| logo/tên kênh | 9/30 (30%) | 7/42 (17%) | 0.251 | 0.41 |
| TD có số | 11/30 (37%) | 25/42 (60%) | 0.094 | 0.30 |
| TD câu hỏi | 2/30 (7%) | 5/42 (12%) | 0.692 | 0.85 |
| TD hai vế | 21/30 (70%) | 21/42 (50%) | 0.145 | 0.30 |
| TD nhãn thảm họa | 4/30 (13%) | 12/42 (29%) | 0.157 | 0.30 |
| TD từ xung đột (gồm nhãn thảm họa) | 6/30 (20%) | 20/42 (48%) | 0.025 | 0.26 |
| TD lõi <=55 | 16/30 (53%) | 22/42 (52%) | 1.000 | 1.00 |
| TD lõi 45-70 | 16/30 (53%) | 22/42 (52%) | 1.000 | 1.00 |
| TD tên trong 40 ký tự | 21/30 (70%) | 30/42 (71%) | 1.000 | 1.00 |
| TD IN HOA | 9/30 (30%) | 2/42 (5%) | 0.006 | 0.12 |
| đề chết chóc | 6/30 (20%) | 19/42 (45%) | 0.044 | 0.30 |

## E. Tầng đề chết chóc: W3 n=5, L n=19
tò mò+bí ẩn: W3 1/5  L 1/19  p=0.380
tò mò+bí ẩn+kỳ thú: W3 1/5  L 1/19  p=0.380
mat nguoi: W3 1/5  L 6/19  p=1.000
sốc+nguy hiểm: W3 3/5  L 12/19  p=1.000
chu stakes: W3 2/5  L 12/19  p=0.615
TD từ xung đột (gồm nhãn thảm họa): W3 3/5  L 15/19  p=0.568
số trên thumb: W3 1/5  L 10/19  p=0.327

## E. Tầng đề không chết chóc: W3 n=12, L n=23
tò mò+bí ẩn: W3 7/12  L 3/23  p=0.015
tò mò+bí ẩn+kỳ thú: W3 10/12  L 3/23  p=0.000
mat nguoi: W3 2/12  L 11/23  p=0.139
sốc+nguy hiểm: W3 1/12  L 8/23  p=0.121
chu stakes: W3 5/12  L 12/23  p=0.725
TD từ xung đột (gồm nhãn thảm họa): W3 0/12  L 5/23  p=0.141
số trên thumb: W3 5/12  L 11/23  p=1.000

W3 off: [1, 21, 38, 45, 47, 57] L off: []
W3 subs: [565, 601, 1520, 1520, 15300, 15300, 59400, 59400, 63600, 104000, 267000, 267000, 332000, 756000, 1910000, 2290000, 2620000]
W3 median words (có chữ) 3.0 breakout 3.435 thoi luong 17.5
L median words (có chữ) 3.5 breakout 3.21 thoi luong 13.775

## F. Cấp kênh (mỗi kênh 1 video đầu tiên): W3 14 kênh, L 37 kênh
MU: kỳ thú (mã mù): 7/14 vs 8/37 p=0.083
MU: sốc/nguy hiểm (mã mù): 3/14 vs 20/37 p=0.058
tò mò+bí ẩn+kỳ thú: 8/14 vs 3/37 p=0.001
mat nguoi: 3/14 vs 15/37 p=0.326
TD nhãn thảm họa: 3/14 vs 11/37 p=0.730
số trên thumb: 4/14 vs 17/37 p=0.346

## E2. Phân tầng đề, mã mù (cấp video)
đề chết chóc MU: kỳ thú (mã mù): 1/5 vs 5/19 p=1.000
đề chết chóc MU: sốc/nguy hiểm (mã mù): 3/5 vs 13/19 p=1.000
đề không chết chóc MU: kỳ thú (mã mù): 8/12 vs 4/23 p=0.007
đề không chết chóc MU: sốc/nguy hiểm (mã mù): 0/12 vs 10/23 p=0.007
W3 view/tháng trung vị 16227
L view/tháng trung vị 64.0
đề không chết chóc + đúng thể loại MU: kỳ thú (mã mù): 5/6 vs 4/23 p=0.005
đề không chết chóc + đúng thể loại MU: sốc/nguy hiểm (mã mù): 0/6 vs 10/23 p=0.068
W3 kênh: ['Heavens to Scale', 'Kosmos Aktuell', 'Leos Königreich', 'Mission Unendlichkeit', 'National Geographic Deutschland', 'Niklas Kolorz', 'Quarks Science Cops', 'Simplicissimus', 'TheSimplySpace', 'Tiefe & Ferne', 'WELT Space', 'ZDFheute Nachrichten', 'tagesschau', 'vince']
kappa kỳ thú lần1 vs mù (0.62, 50, 59)
kappa sốc/nguy hiểm lần1 vs mù (0.86, 55, 59)
