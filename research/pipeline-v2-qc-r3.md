# QC vòng 3: Fable 5.2 (claude-fable-5-2), nguyên văn
Lời nhắc: như vòng 1 (xem `pipeline-v2-qc-r1.md`) cộng đoạn: "Đây là vòng QC 3 (vòng cuối) … Chỉ xếp NẶNG khi thật sự làm phương án hỏng, sai số liệu hoặc vi phạm luật/chính sách."

# Phản biện vòng 3: `research/pipeline-v2-proposal.md`

Em chỉ đọc, không sửa file nào trong repo. Bản sửa sau vòng 2 không còn lỗi nặng: mọi con số em đếm lại đều khớp nguồn. Còn 6 lỗi vừa và 7 lỗi nhẹ, chủ yếu là chỗ phương án tự mâu thuẫn hoặc còn hở.

## Điểm từng phần (thang 1-10)

| Phần | (a) Chất lượng, đề xuất YouTube | (b) Tốc độ | (c) Hàng loạt | (d) Rủi ro chính sách |
|---|---|---|---|---|
| Tóm tắt 1 trang | 7 | 8 | 7 | 7 |
| 1. Rà soát E001 | 8 | 9 | 8 | 7 |
| 2. Luồng mới | 7 | 7 | 7 | 7 |
| 3. Dự kiến | 7 | 6 | 6 | 6 |
| 4. Danh sách thay đổi | 7 | 7 | 6 | 7 |

## Số đã kiểm, khớp nguồn

- **17 giờ 25 phút**: `log.md:4` (02:02:44) đến 19:27.
- **208 dòng cổng, 83 KHÔNG ĐẠT**: `gates.jsonl` có 125 ĐẠT, 83 KHÔNG ĐẠT.
- **46 lượt chấm chương**: 09:13:02 đến 17:54:48, tức 8 giờ 41 phút.
  - 10/10 chương trượt lượt đầu; ch08 13 lượt, ch03 6, ch01 5.
  - Hai chuỗi điểm ch08 và ch03 đúng từng số.
- **28 lần gỡ cờ dừng**: 28 dòng trong `log.md`, khớp `cap_bonus` (6 + 3 + 2 + 3 + 1 + 1 + 11 + 1).
- **TTS 33.772 ký tự**: cộng 20 dòng "giọng: … ký tự"; lượt đầu 13.717; tỉ lệ 2,46.
- **73/159**: `status.yaml` ghi 0,459.
- **Các lượt cổng khác**: 24 lượt ảnh ghép, 43 lượt plan-lint, 11 lượt giọng, 8 lượt kịch bản.
- **Gemini**: 82 lần gọi, 67 Neon High, 305,8 phút; chấm chương 165,8 phút.
- **GPT**: 122 bản ghi (102 ảnh ghép, 12 ảnh AI, 8 thumbnail).
- **Lỗi chương**: 409 dòng, 67 nặng, 68 dòng có chữ Symbolbild (hình minh họa), 25 dòng nặng có chữ đó; lượt đầu 24 nặng.
- **E002**: 45, 25 và 95 phút; giọng ĐẠT lượt 2 lúc 19:49; các commit 606433a, d0025d8, 27d3a09, 27debf2 (10:51) có thật.
- **Kênh mẫu**: 985 sub trên 1.184.189 view (`reference-dna.md:17`).
- **Phép cộng mục 3.1** và các phép tính view ở mục 3.5 đúng.
- **Sổ lỗi còn mở** (14, 30-35, mục 36 thứ hai): đúng.

## Kiểm các lỗi vòng 2

- **N1** (bỏ nhãn gỡ 1/3 lỗi nặng): đã sửa đúng ở dòng 15 và 75-76.
- **V1, V2, V5, L1-L8**: đã sửa đúng.
- **V3** (sót file đòi nhãn): danh sách file ở 1A nay đủ, số dòng khớp. Còn hở số phận nhãn thời điểm (V4 bên dưới).
- **V4** (khóa code): đã thêm định nghĩa cửa sổ mới, nhưng định nghĩa đó mâu thuẫn với chính mục 2.2 (V2 bên dưới).

## Lỗi NẶNG

Không có.

## Lỗi VỪA

