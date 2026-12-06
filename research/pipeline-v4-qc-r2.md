# QC vòng 2 phương án v4 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-06)
Bản được chấm: research/pipeline-v4-proposal.md tại commit 6fdd7ab. Nguyên văn đầu ra:

**Kết luận vòng 2:** DUYỆT có điều kiện, 82/100, không có lỗi nặng. Cả 15 mục vòng 1 đã được sửa. Còn 2 lỗi vừa phải sửa trước khi áp: V1 chưa lên main, và mức "~1,5 tập/ngày" trên máy dùng chung trái với chính bảng RAM của bản này.

Em chỉ đọc, không sửa file nào. `P:` là `research/pipeline-v4-proposal.md` tại 6fdd7ab. Hai việc em không làm được vì bị chặn quyền lệnh: chạy `status.py metrics` (em đếm thẳng từ `qa/gates.jsonl` và `qa/gemini_runs.jsonl`) và đo lại máy (RAM, swap, ổ, số tiến trình giữ số vòng 1). Số token theo phiên em không đếm lại, dùng số vòng 1.

## Số em tự đếm lại

| Số trong đề xuất | Em đếm | Kết quả |
|---|---|---|
| V1 đã sửa trên nhánh rà soát (P:2, P:281) | `core/scripts/gemini_run.py:53`, `:58` ở nhánh này đã có dấu phẩy. `origin/main` vẫn thiếu ở cả hai dòng; 9 worktree còn lỗi (wahoo, tuna, leatherjacket, pollock, cunner, filefish, pompano, saithe, stingaree) | Đúng, nhưng chưa tới tập nào |
| E001: 46 lượt chương, 10/10 trượt lượt đầu, 67 lượt Neon High | 46 lượt (37 trượt); lượt đầu 57-78, 10/10 trượt; Neon High 8+11+46+1+1 = 67 | Đúng |
| E002: 32 lượt chương, 8/8 trượt, 47 lượt Neon High | 32 lượt (22 trượt); lượt đầu 60-80, 8/8 trượt; Neon High 6+4+1+32+2+2 = 47 | Đúng |
| V1 dính 3 lượt chương và bản cuối 89,7 của E002, 10:02-10:48 (P:22) | ch00 10:02, ch01 10:22, ch07 10:30, bản cuối lượt 2 10:48 (89,7) | Đúng |
| E002 `plan-lint` 82 lượt (36 trượt), ảnh ghép 22 (20 trượt) | 82/36 và 22/20 | Đúng |
| E003 bảng phủ 25 lượt máy, 7 lượt GPT, 2 ngoại lệ; thử tên 5/5 trượt | Máy 25 (7 trượt); GPT nay 8/8 trượt; ngoại lệ nay 3; thử tên 5/5 | Đúng lúc đo, đã trôi |
| E004 bảng phủ 21 lượt máy, GPT 4/4 trượt | Máy 21 (6 trượt); GPT nay 6/6 trượt | Đúng lúc đo, đã trôi |
| E005 thumbnail 14 lượt, 11 trượt | vidIQ 8/5, GPT 3/3, Carbon 3/3 | Đúng |
| E002 Carbon 6 lượt (P:66) | Nay 7 lượt (lượt 7 lúc 12:00, ĐẠT 86) | Đã trôi |
| E003 "qua cổng kịch bản, đang thử tên/giọng" (P:221) | Cổng kịch bản lượt 2 ĐẠT 88 (11:49), lượt 3 KHÔNG ĐẠT 86 với 2 lỗi nặng (12:17); `can_sep: true` | **Đã cũ** |
| Bảng làn: 2,1 / 3,6 / 2,8 / 4,8 (P:165-169) | L × 24 × u / W ra đúng từng ô | Đúng phép tính |
| RAM: 14,9 / 15,85 / 16,8 / 17,75 GB (P:175-178) | Cộng lại đúng | Đúng phép tính |
| Việc nặng 2,3-2,8 giờ mỗi tập (P:162) | 135-168 phút | Đúng |
| Token 120-220 triệu, −40-65% (P:41) | 800-1.100 lượt × 150-200 nghìn = 120-220 triệu; so 356 triệu là −38% tới −66% | Đúng |
| Tổng giờ luồng 9-12 giờ (P:131) | Cộng P1-P8: 8,5-12,3 giờ | Đúng |
| Giá máy 1.200 và 2.000 USD (P:207-208) | Khớp giá niêm yết Mỹ em nhớ (1.199 và 1.999 USD); em không tra mạng | Đúng theo trí nhớ |
| Nguồn 6 tiêu chí, mật độ SFX (P:112) | `vs-reference-prompt.md:4-6`, `:8`; `craft-playbook.md:292`; `plan_lint.py:208-212` đang là cảnh báo | Đúng |
| Nhịp lô, luật 3.4, Điều 9 dòng 7 | `decisions.md:198`; `title-thumbnail-rules.md:332`; `channel-dna.md:103` | Đúng |

