# QC vòng 2: Fable 5.2 (claude-fable-5-2), nguyên văn
Lời nhắc: như vòng 1 (xem `pipeline-v2-qc-r1.md`) cộng đoạn: "Đây là vòng QC 2 … Chỉ xếp NẶNG khi thật sự làm phương án hỏng, sai số liệu hoặc vi phạm luật/chính sách."

# Phản biện vòng 2: `research/pipeline-v2-proposal.md`

Em chỉ đọc, không sửa file nào. Bản sửa đã tốt hơn rõ so với vòng 1: số gốc khớp nguồn, 4 lỗi nặng cũ đã được xử lý. Còn 1 lỗi nặng mới: số đếm nhãn "Symbolbild" (hình minh họa) đúng, nhưng câu "bỏ nhãn gỡ hơn 1/3 lỗi nặng" suy ra từ nó thì sai.

## Điểm từng phần (thang 1-10)

| Phần | (a) Chất lượng, đề xuất YouTube | (b) Tốc độ | (c) Hàng loạt | (d) Rủi ro chính sách |
|---|---|---|---|---|
| Tóm tắt 1 trang | 7 | 7 | 7 | 7 |
| 1. Rà soát E001 | 8 | 8 | 7 | 7 |
| 2. Luồng mới | 7 | 7 | 7 | 7 |
| 3. Dự kiến | 6 | 5 | 6 | 7 |
| 4. Danh sách thay đổi | 7 | 7 | 6 | 6 |

## Số đã kiểm, khớp nguồn

- **17 giờ 25 phút**: `log.md:4` (02:02:44) → `log.md:241` (19:27:45).
- **208 dòng cổng, 83 KHÔNG ĐẠT**: `gates.jsonl` (125 ĐẠT, 83 KHÔNG ĐẠT).
- **46 lượt chấm chương**: 10/10 chương trượt lượt đầu; ch08 13 lượt, ch03 6, ch01 5; mốc 09:13 → 17:54 là 8 giờ 41 phút. Hai chuỗi điểm ch08 và ch03 đúng từng số.
- **28 lần dừng**: 28 dòng "gỡ cờ dừng" (ch08 11, giọng 6, ảnh ghép 3, ch03 3, ch01 2, ch06 1, ch07 1, kịch bản 1).
- **TTS 33.772 ký tự**: cộng 20 dòng "giọng: … ký tự"; lượt đầu 13.717; tỉ lệ 2,46.
- **73/159, 28/156**: `log.md:77`; `status.yaml` ghi 0,459.
- **Gemini**: 82 lần, 67 Neon High, 305,8 phút; chấm chương 165,8 phút, 3,6 phút/lượt.
- **GPT**: 122 bản ghi (102 ảnh ghép, 12 ảnh AI, 8 thumbnail).
- **Cảnh**: 155 (128 clip, 23 ảnh tĩnh, 3 sa bàn, 1 màn đen); video 79,6%; bản cuối 84,3; so kênh mẫu 67,3; ảnh tĩnh 34,5% (`qc-final_v1.md:21`).
- **Lỗi chương**: 409 dòng, 67 nặng, 68 dòng có chữ Symbolbild, 25 dòng nặng có chữ đó, lượt đầu 24/11. Em đếm lại bằng script, khớp.
- **E002**: lọc đề 45, tư liệu 25, kịch bản 95 phút; giọng ĐẠT ở lượt 2 lúc 19:49; commit 606433a, d0025d8, 27d3a09 có thật.
- **Kênh mẫu**: 985 sub / 1.184.189 view (`reference-dna.md:17`). Phép tính 1,2 triệu view, 330-500 nghìn view và 30-40 nghìn view đúng.
- **Phép cộng mục 3.1**: 7,25-9,0 giờ và 9,2-10,9 giờ, cộng lại khớp.

## Kiểm các lỗi vòng 1

- **N1**: số đã sửa đúng, nhưng diễn giải vẫn sai (xem N1 mới bên dưới).
- **N2**: đã sửa đúng hướng (lượt chấm lại có phạm vi do Neon High chấm). Còn hở cách tính điểm (V1).
- **N3**: đã thêm đủ các file vòng 1 nêu, số dòng đúng. Vẫn sót một số file máy đang dùng (V3).
- **N4, V1, V2, V4, V5, V6, V8**: sửa đúng.
- **V3**: đã bỏ chữ "chắc chắn" và tách hai nhóm độ dài. Ước tính chấm chương vẫn lạc quan so với chính số đo (V2).
- **V7 (nhận một phần)**: việc giữ 2 câu hỏi cho Sếp là hợp lý. Nhịp duyệt đề và việc đăng đều là việc của chính Sếp, không thuộc quyền MrBeast.
- **L1-L9**: đã sửa. Riêng L7 còn lệch nguồn (L2 bên dưới).

