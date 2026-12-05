# QC vòng 3 phương án v3 (Fable 5.2, `claude -p --model claude-fable-5-2`, 2026-12-06)
Bản được chấm: research/pipeline-v3-proposal.md tại commit 630310c. Nguyên văn đầu ra:

**Kết luận vòng 3:** không còn lỗi nặng. 13/16 mục vòng 2 đã sửa đúng, 3 mục còn sót (V20, V22, L14), và luật logo mới chỉ được ghi thành chữ, chưa có đường thực thi. Em không sửa file nào.

Chỗ em không kiểm được:
- Trang trợ giúp YouTube: WebFetch bị từ chối quyền lần thứ ba, nên bảng 2.6.4 vẫn chưa ai đối chiếu với trang gốc.
- Điểm lượt 1 từng chương: lệnh Python đếm bị từ chối, em dựa vào số đã khớp ở vòng 2.

**Số em tự đếm lại (đều khớp đề xuất):**
- Sổ cổng 208 và 189 dòng; Gemini E002 58 dòng (`status.yaml:34` ghi 62); GPT E002 135 bản ghi.
- Lượt chấm chương 46 (E001) và 29 (E002).
- E002: 213 cảnh, 12 `reuse_ok`, 82 `stand_in`, 3 `short_ok`; bản cuối 86 KHÔNG ĐẠT, 2 lỗi nặng (`gates.jsonl:180`).
- Vòng làm lại 2,6 giờ (50 phút + 1,6 giờ + 10 phút).
- Mục 3.1: tầng B 3,58–4,25 giờ, tầng C 5,7–7,7 giờ, tổng 9,3–12 giờ.

## 1. Kiểm các mục vòng 2

| Mã | Kết quả | Ghi chú |
|---|---|---|
| V15 | chưa xong hẳn | đã quét theo mẫu credit; mẫu còn hở, xem L16 |
| V16, V17, V18, V23 | đã xong | dòng 265, 268, 269, 54 |
| V19 | đã xong | ba ca nghiệm thu E002 đều có tên Đức trong câu (`script.de.md:163`, `:178`, `:285`); còn L19 |
| V20 | chưa xong | mục 2.6.5 đã chuyển sang hub, nhưng dòng 109 và mục 4 chưa đổi theo (V26) |
| V21 | đã xong | cách lưu sinh L18 |
| V22 | chưa xong hẳn | bảng 3.1 đã cộng lại đúng; còn V27 và L15 |
| L8–L13 | đã xong | L11: dòng 71, 79, 330 vẫn ghi cứng ≤ 3 và ≤ 5 dù mục quyết 10 nói chốt sau (gộp vào L15) |
| L14 | chưa xong | L20 |
| Số lệch | đã xong | |

## 2. Lỗi mới

