# QC vòng 4 (xác nhận, chấm duyệt) phương án v3 (Fable 5.2, `claude -p --model claude-fable-5-2`, 2026-12-06)
Bản được chấm: research/pipeline-v3-proposal.md tại commit aeee6a5. Nguyên văn đầu ra:

**Kết luận vòng 4:** không có lỗi nặng, phương án đủ tốt để áp đợt 0A, kèm 3 điều kiện sửa chữ (V28-V30). Em không sửa file nào.

Chỗ em không kiểm được: trang trợ giúp YouTube. WebFetch bị từ chối quyền lần thứ tư, nên bảng 2.6.4 vẫn chỉ có lời người viết là "đã mở trang gốc".

**Số em tự đếm lại (đều khớp đề xuất):**
- Sổ cổng 208 và 189 dòng; Gemini E002 58 dòng; GPT E002 135 bản ghi; ngoại lệ ảnh ghép E002 17 dòng.
- Lượt chấm chương 46 (E001) và 29 (E002). E002 lượt 1 trượt 8/8 với điểm 69, 80, 77, 70, 70, 66, 60, 64.
- Gỡ cờ: E001 28 lần, E002 14 lần (`status.yaml`, ô `cap_bonus`).
- Bản cuối E002 86, KHÔNG ĐẠT, 2 lỗi nặng (`gates.jsonl:180`); so kênh mẫu 73,3 (`:181`).
- Mục 3.1: tầng B 3,58-4,25 giờ, tầng C 5,7-7,7 giờ, tổng 9,3-12 giờ; nhân 1,3 ra 12,1-15,6 giờ.

## 1. Kiểm các mục vòng 3

| Mã | Kết quả | Ghi chú |
|---|---|---|
| V24 | đã xong | mục quyết 11 và mục 2.8 có đường làm cho E002; còn V28 |
| V25 | đã xong phần thông số | 88 px, lề 52/44, 3 màu, 85%, không ident; chỗ đặt logo còn tự mâu thuẫn (V28) |
| V26 | đã xong | dòng 109 và việc 0.3 (dòng 329) đã theo hub, có sao lưu Drive |
| V27 | đã xong | dòng 54 và 154 giữ 0 lỗi nặng và ≥ 85; sinh V29 |
| L15 | đã xong | dòng 50, 296-300, 304 khớp nhau; còn L21 |
| L16 | đã xong | mẫu "tiền tố + tổ chức/mã ảnh" đã thêm; còn chữ cũ (L22) |
| L17 | đã xong | dòng 278; sót `pipeline.md:103` (L23) |
| L18, L19 | đã xong | dòng 247, 145 |
| L20 | chưa kiểm được | xem L26 |

## 2. Quyết định đã chốt so với luật kênh

- Không có quyền nào bị chuyển sai người. Sếp vẫn chỉ duyệt chủ đề và tiêu đề; MrBeast sửa luật theo quyền được giao (`decisions.md:159`).
- 6 phút đầu ≥ 75% đã đồng bộ ở dòng 48, 54, 149, 189-203, 211, 337; không còn chỗ nào ghi 85% cho sàn tư liệu.
- Logo R không trái Điều 7a: video trong kho mang sẵn bộ áo, logo là ô của bộ áo, vùng màn hình kết vẫn trống (`channel-dna.md:81-82`).
- Không nhãn AI, không Symbolbild, không chữ nguồn trên hình: thân bài khớp luật cứng 3, 12 và mục 2.7.
- Ba chỗ còn lệch là V28, V29, V30 dưới đây.

