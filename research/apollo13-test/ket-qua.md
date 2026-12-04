# Kết quả test Apollo 13 (dưới 60 giây), 2026-12-04
- Kế hoạch: `research/edit-study-vikonus-2026-12-04/ke-hoach-test.md`.
- Mã dựng: `pilot/apollo13-test/`.
- Thành phẩm (không có trong Git): `projects/youtube/00. Dữ liệu - Nghiên cứu chung/cache/apollo13-test/out/v2/Apollo13-test-{A,B,C}.mp4`.

## Ba bản
| Bản | Hình | Âm thanh |
|---|---|---|
| A | Tư liệu cộng 3 ảnh, không sa bàn | Nhạc phủ kín dưới giọng khoảng 18 dB (chạy cả dưới tiếng gốc), không SFX |
| B | Tư liệu, 3 ảnh, sa bàn 8,9 giây (KI-Illustration) | Nhạc tự hạ theo giọng, tắt 1 giây trước cú lật và khi có tiếng gốc cuối. SFX: tiếng trầm lúc nổ, tiếng ù khoang tàu, whoosh, tiếng va, Quindar |
| C | Như B | Như B nhưng không nhạc |

## Đo tự động
| | A | B | C |
|---|---|---|---|
| Độ dài | 58,2 giây | 58,2 giây | 58,2 giây |
| Âm lượng thành phẩm | -14,3 LUFS, đỉnh -1,4 dBTP | như A | -14,3 LUFS, đỉnh -1,5 dBTP |
| Video tư liệu | **77%** (45,1 giây) | **62%** (36,2 giây) | 62% |
| Ảnh tĩnh / sa bàn | 13,1 giây / 0 | 13,1 giây / 8,9 giây | như B |
| Số cảnh, trung bình mỗi cảnh | 15 cảnh, 3,9 giây | 14 cảnh, 4,2 giây | như B |
| Tiếng gốc | 2 đoạn, 7,6 giây (13%) | như A | như A |
| Nhạc dưới giọng | khoảng 18 dB | khoảng 18 dB, có tắt | không nhạc |

Cả hai bản có hình chưa đạt luật 1 (video từ 80%). Lý do: trong 60 giây có 3 ảnh và 1 khối sa bàn. Ở tập 12 phút, phần này sẽ loãng ra, nhưng phải tính lại trước khi dựng tập thật.

## Gemini 4 Neon chấm mù
Bản được gắn nhãn ngẫu nhiên. Bảng đối chiếu ở `gemini/blind-map.json`: X1 = A, X2 = B, X3 = C.

**So sánh ba bản cạnh nhau** (`gemini/so-sanh-3-ban.md`): **B 8,5 > A 7,0 > C 5,5.**
- B hơn A: sa bàn làm rõ nút thắt "hộp vuông, lỗ tròn". Nhạc biết lùi, tắt đúng lúc, nhường tiếng NASA ở cuối. Tiếng bíp Quindar "lập tức kéo về không khí Apollo".
- A hơn C: không có nhạc thì nửa sau bị khô, giọng AI lộ nhịp máy, SFX nghe "trơ trọi như bản dựng thô".
- Sa bàn "không làm mất cảm giác tư liệu thật đáng kể" nhờ nền tối và có nhãn KI. Vật thể 3D trắng hơi "bóng bẩy kiểu render hiện đại". Gemini đề xuất chuyển sang phong cách bản vẽ kỹ thuật hoặc vector phẳng, cho hợp chất phim 1970.
- Whoosh và tiếng va hơi "màu trailer". Gemini đề xuất hạ 3-4 dB (đã sửa ở v2: hạ 4 dB).

**Chấm riêng từng bản** (thang 1-10, trung bình 7 tiêu chí): A 7,6, B 7,7, C 7,7.
- Chấm riêng gần như không phân biệt được 3 bản. Chỉ khi xem cạnh nhau mới rõ khác biệt.
- Tiêu chí "chân thực": A 9, B 8, C 8. Tiêu chí "hiểu vấn đề": A 6, B 6, C 7.

**Lỗi cả ba lượt chấm riêng cùng bắt:**
1. **Ghi sai người nói ở tiếng gốc mở đầu.** Clip là câu của Jack Swigert ("...we've had a problem here"), nhưng chú thích ghi Jim Lovell. Whisper cắt theo câu đã đặt nhầm mốc. **Đã sửa ở v2** và kiểm lại bằng Whisper trên riêng clip đó.
2. Chưa giải thích bộ ghép làm việc thế nào (túi, bìa, băng dính dẫn khí qua hộp lọc vuông vào ống tròn). Gemini đề xuất thêm 3-4 giây sơ đồ luồng khí.
3. Tên "Odyssey" xuất hiện ở cuối mà chưa được giới thiệu trước.

