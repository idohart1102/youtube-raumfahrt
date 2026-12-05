# QC vòng 4b phương án v3: nhịp hình mở đầu (Fable 5.2, `claude -p --model claude-fable-5-2`, 2026-12-06)
Bản được chấm: mục 2.9 của research/pipeline-v3-proposal.md tại commit 74c8e86. Nguyên văn đầu ra:

**Kết luận:** mục 2.9 làm đúng lệnh (2) và (3) của Sếp và máy kiểm được thật; riêng lệnh (1) "hình đẹp nhất" thì máy chưa kiểm được như đang viết. Không có lỗi nặng, có 5 lỗi vừa phải sửa chữ trong đề xuất trước khi viết code. Em không sửa file nào.

Em không kiểm được bảng số đo E001/E002 (154 cảnh; 212 cảnh, 55 cảnh dưới 3 s) vì thiếu `build/episode.json`. Từ `edl.json` em chỉ xác nhận được số cảnh (155 và 213, gồm màn đen cuối) và 3 cờ `short_ok` của E002 (s100, s197, s221).

## (a) Đúng ý Sếp và máy kiểm được không

- **Cắt trong giây 3-5: đúng, kiểm được.** Độ dài cảnh lấy từ mốc lời (`timeline.py:239-241`), cảnh đầu luôn bắt đầu ở 0, `fadeIn` mặc định 0 (`types.ts:72`). Phần mở đầu không có tên chương đè lên (`timeline.py:326-327` chỉ lấy chương `num > 0`). "Đúng 1 điểm cắt" tự đúng khi không có cảnh dưới 3 s. Hở: điểm cắt giả (V34).
- **Cấm cảnh dưới 3 s sau `--fix-edges`: đúng, kiểm được.** `--fix-edges` chỉ đổi `in`, không đổi độ dài (`prep_assets.py:165-168`). `prep_assets` từ chối chạy khi `plan_lint` chưa ĐẠT đúng bản hiện tại (`prep_assets.py:52-54`, `sigs.py:74-75`). Hở: cảnh chớp do vết cắt nằm trong phim gốc (V34).
- **Hình đẹp nhất ở 0-5 s: đúng ý, nhưng "top 3 điểm `dep`" chưa phân biệt được gì** (V31), và việc chọn hình đặt sai bước (V32).

## (b) Mâu thuẫn

- **Sàn 75%, khối minh họa ≤ 30 s, chấm có phạm vi, logo:** không mâu thuẫn. Logo hiện sau hook nên không đè hình mở đầu.
- **Sa bàn trước 2:00:** khớp sổ tay ("sau cảnh mở bằng tư liệu thật", `craft-playbook.md:329`); ngoại lệ cho cảnh đầu không dùng được (L29).
- **Luật dùng một lần:** vướng khi hình đẹp nhất cũng là hình cao trào (V33).
- **Bảng phủ theo câu (B4):** vướng khi hình đẹp nhất không khớp câu mở (V32).
- **Code và chữ cũ:** `short_ok` còn ở nhiều chỗ (V35).

## (c) Ước ảnh hưởng

- **Số cảnh:** "~190 thay vì 212" là cận lạc quan. 55 cảnh ngắn gộp vào cảnh kề thì còn khoảng 157; gộp từng đôi với nhau thì khoảng 185. Nên ghi 160-190.
- **Giờ:** "+5-10 phút" chỉ đúng nếu câu mở đã viết sẵn cho hình mở. Em ước thêm 10-15 phút ở B3/B4 và 1 bản ghi GPT xếp hạng.
- **Công 0A:** phần code cho 2.9 (`plan_lint`, ô `dep` trong `shots.py`, 2 brief, config, tài liệu) chưa cộng vào 2-3 ngày.