**V1. Lượng đề trình không đủ nuôi 1 tập/ngày.** (dòng 18, 40, 124, 135, 217)
- Phiếu 3-4 đề, 2 lần/tuần là 6-8 đề trình mỗi tuần. Nhịp 1 tập/ngày cần 7 đề **được duyệt** mỗi tuần, cộng 2-3 tập đi trước.
- Luật hiện hành là gửi 3-5 đề để Sếp chọn (`topic-compass.md:86`, `pipeline.md:12`), không phải duyệt hết. E002 quét 5 đề, làm 1 (commit 6edcb08).
- Sếp chỉ cần bác 1-2 đề mỗi tuần là tầng B hết việc.
- Cách sửa: ghi rõ số đề cần duyệt mỗi tuần (≥ 7, cộng 2 dự phòng). Nâng phiếu lên 5-6 đề mỗi lần hoặc 3 lần/tuần. Đề bị bác giữ lại ở danh sách chờ có hạn.

**V2. Cửa sổ sửa code mới không bao giờ mở.** (dòng 129 và 315)
- Dòng 129: kế hoạch cảnh tập sau chạy song song với chấm chương tập trước.
- Dòng 315: chỉ sửa `core/` sau khi tập đang dựng giao kho và trước khi tập kế vào Pha 1.
- Nếu tập kế đã vào Pha 1 khi tập trước còn chấm chương thì mốc này không tồn tại. Đợt 2 (dòng 339) dựa vào chính cửa sổ đó.
- Cách sửa, chọn một:
  - Bỏ câu chạy song song ở dòng 129: Pha 1 tập sau chỉ bắt đầu sau khi tập trước chốt.
  - Định nghĩa mốc đóng băng mỗi ngày: không tập nào nằm giữa plan-lint và chốt. Ghi rõ tập đã có Pha 1 phải chạy lại plan-lint sau khi sửa.

**V3. Luật chấm lại có phạm vi gần như không làm vòng chấm hội tụ, và có thể đẩy lỗi về bản cuối.** (dòng 84, 149, 172, 236)
- Dòng 84 nêu nguyên nhân "ngưỡng 85 nên lỗi nhẹ cũng kéo thêm lượt". Thực tế chỉ 2/37 lượt trượt có 0 lỗi nặng (ch01 lượt 3 được 81, ch07 lượt 3 được 80). 35 lượt còn lại trượt vì lỗi nặng.
- Sau sửa vòng 2, lượt có phạm vi vẫn báo mọi lỗi nặng mới ở bất kỳ đâu. Vậy luật ĐẠT mới chỉ tiết kiệm khoảng 2/46 lượt trên số E001.
- Lỗi nặng ở lượt sau phần lớn sinh ra ở chính cảnh vừa sửa. Ví dụ ch03 mốc 01:40 và 01:53 trượt liên tiếp ở lượt 3, 4, 5 với ba hình thay khác nhau (`qc-chapter_ch03_v3.md:14`, `_v4.md:13,15`, `_v5.md:13`).
- Mức 46 → 20-28 lượt vì thế dựa gần hết vào bảng phủ và kiểm máy, không phải vào phạm vi chấm.
- Mặt trái: 9 chương ĐẠT ở E001 đều 86-91 điểm mà bản cuối vẫn chỉ 84,3. Cho chương qua ở "0 lỗi nặng" (khoảng 80 điểm) thì bản cuối dễ dưới 85 hơn, và dòng 186 buộc dừng hỏi MrBeast ở chỗ sửa đắt nhất.
- Cách sửa:
  - Sửa dòng 84 và 236 theo số trên.
  - Thêm bước GPT 6.2 sol soi lại riêng các cảnh vừa đổi trước khi gửi chấm lại chương.
  - Lượt có phạm vi cần thêm sàn điểm (ví dụ ≥ 80) hoặc trần số lỗi nhẹ được hoãn mỗi chương.
  - Theo dõi cả điểm bản cuối lượt 1 ở E003-E005, không chỉ "lỗi nặng phát hiện muộn".

**V4. Chưa nói nhãn thời điểm còn hay bỏ.** (dòng 74, 144, 289-299)
- Dòng 74 gộp nhãn thời điểm (kiểu "Foto: 17. April 1970") vào phần lỗi sẽ hết khi bỏ nhãn.
- Mục 1A lại chỉ bỏ chữ "Symbolbild". Các chỗ sau không được nhắc:
  - `card-rules.md:22` (nhãn thời điểm trên ảnh tư liệu).
  - `review-brief.md:75` (lỗi vặt 13: thiếu nhãn thời điểm).
  - `plan_lint.py:89` (chấp nhận `caption` thay nhãn).
  - `craft-playbook.md:247`.
