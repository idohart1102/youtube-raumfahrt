# QC vòng 1 phương án v4 (Fable 5.2, `claude -p --model claude-fable-5-2`, chỉ đọc, 2026-12-06)
Bản được chấm: research/pipeline-v4-proposal.md tại commit 68e622f. Nguyên văn đầu ra:

**Kết luận vòng 1:** PHẢI SỬA, 73/100, không có lỗi nặng. Phần bắt lỗi tốt và số đo phần lớn đúng, nhưng ước tính token, kết luận phần cứng và vài chỗ chạm quyết định của Sếp cần sửa trước khi trình. Riêng V1 (sửa thiếu dấu phẩy) nên làm ngay, không chờ vòng 2.

Em chỉ đọc, không sửa file nào. Viết tắt: `P:` là `research/pipeline-v4-proposal.md`.

## Số em tự đếm lại

| Số trong đề xuất | Em đếm | Kết quả |
|---|---|---|
| Thiếu dấu phẩy `gemini_run.py:53`, `:58`, từ commit 7553b95 | Đúng hai dòng; `inline()` dòng 163-165 ghi "(CHƯA CÓ)"; lỗi có ở origin/main và 10 worktree | Đúng |
| E001: 46 lượt chương, 10/10 trượt lượt đầu, 67 lượt Neon High | 46; 10/10 (57-78 điểm); 67 | Đúng |
| E002: 32 lượt chương, 8/8 trượt, 47 lượt Neon High, 107 phút | 32; 8/8 (60-80 điểm); 47; 107 phút (3,3 phút/lượt) | Đúng |
| 38 commit chạm luật/skill/`core/` ngày 12-06, 27 chạm `core/` | 38 và 27 | Đúng |
| E005 thumbnail: 14 lượt, 11 trượt | vidIQ 8/5, GPT 3/3, Carbon 3/3 | Đúng |
| E003 bảng phủ 7 lượt GPT, ngoại lệ 2 lần | 7/7 trượt; `override:coverage` 2 dòng | Đúng |
| Ổ còn 27 GB; swap 3,6/5,1 GB | 27 GB; 3,57/5,12 GB; 8 tiến trình claude, 28 codex | Đúng |
| E001 chiếm 14 GB | 14 GB, nằm ở đường dẫn cũ `IDOHART UNIVERSE/.../episodes/E001_*`; trong pollock chỉ 2 MB | Đúng số, thiếu chỗ |
| E002: 1.169 lượt Opus, đọc 490 triệu token "mỗi tập" (P:17, P:40) | Cả phiên pollock: 1.141 lượt, 493 triệu. Từ mở tập tới giao kho lần 1 (00:57): **684 lượt, 356 triệu**. Sau đó 414 lượt, 132 triệu là dựng lại có logo và làm lại thumbnail | **Mốc gốc cao hơn thật khoảng 38%** |
| E005: 260 lượt, 95 triệu | 260 lượt, 95 triệu, trong 81 phút, mới tới kịch bản nháp và thumbnail | Đúng |
| Ngữ cảnh mỗi lượt 300-420 nghìn | Phiên mới bắt đầu ở 81-87 nghìn, lên 530-600 nghìn ở lượt cuối (E003-E005) | Đúng hướng |
| v3 ước 12,9-16,9 giờ cho tập chuẩn | `pipeline-v3-proposal.md:50` | Đúng |
| X1, X2, X3, X5, X7 | `san-xuat-tap/SKILL.md:12`, `pipeline.md:76`, `viet-kich-ban/SKILL.md:20`, `tu-lieu/SKILL.md:12`, `pipeline.md:124` | Đúng |

Em không kiểm được chữ "(CHƯA CÓ)" trong lời nhắc thật: thư mục `qa/runs` của E002 chỉ còn 2 lượt. Kết luận về lỗi dấu phẩy dựa trên code.