## (d) Bảng lỗi

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V31 | vừa | "Top 3 điểm `dep`" không phân biệt được. Điểm nguyên 1-10 chấm rời trên khoảng 95 trang 12 cảnh nên lệch thước đo giữa các trang và trùng điểm hàng loạt. Tính theo giá trị thì mọi cảnh 9 điểm đều qua; tính theo thứ hạng thì báo LỖI tùy tiện. Tiêu chí "đẹp" chưa định nghĩa. | đề xuất dòng 142, 299, 334 | Dùng `dep` để lọc 8-12 ứng viên, rồi GPT xếp hạng trên một trang (1 bản ghi) ra `qa/hook_rank.json`, chỉ GPT ghi. Lint đòi cảnh 1 và 2 thuộc 3 hạng đầu. Ghi tiêu chí: nét, bố cục, sức gợi, không chữ phim gốc, không cảnh tử nạn (luật cứng 5, `craft-playbook.md:195`). |
| V32 | vừa | Chọn hình mở đặt ở C1, sau khi đã có giọng. B4 đòi hình ĐÚNG cho câu khẳng định cụ thể, nên hình đẹp nhất không khớp câu đầu thì phải mở lại kịch bản và giọng, hoặc dùng đứng thay. | đề xuất dòng 145, 305; `config.yaml:35` | Đưa lên B3/B4: brief kịch bản nhận 3 ứng viên; B4 LỖI nếu câu phủ 0-5 s không gán cảnh thuộc 3 hạng đầu. Ghi rõ mốc cắt phải rơi vào giây 2,2-4,2 của lời (`lead_in` 0,8 s). |
| V33 | vừa | Hình đẹp nhất thường là hình cao trào. Dùng ở 0-5 s rồi thì không dùng lại được: luật chồng đoạn, dHash cùng nguồn, và `reuse_ok` đòi GPT phán "KHÁC CẢNH". | `plan_lint.py:99`, `:239`, `:283-286`; `config.yaml:26`; AGENTS luật cứng 1 | MrBeast chọn: (a) cấm dùng lại, cao trào lấy khúc khác; hoặc (b) cờ `hook_reuse` 1 lần mỗi tập, ngoài trần 3, GPT xác nhận. Ghi vào 2.9. |
| V34 | vừa | Lint chỉ đếm ranh giới cảnh trong `edl.json`. Hai cảnh liền mạch cùng nguồn qua lint mà người xem không thấy chuyển cảnh (E002 mở đầu: s001 F02 từ 1007,0 dài 7,4 s, s002 F02 từ 1014,6). Ngược lại, vết cắt trong phim gốc tạo cảnh chớp mà lint không thấy; chỉ việc 0.1 chặn, mà `shots.py` chưa có trong `core/scripts/`. | `edl.json` E002 s001, s002; `qc-final_v1.md:107` (bảng chữ chớp ~1 s ở 01:01); đề xuất dòng 356 | Lint: cảnh 1 và 2 phải khác mã cảnh danh mục. Ghi 2.9 phụ thuộc việc 0.1 (clip nằm trọn trong một cảnh danh mục). |
| V35 | vừa | 2.9 chưa có việc ở mục 4, chưa có danh sách chỗ phải đổi, chưa có trong `decisions.md` và AGENTS.md. Chữ cũ "`short_ok` ≤ 2" còn ở đề xuất; code và tài liệu còn ngưỡng 1,5 s. | đề xuất dòng 38, 149, 361, 368; `decisions.md:200-207`; `plan_lint.py:90-92`, `:224-225`; `config.yaml:25`; `review-brief.md:79`; `pipeline.md:210` | Thêm việc 0.19 và danh sách chỗ đổi. MrBeast ghi `decisions.md` trước (như V30). Sửa 4 dòng cũ. |
| L27 | nhẹ | Ảnh tĩnh không có điểm `dep` (danh mục chỉ có phim). Điểm minh họa lấy từ ảnh ghép, có sau lint. | đề xuất dòng 142, 299; `prep_assets.py:52-54` | Ảnh tĩnh và minh họa làm ứng viên thì đưa vào trang xếp hạng của V31; hoặc ghi cảnh đầu phải là phim. |
| L28 | nhẹ | Câu "B1b chưa xong thì chỉ cảnh báo" trái cổng 2.3: không có danh mục thì không có kế hoạch cảnh. Để lại là cửa hạ luật của Sếp thành cảnh báo. | đề xuất dòng 162, 299 | Bỏ câu này. |
| L29 | nhẹ | Sa bàn bắt buộc dài 6-15 s nên không thể là cảnh đầu 3-5 s. Ngoại lệ "trừ khi là hình đẹp nhất" chỉ dùng được cho cảnh thứ hai. | `config.yaml:22`; `plan_lint.py:76-78`; đề xuất dòng 300 | Ghi rõ như vậy. |
| L30 | nhẹ | Ước số cảnh và giờ lạc quan (mục c). Cảnh nguồn dưới 3 s thành không dùng được, chưa đo mất bao nhiêu tư liệu. | đề xuất dòng 304-305 | Sửa số; `shots.py` báo tỉ lệ cảnh nguồn dưới 3 s. |
| L31 | nhẹ | Ba chỗ nói về `--fix-edges` lệch code: dòng H12 ghi "làm ngắn cảnh"; "nguồn không đủ dài thì cảnh bị cắt ngắn" (thật ra báo LỖI); "tự chạy lại `plan_lint`" là thừa. | đề xuất dòng 76, 298; `prep_assets.py:94-95`, `:52-54`, `:172` | Sửa chữ cho khớp code. |

## (e) Chấm điểm

| Phần | Điểm | Lý do |
|---|---|---|
| Đúng ý Sếp | 24/30 | Lệnh (2), (3) đúng nguyên văn, không lan thành nhịp cả tập. Lệnh (1) thiếu định nghĩa "đẹp", thiếu ảnh tĩnh, có cửa hạ thành cảnh báo. |
| Máy kiểm được | 19/30 | Hai luật thời lượng kiểm chắc. "Hình đẹp nhất" chưa kiểm được; điểm cắt giả và cảnh chớp trong phim gốc còn hở. |
| Khả thi và giờ | 13/20 | Làm được, ít tốn. Giờ và số cảnh ước lạc quan, công 0A chưa cộng. |
| Khớp luật và phần đã duyệt | 14/20 | Không trái sàn 75%, sa bàn, khối 30 s, logo. Trừ V32, V33, V35. |

**Điều kiện duyệt:** sửa V31-V35 vào đề xuất trước khi viết code 2.9. V33 cần MrBeast chọn (a) hay (b). Không cần thêm vòng QC nếu sửa đúng bảng trên.

TỔNG: nặng 0, vừa 5, nhẹ 5
ĐIỂM: 70/100
KẾT LUẬN: DUYỆT (có điều kiện: sửa V31-V35 trước khi viết code mục 2.9; MrBeast quyết V33)