## Lỗi NẶNG

**N1. "Bỏ nhãn Symbolbild gỡ hơn 1/3 lỗi nặng" là suy diễn sai từ số đếm theo từ khóa.** (dòng 15, 74-75, 94; kéo theo dòng 30 và 230)
- 25/67 là số dòng lỗi nặng *có chữ* Symbolbild, không phải số lỗi biến mất khi bỏ nhãn.
- Em đọc cả 25 dòng: chỉ 3 dòng thuần "thiếu nhãn" (`qc-chapter_ch01_v1.md`, mốc 01:00, 01:11, 01:29).
- 22 dòng còn lại là hình không khớp lời, sai người, sai sứ mệnh, lặp cảnh, hoặc chỉ trích lại dòng nhãn đang có trên hình. Ví dụ:
  - ch01 v2 01:42: kể Apollo 7 nhưng chiếu Saturn V của Apollo 8.
  - ch06 v1 01:16: gọi tên Joe Laitin nhưng chiếu nhân viên phòng điều khiển.
  - ch08 v9, v12, v13: thẻ tên Hamilton đặt trên ảnh bàn phím hoặc ảnh phi hành gia.
- Chính đề xuất (dòng 257) nói các lỗi "sai vật rõ ràng" vẫn bị chặn sau khi bỏ nhãn.
- Hệ quả:
  - Bỏ nhãn chỉ gỡ khoảng 3/67 lỗi nặng (4-5%), tối đa 5-6 nếu tính dòng gộp.
  - Lượt đầu còn khoảng 21 lỗi nặng trên 10 chương, không phải 13.
  - Bỏ nhãn còn làm mất cách sửa rẻ: trước đây gắn nhãn là xong, nay phải đổi đoạn tư liệu.
  - Mức "46 → 20-28 lượt" và "2-2,5 giờ chấm chương" vì thế mất một phần căn cứ.
- Cách sửa:
  - Phân loại tay 25 dòng nặng (và mẫu trong 68 dòng) thành "thuần thiếu nhãn" và "hình sai, nhãn chỉ là cách chữa".
  - Sửa tóm tắt thành "gỡ khoảng 1/5 dòng lỗi (đa số nhẹ) và dưới 1/10 lỗi nặng".
  - Ước lại số lượt chấm chương, ghi rõ phần giảm đến từ kiểm máy, bảng phủ và lượt chấm có phạm vi.

## Lỗi VỪA

**V1. Lượt chấm lại có phạm vi chưa có luật ĐẠT.** (dòng 148, 171, 177, 192)
- Máy chỉ ghi ĐẠT khi ≥ 85 điểm và 0 lỗi nặng (`gemini_run.py:248`, `config.yaml:60`). Lượt có phạm vi không xem cả chương, nên điểm 85 tính trên cái gì thì chưa nói.
- Luật "lỗi mới ở cảnh không đổi chỉ ghi nhẹ, để tập sau" sẽ bỏ lọt lỗi nặng thật mà lượt đầu sót. Ví dụ ch01 lượt 4 mới thấy lỗi sai người ở 00:50 (`gates.jsonl` 14:32: 77 điểm, 1 nặng).
- Lỗi lọt sẽ dồn về bản cuối, nơi sửa đắt nhất.
- Cách sửa: định nghĩa trong `config.yaml` rằng lượt có phạm vi ĐẠT khi mọi lỗi nặng cũ đã hết và không có lỗi nặng mới. Lỗi nặng mới ở cảnh không đổi vẫn tính nặng; chỉ lỗi nhẹ mới được hoãn. Đo số lỗi nặng "phát hiện muộn" ở E003-E005.

**V2. Ước "render + chấm chương 2-2,5 giờ" thấp hơn tốc độ đo được.** (dòng 230, 27-28)
- E001: 521 phút cho 46 lượt, tức 11,3 phút/lượt (9,2 nếu trừ 96 phút chờ). Máy chấm chỉ chiếm 3,6 phút; phần còn lại là sửa giữa các lượt.
- 20-28 lượt theo tốc độ đó là 3,1-4,3 giờ, chưa kể khoảng 45 phút render.
- Chấm song song 3 phiên chỉ nén phần 3,6 phút, đúng như dòng 193 tự ghi.
- Cách sửa: ghi 3,5-5 giờ cho tập 17-20 phút (tổng khoảng 8,5-11 giờ), hoặc nêu rõ giả định thời gian sửa mỗi lượt giảm vì sao.