## Bảng lỗi

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V4-01 | vừa | Ước token "−70-80%" không vững. Mốc gốc gộp cả phần dựng lại E002. Số lượt Opus v4 (450-650) thấp hơn cả E002 luồng cũ (684), trong khi E005 đã 260 lượt trước bước giọng. | P:40, P:170-174; số đếm ở trên | Lấy mốc 356 triệu. Ước lại lượt theo E003-E005 (em ước 800-1.100 lượt, 150-220 triệu, tức −40-60%). Ghi là khoảng, chờ đo. |
| V4-02 | vừa | Phần cứng chưa "cụ thể" như Sếp yêu cầu. Đề xuất 48-64 GB trong khi chính bản này tính đỉnh 16-20 GB. Không có tên máy, không có giá. Các số "~1,5" và "2-2,5 tập/ngày" không có phép tính dẫn tới. | P:187 ("cần ~16-20 GB lúc đỉnh"), P:186 (ô giá trống), P:164-165 | Tính RAM theo số làn (3, 4, 5 làn cộng render). Nêu mức tối thiểu (32 GB theo số của chính bản này) và mức dư. Ghi cấu hình và giá. Viết rõ phép tính ra 1,5 và 2-2,5. |
| V4-03 | vừa | "Máy chỉ chạy Raumfahrt" là điều kiện của mức 1,5 tập/ngày nhưng nằm trong mục "không tốn tiền". Dừng dự án khác trên máy là việc Sếp quyết. Hạn mức gói Claude, Neon High, GPT khi chạy 3-4 làn cũng chưa tính. | P:164, P:188, P:222; P:59 ("dễ chạm giới hạn gói") nhưng mục 3.2 không dùng | Đưa "máy riêng" vào K1. Thêm một dòng tính hạn mức model cho 2 tập/ngày. |
| V4-04 | vừa | V4 đổi nhịp lô Sếp đã duyệt (5-6 đề mỗi lô, ≥ 7 đề/tuần) thành ≥ 8 đề mỗi lô và sửa luôn skill `quet-song` trong đợt 4A. Cùng nội dung lại nằm ở K4 "không áp". Làn nhanh cũng chưa rõ mở tập thế nào khi `--title-approved` bắt buộc. | P:102, P:205 so với P:232; `decisions.md:198`; `quet-song/SKILL.md:9` | Phần đổi số đề chỉ áp sau khi Sếp quyết K4. Viết rõ đường làn nhanh. |
| V4-05 | vừa | Xung đột mới: luật xoay vòng tính theo "thứ tự chốt tiêu đề". Duyệt lô chốt 8 tiêu đề cùng lúc, thumbnail sớm lại chạy song song, nên "tập ngay trước" không xác định. K2 chưa quyết thì nháp vẫn bị chặn như E004. | `title-thumbnail-rules.md:4`, `:332`; P:102-103, P:230 | Thêm cách chạy tạm không đổi luật: thứ tự trong phiếu lô là thứ tự chốt, gán biến thể cho từng tập ngay ở phiếu lô. |
| V4-06 | vừa | Thumbnail sớm: khi cảnh nền bị bỏ khỏi `edl.json`, signoff chỉ "cảnh báo". Luật đòi mọi lời hứa trên thumbnail được trả trong video. Đổi nền sau khi Sếp đã chọn là thêm một lần chờ Sếp, chưa tính vào thời gian. | P:103, P:206, P:216; `title-thumbnail-rules.md:380`; `tao-thumbnail/SKILL.md:124` | Đổi thành lỗi chặn signoff, cả với con số và sự việc trên thumbnail. Phương án thay phải qua lại đủ cổng và trình lại. Kiểm thêm lượt Carbon sớm có đủ `metadata.md` không. |
| V4-07 | vừa | Phát hành luật 2 lần/ngày không có đường cho luật Sếp chốt trực tiếp. Hôm nay có 4 luật như vậy, có luật áp ngay cho tập đang dựng. Ngoại lệ khẩn chỉ ghi "lỗi máy chặn". | P:112; `decisions.md:201-210`; commit 90cc060, 506fa47, 7d8e0d9 | Thêm làn "Sếp chốt, có hiệu lực ngay", MrBeast ghi tập nào áp. Hai đợt mỗi ngày chỉ cho việc còn lại. |
| V4-08 | vừa | Áp cho E003-E005: V2 và V3 là thay phiên và thay model của worker đang chạy, chưa có điều kiện "chỉ đổi ở ranh giới bước". V12 dùng `heavy.py` của main cho tập đang đóng băng `core_ver`, cần MrBeast quyết theo luật cứng 16. Khóa chỉ có tác dụng khi mọi làn cùng dùng. | P:198-200; AGENTS luật cứng 16 | Ghi: chỉ đổi phiên khi bước hiện tại xong và đã ghi bàn giao. Đưa V12 cho tập cũ vào danh sách M. |
| V4-09 | nhẹ | Hệ quả lỗi dấu phẩy bị nói quá. Brief chấm chương vẫn mang luật Symbolbild và nhịp cảnh. Lỗi có từ 02:40 ngày 12-06, chỉ dính 3 lượt chương và 1 lượt bản cuối của E002 (10:02-10:48), không giải thích 18/18 chương trượt. | P:61; `core/templates/briefs/qc-chapter.md:8-9`; `gates.jsonl` E002 | Sửa câu hệ quả. Ghi rõ bản cuối E002 (89,7) được chấm khi thiếu hai tài liệu. |
| V4-10 | nhẹ | Đổi thứ tự cổng thumbnail chưa chắc bớt lượt Carbon. E005 qua vidIQ (81-89) mà Carbon vẫn trượt 3/3 (70-74 điểm). | P:104; `gates.jsonl` E005 | Rút lý do Carbon trượt vào bảng đối chiếu trước đó. Hạ mức tiết kiệm ước. |
| V4-11 | nhẹ | "Kiến nghị K5" không tồn tại (thực ra là M1). M1 đòi xóa cả media E002 khi Sếp chưa chọn thumbnail E002. | P:188, P:234; `decisions.md:211` | Sửa tham chiếu. Xóa E001 trước, giữ E002 tới khi Sếp chọn. |
| V4-12 | nhẹ | Ghi "tối thiểu 2 tập/ngày" vào AGENTS và lịch gối đầu, trong khi kết luận là máy hiện tại chỉ ~1,5. | P:79, P:204 so với P:45 | Ghi là mục tiêu, kèm điều kiện phần cứng. |
| V4-13 | nhẹ | Sonnet gom lỗi vào `fixlist` có thể làm rơi hoặc nhẹ đi lỗi của Neon High. | P:101 | Opus sửa theo phiếu gốc; `fixlist` chỉ là mục lục trỏ dòng. |
| V4-14 | nhẹ | 6 tiêu chí kênh mẫu chưa ghi nguồn từng tiêu chí. | P:109 | Dẫn dòng trong `reference-dna.md` hoặc phiếu so kênh mẫu. |
| V4-15 | nhẹ | Sót nút thắt có số: máy kiểm bảng phủ 23 lượt (E003) và 18 lượt (E004); thử tên E003 trượt 5/5 lượt Neon High; kế hoạch cảnh E002 105 lượt, 56 trượt. | `status.py metrics` E002-E004 | Thêm vào bảng nút thắt, ghi rõ phần nào chờ đo ở tầng C. |