## Đối chiếu ngưỡng quyết định
| Giả thuyết | Kết quả | Kết luận |
|---|---|---|
| H2: âm thanh 5 lớp cộng sa bàn hơn bản nền ít nhất 1 điểm | So cạnh nhau: B hơn A 1,5 điểm. Chấm riêng: chỉ hơn 0,1 | **Đạt khi so cạnh nhau, chưa đạt khi chấm riêng.** Cần Sếp xem để chốt |
| H1: sa bàn tăng "hiểu" từ 1 điểm, "chân thực" giảm không quá 0,5 | Chấm riêng: "hiểu" không tăng, "chân thực" giảm 1. So cạnh nhau: sa bàn "giúp hiểu rất rõ, không mất chân thực đáng kể" | **Chưa rõ.** Nên đổi sang phong cách bản vẽ kỹ thuật rồi test lại |
| H3: có cần nhạc không | So cạnh nhau: bản không nhạc đứng cuối (5,5). Chấm riêng: ngang nhau | **Cần nhạc**, nhưng nhạc phải biết tắt. Khớp với nghiên cứu 9/10 video viral có nhạc |
| H4: không có đoạn quá 45 giây chỉ một loại hình | Đạt (cảnh dài nhất 4,3 giây, xen tư liệu, ảnh, sa bàn) | Đạt |
| H5: giờ công | Khoảng 3 giờ máy cho toàn bộ: nghiên cứu nguồn, dữ kiện, giọng, ảnh AI, bộ mẫu, render, chấm. Phần làm một lần: `prep.py`, `Test.tsx` | Bộ mẫu dùng lại được. Mỗi tập vẫn tốn công chọn cảnh và kiểm từng clip |

## Bài học quy trình
- **Whisper cắt theo câu không đủ tin cậy để gán người nói** trong băng radio nhiều tiếng ồn. Phải kiểm từng đoạn tiếng gốc bằng cách chép lời riêng clip đó, rồi đối chiếu với bản ghi lời AFJ.
- Phim 1970 có nhiều khung nhiễu băng (VHS), bảng đo phim, khung chữ của đài truyền hình. Ảnh ghép mỗi 1-3 giây quanh mốc cắt bắt được hết. Ảnh ghép mỗi 40 giây thì không.
- Gemini chấm riêng từng bản thì cho điểm sát nhau. Muốn phân biệt phương án thì phải cho **so cạnh nhau**.
- Tài khoản Chrome của Sếp chưa có kênh YouTube, nên chưa vào được Audio Library. Nhạc trong test lấy từ Pixabay (Sếp duyệt chỉ cho test).

## Đề xuất bước tiếp (chờ Sếp)
1. Sếp xem 3 bản v2 và chọn bản thích nhất.
2. Nếu chọn B: sửa thêm 3 việc rồi chấm lại, so cạnh bản B v2:
   - (a) Đổi sa bàn sang phong cách bản vẽ kỹ thuật nét mảnh, bỏ khối 3D bóng.
   - (b) Thêm 3-4 giây sơ đồ luồng khí.
   - (c) Giới thiệu "Odyssey" ở seg2.
3. Thử nhạc ở mức dưới giọng 14-16 dB (gần mức đo được ở video viral).
4. Đưa kết luận vào DNA mục 8 (hình) và 9 (âm thanh) sau khi Sếp chốt. Đổi DNA phải hỏi Sếp.

## Quyết định của Sếp (2026-12-04)
- **Chọn bản B** làm phong cách dựng mặc định. Đã ghi vào `docs/craft-playbook.md` B.1-B.3 (sổ tay 1.5).
- **Bỏ mọi chữ ghi AI trên hình**, gồm "KI-Illustration" và "Erzählstimme: KI-generiert". Minh bạch về AI chuyển sang câu nói ở đầu tập, mô tả video và nhãn YouTube (hiến pháp 4.3 Điều 3 mục 9). Đã sửa `AGENTS.md`, `card-rules.md`, `channel-page.md`, `decisions.md`.
- Bản cuối: `cache/apollo13-test/out/v3/Apollo13-test-B-final.mp4`. Sa bàn vẫn dùng vật thể AI, chỉ bỏ chữ ghi trên hình.
- Có làm thử bản B2 (thay sa bàn AI bằng sơ đồ gốc NASA), do em hiểu nhầm ý Sếp. Không dùng. Mã vẫn để trong `Test.tsx` (composition `Apollo13B2`) để tham khảo.