## 3. Lỗi mới

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V28 | vừa | Chỗ đặt logo tự mâu thuẫn. Mục quyết 11 ghi logo là lớp phủ ghép ở bước ghép bản cuối, ngoài băm cảnh. Thân bài vẫn ghi logo nằm trong render chương (C5) và phải sửa `Episode.tsx`, `skins.ts`, tức là trong băm. Bước ghép bản cuối hiện chép thẳng hình, không mã hóa lại; thêm lớp phủ nghĩa là mã hóa lại cả tập lần hai, chưa tính giờ và chưa xét với luật "không render lại cả tập". Nếu chỉ ghép ở bản cuối thì lượt chấm chương không thấy logo. Câu "E002 chỉ render lại cảnh đổi chú thích" cũng không đứng: 0A sửa `core/remotion/src` nên băm mọi cảnh đổi. | đề xuất dòng 54, 153, 276, 278, 279, 378; `render.py:32-35`, `:74`, `:130`, `:139` | Chọn một cách và sửa cả 4 chỗ. Nếu là lớp phủ lúc ghép: ghi rõ mã hóa lại một lượt có phải ngoại lệ luật render không, bản nháp chương và 3 đoạn 480p cũng phủ logo, bỏ `Episode.tsx` khỏi danh sách. Ghi thẳng E002 render lại cả 213 cảnh. |
| V29 | vừa | Lượt xác nhận toàn chương ≥ 85 chưa có lối đi khi chương 0 lỗi nặng nhưng 80-84 điểm, và giờ C6 chưa cộng. E002 có 3/8 chương ĐẠT dưới 85 (ch03 84, ch04 84, ch06 80). Bảng soạn sẵn chỉ cho thêm lượt có phạm vi, sàn 80, nên chương có thể quay vòng giữa hai sàn. Số 1,7-2,7 giờ tính từ lúc sàn còn 80 và không đổi khi nâng lên 85. | đề xuất dòng 154, 294; `gates.jsonl:168`, `:169`, `:171` (E002); `config.yaml:54`, `:64-65`; `policy.yaml:8-13` | Thêm mục bảng soạn sẵn: xác nhận trượt chỉ vì điểm thì sửa gộp một lần, xác nhận lại một lần, vẫn dưới 85 thì hỏi MrBeast. Cộng 0,3-0,5 giờ vào C6 (tầng C khoảng 6-8,2 giờ). |
| V30 | vừa | Các quyết định ngày 2026-12-06 mới chỉ nằm trong file `research/`. `decisions.md` chưa có dòng nào của ngày này; `AGENTS.md` và hiến pháp vẫn ghi 80%; logo còn ở mục "Đang chờ". Mục 4 không có việc nào ghi rõ "chép quyết định vào `decisions.md`", trong khi worker logo E002 đã được giao việc dựa trên các quyết định này. | `decisions.md:195-203` (mục cuối là 2026-12-05); `AGENTS.md:68`; `channel-dna.md:25`, `:97`; đề xuất dòng 54, 337 | Thêm việc 0.0 làm đầu tiên của 0A: MrBeast ghi vào `decisions.md` các quyết định của Sếp, 11 mục đã chốt và việc hoãn xóa media; sau đó mới sửa `AGENTS.md` và hiến pháp. |
| L21 | nhẹ | C1-C4 cộng các bước ra 3,1-4,4 giờ (40-50 + 90-150 + 15 + 20-30 + 20 phút), đề xuất ghi 3-4 giờ. Chưa tính lượt GPT so minh họa 5 tập và giờ mã hóa lớp logo. | đề xuất dòng 149-152, 248, 293 | Ghi 3,1-4,4 giờ; tổng cận trên khoảng 12,4 giờ. |
| L22 | nhẹ | Thân bài còn chữ cũ trái mục đã chốt: QUELLEN "do MrBeast quyết"; "Foto:" còn là "đề xuất" và "cảnh báo tới khi chốt"; "nếu MrBeast duyệt" chữ minh họa; "không đụng E001, E002" trong khi `purge_at` đã đổi; "không chạy thêm vòng QC". | đề xuất dòng 2, 265, 270, 271, 383, 458; commit 8ce677e, 922ddb9 | Rà một lượt. `Foto:` thành LỖI từ E003 theo mục quyết 9. |
| L23 | nhẹ | Bảng chỗ phải đổi còn sót. 80%: `pipeline.md:76`. Màn hình ghi nguồn: `craft-playbook.md:124`, `:135`, `:263`, `:578`. Logo: `pipeline.md:103`. Hiến pháp Điều 8 vẫn ghi Sếp chọn kênh đích và duyệt sửa hiến pháp; mục quyết 8 chỉ nêu Điều 10. | các dòng trên; `channel-dna.md:87`, `:108` | Thêm vào bảng 2.6.1, 2.7, 2.8 và mục quyết 8. |
| L24 | nhẹ | "Xen tập ngắn" để giữ nhịp dễ thành chọn độ dài vì tốc độ, trái Điều 7 (chất liệu quyết định độ dài, chuẩn 22-26 phút). | đề xuất dòng 50, 304; `channel-dna.md:70-71` | Ghi rõ nhóm độ dài vẫn chốt theo chất liệu lúc chọn đề; nhịp chỉ là "nhắm khoảng". |
| L25 | nhẹ | E002 dựng lại: bản cuối chấm lại gần như chắc lại KHÔNG ĐẠT vì 2 lỗi nặng cũ còn nguyên, ngoại lệ cũ gắn mã băm cũ. E002 cũng không có danh mục cảnh cho luật "ẩn logo khi tư liệu có chữ góc phải trên". Hai worker cùng sửa bộ mẫu dựng, chưa nói ai gộp trước. | `gates.jsonl:180` (E002); đề xuất dòng 54, 276, 279 | Ghi sẵn: MrBeast giữ ngoại lệ cho 2 lỗi cũ, chỉ xét lỗi mới; E002 dò chữ góc phải trên bằng ảnh ghép; 0A lên main trước, worker logo gộp sau. |
| L26 | nhẹ | Bảng nhãn YouTube 2.6.4 vẫn chưa có kiểm độc lập, và chính đề xuất ghi phần minh họa trong phim tư liệu là suy luận. | đề xuất dòng 231 | Giữ bước người đăng mở trang kiểm mỗi lần đăng; không chép bảng vào `visual-policy.md` như luật chắc chắn. |