Em không thấy thay đổi nào bỏ cổng hoặc hạ sàn. Các luật Sếp chốt còn lại đều được giữ: 2 phương án thumbnail, không nhãn AI, không Symbolbild, logo, nhịp cảnh, sàn 75%, nguồn hợp pháp. K2 được đặt đúng vào kiến nghị.

## Chấm điểm

| Phần | Điểm | Lý do |
|---|---|---|
| Bắt lỗi và nút thắt | 24/30 | Tìm ra lỗi máy thật, 13 xung đột kiểm được, số đo đúng. Trừ vì nói quá hệ quả (V4-09) và sót nút thắt (V4-15). |
| Tốc độ và sản lượng | 12/20 | Trung thực ở chỗ nói chưa đo tầng C và không cam kết 2 tập/ngày. Trừ vì V4-01, V4-02, V4-03. |
| Chất lượng video | 19/25 | Giữ đủ cổng, thêm kiểm tra ở kịch bản. Trừ vì V4-06, V4-10, V4-13. |
| Khớp luật và quyết định | 18/25 | Trừ vì V4-04, V4-05, V4-07, V4-08. |

TỔNG: nặng 0, vừa 8, nhẹ 7
ĐIỂM: 73/100
KẾT LUẬN: PHẢI SỬA (sửa 8 lỗi vừa rồi trình vòng 2; V1 sửa dấu phẩy `gemini_run.py:53,58` nên tách ra làm ngay vì E003 sắp tới bước chấm chương)