## Kiểm các mục vòng 1

| Mã | Kết quả | Ghi chú |
|---|---|---|
| V4-01 | đã xong | Mốc 356 triệu, ghi là khoảng chờ đo (P:41, P:186-193) |
| V4-02 | đã xong, sinh lỗi mới | Có phép tính, cấu hình, giá. Lỗi mới: V4-17, V4-18 |
| V4-03 | đã xong | Máy riêng vào K1 (P:252). Hạn mức model mới nêu nhu cầu, chưa có trần; chấp nhận vì repo không có số |
| V4-04 | đã xong, sinh lỗi mới | Giữ nhịp lô, số đề ở K4. Lỗi mới: V4-20 |
| V4-05 | đã xong | V5b khớp `title-thumbnail-rules.md:332`. Còn kẽ hở nhỏ: V4-23 |
| V4-06 | đã xong | Signoff chặn; `metadata.md` nháp khớp vai `qc-thumbnail` (`gemini_run.py:55`). Còn sót: V4-22 |
| V4-07 | đã xong | V14a (P:115) |
| V4-08 | đã xong, sinh lỗi mới | Ranh giới bước, M6. Lỗi mới: V4-21 |
| V4-09 | đã xong | Khớp số em đếm |
| V4-10 | xong một phần | Đã hạ mức tiết kiệm, nhưng dẫn sai checklist: V4-19 |
| V4-11 | đã xong | M1 giữ E002; dòng hoãn xóa (`decisions.md:211`) không ghi "Sếp quyết" nên thuộc quyền MrBeast |
| V4-12 | đã xong | P:227 |
| V4-13 | đã xong | P:103 |
| V4-14 | đã xong | Tiêu chí 4-6 chỉ dựa một phiếu E002; chấp nhận vì có đo E006-E008 (P:242) |
| V4-15 | đã xong | N6 đủ số |
| V1 | xong trên nhánh, chưa lên main | V4-16 |