| Mã | Mức | Vấn đề | Bằng chứng | Đề nghị sửa |
|---|---|---|---|---|
| V24 | vừa | Logo "từ E002" không có đường làm cho E002. Đề xuất không đụng E002 và danh sách MrBeast quyết không có mục logo. Thêm logo vào bộ mẫu làm đổi mã băm mọi cảnh, tức E002 phải render lại cả 213 cảnh, ngược luật "không render lại cả tập". Bản mới cũng làm mất hiệu lực các cổng chương và ngoại lệ bản cuối. Media E002 bị xóa lúc 12:57 hôm nay. | đề xuất dòng 2, 54, 336, 368; `render.py:32-35`, `:74` (băm toàn bộ `core/remotion/src`); `E002/status.yaml:37` | Thêm mục quyết 11: E002 dựng lại một lượt gộp (logo, bỏ QUELLEN, chú thích) hay giữ bản trong kho; có hoãn xóa media không; chấm lại cổng nào. Nếu dựng lại thì MrBeast ghi ngoại lệ luật render. |
| V25 | vừa | Luật logo thiếu thông số để dựng và kiểm, và không có việc nào ở mục 4. Dòng 368 chỉ ghi góc và độ đậm. Chưa nói: file nào, cỡ, hiện từ giây 0 hay sau hook, có hiện trên tên chương, lời trích, sa bàn, và vùng màn hình kết hay không. Vùng màn hình kết hiện là "không lớp phủ nào". Phương án của worker logo lệch quyết định của Sếp ở bốn điểm: 0,72 thay vì 85%, trắng một màu thay vì 3 màu, áp từ tập sau E002, có thử ident. Việc 0.5 và 0.6 không nhắc vẽ logo hay kiểm chồng vùng; không có ca nghiệm thu. | đề xuất dòng 153, 322-323, 368; `Episode.tsx:3`; `types.ts:75`; `channel-dna.md:82`; nhánh `raumzeugen-logo-design` commit 3771ba6, `research/brand/logo-r/on-video.md`; `AGENTS.md:126`; `decisions.md:106`, `:202` | Thêm mục 2.8 kiểu 2.7: bảng thông số theo quyết định của Sếp, bảng chỗ phải đổi (`bo-ao.md`, `skins.ts`, `Episode.tsx`, `contact_sheet.py`, `plan_lint.py`, `qc-checklist.md`, `AGENTS.md`, `decisions.md`), việc 0.18 thuộc 0A. Ghi rõ logo phải vào main trước B0 của E003. MrBeast quyết vùng màn hình kết. |
| V26 | vừa | Cách sửa V20 mới làm một nửa. Dòng 109 vẫn ghi dữ liệu dùng chung "ghi thẳng vào main qua commit nhỏ", ngược dòng 245 (bản làm việc ở hub, máy không push). Mục 4 không có việc chuyển từ điển phát âm sang hub. Sổ ở hub nằm ngoài git và chỉ về main lúc giao kho, nên tập bỏ dở hoặc hỏng máy là mất. | đề xuất dòng 109, 245, 320, 329; `rz.py:32` | Sửa dòng 109 theo 245. Thêm việc vào 0.3: `voice.py`, `names.py` đọc và ghi từ điển ở hub; sao lưu hub lên Drive mỗi lần giao kho. |
| V27 | vừa | Cách sửa V22 hạ sàn chấm toàn chương từ 85 xuống 80 mà không đưa vào danh sách MrBeast quyết. Luật hiện hành: lượt toàn chương ≥ 85, sàn 80 chỉ cho lượt có phạm vi. Cùng dòng tự mâu thuẫn: "theo thang bản cuối" (85) rồi "sàn có phạm vi (80)". | đề xuất dòng 154; `config.yaml:64-65`; `pipeline.md:212` | Thêm vào mục quyết 5. Chọn một cách nói: lượt xác nhận chỉ xét "0 lỗi nặng", điểm ≥ 80. |
| L15 | nhẹ | Số chưa đồng bộ sau khi sửa V22. Dòng 290 và 295 vẫn ghi tầng C 5,5–7,5 giờ và "9–12 giờ công". Tập 22–26 phút chưa nhân lại: 5,7–7,7 × 1,3 ra 7,4–10 giờ (đề xuất ghi 7–9,8), tổng 12,1–15,6 giờ (ghi 11,5–15,4). "Không có minh họa thì 4–5 giờ" đúng ra là 4,2–5,2 giờ. | đề xuất dòng 50, 290, 291, 295 | Rà một lượt. Tập chuẩn nay vượt 10 giờ tầng dựng, nên ghi thẳng "không khả thi 1 tập/ngày nếu không xen tập ngắn". |
| L16 | nhẹ | Mẫu credit không bắt được ca mà chính đề xuất đòi bắt. "Simulation: NASA SVS, 2013" và "Rekonstruktion: NASA SVS, 2013" không có tiền tố nào trong danh sách và không phải dòng chỉ gồm tên tổ chức. Ngược lại `Foto:` đã là LỖI trong khi việc bỏ tiền tố này còn chờ MrBeast, nên "Foto: 1970" (chú thích thời điểm) bị chặn. | đề xuất dòng 270-271; `E001/edl.json:246`, `:267`, `:1065` | Thêm mẫu "tiền tố + tên tổ chức hoặc mã ảnh". `Foto:` kèm ngày chỉ cảnh báo tới khi MrBeast chốt mục 9. |
| L17 | nhẹ | Lời nhắc người chấm hiện coi "logo, watermark" là lỗi; đề xuất chỉ sửa `visual-policy.md`. Danh mục cảnh không ghi vị trí chữ của phim gốc, nên logo có thể đè chữ tư liệu ở góc phải trên. Logo chưa gắn với bộ áo, trong khi kênh 2-3 có bộ áo riêng. | `gpt_review.py:196`; `review-brief.md:22`, `:27`, `:65`; `pipeline.md:56`; `channel-dna.md:81` | Sửa các lời nhắc thành "logo của bên khác". B1b ghi "chữ ở góc phải trên", `plan_lint` cảnh báo. Logo là ô của bộ áo; bộ áo khác mà hiện logo R là LỖI. |
| L18 | nhẹ | Dãy màu 32×18 dạng hex, 1 khung/giây: em ước khoảng 3,5 KB mỗi khung, khoảng 0,5 MB mỗi tập. Bản chép vào `docs/illus-used.tsv` làm git phình theo ngày và sát luật cứng 9. | đề xuất dòng 245, 247 | Bản trong git chỉ giữ thông số; dãy màu để ở hub và Drive. |
| L19 | nhẹ | B4: máy khớp được tên trong khối thực thể, nhưng vế "kể một sự việc xảy ra ở đó" máy không tự phán; đề xuất chưa nói ai phán. | đề xuất dòng 145 | Máy đánh dấu mọi câu có thực thể nơi/người/tàu; GPT phán có khẳng định sự việc không, trong cùng lượt soi B4. |
| L20 | nhẹ | Bảng nhãn YouTube 2.6.4 vẫn dựa trên kết quả tìm kiếm, chưa ai mở trang gốc. | đề xuất dòng 231, 442 | Một phiên có quyền mở web kiểm trước khi chép vào `visual-policy.md`. |

**Các mặt khác:**
- Không sót lỗi hay lượt làm lại lớn nào của E001, E002.
- Không có quyền nào bị chuyển sai người: Sếp vẫn chỉ duyệt chủ đề và tiêu đề; cách dùng hub trả quyền commit, push về MrBeast.
- Sàn 75% liệt kê đủ chỗ phải đổi.
- Kiểm trùng giữa tập khả thi trên giấy; ngưỡng hình còn chờ đo ở đợt 0B.

TỔNG: nặng 0, vừa 4, nhẹ 6