- Nếu giữ nhãn thời điểm thì con số 81 dòng (20%) sai. Nếu bỏ thì 1A thiếu file và người chấm vẫn đòi nhãn.
- Cách sửa: ghi một dòng quyết định rõ, MrBeast chốt theo ý Sếp. Em nghiêng về giữ nhãn thời điểm: nó là thông tin, không phải nhãn minh họa, và giúp chặn hiểu nhầm. Khi đó sửa dòng 74 còn 68 dòng (17%).

**V5. Bảng rủi ro thiếu "reused content" (nội dung dùng lại) và thời gian xét duyệt kiếm tiền.** (dòng 35-36, 259, 270-277)
- Với kênh dùng ≥ 80% phim NASA, lý do bị từ chối kiếm tiền dễ gặp nhất là reused content, không chỉ inauthentic content (nội dung hàng loạt). Repo đã biết việc này (`footage-sources.md:58`, `craft-playbook.md:539`).
- Dòng 259 còn ghi "tư liệu thật ≥ 80%" như cách chặn. Với reused content, đó lại là yếu tố rủi ro.
- Mục tiêu 2 tháng chưa tính thời gian YouTube xét duyệt sau khi đủ ngưỡng. Khoảng thời gian này em chưa có số liệu chắc, cần tra lại.
- Cách sửa:
  - Thêm một dòng rủi ro riêng, dẫn luật sẵn có: lời kể phân tích liên tục, sa bàn và đồ họa tự làm, tư liệu không chạy quá 20 giây không lời.
  - Máy đo tỉ lệ thời lượng có lời hoặc đồ họa riêng.
  - Ghi rõ mốc 2 tháng là "đủ ngưỡng" hay "đã bật".

**V6. Đợt 1 không có phép thử trước khi chạy tập thật.** (dòng 283-327)
- Đợt 1 đổi cả luật ghi ĐẠT của cổng chương (`--scope prev`), thêm `resume --policy`, `--parallel`, `--audition`, luật `illustration: true` và sửa 7 lỗi mở.
- Đây là vùng từng có lỗ hổng tự cho qua (sổ lỗi 17, 18, 25). Đề xuất không ghi phép thử hay ước công.
- Tiền lệ có sẵn: commit 27d3a09 thử luật mới trên bản chép E001.
- Cách sửa: thêm mục "nghiệm thu đợt 1".
  - Chạy lại trên bản chép E001 và tập giả E900.
  - Lượt có phạm vi không ghi ĐẠT khi còn lỗi nặng.
  - Bảng soạn sẵn không gỡ cờ ở các tình huống "hỏi MrBeast".
  - Ước số giờ làm đợt 1, vì nó nằm trong 2 tháng.

## Lỗi NHẸ

- **L1** (dòng 59): thiếu ngoại lệ thứ ba. `gates.jsonl:208` có `override:vs-reference` do Opus ghi theo lời Sếp.
- **L2** (dòng 250): "12 ảnh (dùng 3-4)" lệch nguồn. `log.md:224` ghi tập còn 2 ảnh AI (ai01, ai06); `HANDOFF.md:14` ghi 3 vật thể. Nên ghi "dùng 2-3".
- **L3** (dòng 228-229): ước tầng B cộng giọng là 2,75-3,5 giờ, trong khi E002 đo được 5 giờ 49 phút. Cổng kịch bản E002 cần 5 lượt (`status.yaml` có `cap_bonus.script: 2`). Nên ghi 3-6 giờ tới khi E003 đo.
- **L4** (dòng 178): tình huống "chương quá trần, chỉ còn lỗi nhẹ" không còn xảy ra theo luật C6, vì lượt 2-3 đã ĐẠT khi hết lỗi nặng. Bỏ dòng này hoặc sửa cho khớp.
- **L5** (dòng 64-68): thiếu một bộ đếm hỏng. E002 `status.yaml` ghi `tts_chars: 1256` cho tập 17,2 phút đã có giọng. `status.py metrics` nên tính lại từ `log.md`.
- **L6** (dòng 296): `qc-checklist.md` không có chữ "Symbolbild", chỉ có "nhãn đúng luật" ở dòng 38 và 49. `pipeline.md` còn nhắc kiểm nhãn ở dòng 56, 83, 102-103, chưa có trong 1A.
- **L7** (dòng 35, 273): kênh mẫu có 985 sub sau 36 ngày, 7 video, nhờ một video bùng (`reference-dna.md:16-19`). Nên nói thẳng với Sếp rằng 1.000 sub trong 2 tháng cần ít nhất một video bùng, và đặt mốc kiểm ngày 14 và ngày 30.

KẾT LUẬN: 0 LỖI NẶNG, 6 VỪA, 7 NHẸ.