## Bảng lỗi

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V4-16 | vừa | V1 vẫn "chờ cùng đợt đẩy lên main". Main và 9 worktree còn lỗi. E003-E005 chỉ nhận V1 qua `upgrade-core` M3, kéo theo cả V7, V9, V10 và khóa nặng vào tập đang chạy. Vòng 1 em đã đề nghị tách. | P:2, P:281, P:221; `origin/main` `gemini_run.py:53,58` | Đưa riêng bản sửa một dòng lên main ngay, theo làn "lỗi máy" của V14. M3 chỉ cần nhận V1; phần còn lại MrBeast quyết riêng. |
| V4-17 | vừa | "~1,5 tập/ngày" trên M2 dùng chung trái với bảng RAM: 2 làn dùng chung cần 17,9 GB, ghi "không". Còn 1 làn thì công thức ra 0,7-1,2. Khoảng "1,4-2,4" lấy từ hàng 2 làn. K1 dùng số này làm phương án "không mua", nên Sếp có thể quyết sai. | P:43, P:175, P:181, P:209, P:252 | Ghi mức dùng chung là khoảng 1 tập/ngày (0,7-1,2), hoặc nêu rõ điều kiện để chạy được 2 làn. Sửa cùng số ở tóm tắt, mục 4, K1. |
| V4-18 | nhẹ | "Đồng hồ ≤ 14 giờ" trái với u = 35-45%: làm thật 9-12 giờ ở u đó là 20-34 giờ đồng hồ mỗi tập. Mẫu số của u (1.807 và 1.240 phút) cũng không khớp đồng hồ mở → kho (17 giờ 25, 9 giờ 44). | P:40, P:164 | Ghi rõ u đo trên khoảng nào. Chọn một trong hai: sửa mốc đồng hồ, hoặc sửa u rồi tính lại số làn. |
| V4-19 | nhẹ | V6 dẫn "checklist Carbon dùng" ở `qc-checklist.md` mục Thumbnail, nhưng mục đó chỉ có 2 dòng. Bảng tự kiểm đã có sẵn và E005 vẫn trượt Carbon 3/3, nên "Carbon 1-2 lượt" chưa có căn cứ. `check_title.py --thumb` không có trong danh sách máy đợt 4A. | P:107, P:229; `qc-checklist.md:54-55`; `tao-thumbnail/SKILL.md:107,127,131` | Dẫn đúng bảng bước 5 của `tao-thumbnail`. Ghi rõ dòng nào thêm mới (chữ lặp tiêu đề, ảnh nền đúng thời điểm). Thêm `check_title.py` vào danh sách máy. |
| V4-20 | nhẹ | Làn nhanh "giữ cách hiện hành, mở với `title_pending`", nhưng tên này không có trong code. Chưa có máy chặn viết kịch bản khi tiêu đề chưa duyệt. | P:104; `new_episode.py:37,60` | Ghi là việc mới và đưa vào danh sách máy 4A, hoặc bỏ tên và tả đúng cách đang làm. |
| V4-21 | nhẹ | M3 cho `upgrade-core` "trước 4e", còn V14b chỉ cho khi "chưa vào 4b". Hai mốc lệch nhau trong cùng bản. | P:115, P:221, P:257 | Thống nhất một mốc; ghi M3 là ngoại lệ có lý do theo luật cứng 16. |
| V4-22 | nhẹ | Signoff chặn nguồn thumbnail chỉ từ E006, trong khi E004 và E005 đã trình thumbnail sớm, trước khi có `edl.json`. Bảng áp không giao việc kiểm tay cho hai tập này. | P:105, P:222-223, P:229 | Thêm vào bảng áp: Opus đối chiếu nguồn ảnh nền với `edl.json` ở bước chốt mắt của E004, E005. |
| V4-23 | nhẹ | V5b dựa vào "biến thể dự kiến" trong phiếu lô. Tập làn nhanh không có phiếu lô, và biến thể dự kiến có thể đổi khi thấy tư liệu. Hai tập làm thumbnail cùng lúc vẫn có thể đụng nhau. | P:106 | Ghi giữ chỗ vào sổ biến thể ngay khi bắt đầu phiên thumbnail; đổi biến thể thì ghi lại trước khi dựng. |
| V4-24 | nhẹ | Bảng "đang ở đâu" đã cũ (E003, xem bảng đếm). Ô `step` của E003-E005 đều ghi `2-tu-lieu` dù E003 đã tạo giọng, nên bảng làn của `doctor.py` sẽ sai nếu đọc ô này. | P:114, P:221; `status.yaml` E003-E005 | Đo lại bảng áp lúc áp. Bảng làn suy bước từ `gates.jsonl`, hoặc các skill phải cập nhật `step`. |
| V4-25 | nhẹ | Lệch chữ: tóm tắt ghi "14 thay đổi", bảng có 15 (thêm V5b). RAM tính Remotion 4 luồng, V12 ghi 3 ban ngày và 6 ban đêm; mức 6 luồng chưa tính RAM trên máy 16 GB. Đổi giao kho sang Sonnet chưa nêu sửa `pipeline.md:63,90,174`. | P:30, P:113, P:172, P:227 | Sửa số đếm; tính RAM cho 6 luồng hoặc chỉ bật trên máy mới; thêm ba dòng `pipeline.md` vào đợt 4A. |

Em không thấy thay đổi nào bỏ cổng, hạ sàn hay chuyển quyền của Sếp. Duyệt đề và tiêu đề, 2 phương án thumbnail, không nhãn AI, không Symbolbild, logo, nhịp cảnh, sàn 75%, dọn media, nguồn hợp pháp đều giữ. K1-K4 đặt đúng chỗ. Phạm vi E002-E005 đúng ràng buộc: E002 không áp, E003-E005 chỉ đổi ở ranh giới bước.

## Chấm điểm

| Phần | Điểm | Lý do |
|---|---|---|
| Bắt lỗi và nút thắt | 26/30 | Số đo khớp, nút thắt đủ, hệ quả V1 đã nói đúng mức. Trừ vì bảng hiện trạng đã cũ và V4-19. |
| Tốc độ và sản lượng | 14/20 | Có phép tính làn, RAM, giá; trung thực là chưa đo tầng C. Trừ vì V4-17, V4-18. |
| Chất lượng video | 21/25 | Giữ đủ cổng, thêm 6 tiêu chí, SFX thành lỗi, signoff chặn. Trừ vì V4-16 (người chấm vẫn thiếu tài liệu tới khi lên main), V4-22. |
| Khớp luật và quyết định | 21/25 | Không đổi luật Sếp chốt, phân quyền đúng. Trừ vì V4-20, V4-21, V4-23, V4-25. |

TỔNG: nặng 0, vừa 2, nhẹ 8
ĐIỂM: 82/100
KẾT LUẬN: DUYỆT (điều kiện trước khi áp: đưa riêng bản sửa V1 lên main ngay theo V4-16; sửa mức sản lượng máy dùng chung ở tóm tắt, mục 3.2, mục 4 và K1 theo V4-17; đo lại bảng áp E003-E005 lúc áp; 8 lỗi nhẹ sửa chữ trong đợt 4A, không cần vòng 3)