**V3. Đợt 1A vẫn sót chỗ máy đang đòi nhãn, và chưa nói số phận luật máy "sai năm".** (dòng 286-296)
- Sót:
  - `core/templates/briefs/qc-chapter.md:8` (lời nhắc người chấm chương vẫn đòi nhãn) và `builder-p2.md:3`.
  - `core/templates/episode/footage.yaml:2`.
  - Skill `dung-tap/SKILL.md:16` và `dong-goi/SKILL.md:58`.
  - `dong-goi/scripts/render_thumb.py:15`.
  - Bài học ở `error-log.md:48` ("nhãn Symbolbild nhất quán").
- `plan_lint.py:89-90` hiện báo lỗi khi tư liệu khác năm sự kiện mà không có nhãn. Đề xuất ghi "bỏ kiểm nhãn" nhưng không nói thay bằng gì. Bỏ hẳn thì luật cứng 3 (đúng thời đại, Sếp không bỏ) mất lớp máy.
- Luật mới "lời không gán ngày cho hình minh họa" cũng chưa có ai kiểm trong bảng 2.3.
- Cách sửa: thêm các file trên. Đổi luật máy thành: khác năm thì phải khai `illustration: true` kèm lý do trong `edl.json`, GPT 6.2 sol phán "có gây hiểu nhầm không". Giao việc kiểm "lời gán ngày" cho bước B4 hoặc C3.

**V4. Gối đầu tầng C và Đợt 2 mâu thuẫn với luật khóa code.** (dòng 128, 264, 319-327)
- `pipeline.md:124`: chỉ sửa `core/` sau khi tập N chốt và trước khi tập kế vào bước 4b.
- Luồng mới cho kế hoạch cảnh tập sau chạy song song chấm chương tập trước, nên cửa sổ này không còn.
- Đợt 2 lại sửa `prep_assets.py`, `plan_lint.py`, `script_check.py` "trong lúc làm E003-E005".
- Cách sửa: định nghĩa lại cửa sổ (ví dụ mỗi ngày một mốc dừng tầng C, hoặc luật máy mới chỉ là cảnh báo với tập đang dựng), ghi vào 1B.

**V5. "28 lần phải hỏi" không phải 28 lần hỏi thật.** (dòng 14, 29, 85)
- 22/28 lệnh gỡ cờ cách lượt chấm trượt dưới 1 phút. Ví dụ ch03 trượt lúc 14:47:10, gỡ cờ 14:47:14.
- Đó là áp quyết định có sẵn, không phải hỏi rồi chờ. 2 lần Sếp ghi ngoại lệ (18:33, 18:57) lại không được đếm.
- So "28 → 2-3" vì thế là so hai thứ khác nhau.
- Cách sửa: đếm riêng "lần gỡ cờ" (28) và "lần phải chờ người" (khoảng 6-8, gồm 2 ngoại lệ của Sếp). Đặt mục tiêu cho từng loại.

## Lỗi NHẸ

- **L1** (dòng 14, 85): thời gian chờ em đo được 5,9 giờ (240 + 96 + khoảng 19 phút), không phải 6,2. 26 lần còn lại khoảng 19 phút, không phải 30.
- **L2** (dòng 21, 89, 143): "ảnh tĩnh quá 12 giây" không có nguồn. `review-brief.md:79` ghi "cảnh tư liệu dài trên 12 giây".
- **L3** (dòng 138, 199, 316): kiểm "tiếng gốc trong 6 phút đầu" lúc ghi ở máy kiểm kịch bản A.9, lúc ghi ở `plan_lint.py`. Nên kiểm ở kịch bản, trước khi tạo giọng.
- **L4** (dòng 244): mục tiêu TTS ≤ 23.000 cho tập 22-26 phút không khớp "≤ 1,3 lần". E001 khoảng 770 ký tự/phút, nên tập 26 phút cần khoảng 26.000.
- **L5** (dòng 76): lỗi nặng phát âm em đếm được 3 dòng (Houston ch01 v2, MIT ch08 v5, Lauren ch08 v10), không phải 4.
- **L6** (dòng 198, 256, 325): máy so độ giống kịch bản là chốt chặn cho rủi ro mức "Cao" nhưng xếp ở Đợt 2. Nên đưa lên Đợt 1 hoặc ghi rõ các tập đầu so bằng tay.
- **L7** (dòng 39-41, 267-268): mục tiêu 2 tháng không có mốc bắt đầu. Các việc đang chờ ở `AGENTS.md` (logo, banner, thư viện nhạc) không được nhắc dù chặn việc đăng.
- **L8** (dòng 3): dẫn file `-r2.md`, `-r3.md` chưa tồn tại.

KẾT LUẬN: 1 LỖI NẶNG, 5 VỪA, 8 NHẸ.