## 4. Chấm điểm

| Phần | Điểm | Lý do |
|---|---|---|
| Bắt lỗi cũ | 25/30 | Mỗi lỗi đắt của E001, E002 đều có máy hoặc cổng chặn ở bước rẻ hơn (H1-H15, G1-G8, F1-F5, Q1-Q11), có ca nghiệm thu trên nguồn thật (dòng 347-354). Trừ điểm: tất cả chưa viết code; ngưỡng dHash, trần đứng thay, ngưỡng trùng minh họa còn chờ đo; giả định 2-4/8 chương qua lượt 1 trong khi lịch sử là 0/18. |
| Tốc độ | 14/20 | Ước giờ trung thực và cộng đúng. Trừ điểm: không nhanh hơn E002 (tầng C 5,7-7,7 giờ so với 5,1 giờ); tập chuẩn 22-26 phút không đạt 1 tập/ngày; 0A mất 2-3 ngày; thiếu giờ ở V29, L21; thư viện nhạc chặn nhịp từ khoảng E004. |
| Chất lượng video | 20/25 | Minh họa thay hình đứng thay dễ hiểu nhầm, sa bàn trước 2:00, đo SFX, dò tiếng thở, tiếng gốc mỗi phần ba. Trừ điểm: SFX và tiếng gốc chỉ là cảnh báo; không có cổng nào kéo điểm so kênh mẫu (67,3 và 73,3); sàn 6 phút đầu 75% gần mức 66% từng bị chê ở E001; chất lượng minh họa chưa có mẫu nào. |
| Khớp luật và quyết định | 21/25 | Không chuyển sai quyền, không đổi model, giữ luật nhãn và luật dọn media. Trừ điểm: V28, V30, và chữ cũ ở L22, L23. |

## 5. Điều kiện duyệt

1. Sửa V28, V29, V30 vào đề xuất trước commit đầu tiên của 0A; không cần vòng QC thứ 5.
2. V30 (ghi `decisions.md`) làm trước mọi việc khác của 0A.
3. Nhịp 1 tập/ngày chỉ cam kết sau khi đo E003.

TỔNG: nặng 0, vừa 3, nhẹ 6
ĐIỂM: 80/100
KẾT LUẬN: DUYỆT (có điều kiện: sửa V28, V29, V30 trước commit đầu của đợt 0A)
