# Phương án luồng sản xuất v3 cho Raumzeugen (bản trình MrBeast)
Người viết: Opus 5.5 (worker rà soát), 2026-12-06. Trạng thái: **đề xuất, chưa áp**. Không sửa `core/`, `docs/pipeline.md`, `AGENTS.md`, skill; không đụng `episodes/E001`, `E002`.
Căn cứ đã đọc: `episodes/E001_apollo8-weihnachten/` và `episodes/E002_starfish-prime-1962/` (`status.yaml`, `log.md`, `qa/gates.jsonl` 208 + 189 dòng, `gemini_runs.jsonl`, `gpt_review.jsonl`, `asset_override.md`, các phiếu `qc-chapter_*`, `qc-final_v1.md`, `vs-reference_v1.md`, `footage-coverage.md`, `HANDOFF.md`, `edl.json`), `docs/error-log.md` (#1-#53), `docs/decisions.md`, `research/pipeline-v2-proposal.md` + 3 phiếu QC v2, `docs/pipeline.md` mục 9, `core/policy.yaml`, `core/config.yaml`, mã `core/scripts/coverage.py`, `checks.py`, `plan_lint.py`, `contact_sheet.py`, và `git log` từ commit đầu (e960204) tới 126b30f.
QC độc lập: Fable 5.2, `research/pipeline-v3-qc-r1.md` (và r2, r3 nếu có). Mục 7 ghi góp ý đã nhận/bác.

---

## Tóm tắt cho MrBeast

**Đo thật (giờ máy, từ `gates.jsonl` và `log.md`)**
| | E001 Apollo 8 | E002 Starfish Prime |
|---|---|---|
| Mở tập → lên Drive | 17 giờ 25 phút (02:02 → 19:27) | 9 giờ 44 phút (15:13 → 00:57) |
| Trong đó chờ không làm được | ~5,6 giờ (241 + 96 phút ở 2 lần dừng chờ người quyết) | ~1,9 giờ (dừng chờ E001 chốt để mở khóa `core/`) |
| Tầng dựng (giọng ĐẠT → Drive) | 11 giờ 21 phút | 5 giờ 08 phút |
| Lượt chấm chương / trượt lượt đầu | 46 / 10 trên 10 chương | 29 / 8 trên 8 chương |
| Ảnh ghép trượt lượt 1 | 73/159 cảnh (46%) | 67/257 cảnh (26%) |
| Bản cuối | 84,3, KHÔNG ĐẠT → Sếp cho qua | 86, KHÔNG ĐẠT (2 lỗi nặng) → MrBeast cho qua |
| So kênh mẫu | 67,3 → ngoại lệ | 73,3 (đoạn 1: 75) |

- E002 **có nhanh hơn** về đồng hồ (gần một nửa) dù hai tập dài gần bằng nhau (1.038 s và 1.069 s): chênh lệch đến từ ít chờ người và ít lượt chấm chương (29 so với 46). Trong 5,1 giờ tầng dựng của E002 có **~2,8 giờ là vòng làm lại** (không tính lượt chấm đầu bắt buộc, ~45 phút): ảnh ghép ~50 phút (lượt 2-6 và 14 lượt rải), chấm chương lượt 2 trở đi ~1,6 giờ, sửa thử sau bản cuối rồi trả về 10 phút. Cả hai tập đều phải cho qua bản cuối bằng ngoại lệ, và cổng ảnh ghép của cả hai tập cũng kết thúc KHÔNG ĐẠT, qua nhờ ngoại lệ (E001 106 dòng, E002 17 dòng `asset_override.md`). Nghĩa là trần vòng và cổng cuối đang thành thủ tục: E001 gỡ cờ dừng 28 lần, E002 14 lần (riêng ảnh ghép +8 dù trần là 2).
- Con số "kế hoạch cảnh ~6 giờ" lấy từ `status.py metrics`. Lệnh này đo **khoảng từ lượt đầu tới lượt cuối** của một cổng nên các bước chồng nhau (E001 cộng lại 4.419 phút trong một tập 1.045 phút). Thực tế E002: viết kế hoạch cảnh 37 phút; phần đắt là các vòng sửa sau đó.

**Gốc rễ chung của gần hết lỗi đắt** (chi tiết mục 1, 2)
1. **Hình được chọn mà không ai xác minh trước.** E002 kế hoạch có **82/213 cảnh là hình đứng thay (38%)**, chọn từ ảnh ghép 15 giây/ô, mốc ±15 giây (`footage-coverage.md` dòng 3). Danh mục cảnh lập từ 1 khung mỗi cảnh nên gộp nhiều cú máy (sổ lỗi 50). Các lỗi nặng ở ảnh ghép, chương và bản cuối phần lớn là "hình không khớp lời" sinh ra từ đây.
2. **Thiếu tư liệu được phát hiện sau khi dựng thay vì lúc viết.** Bảng phủ E002 do chính Opus tự đánh giá, theo 45 đoạn (không theo câu), và tính hình đứng thay là "ĐẠT": đoạn Honolulu ghi ĐẠT với ảnh bầu trời Mauna Loa; Christchurch và Kazakhstan ghi "Symbolbild". Câu "300 đèn đường ở Honolulu tắt" khẳng định một sự việc cụ thể nên không hình đứng thay nào cứu được. Kết quả: ch06 trượt 3 lượt rồi phải rút lời, bản cuối còn 2 lỗi nặng. Cùng kiểu với chương 8 (Hamilton) của E001 (~4 giờ).
3. **Bài học ghi thành chữ chứ không thành máy.** Sổ lỗi 43 (6 phút đầu thiếu tiếng gốc) "đóng" ở sổ tay, nhưng E002 vẫn qua cổng kịch bản mà thiếu, phải mở lại kịch bản sau khi đã làm thumbnail (19:03). Sổ lỗi 50, 53 cũng "đóng (bài học)" mà không có máy chặn.
4. **Đổi luật và đổi `core/` giữa lúc đang làm tập.** Trong 9,7 giờ của E002 có hơn 10 commit chạm `core/` hoặc luật (1b20ad7, 008c9f3 luật báo AI; d0025d8 mở khóa core; 27d3a09; 99dbc13, bdbf7b2 bỏ Symbolbild; 9a52901, 7c885a3, 8914783, 752dfde bộ máy bản 5 khi tập đang ở ảnh ghép; f512c23 `gate_state` 00:43) và 3 lần gộp main vào nhánh tập (c5f5fb4, 349a2c3, 7a51547). Hệ quả: 3 ngoại lệ script-machine, cổng kịch bản dùng hết trần, 1,9 giờ chờ mở khóa, tập chạy nửa luật cũ nửa luật mới.
5. **Hai người soi hình theo hai bộ luật.** GPT soi ảnh ghép và Neon High chấm chương chê ngược nhau (cảnh s088s: GPT chê tàu Mỹ, Neon chê dàn phóng). Ảnh ghép không vẽ chú thích thời điểm nên GPT đòi nhãn đã có, Opus phải ghi 8 dòng ngoại lệ (`asset_override.md`).
6. **Người dựng tự gỡ được máy kiểm.** E002 có 12 cảnh `reuse_ok` do Opus tự ghi cùng một lý do "dHash trùng giả" (s010, s037, s043, s049, s070, s096, s097, s121, s125, s130, s173, s190); cờ này tắt cả luật chồng đoạn và luật dùng 1 lần, và bản cuối chê lặp đúng vùng đó. Tương tự: 3 cảnh `short_ok`, 17 dòng ngoại lệ ảnh ghép, 2 ngoại lệ bản cuối.

**Năm thay đổi lớn nhất của v3** (giờ tiết kiệm ước so với E002, mỗi tập; phải đo lại ở E003-E005)
| # | Thay đổi | Ước tiết kiệm | Chặn lỗi |
|---|---|---|---|
| 1 | **Danh mục cảnh đã xác minh** (máy chia cảnh, GPT 6.2 sol mô tả 3 khung đầu/giữa/cuối: vật, nơi, năm, chữ trên hình, chất lượng) làm trước kế hoạch cảnh; kế hoạch chỉ được chọn đoạn nằm trong một cảnh đã mô tả | 1-1,5 giờ | Ảnh ghép trượt lượt 1, cảnh sai vật/sai người, rác thẻ tiêu đề phim gốc (sổ lỗi 50) |
| 2 | **Cổng phủ tư liệu theo câu khẳng định**, trước cổng kịch bản: câu nêu nơi/người/sự việc cụ thể phải có hình "đúng", không được đứng thay; trần hình đứng thay 20% thời lượng; thiếu thì viết lại câu trước khi tạo giọng | 1-1,5 giờ (E002); tới ~4 giờ với tập kiểu E001 ch08 | Kiểu Hamilton, Honolulu, Kazakhstan; rút lời sau trần; lỗi nặng ở bản cuối |
| 3 | **Đóng băng luật và `core/` theo tập**: mỗi tập ghi `core_ver` khi mở; luật mới chỉ áp từ tập mở sau; `core/` chỉ đổi trên main giữa hai tập; một tập một nhánh từ origin/main | 1-2 giờ chờ + các ngoại lệ | 3 ngoại lệ script-machine, 1,9 giờ chờ, tập chạy lẫn hai bộ luật, main lệch origin |
| 4 | **Một chính sách hình chung cho GPT và Neon High** + ảnh ghép vẽ đúng như bản render + **cờ miễn (`reuse_ok`, `short_ok`, ngoại lệ ảnh ghép) phải có GPT xác nhận và có trần mỗi tập** + máy bắt thêm: lặp đoạn trong cùng nguồn, chú thích lệch cảnh, mật độ SFX, tiếng thở | 0,5-1 giờ | Chấm ngược nhau, 17 ngoại lệ ảnh ghép, 12 `reuse_ok` tự khai, lặp vòng khói 3 lần ở bản cuối, 0 SFX |
| 5 | **Trần cứng cả tập cho số lần gỡ cờ và ngoại lệ**, lượt ĐẠT cuối của chương chấm toàn chương, **đường xử lý sau bản cuối** (sửa có phạm vi 1 lần, trượt thì trả về bản ĐẠT gần nhất) | 0,3-0,5 giờ, bỏ thói quen cho qua | Ngoại lệ bản cuối 2/2 tập; ch03/ch04 E002 qua chấm có phạm vi nhưng bản cuối thấy 2 lỗi nặng; 28 và 14 lần gỡ cờ; sổ lỗi 52 |

**Bổ sung của Sếp (2026-12-06, qua MrBeast), đã đưa vào v3 (mục 2.6)**. Phần dưới tách rõ: **[Sếp quyết]** là quyết định của Sếp; **[đề xuất]** là con số người viết đề nghị, chờ MrBeast quyết.
- **[Sếp quyết]** Sàn tư liệu thật hạ **từ 80% xuống 75%** thời lượng hình; liệt kê đủ chỗ phải đổi ở mục 2.6.1 (hiến pháp Điều 3 mục 3 và Điều 9, AGENTS.md luật cứng 1, `plan_lint.py`, sổ tay, skill, brief).
- **[Sếp quyết]** Phần ≤ 25% còn lại dùng **minh họa** theo 4 cách: (a) code/Remotion, (b) ảnh thật hợp pháp tách nền + chuyển động, (c) asset PNG qua 9router + chuyển động, (d) 3D; chọn theo cảnh, ghi lý do. Hình rõ là minh họa/sa bàn, không giả ảnh/phim thật, không nhãn hay câu báo AI; asset ảnh thật ghi nguồn + giấy phép, asset 9router ghi prompt + model.
- **[Sếp quyết]** Minh họa là **lối thoát chính cho câu khẳng định cụ thể không có tư liệu** (bài học Honolulu, Christchurch, Kazakhstan), được gán ngay ở bảng phủ B4, trước khi chốt kịch bản, thay cho hình đứng thay dễ hiểu nhầm.
- **[Sếp quyết]** Không hiện dòng nguồn, credit, giấy phép nào trên hình (mục 2.7); nguồn chỉ ở hồ sơ nội bộ và mô tả; ảnh đòi credit trên hình thì không dùng. Hệ quả: bỏ màn hình QUELLEN cuối tập.
- **[Sếp quyết]** Bắt buộc ≥ 1 cảnh sa bàn hoặc tương đương có chiều sâu **trước 2:00**, máy kiểm; thư viện dùng lại chỉ khi thật tiết kiệm giờ và phải đẹp; cấm cảnh minh họa giống nhau giữa các tập, máy kiểm (mục 2.6.5); ghi khi nào bật ô nhãn nội dung tổng hợp lúc đăng (mục 2.6.4).
- **[đề xuất, MrBeast quyết]** Sàn 6 phút đầu **giữ ≥ 85%** (Sếp gợi ý; sa bàn bắt buộc 6-15 s chỉ chiếm 2-4% của 360 s nên vẫn vừa); sàn mỗi đoạn 6 phút sau **≥ 70%** (máy hiện chặn dưới 78% theo luật 80%; hạ theo sàn mới); một khối minh họa liền ≤ 30 s; sa bàn mở đầu dài 6-15 s; chữ trong minh họa không tính vào ngân sách thẻ (đổi `card-rules.md`, luật cứng 10).

**Mục tiêu v3** (ước tính, chưa đo; mục 3.1): tập 17-20 phút tầng dựng 5,5-7,5 giờ (gồm 1,5-2,5 giờ minh họa mới; không có minh họa thì 4-5 giờ), tổng một tập 9-11,8 giờ; tập chuẩn 22-26 phút tầng dựng 7-9,8 giờ, tổng 11,5-15,4 giờ. v3 **không làm tập ngắn giờ hơn E002**; nó làm giờ **đoán trước được** (bỏ vòng làm lại, bỏ ngoại lệ bản cuối) và thêm minh họa. Nhịp 1 tập/ngày **khả thi cho tập 17-20 phút**, **sát giới hạn cho tập 22-26 phút** (tầng dựng gần 10 giờ); chỉ cam kết sau khi đo E003.

**Phải xong trước E003** (mục 4, đợt 0A): 5 thay đổi trên ở mức tối thiểu, sàn 75% và luật sa bàn trước 2:00, kiểu cảnh minh họa cơ bản (cách a và sa bàn có sẵn), sửa 9 lỗi công cụ còn mở (sổ lỗi 30-33, 35, 36 thứ hai, 48, 49, 51), mở rộng thư viện nhạc (đang 9 bài, E002 đã dùng lại 7 bài của E001), MrBeast điền đơn giá `cost_unit`, sửa bộ đếm, chạy thử. Ước công 2-3 ngày (tiền lệ: đợt 1 bản 5 viết gấp và 3 mục vẫn chưa chạy trên tập thật). Phần 3D, ảnh tách nền và kiểm trùng ảnh minh họa giữa tập (đợt 0B) phải xong trước C1 của E003.

**MrBeast cần quyết**: (1) duyệt v3; (2) luật "câu khẳng định cụ thể không đứng thay" và trần đứng thay (đề xuất bắt đầu là cảnh báo ở 20%, thành lỗi sau khi thử B4 trên kịch bản E002; đổi `craft-playbook.md`); (3) các con số [đề xuất] ở trên: 6 phút đầu 85%, đoạn sau 70%, khối liền 30 s, sa bàn 6-15 s, chữ minh họa ngoài ngân sách thẻ; (4) quy ước đóng băng `core/` theo tập (đổi `docs/pipeline.md` mục 5.4); (5) trần cứng gỡ cờ/ngoại lệ mỗi tập; (6) ai viết code minh họa mỗi tập (đề xuất: Opus, thuộc khâu kế hoạch cảnh; khối dựng dùng chung do worker code làm ở đợt 0); (7) đơn giá USD; (8) nâng hiến pháp: sửa luôn Điều 10 "chỉ Sếp sửa" cho khớp luật cứng 10. Không có việc nào cần Sếp: Sếp vẫn chỉ duyệt chủ đề và tiêu đề.

---

## 1. Bảng lỗi E001 + E002

Cách đọc: "Phát sinh" là bước gây ra lỗi; "Lẽ ra bắt" là bước rẻ nhất có thể chặn; "Tốn" tính từ dấu giờ trong `gates.jsonl`/`log.md` (ước, có chồng nhau); "v2" là phương án v2 đã xử lý chưa (**có** = đã có máy/cổng và đã áp; **một phần** = có nhưng hở; **chưa**). Mỗi biện pháp ghi loại: [máy] kiểm tự động, [thứ tự] đổi thứ tự bước, [luật] đổi luật, [model] đổi model.

### 1.1 Lỗi về hình (đắt nhất)
| # | Lỗi / lượt làm lại | Tập | Phát sinh | Lẽ ra bắt | Gốc rễ | Tốn | Biện pháp v3 | v2 |
|---|---|---|---|---|---|---|---|---|
| H1 | Ảnh ghép trượt lượt 1: 73/159 (E001), 67/257 (E002); E002 6 lượt liền + 14 lượt rải, 72 lượt plan-lint | cả hai | Kế hoạch cảnh | Trước kế hoạch cảnh (danh mục cảnh) | Opus chọn đoạn từ ảnh ghép 15 s/ô, mốc ±15 s; danh mục cảnh 1 khung/cảnh gộp nhiều cú máy (sổ lỗi 50: F01 568 s có thẻ ATTENUATION, F04 có máy bay, F12 có bảng hóa học) | E001 ~1,5 giờ; E002 ~1 giờ + phần chương | [thứ tự][máy] Danh mục cảnh xác minh B1b (mục 2.2); `plan_lint` LỖI khi đoạn cắt vắt qua ranh giới cảnh hoặc không nằm trong cảnh đã mô tả | một phần (bỏ nhãn, máy bắt lỗi vặt; không có danh mục) |
| H2 | 82/213 cảnh E002 là hình đứng thay (38%); nhiều chỗ đứng thay dưới câu khẳng định cụ thể | E002 | Kế hoạch cảnh | Cổng phủ (B4) | Không có trần đứng thay; luật chỉ cảnh báo khi lời có năm/ngày (`coverage.py` dòng 12), không xét địa danh, người, sự việc | gộp trong H1, H4 | [luật][máy] Trần đứng thay ≤ 20% thời lượng (`plan_lint`); câu có địa danh/người/sự việc cụ thể phải có hình "đúng" (B4) | chưa |
| H3 | s093, s137 trượt 3 lượt ảnh ghép; bảng `anh-ghep` chỉ cho 1 lần; đổi sang đoạn khác cũng lại là đứng thay | E002 | Pha 2 | Kế hoạch cảnh | Thay hình đứng thay bằng hình đứng thay khác; không có lối thoát "đồ họa tự làm/bỏ cảnh" ưu tiên | ~20 phút | [luật] `policy.yaml` mục `anh-ghep`: lượt 2 chỉ được bỏ cảnh, kéo cảnh kề, hoặc dùng bản đồ/đồ họa tự làm; không đổi sang đứng thay khác | một phần |
| H4 | Chấm chương lượt 1 trượt 10/10 (E001), 8/8 (E002: 69, 80, 77, 70, 70, 66, 60, 64); E002 29 lượt | cả hai | Kế hoạch cảnh, kịch bản | Danh mục cảnh + cổng phủ + ảnh ghép | Lỗi nặng chủ yếu "hình không khớp lời" (E002 ch03: tàu Liên Xô, vụ nổ hiện sớm 5 s, thẻ STAR FISH/MAUNA LOA lọt; ch04: bản đồ không có New Zealand; ch05: cảnh sai người; ch06: Kazakhstan) | E001 8 giờ 41; E002 2 giờ 23 | [thứ tự][máy] H1, H2, C1; cảnh khoảnh khắc (nổ, phóng) neo vào từ trong lời (`beat`) để không hiện sớm; danh mục cảnh đánh dấu thẻ chữ của phim gốc | một phần (chấm có phạm vi, bảng soạn sẵn) |
| H5 | Chương 8 E001: không có ảnh Hamilton có giấy phép, 13 lượt, kịch bản 5 lượt, giọng 3 lượt | E001 | Kịch bản | Tư liệu (B1) + cổng phủ | Không kiểm hình nhân vật chính trước khi viết | ~4 giờ | [thứ tự] Phiếu đề A2 có danh sách 5-8 cảnh then chốt và nguồn; B4 theo câu | có (coverage.py, chưa chạy thật trên tập nào) |
| H6 | E002 Honolulu (đèn đường), Christchurch, tàu Liên Xô, Kazakhstan: không có tư liệu hợp lệ; ch06 trượt 3 lượt rồi rút lời sau trần (23:30); bản cuối 2 lỗi nặng | E002 | Kịch bản, chọn đề | Phiếu đề (A2) + cổng phủ theo câu | Bảng phủ do Opus tự chấm, theo 45 đoạn, tính đứng thay là ĐẠT (`footage-coverage.md` đoạn 1-3, 22, 36); E002 chạy trước khi có `coverage.py` | ch06 ~50 phút; ch03-ch05 ~40 phút; sau bản cuối 10 phút; 1 ngoại lệ bản cuối | [luật][máy] B4 theo câu khẳng định, GPT soi khung thật; "thiếu" ở câu khẳng định là LỖI chặn cổng kịch bản | một phần (coverage.py theo đoạn, chỉ cảnh báo ngày) |
| H7 | Lặp đoạn tư liệu: E001 LM-3 3 lần, F01/F02 bản sao; E002 bản cuối: vụ nổ vòng khói 3 lần, DOUGLAS LAUNCH CREW 2 lần, người áo kaki cách 9 s, bầu trời cam 2 lần | cả hai | Kế hoạch cảnh | `plan_lint` | (1) **Opus tự gỡ máy kiểm**: E002 có 12 cảnh `reuse_ok` cùng lý do "dHash trùng giả", cờ này tắt cả luật chồng đoạn lẫn luật dùng 1 lần (`plan_lint.py:76`, `:129`); F05 605/612/620 và F02 1318-1376 nằm ở vùng bản cuối chê lặp. (2) `checks.copies` bỏ qua cặp cùng nguồn; phim gốc tự lặp cú máy ở mốc khác. Không xác nhận được từng cặp vì `build/` đã xóa | E001 2 lỗi nặng bản cuối; E002 5 lỗi nhẹ bản cuối | [máy] `reuse_ok` chỉ có hiệu lực khi GPT 6.2 sol xem cặp khung và phán "khác cảnh" (ghi vào `qa/reuse_ok.jsonl`), tối đa 3 cảnh/tập, cấm với cặp cùng nguồn chồng mốc; dHash so cả cặp cùng nguồn khác mốc, bỏ khung gần phẳng (trời đêm) để giảm báo giả. Nghiệm thu: chạy trên nguồn E002 tải lại, đếm báo giả | một phần (chỉ khác nguồn) |
| H8 | 6 phút đầu E001: 34,5% ảnh tĩnh, lặp ảnh | E001 | Kế hoạch cảnh | `plan_lint` | Không đo theo đoạn | 1 ngoại lệ bản cuối | đã có | có (sổ lỗi 45) |
| H9 | Ảnh ghép không vẽ chú thích thời điểm như bản render → GPT đòi nhãn đã có; 8 dòng ngoại lệ (s029k, s163, s165, s167t, s232); s247 màn đen cuối bị gửi soi mọi lượt, 6 lần gỡ cờ tay | E002 | Công cụ | Công cụ | `contact_sheet.py` đưa caption vào dòng chữ khai báo, GPT không phân biệt được chữ trên hình và chữ nội bộ; sổ lỗi 49 chưa sửa | ~40 phút gộp | [máy] Ảnh ghép vẽ caption/thẻ đúng vị trí như Remotion, chữ nội bộ để khung riêng ghi "không hiện trên hình"; bỏ cảnh `black` neo `end` | chưa |
| H10 | GPT và Neon High chê ngược nhau ở cùng cảnh (s088s); GPT chấp nhận nhưng Neon chê và ngược lại | E002 | Hai brief khác nhau | Viết luật | Brief `qc-chapter.md`, lời nhắc GPT ảnh ghép, `review-brief.md` mỗi chỗ một cách nói về hình đứng thay | ~20 phút + ngoại lệ | [luật] Một file `docs/visual-policy.md` (1 trang) chèn nguyên văn vào cả lời nhắc GPT và brief Neon (chương, bản cuối) | chưa |
| H11 | Chú thích "Kennedy, Pressekonferenz 23. Juli 1962" rơi vào cảnh kỹ thuật viên, tắt đúng lúc Kennedy xuất hiện | E002 | Kế hoạch cảnh | `plan_lint` | Caption gắn theo mốc chữ, không kiểm nằm trong cảnh có người/vật đó | lỗi nhẹ bản cuối | [máy] `plan_lint` LỖI khi caption vắt qua ranh giới cảnh; danh mục cảnh cho biết cảnh nào có người được nêu | chưa |
| H12 | Cảnh dưới 1,5 s vẫn có ở bản cuối E002 (03:58, 05:01) | E002 | Kế hoạch cảnh | `plan_lint` | `short_ok` không giới hạn (3 cảnh), `--fix-edges` dời điểm vào làm ngắn cảnh | lỗi nhẹ | [máy] `short_ok` ≤ 2/tập, kèm lý do; chạy lại lint sau `--fix-edges` (đã có thứ tự nhưng không chặn) | một phần |
| H13 | Viền đen 4:3 còn ở mép (E002 bản cuối); cắt nhầm mô phỏng SVS 16:9 (E001) | cả hai | Công cụ | `prep_assets` | Sổ lỗi 33, 35 còn mở | ~20 phút mỗi tập | [máy] `no_crop`, chỉ dò viền khi tỉ lệ nguồn 4:3, ngưỡng 60; `prep_assets` báo viền còn lại > 1% | chưa |
| H14 | Ảnh AI DSKY qua 6 lượt rồi bỏ (E001) | E001 | Tư liệu | B1 | Ảnh AI bám ảnh tham chiếu của đúng cảnh | ~30 phút | giữ luật sổ lỗi 16 | có |
| H15 | Cổng ảnh ghép kết thúc KHÔNG ĐẠT ở cả hai tập (E001 lượt 24 còn 6 cảnh, E002 lượt 20 còn 2 cảnh), qua nhờ ngoại lệ Opus: E001 106 dòng, E002 17 dòng `asset_override.md`; E002 gỡ cờ ảnh ghép thêm 8 lượt dù trần là 2 (`cap_bonus.sheet: 8`); 14 lượt ảnh ghép rải sinh từ sửa sau chấm chương | cả hai | Mọi bước hình | Kế hoạch cảnh | Trần không có hiệu lực; ngoại lệ không giới hạn; ảnh ghép sau mỗi lượt sửa chương không có quy định | gộp trong H1, H4 | [luật][máy] Trần ngoại lệ ảnh ghép ≤ 5 dòng/tập, quá thì GPT chấm lại cảnh đó, không ghi thêm; ảnh ghép có phạm vi (chỉ cảnh đổi) là bước bắt buộc trước mỗi lượt chấm chương lại, tính trần riêng; trần cứng cả tập cho gỡ cờ (mục 2.5) | chưa |

### 1.2 Lỗi về lời, giọng, âm thanh
| # | Lỗi | Tập | Phát sinh | Lẽ ra bắt | Gốc rễ | Tốn | Biện pháp v3 | v2 |
|---|---|---|---|---|---|---|---|---|
| G1 | Tên tiếng Anh đọc sai (Houston, Lovell, Slayton, Laitin, MIT, Genesis); 11 lượt giọng, TTS 2,5 lần | E001 | Từ điển | Thử tên trước giọng | Phiên âm chưa nghe thử; sửa theo cụm làm các đoạn lệch nhau | ~2 giờ làm + ~5,6 giờ chờ | Đã có: `voice.py` từ chối tạo giọng cả tập khi còn tên chưa đạt (`voice.py:198-205`). **Chỗ hở** là danh sách tên lạ do Opus chép tay vào `terms.txt` và được để rỗng; máy chỉ gợi ý vì tiếng Đức viết hoa mọi danh từ (`names.py:4-7`). v3: [máy] đối chiếu `terms.txt` với thực thể có trong `facts.md` (tên người, nơi, tàu đã có nguồn) và các gợi ý của `names.py`; tên có trong facts mà vắng ở `terms.txt` là LỖI; `terms.txt` rỗng phải có người chấm `qc-lexicon` xác nhận | có (từ E003), hở ở danh sách tay |
| G2 | E002 qc-voice v2 ĐẠT 98, nhưng thử tên làm sau (20:50) bắt Kwajalein, Karaganda, Astana sai → tạo lại 2 đoạn | E002 | Thứ tự bước | Thử tên trước giọng | Cổng giọng nghe cả chương, không nghe mù từng tên; E002 trước mốc `audition_from: 3` | ~15 phút | như G1 | có (từ E003) |
| G3 | "Transit 4B" đọc "vier Bay" trong câu dù đã thử | E002 | Từ điển | Thử tên trong câu thật | Thử tên trong câu ngắn khác ngữ cảnh | ~10 phút | [máy] câu thử lấy đúng câu trong kịch bản chứa tên (E002 làm tay, nên thành mặc định của `--audition`) | một phần |
| G4 | Tiếng thở gắt 3 đoạn (ch01_4, ch02_4, ch04_3) | E002 | TTS | `voice.py` | Không có máy dò | lỗi nhẹ | [máy] `voice.py` dò đỉnh năng lượng trong khoảng lặng giữa câu (> -30 dBFS, < 400 ms) → "nghi" cho Neon; tự tạo lại ≤ 2 lần | chưa |
| G5 | 6 phút đầu không có tiếng gốc (E001 vs-reference 67,3); E002 qua cổng kịch bản lúc 15:44 vẫn thiếu, phải mở lại 19:03 sau khi đã làm thumbnail | cả hai | Kịch bản | `script_check` | Bài học 43 chỉ ghi sổ tay; máy kiểm có từ 20:51 (v2 phần 3) | E002 ~30 phút + chấm lại script, facts, promise | đã có (`script.v5_from: 3`) | có (từ E003) |
| G6 | E002 đoạn giữa (5 phút 46) 0 giây tiếng gốc; vs-reference chê | E002 | Kịch bản | `script_check` | Luật chỉ đòi tiếng gốc trong 6 phút đầu | chất lượng | [máy] mỗi phần ba tập có ≥ 1 tiếng gốc/lời nhân chứng có nguồn **khi** `oton.yaml` có nguồn hợp lệ; thiếu thì cảnh báo, không chặn | chưa |
| G7 | E002 0 SFX trong `edl.json` (sổ tay B.2: 1,5-3 điểm/phút); E001 7 SFX/18 phút; vs-reference E002 chê âm trường phẳng | cả hai | Kế hoạch cảnh | `plan_lint` | Không có máy đo; SFX tự tổng hợp đã có trong `mix_audio.py` | chất lượng | [máy] `plan_lint` cảnh báo khi SFX < 1/phút; danh mục cảnh gắn thẻ `phóng/nổ/radar/máy bay` để gợi ý SFX | chưa |
| G8 | Kịch bản E002 cổng script hết trần 3/3 vì đổi luật báo AI giữa tập | E002 | Quản lý | — | Luật đổi lúc tập đang ở cổng | ~45 phút | [luật] mục 1.4 Q1 | chưa |
| G9 | `voice.py --redo` ghi đè bản đã chấm (E001 ch08) | E001 | Công cụ | Công cụ | | ~20 phút | có (sổ lỗi 40) | có |
| G10 | `mix.wav` 24,6 GB làm đầy ổ | E001 | Công cụ | Công cụ | | ~30 phút | có (sổ lỗi 36) | có |

### 1.3 Cổng cuối, gói đăng
| # | Lỗi | Tập | Phát sinh | Lẽ ra bắt | Gốc rễ | Tốn | Biện pháp v3 | v2 |
|---|---|---|---|---|---|---|---|---|
| F1 | Bản cuối KHÔNG ĐẠT ở cả 2 tập → cho qua bằng ngoại lệ (E001 Sếp 84,3; E002 MrBeast 86) | cả hai | Mọi bước trước | B4, B1b | Lỗi nặng ở bản cuối đều là thiếu/sai tư liệu (H5, H6, H8) | 1 ngoại lệ/tập | [thứ tự] H1, H2, H6 làm trước; bản cuối chỉ còn bắt lỗi ghép | chưa |
| F2 | E002 sửa thử ch03/ch04 sau bản cuối → trượt 81, 75 → trả về bản cũ; `gate_state` không nhận bản cũ (sổ lỗi 52) | E002 | Sau bản cuối | Luật | Không có quy trình sửa sau bản cuối; `gate_state` chỉ xét lượt cuối | ~10 phút + sửa `core/` giữa tập | [luật][máy] Mục 2.4 C7: sửa sau bản cuối chỉ 1 lần, có phạm vi; trượt thì `status.py revert-scenes` trả về in_sha ĐẠT gần nhất (đã có nhờ sổ lỗi 52), không thử tiếp | một phần (sổ lỗi 52 đã sửa) |
| F3 | `render_check` báo lệch 67 ms ở đuôi tiếng → ngoại lệ Opus | E002 | Công cụ | Công cụ | Sổ lỗi 51 mở | ~5 phút | [máy] `-shortest` ở lượt `.sync.mp4`, so đồng bộ ở đầu file | chưa |
| F4 | Thumbnail dự phòng T2 vidIQ 50 làm cổng `thumbnail-vidiq` trượt (cổng đòi mọi ảnh ≥ 80); 4 lượt, phải `resume` | E002 | Luật cổng | — | Cổng tính cả bản dự phòng | ~25 phút | [máy] cổng chỉ xét bản chính; dự phòng < 80 thì tự bỏ và ghi log | chưa |
| F5 | qc-package trượt 83 vì mốc chương tạm (làm metadata trước timeline) | E002 | Thứ tự | Thứ tự | Gói đăng làm trước khi có `chapters.txt` | ~5 phút | [thứ tự] thumbnail làm sớm được, metadata chốt sau timeline | chưa |
| F6 | So kênh mẫu 67,3 / 73,3: mở biên niên, âm trường phẳng, đoạn giữa không tiếng gốc | cả hai | Kịch bản, dựng | Kịch bản | G5, G6, G7 | chất lượng | G5-G7; brief viết kịch bản: câu hỏi lớn trong 60 s đầu | một phần |

### 1.4 Lỗi quản lý, công cụ, đo lường
| # | Lỗi | Tập | Gốc rễ | Tốn | Biện pháp v3 | v2 |
|---|---|---|---|---|---|---|
| Q1 | Đổi luật giữa tập: báo AI (16:32, 16:46), Symbolbild (19:57); E001 ngoại lệ hiến pháp riêng | cả hai | Sếp chốt luật lúc tập đang chạy; không có quy ước luật áp từ tập nào | E002 ~45 phút + 3 ngoại lệ | [luật] Mỗi quyết định luật ghi rõ "áp từ tập nào" (như Sếp vẫn chốt: "từ E002"); khi không ghi thì mặc định áp từ tập mở sau; khi áp ngay thì tập đang chạy ghi một dòng `rule_change` và chỉ chấm lại cổng bị ảnh hưởng (không tốn trần) | chưa |
| Q2 | Sửa `core/` giữa tập: d0025d8 (mở khóa giữa E002), 99dbc13, 9a52901 + 752dfde merge vào nhánh E002 lúc đang ảnh ghép (20:48, 20:55), f512c23 (gate_state) | E002 | Một `core/` dùng chung cho mọi tập; khóa code gắn với tập khác (E001) | ~1,9 giờ chờ; đổi bộ mẫu làm đổi mã băm, render lại phần bị ảnh hưởng | [luật][máy] `status.yaml` ghi `core_ver` = băm của **code và bộ mẫu** (`core/scripts`, `core/remotion`, `core/templates`, `config.yaml`, `policy.yaml`) khi mở tập; **dữ liệu dùng chung không tính** (`lexicon.yaml`, `lexicon-heard.yaml`, các sổ `docs/*-used.tsv`, `kho.md`, `illus-used`): ghi thẳng vào main qua commit nhỏ, mọi tập đọc bản mới nhất, để thử tên giữa tập không phải nâng phiên bản; script so với `core/` hiện tại, khác thì dừng trừ khi `status.py upgrade-core <mã> --reason` (MrBeast duyệt, ghi log); sửa `core/` chỉ trên main, giữa hai tập ở tầng dựng | một phần (khóa code bản 4 mục 5.4) |
| Q3 | Nhánh và thư mục: E002 làm trên nhánh tên `raumzeugen-e002-topic-scan` ở worktree khác, 2 lần merge origin/main giữa tập (349a2c3, 7a51547); E001 sửa `core/` chưa commit ở thư mục main, E002 vá tay từ đó; sửa skill sót vì `.claude/skills` là symlink (7c885a3); main local chậm 6 commit; worktree cần `RZ_HUB` | cả hai | Không có quy ước nhánh | khó đo, rủi ro mất sửa | [luật] Một tập một nhánh `ep/E00x-slug` tạo từ origin/main; không merge main vào giữa tập (trừ `upgrade-core`); không sửa ở thư mục main; `new_episode.py` từ chối mở tập khi có thay đổi chưa commit trong `core/` | chưa |
| Q4 | Sổ lỗi ghi "đóng (bài học)" mà không có máy chặn: 43 (tới khi v2 phần 3), 50, 53, 42 | — | Định nghĩa "đóng" trong `error-log.md` có nhưng không được giữ | gây G5, H6 | [luật] Chỉ "đóng" khi có máy kiểm hoặc mục cổng **và** một ca thử (bản chép E001/E002/E900) bắt được lỗi; còn lại ghi "bài học, chưa chặn" | chưa |
| Q5 | Sổ lỗi mở: 14 (trang hồ sơ nguồn), 30 (cột kho), 31 (drawtext), 32 (User-Agent), 33, 35 (dò viền), 36 thứ hai (QUELLEN, trùng số 36), 48 (manifest), 49 (màn đen cuối), 51 (đồng bộ đuôi) | cả hai | Chưa có cửa sổ sửa code; E002 làm tay lại đúng các lỗi E001 đã gặp (curl tải Commons, ảnh ghép tự làm) | ~30-60 phút/tập | [máy] Đợt 0 sửa hết | chưa (v2 có liệt kê) |
| Q6 | Đo lường: `cost_unit` toàn `null`; E002 `tts_chars` 3.577 (thật khoảng 14.000 trở lên cho tập 17 phút); `time_min` chỉ 3 bước; `tokens_claude` trống; `metrics` đo khoảng chồng nhau | cả hai | Bộ đếm cộng theo dòng log của worktree hiện tại; cache TTS ở worktree khác | không biết chi phí thật | [máy] `metrics` đo thời gian làm thật (tổng các quãng giữa hai sự kiện liền nhau < 15 phút, gán theo bước), tách thời gian chờ; đếm TTS từ `voice/*.json` (ký tự đã gửi API, cache trúng thì 0); MrBeast điền đơn giá | một phần (có `metrics`, chưa đúng) |
| Q7 | Chấm lại cổng vì file đổi sau ĐẠT: E001 facts 6 lượt, promise 2; E002 promise 3, facts 5 | cả hai | Mã băm theo cả file | ~3-4 phút/lượt | [máy] giữ (an toàn hơn); chỉ gộp sửa trước khi chấm | — |
| Q8 | Chờ người quyết ban đêm 4 giờ (E001) | E001 | Trước khi MrBeast điều phối | 4 giờ | đã có (MrBeast + bảng soạn sẵn) | có |
| Q9 | Trần vòng không còn là trần: E001 gỡ cờ 28 lần (`cap_bonus` voice +6, ch08 +11), E002 14 lần (sheet +8). Mục tiêu v2 "chờ người 1-2 lần/tập" không có cơ chế giữ | cả hai | Mỗi lần gỡ cờ chỉ xét một cổng; không có trần cả tập | gộp | [luật][máy] `status.py` đếm gỡ cờ cả tập; quá 6 lần (đề xuất) thì tập gắn cờ "tập có vấn đề", MrBeast quyết đi tiếp hay trả đề; mỗi lần gỡ cờ ngoài bảng soạn sẵn ghi vào sổ lỗi | chưa |
| Q10 | Ngoại lệ bản cuối E002 do MrBeast quyết nhưng sổ ghi người quyết "sep (chủ kênh)" vì công cụ chỉ có `--by sep` và đòi lý do chứa "Sếp quyết"; ghi chú còn viết "người chấm kết luận ĐẠT" trong khi cổng ghi KHÔNG ĐẠT, 2 lỗi nặng | E002 | `status.py:104-121` | sổ sai người quyết | [máy] thêm `--by mrbeast`; ghi chú ngoại lệ tự chép nguyên kết luận của cổng | chưa |
| Q11 | Thư viện nhạc chỉ 9 bài; E002 dùng lại 7 bài của E001, một bài lần thứ 3; luật "không quá 2 lần trong 5 tập" sẽ vỡ từ E003 nếu 1 tập/ngày | cả hai | Thư viện nhạc chờ tài khoản YouTube (`decisions.md` Đang chờ) | chất lượng, rủi ro lặp | [việc] Đợt 0A: tải đủ 40-60 bài từ YouTube Audio Library, sao lưu Drive; `mix_audio`/`plan_lint` chặn bài đã dùng 2 lần trong 5 tập | chưa |

---

## 2. Luồng v3

### 2.1 Nguyên tắc
1. **Sửa ở bước rẻ nhất, và chỉ tin máy.** Bài học nào chưa có máy chặn thì chưa coi là đã chặn (Q4).
2. **Không chọn hình chưa xác minh.** Kế hoạch cảnh chỉ lấy từ danh mục cảnh đã mô tả.
3. **Thiếu hình thì sửa lời, trước khi tạo giọng.** Không có hình đúng cho câu khẳng định cụ thể thì viết lại câu (kể qua nhân chứng, số liệu, bản đồ tự làm, hoặc gộp ý). Không để tới bước dựng.
4. **Một bộ luật cho mọi người chấm hình.**
5. **Một tập chạy trên một phiên bản luật và `core/` cố định.**
6. Giữ nguyên mọi luật ở mục 5, 6.

### 2.2 Từng bước (tập 17-20 phút; giờ là thời gian làm thật, không tính chờ)
Ký hiệu: **[CHẶN]** = cổng chặn sớm mới hoặc siết; bước sau không chạy khi chưa ĐẠT.

| # | Bước | Làm | Chấm / chặn | Mục tiêu | E002 đo | Đổi so với bản 5 |
|---|---|---|---|---|---|---|
| A1 | Quét sóng, vidIQ, lọc đề (lô 2 lần/tuần) | Neon Med quét; Sonnet vidIQ; **Opus** lọc | — | ngoài đường găng | 45 phút/đề | Giữ |
| A2 | Phiếu đề + 3 tiêu đề, **thêm danh sách 5-8 cảnh then chốt** của chuyện, mỗi cảnh ghi nguồn hình dự kiến hoặc "không có" | **Opus** | Neon Med (phiếu lời hứa) | 15 phút/đề | — | **[CHẶN]** đề có > 2 cảnh then chốt "không có" thì phải ghi cách kể không cần hình, hoặc không trình |
| A3 | Sếp duyệt đề + tiêu đề; MrBeast chốt kênh | Sếp qua MrBeast | — | — | — | Giữ |
| B0 | Mở tập: `new_episode.py` ghi `core_ver`, tạo nhánh `ep/E00x-slug` từ origin/main | máy | máy từ chối nếu `core/` có thay đổi chưa commit | 2 phút | — | **Mới** (Q2, Q3) |
| B1 | Tư liệu, giấy phép (`footage.py add`, User-Agent, ảnh xem trước không cần drawtext) | Neon Low tìm; máy tải nền; Opus xem | Opus | 40 phút | ~40 phút | Sửa lỗi 31, 32 |
| B1b | **Danh mục cảnh**: máy dò cảnh (ngưỡng 0,2; cảnh > 8 s thì chia), lấy 3 khung đầu/giữa/cuối mỗi cảnh, chỉ trong các khúc Opus đánh dấu "dùng được" ở B1; máy chép lời thuyết minh của phim gốc bằng mlx-whisper theo mốc và gắn vào từng cảnh; GPT 6.2 sol mô tả theo trang 12 cảnh (kèm lời gốc và thẻ tên đọc được): vật, nơi, năm/ngày nếu thấy, chữ trên hình (thẻ tiêu đề phim gốc), chất lượng, khung hỏng; ô "người" và "vụ nào" chỉ điền khi có chú thích nguồn, thẻ tên hoặc lời gốc nói rõ, còn lại ghi "không rõ" (GPT nhìn 3 khung không phân biệt được vụ nổ nào, người nào) → `media/shots.jsonl` (chỉ mục chữ vào git: `shots.md`) | máy + GPT (nền) | máy: mọi khúc "dùng được" đã có mô tả | Opus ~10 phút; máy/GPT 30-45 phút chạy nền | không có | **Mới** (H1, H4, H11). Bản 5 để "thư viện cảnh" ở đợt 2; v3 đưa phần trong tập lên trước E003, thư viện dùng chung giữa các tập vẫn để sau |
| B2 | Số liệu, brief, facts | Carbon Med; **Opus** brief | Neon Med facts | 30 phút | ~25 phút | Giữ |
| B3 | Nháp kịch bản Đức + bản lược Việt | **Opus** | máy A.9 (`script_check`: tiếng gốc 6 phút đầu, độ giống, **mới**: tiếng gốc mỗi phần ba khi có nguồn, cảnh báo) | 60 phút | ~60 phút | Thêm G6 |
| B4 | **Bảng phủ theo câu**: máy tách câu và đánh dấu câu "khẳng định cụ thể" = câu có **tên riêng nơi/người/tàu có trong `facts.md` và kể một sự việc xảy ra ở đó** (không phải mọi câu có ngày hay tên; tiêu chí thử trên kịch bản E002 trước khi chốt); Opus gắn mỗi câu với mã cảnh trong danh mục **hoặc với một minh họa** (loại `minh họa`, ghi cách a-d và dữ liệu, ví dụ `a: bản đồ Johnston→Christchurch`); GPT 6.2 sol xem khung của cảnh đó kèm câu, phán ĐÚNG / ĐỨNG THAY / SAI; dòng minh họa thì máy kiểm có cách làm, lý do và dữ liệu có nguồn trong `facts.md` | Opus + máy | **[CHẶN]** máy + GPT, cổng `coverage` | 30-40 phút | không có (Opus tự chấm theo đoạn) | Siết `coverage.py`: theo câu, chọn từ danh mục hoặc gán minh họa; câu khẳng định cụ thể mà chỉ ĐỨNG THAY hoặc "thiếu" = LỖI (sửa: gán minh họa, hoặc viết lại câu); đứng thay dự kiến > 20% thời lượng tư liệu = cảnh báo ở E003, thành LỖI khi MrBeast chốt sau khi thử trên E002 (E002 đang 38% theo số cảnh; phần vượt phải đi đâu đó trong 25% không phải tư liệu, có thể không đủ chỗ); tư liệu thật dự kiến < 75% cả tập hoặc dưới sàn 6 phút đầu = LỖI; chưa có câu nào trước 2:00 gán sa bàn = LỖI. Sửa xong chạy lại B3-B4, **tối đa 2 vòng**; vẫn LỖI thì hạ nhóm độ dài hoặc trả đề về MrBeast |
| B5 | Cổng kịch bản | — | Neon High (đòi `coverage` ĐẠT đúng bản) | 15-25 phút | 2 lượt | Giữ |
| B6 | Thử tên: Opus ghi `terms.txt`, máy đối chiếu với thực thể trong `facts.md` và gợi ý của `names.py`; câu thử là **chính câu trong kịch bản** | Opus + máy | Neon High nghe mù | 15 phút | làm tay, sau giọng | **[CHẶN]** đã có: `voice.py` từ chối khi còn tên chưa đạt; mới: thiếu tên có trong facts là LỖI (G1, G2, G3) |
| B7 | Giọng cả tập; máy so chữ, **máy dò tiếng thở/âm rác** | máy | Neon High cổng giọng | 20 phút | ~10 phút (có cache) | Thêm G4 |
| C1 | Kế hoạch cảnh từ danh mục; cảnh minh họa (`kind: illus`, `illus_method`, `illus_reason`, `look`), dữ liệu từ dòng B4 | **Opus** | **[CHẶN]** `plan_lint` mở rộng: tư liệu thật ≥ 75% cả tập, ≥ sàn 6 phút đầu (đề xuất 85%), ≥ sàn đoạn sau (đề xuất 70%); ≥ 1 cảnh sa bàn/3D/bản đồ có chiều sâu (6-15 s) bắt đầu trước 2:00; một khối minh họa liền ≤ 30 s; minh họa trùng thông số với tập cũ (mục 2.6.5); đoạn cắt nằm trọn trong một cảnh đã mô tả; đứng thay ≤ 20%; lặp đoạn mọi cặp cảnh (kể cả cùng nguồn); caption nằm trong cảnh; `short_ok` ≤ 2; cảnh có thẻ `beat` (nổ, phóng) bắt đầu không sớm hơn từ neo; SFX ≥ 1/phút (cảnh báo) | 40-50 phút | 37 phút + 72 lượt lint | H1, H2, H4, H7, H11, H12, G7 |
| C2 | Máy: cắt clip, hai đầu clip, viền | máy | máy (`prep_assets` báo viền còn lại) | 15 phút | ~10 phút | Sửa 33, 35 |
| C3 | Ảnh ghép **vẽ đúng như bản render** (caption, thẻ, vùng cắt, khung minh họa đã render); chữ nội bộ ở khung riêng; bỏ cảnh `black` cuối | máy | GPT 6.2 sol theo `visual-policy.md`; cảnh minh họa soi thêm: đúng vật (dáng tên lửa/vệ tinh đúng loại), đúng địa lý và tỉ lệ, số liệu khớp `facts.md`, không trông như ảnh/phim thật | 20-30 phút | 62 phút (6 lượt) | H9, H10, sửa 48, 49; minh họa không tự chấm |
| C4 | Pha 2 sửa gộp, tối đa 2 lượt ảnh ghép; cảnh trượt 2 lượt chỉ được bỏ/kéo cảnh kề/đồ họa tự làm | Neon Med; Opus khi cần | lại C3 có phạm vi | 20 phút | gộp ở C3 | H3 |
| C5 | Trộn âm, render chương | máy | `audio-master` | 20 phút (nền) | ~15 phút | Giữ |
| C6 | Chấm chương: lượt 1 song song ≤ 3; lượt sau có phạm vi, trước mỗi lượt sau có **ảnh ghép có phạm vi** cho cảnh vừa đổi; **lượt ĐẠT cuối phải chấm toàn chương** theo thang bản cuối (E002 ch03/ch04 qua chấm có phạm vi 84 điểm, bản cuối lại thấy 2 lỗi nặng; Honolulu từng bị ghi "nhẹ" ở ch03 lượt 1); người chấm nhận `lexicon_ok.md` và `visual-policy.md` | — | Neon High | 1,5-2,5 giờ (giả định 2-4/8 chương qua lượt 1; lịch sử 0/18) | 2 giờ 23 | Siết luật ĐẠT bản 5 |
| C7 | Bản cuối 3 đoạn; **sửa sau bản cuối**: chỉ 1 lần, chỉ cảnh lẻ, GPT soi cảnh đổi + chấm chương đó toàn chương; trượt thì máy trả về in_sha ĐẠT gần nhất. Ngoại lệ bản cuối chỉ MrBeast ghi (`--by mrbeast`), chỉ khi lỗi còn lại không làm người xem hiểu sai sự việc, và tính vào trần gỡ cờ cả tập | máy | Neon High | 30-40 phút | 30 phút + 10 phút thử sửa | F1, F2, Q10 |
| C8 | So kênh mẫu (E003, rồi mỗi 5 tập) | — | Neon High | 10 phút | 10 phút | Giữ |
| C9 | Thumbnail sớm (song song C1-C6); **metadata chốt sau timeline**; cổng vidIQ chỉ xét bản chính | **Opus** | GPT, Carbon, vidIQ ≥ 80, Neon Med gói | 30 phút (song song) | 24 phút + 1 lượt trượt | F4, F5 |
| C10 | Opus chốt, Điều 9; giao kho; xóa media sau 12 giờ | **Opus**; máy | Neon Med gói | 20 phút | 16 phút | Giữ |

### 2.3 Cổng chặn sớm (tóm)
1. **A2**: đề thiếu hình ở > 2 cảnh then chốt không được trình nếu không có cách kể thay.
2. **B1b**: chưa có danh mục cảnh thì không viết được bảng phủ và kế hoạch cảnh (máy kiểm mã cảnh tồn tại).
3. **B4**: câu khẳng định cụ thể không có hình "đúng" = LỖI; đứng thay dự kiến > 20% = LỖI. Cổng kịch bản đòi B4 ĐẠT (bản 5 đã nối, v3 siết luật).
4. **B6**: giọng cả tập không chạy khi còn tên chưa nghe đạt.
5. **C1**: đoạn cắt phải nằm trong cảnh đã mô tả.
6. **B0**: tập không mở khi `core/` bẩn; script dừng khi `core/` khác `core_ver`.

### 2.4 Chính sách hình chung (`docs/visual-policy.md`, mới, 1 trang)
Một nguồn duy nhất cho GPT (ảnh ghép, bảng phủ, danh mục) và Neon High (chương, bản cuối). Nội dung chính, không đổi luật đã chốt, chỉ gom lại:
- Hình **đúng**: đúng vật/nơi/người và đúng thời điểm được nói (hoặc có caption thời điểm).
- Hình **đứng thay** (đúng loại, khác vật/ngày): chỉ dưới câu không khẳng định nơi/người/sự việc cụ thể; khai `stand_in`; **không** nhãn Symbolbild trên hình (luật cứng 3); ghi trong mô tả video.
- **Sai**: khác loại, khác phe (thiết bị Mỹ minh họa vụ thử Liên Xô), vật hiện đại trong cảnh cũ, thẻ chữ của phim gốc không liên quan lọt vào, người dễ nhận nhầm.
- Bản đồ, sơ đồ, thẻ số liệu tự làm theo bộ áo là lối thoát hợp lệ cho câu không có tư liệu.
- Người chấm được báo "lỗi nặng" khi hình làm người xem hiểu sai sự việc; không báo lỗi khi hình đứng thay đúng luật trên.

### 2.5 Bảng soạn sẵn (`core/policy.yaml`) sửa
| Mục | Đổi |
|---|---|
| `anh-ghep` | Lượt 2 chỉ được bỏ cảnh, kéo cảnh kề, hoặc dùng bản đồ/đồ họa tự làm; không đổi sang hình đứng thay khác |
| `chuong-thieu-tu-lieu` | Giữ (lối thoát rút lời). Mục tiêu v3: không còn phải dùng; máy đếm số lần dùng mỗi tập, > 0 thì ghi sổ lỗi cho B4 |
| **mới** `ban-cuoi-sua-1-lan` | Bản cuối có lỗi nặng ở cảnh lẻ: sửa 1 lần có phạm vi; trượt thì trả về in_sha ĐẠT gần nhất, hỏi MrBeast |
| **mới** `doi-luat-giua-tap` | Khi Sếp/MrBeast ghi "áp ngay": chấm lại cổng bị ảnh hưởng, cộng 1 lượt cho cổng đó, không tính vào trần |

### 2.6 Sàn tư liệu 75% và minh họa dựng bằng code (Sếp bổ sung 2026-12-06)

#### 2.6.1 Mọi chỗ đang ghi 80% (đổi thành 75%; chưa sửa main)
| File | Dòng | Hiện ghi | Đổi thành | Ai duyệt |
|---|---|---|---|---|
| `docs/channel-dna.md` (hiến pháp) | 25 (Điều 3 mục 3), 97 (Điều 9 câu 3) | "ít nhất khoảng 80%" | "ít nhất khoảng 75%; phần còn lại là minh họa dựng bằng code, ảnh tư liệu, ảnh AI (chỉ khi không có cách khác)"; Điều 9: "từ khoảng 75%; có sa bàn trước 2:00" | 75% và sa bàn: Sếp đã quyết, MrBeast ghi (luật cứng 10), ghi `docs/decisions.md`. Sàn 6 phút đầu (đề xuất 85%) chỉ ghi khi MrBeast quyết |
| `AGENTS.md` | 68 (luật cứng 1), 52 (ảnh AI "tối đa khoảng 20% không phải video") | 80% / 20% | 75% / 25%; thêm "≥ 1 sa bàn trước 2:00" (Sếp quyết) và "6 phút đầu ≥ 85%" (nếu MrBeast duyệt) và "minh họa (4 cách) là lựa chọn đầu cho phần không phải tư liệu; ảnh AI trông như thật là cách cuối" | MrBeast |
| `docs/decisions.md` | 61 (ảnh AI trong "khoảng 20%") | 20% | 25%; thêm dòng quyết định 2026-12-06 | MrBeast |
| `core/scripts/plan_lint.py` | 46-49 (cả tập: lỗi < 0.78, cảnh báo "sát 80%"), 61-64 (đoạn 6 phút) | 0.78 / 80% | đưa ngưỡng ra `config.yaml` (`video.min_total: 0.75`, `video.min_first6: 0.85`, `video.min_window: 0.70`, hai số sau chờ MrBeast); cảnh `illus` tính vào phần không phải tư liệu; cảnh báo khi sát ngưỡng +2 điểm | máy |
| `core/templates/episode/status.yaml` | 14 | "từ khoảng 80%" | 75% | máy |
| `core/templates/episode/images.yaml` | 1 | "tối đa khoảng 20%" | 25% | máy |
| `core/templates/briefs/footage-scout.md` | 5 | "đủ khoảng 80% video" | 75% | máy |
| `docs/craft-playbook.md` | 139, 224, 262, 304 | 80% / 20% | 75% / 25%; dòng 262 thêm sa bàn trước 2:00 và sàn 6 phút đầu MrBeast chốt; B.3 sa bàn mở rộng thành mục minh họa 4 cách | MrBeast |
| `docs/pipeline.md` | 14, 102 | "khoảng 80% video" | 75% | MrBeast |
| `docs/topic-compass.md` | 72 | "đủ cho khoảng 80%" | 75% | MrBeast |
| `docs/title-thumbnail-rules.md` | 60, 95 | "trên 80% / từ 80% tư liệu thật" | 75% (dòng 60 là lời mô tả lợi thế, dòng 95 là điều kiện của lời hứa "Echte Aufnahmen") | MrBeast (luật cứng 10) |
| `.agents/skills/tu-lieu/SKILL.md` | 11, 21 | 80% | 75% | máy |
| `.agents/skills/quet-song/SKILL.md` | 19 | 80% | 75% | máy |
| `docs/error-log.md` | 45 ("lỗi dưới 78%") | 78% | ghi chú: ngưỡng chuyển ra `config.yaml` | máy |
| Không thấy số 80% (đã grep): `core/policy.yaml`, `coverage.py`, `gpt_review.py`, các brief `qc-chapter*`, `qc-final.md`, `qc-checklist.md`, `review-brief.md` | — | — | `coverage.py` thêm kiểm 75%/80% dự kiến và sa bàn trước 2:00 (B4); brief `qc-final.md` thêm "tư liệu thật ≥ 75%, 6 phút đầu ≥ 80%, sa bàn trước 2:00" để người chấm biết sàn mới | máy |

Lưu ý: `plan_lint` hiện tính "video" là mọi cảnh `clip`, kể cả clip đứng thay. Sàn 75% vẫn tính như vậy; trần đứng thay 20% (mục 2.2) chặn riêng việc dùng clip khác vật để "đủ số".

#### 2.6.2 Khi nào dùng minh họa
- Thứ tự ưu tiên cho một câu: (1) tư liệu đúng; (2) **minh họa** khi câu khẳng định nơi/người/sự việc cụ thể mà không có tư liệu đúng, hoặc khi câu giải thích cơ chế, khoảng cách, quỹ đạo, số liệu; (3) tư liệu đứng thay chỉ dưới câu không khẳng định cụ thể; (4) ảnh AI trông như thật chỉ khi ba cách trên không được (luật cũ, nằm trong phần 25%).
- Gán ở **B4**, trước cổng kịch bản: mỗi câu dùng minh họa ghi cách làm (a-d, mục 2.6.3) và dữ liệu có nguồn. Ví dụ E002: "300 đèn đường Honolulu tắt" → bản đồ động Hawaii/Johnston, vòng EMP, số 300; "Christchurch 9 giờ tối" → bản đồ Thái Bình Dương có New Zealand và đường sức từ nối Johnston với Christchurch; Kazakhstan K-3 → bản đồ Liên Xô với tuyến cáp 570 km và 1.000 km.
- **Bắt buộc (Sếp chốt): trước mốc 2:00 có ít nhất 1 cảnh minh hoạ dạng sa bàn hoặc tương đương có chiều sâu** (mô hình 3D, bản đồ động có chiều sâu/nghiêng máy, sa bàn ghép asset). Dài 6-15 giây, dùng để đặt người xem vào bối cảnh (ở đâu, cái gì bay đi đâu, vì sao nguy hiểm). Khuyên đặt ở 0:20-1:45, sau cảnh mở bằng tư liệu thật. Cảnh này phải gắn với một câu trong lời, không là đoạn chèn trang trí.
- **Tính lại sàn 6 phút đầu** (Sếp yêu cầu tính lại; con số là [đề xuất], MrBeast quyết): 1 cảnh sa bàn 6-15 s chiếm 2-4% của 360 s, nên sàn **≥ 85%** tư liệu thật trong 0-6 phút vẫn vừa (còn ~40 s cho minh họa/ảnh khác). Không cần hạ. E002 6 phút đầu ~100%; E001 66% là mức đã bị chê. Cả tập ≥ 75% [Sếp quyết]; mỗi đoạn 6 phút sau ≥ 70% [đề xuất] (tránh dồn hết 25% vào một đoạn); một khối minh họa liền ≤ 30 s [đề xuất].
- Không dùng minh họa để thay một tư liệu đúng đang có, trừ khi tư liệu đó đã dùng hết hoặc hỏng.

#### 2.6.3 Bốn cách làm (chọn theo cảnh, ghi lý do trong `edl.json`)
Mỗi cảnh `kind: illus` có `illus_method` (a/b/c/d) và `illus_reason` (vì sao cách này, vì sao không có tư liệu đúng). `plan_lint` LỖI khi thiếu hai ô này.
- **Quan hệ với `sabaan` có sẵn**: `kind: sabaan` (bộ mẫu `Sabaan.tsx`, vật thể qua `gen_images.py`, luật lint dùng 1 lần; E001 dùng 3 cảnh, từng bị chê lặp) trở thành một dạng của `illus` (cách b hoặc c trên nền sa bàn). Giữ tương thích E001-E002. Sổ tay B.3 đang ghi "1-3 khối mỗi tập"; v3 nâng lên 8-15 khối minh họa các loại (đổi `craft-playbook.md` B.3, MrBeast duyệt).
- **"Có chiều sâu" (luật sa bàn trước 2:00) định nghĩa bằng thuộc tính máy đọc được**: cảnh `illus` có máy quay 3D chuyển động (cách d) hoặc ≥ 2 lớp parallax có độ sâu khác nhau (cách b/c), hoặc bản đồ có nghiêng máy/địa hình (cách a với `tilt`). `plan_lint` đọc props của cảnh, không đọc nhãn tự khai; GPT xác nhận trên ảnh ghép ("có chiều sâu thật") trước khi cổng ĐẠT.
| Cách | Làm gì | Dùng khi | Nguồn và ghi chép bắt buộc | Rủi ro, cách chặn |
|---|---|---|---|---|
| **a. Code/Remotion** | Sơ đồ, bản đồ động, quỹ đạo, dòng thời gian, so sánh số liệu (SVG/Canvas trong Remotion) | Địa lý, khoảng cách, thời gian, số liệu, cơ chế | Dữ liệu từ dòng `facts.md`; đường bờ biển từ Natural Earth (phạm vi công cộng), ghi trong `footage-sources.md` | Sai địa lý/tỉ lệ → GPT soi; nhãn trùng lời → `plan_lint` |
| **b. Ảnh thật tách nền + chuyển động** | **Chỉ ảnh phạm vi công cộng hoặc CC BY** (NASA, NARA đã đọc Use Restriction, Commons PD/CC BY; **không CC BY-SA**, vì cảnh ghép có thể bị coi là tác phẩm phái sinh phải chia sẻ cùng giấy phép), tách nền thành PNG, Remotion tạo parallax, xoay, ghép lên sa bàn | Cần đúng dáng vật/người thật (tên lửa Thor, trạm, nhà khoa học) trên sa bàn | Khai trong `images.yaml` (kiểu `cutout`): link gốc, giấy phép, người giữ quyền nếu CC; ghi một dòng `log.md`; công cụ tách nền chạy trên máy (ví dụ `rembg` MIT hoặc Vision của macOS), không thêm API key | Ghép ảnh người thật vào khung cảnh như thật có thể thành "cảnh chưa từng xảy ra" → luôn đặt trên sa bàn/nền đồ họa rõ ràng (lưới, viền cắt giấy, tông đơn sắc), không ghép vào phim hoặc ảnh chụp khác; ảnh người chỉ đứng yên (không ghép hành động, không ghép hai người chưa từng đứng cùng nhau); chỉ dùng người của lịch sử đương đại trong vai trò công khai (quyền hình ảnh ở Đức) |
| **c. Asset PNG qua 9router + chuyển động** | `gen_images.py` tạo vật thể (kiểu đất sét trắng, mô hình) nền trong suốt; Remotion tạo chuyển động | Vật không có ảnh hợp lệ, cần khối dáng cho sa bàn | `images.yaml`: prompt, model, ngày, ảnh tham chiếu thật (luật sổ lỗi 16); `log.md` một dòng | Trông như ảnh thật → GPT loại (`looks_photo: true` là LỖI cho asset sa bàn); bám ảnh tham chiếu thật và `facts.md` (Sếp chốt 2026-12-05) |
| **d. 3D** | Sa bàn/mô hình tên lửa, vệ tinh, bệ phóng, Trái Đất (`@remotion/three` và `three`, phiên bản cố định, thêm vào `core/remotion`) | Cảnh mở trước 2:00, tách tầng, quỹ đạo có chiều sâu | Mô hình tự dựng bằng khối hình học; nếu dùng mô hình NASA 3D Resources hay vân Trái Đất Blue Marble thì kiểm điều khoản từng file, ghi nguồn | Render WebGL chậm và khác máy → thử thời gian render ở đợt 0; khối nhìn rõ là mô hình |

Chung cho cả bốn cách:
- Hình **rõ là minh họa/sa bàn**: nền đồ họa hoặc lưới, màu và font bộ áo raumzeugen, không hạt phim, không viền phim, không bóng đổ giả ảnh chụp (bộ lọc hạt phim của bộ mẫu **tắt** ở cảnh `illus`). Không giả ảnh hay phim thật của sự kiện.
- **Không nhãn, không câu báo AI** trên video và trong lời (luật cứng 12). Việc dùng ảnh AI (cách c) ghi ở dòng minh bạch trong mô tả, như luật hiện có.
- Chữ trong minh họa ngắn, tiếng Đức, không chép lời đọc; `plan_lint` kiểm trùng lời như thẻ. Đề xuất (đổi `card-rules.md`, luật cứng 10, **MrBeast quyết**): chữ trong minh họa không tính vào ngân sách thẻ nhưng tối đa 4 nhãn và 8 chữ mỗi khối; khi chưa duyệt thì tính như thẻ.

#### 2.6.4 Khi nào bật ô nhãn nội dung tổng hợp lúc đăng
Theo trợ giúp YouTube "Disclosing use of GenAI content" (support.google.com/youtube/answer/14328491; người viết đọc qua kết quả tìm kiếm ngày 2026-12-06, Fable không mở được trang; luật có thể đổi, **người đăng mở trang này kiểm lại mỗi lần đăng**, skill `dang-tai` ghi bước này): phải khai khi nội dung **trông như thật** và (1) cho người thật nói/làm điều họ không làm, (2) sửa phim/ảnh của sự kiện hoặc nơi có thật, hoặc (3) tạo cảnh trông như thật chưa từng xảy ra. Không phải khai với nội dung rõ là không thật, hoạt hình, hiệu ứng, hoặc AI chỉ hỗ trợ sản xuất; YouTube có thể tự gắn nhãn nếu nội dung dễ gây hiểu nhầm.
| Trường hợp trong tập | Bật ô khi đăng? |
|---|---|
| Minh họa cách a hoặc d rõ là đồ họa/mô hình (GPT phán `looks_photo: false`) | Không. Nếu 3D dùng vân ảnh thật (Blue Marble) mà GPT phán trông như thật về nơi có thật: xét như hàng cuối |
| Cách b ảnh thật tách nền đặt trên sa bàn/nền đồ họa, không đổi hành động của người | Không (không trông như cảnh thật) |
| Cách c asset 9router kiểu đất sét/mô hình, GPT phán không giống ảnh | Không; vẫn ghi dòng minh bạch trong mô tả (luật kênh) |
| Bất kỳ cảnh **minh họa hoặc ảnh AI** nào GPT phán `looks_photo: true` về người, nơi hay sự kiện có thật (cờ này chỉ xét ở cảnh `illus`, `ai`, `sabaan`; tư liệu thật luôn trông như thật nên không xét) (ảnh AI trông như thật, ảnh thật bị ghép thành cảnh như thật) | **Có** (luật hiện có: "ảnh AI trông như thật về người hoặc sự kiện có thật thì bật nhãn") |
| Giọng đọc tổng hợp (Konrad, không phải giọng người thật) | Không theo trang trên; vẫn ghi trong mô tả theo luật kênh |
- Máy: `plan_lint`/`meta_check` ghi vào gói đăng một dòng `ai_disclosure: bật/không` kèm lý do, lấy từ `images.yaml` và kết quả GPT; skill `dang-tai` đọc dòng này.

#### 2.6.5 Thư viện dùng lại và chặn trùng giữa các tập
- **Chỉ làm phần thật sự tiết kiệm giờ** (Sếp chốt): thư viện là **khối dựng** chứ không phải cảnh mẫu thành phẩm: dữ liệu đường bờ và phép chiếu bản đồ, quả địa cầu, bộ khung máy quay 3D, bộ dáng xe (Thor, Delta, Atlas, Saturn, vệ tinh tiêu biểu), bộ màu theo bộ áo. Mỗi tập tự dựng bố cục, góc máy, chuyển động, ánh sáng riêng. Ước dựng khối: ~1-1,5 ngày công một lần (bản đồ + địa cầu ~6 giờ, 3D sa bàn và 4-6 dáng xe ~1 ngày); tiết kiệm ước 1-2 giờ mỗi tập so với dựng từ đầu. Không làm "cảnh mẫu" dùng y nguyên.
- **Phải đẹp**: mỗi khối dựng ra một cảnh thử, Neon High xem và GPT soi trước khi dùng thật; MrBeast duyệt mẫu nhìn (không phải Sếp).
- **Cấm cảnh minh họa giống nhau giữa các tập**; máy kiểm ba lớp:
  0. **Sổ dùng chung đọc được từ mọi nhánh**: `docs/illus-used.tsv` là dữ liệu dùng chung (không tính vào `core_ver`, Q2). `render.py` ghi dòng mới **ngay khi render cảnh `illus`** và commit thẳng vào main (commit nhỏ, chỉ file này); `plan_lint` đọc bản trên origin/main (`git show origin/main:docs/illus-used.tsv` sau `git fetch`), nên tập N+1 thấy cảnh của tập N đang chạy song song. Không mạng thì `plan_lint` cảnh báo, không cho qua cổng ảnh ghép.
  1. **Thông số** (lúc `plan_lint`, trước render): `look` **không do người dựng tự viết**; máy băm từ props thật của component theo từ vựng đóng: `block` (khối dựng), `cam` (một trong ~8 kiểu đường máy), `motion` (~6 kiểu), `palette` (biến thể bộ áo), `layout` (~6 bố cục), cộng dữ liệu (tọa độ, xe). Cùng `block` mà trùng ≥ 3/4 trục `cam/motion/palette/layout` với một cảnh đã dùng là LỖI. Props ngoài từ vựng đóng thì `plan_lint` báo lỗi (buộc khai đúng).
  2. **Hình** (sau render cảnh, trước ảnh ghép): dHash **không** dùng một mình vì bỏ khung gần phẳng (nền tối) và đòi cùng độ lệch thời gian. Thay bằng: ảnh thu nhỏ màu 32×18 của 1 khung/giây, so **theo tập hợp** (mỗi khung mới tìm khung gần nhất trong cảnh cũ, không cần cùng độ lệch), khoảng cách màu trung bình; tỉ lệ khung "gần" vượt ngưỡng là LỖI. Ngưỡng **chưa có**: đo ở đợt 0B trên bộ thử (cùng thông số render hai lần phải bị chặn; cùng khối khác `cam` và `layout` phải qua; hai bản đồ nền tối khác vùng phải qua) rồi MrBeast chốt.
  3. **Mắt** (một lượt GPT 6.2 sol mỗi tập): ảnh ghép các cảnh `illus` của tập đặt cạnh ảnh ghép `illus` của 5 tập gần nhất; GPT chỉ ra cặp "người xem sẽ thấy là cùng một đoạn". Cặp bị chỉ ra phải đổi ≥ 2 trục.
  - Trong cùng tập, cảnh `illus` cũng qua kiểm lặp như clip (H7).

#### 2.6.6 Ai làm, ai chấm
- **Ai viết code minh họa mỗi tập** (việc mới, chưa có trong phân vai AGENTS.md): đề xuất **Opus**, coi là phần của khâu "kế hoạch cảnh" (Opus đã giữ khâu này); khối dựng dùng chung làm ở đợt 0 do một worker code (Opus) làm trên main. Không đổi model nào; MrBeast chốt và ghi vào AGENTS.md mục phân vai.
- Người dựng (Opus) không tự chấm. Cảnh `illus` qua đúng các cổng như cảnh khác: `plan_lint` (dữ liệu có dòng `facts.md`, `illus_method`/`illus_reason`, sa bàn trước 2:00, sàn tư liệu, trùng giữa tập), ảnh ghép GPT 6.2 sol (đúng vật, đúng địa lý, tỉ lệ, số liệu, không giống ảnh/phim thật, `looks_photo`), Neon High ở chương và bản cuối. `visual-policy.md` thêm mục minh họa và bảng 2.6.4.

#### 2.6.7 Giờ dựng minh họa mỗi tập
- 8-15 khối/tập 17-20 phút (gồm 1 sa bàn mở đầu), ~1,5-3 phút hình (10-15%).
- Cách a: 5-10 phút/khối; b: 10-15 phút (tách nền, kiểm giấy phép); c: 10-15 phút (tạo, GPT soi asset); d: 20-30 phút (cảnh mở đầu).
- Cộng: **~1,5-2,5 giờ/tập** ở C1 (máy render nền). Đây là phần tăng lớn nhất của v3; bù lại bớt vòng sửa hình đứng thay (H2, H3, H6).

### 2.7 Không chữ nguồn, credit, giấy phép trên hình (Sếp làm rõ 2026-12-06)
- **[Sếp quyết]** Nguồn + giấy phép của ảnh/phim thật và prompt + model của asset 9router **chỉ** ghi trong nhật ký tập và hồ sơ nội bộ (`log.md`, `footage.yaml`, `images.yaml`, `oton.yaml`), và trong **mô tả video** khi giấy phép bắt buộc ghi công. **Không** hiện bất kỳ dòng nguồn, credit hay giấy phép nào trên hình. Ảnh/phim có giấy phép **đòi ghi công trên hình** thì không dùng.
- Hệ quả phải đổi (hiện đang ngược luật này):
  | Chỗ | Hiện tại | Đổi |
  |---|---|---|
  | `core/scripts/timeline.py:302-312`, `core/remotion/src/components/Sources.tsx`, `core/config.yaml:21` (`sources_dur: 6.0`) | Màn hình **QUELLEN** 6 s cuối tập in "Bild- und Tonmaterial: …", "Musik: YouTube Audio Library" | Bỏ màn hình nguồn từ tập mở sau khi áp (đề xuất E003; E001-E002 giữ như đã giao); `sources_dur: 0`; phần này dồn vào mô tả video (đã có mục Quellen, Bild- und Tonmaterial theo `craft-playbook.md` C.1) |
  | `docs/qc-checklist.md:52`, `core/templates/briefs/qc-final.md:5` | Chấm "Màn hình nguồn có" (5 điểm) | Đổi thành "không có chữ nguồn/credit/giấy phép trên hình"; mục 62 (Quellen trong mô tả) giữ |
  | Sổ lỗi 36 thứ hai (QUELLEN in hai lần), 44 (dòng nguồn phụ đề) | lỗi của màn hình nguồn | đóng theo luật mới khi bỏ màn hình |
  | Giấy phép CC BY | ghi công "phù hợp phương tiện"; kênh đang ghi ở mô tả | Giữ: ghi công ở mô tả; nguồn nào điều khoản đòi credit hiện trên hình thì `footage.py add` từ chối (ô `credit_on_screen: true` → không dùng) |
- **Được giữ** (không phải chữ nguồn): chú thích thời điểm/nơi chốn ("Kennedy, Pressekonferenz 23. Juli 1962"), tên người nói dưới tiếng gốc (`OTonSub` ô `who`), nhãn trong minh họa. Đề xuất (MrBeast quyết): bỏ tiền tố "Foto:" khỏi chú thích thời điểm (sổ lỗi 13) để không bị đọc như credit.
- **Máy kiểm** (`plan_lint`, lỗi chặn): quét mọi chữ ta đặt lên hình (thẻ, caption, `who`, nhãn minh họa, chữ trong sa bàn, màn hình kết) theo từ khóa `Quelle(n)`, `Foto:`/`Bild:` kèm tên tổ chức, `©`, `(c)`, `Credit`, `Courtesy`, `Lizenz`, `CC BY`, `CC0`, `Public Domain`, `gemeinfrei`, `NASA`, `NARA`, `ESA`, `Wikimedia`, `archive.org`, `9router`, tên model ảnh; có thì LỖI. GPT 6.2 sol khi soi ảnh ghép thêm mục "chữ credit/nguồn do người dựng thêm" (chữ có sẵn trong phim gốc như thẻ tiêu đề thì xét theo luật rác tư liệu, không phải luật này). Neon High ở bản cuối kiểm lại.

---

## 3. Thời gian mục tiêu

### 3.1 Theo bước (tập 17-20 phút, làm thật)
| Tầng | Bước | Mục tiêu | E002 đo (làm thật) |
|---|---|---|---|
| Chuẩn bị (B) | B0-B1b tư liệu + danh mục | 1 giờ (Opus ~50 phút; GPT nền) | 40 phút (không có danh mục) |
| | B2-B5 facts, kịch bản, bảng phủ, cổng kịch bản | 2-2,5 giờ | ~1 giờ 50 (cộng 30 phút mở lại kịch bản) |
| | B6-B7 thử tên, giọng | 35-45 phút | ~25 phút (cộng 15 phút tạo lại sau thử tên muộn) |
| | **Cộng tầng B** | **3,5-4,3 giờ** | ~3 giờ (cộng ~1,9 giờ chờ) |
| Dựng (C) | C1-C4 kế hoạch (40-50 phút) + dựng minh họa (1,5-2,5 giờ, mục 2.6.7) + máy + ảnh ghép (20-30 phút) | 3-4 giờ | 1 giờ 39 (19:51-21:30, không có minh họa) |
| | C5-C6 render, chấm chương (giả định 2-4/8 chương qua lượt 1; lịch sử 0/18) | 1,5-2,5 giờ | 2 giờ 23 |
| | C7-C10 bản cuối, so mẫu, chốt, kho | 1 giờ | 55 phút (00:02-00:57) |
| | **Cộng tầng C** | **5,5-7,5 giờ** | 5 giờ 08 (đồng hồ, gồm ~11 phút khe giữa các bước) |
| | **Tổng một tập** | **9-11,8 giờ** | 9 giờ 44 (đồng hồ), ~7,8 giờ làm thật |

- Tổng làm thật của v3 **không nhỏ hơn** E002 (v3 thêm danh mục cảnh, bảng phủ theo câu ~1 giờ, và minh họa 1,5-2,5 giờ theo yêu cầu mới của Sếp). Phần lợi là **dời công từ tầng C sang tầng B** (làm trước được, song song tập khác) và **bỏ vòng làm lại** (ảnh ghép, chương, bản cuối) vốn không đoán trước được. Tầng C là đường găng của nhịp 1 tập/ngày: **dài hơn** E002 (5,1 giờ → 5,5-7,5 giờ) vì minh họa là việc mới; không có minh họa thì 4-5 giờ. Lợi chính là **ít biến động** (E001 11,4 giờ vì vòng làm lại). Lợi về chất lượng: bản cuối không còn lỗi nặng do thiếu tư liệu, không phải cho qua bằng ngoại lệ.
- Với tập 22-26 phút (mức chuẩn): nhân khoảng 1,3: tầng B ~4,5-5,6 giờ, tầng C ~7-9,8 giờ, tổng ~11,5-15,4 giờ.
- Tập kiểu E001 (thiếu hình nhân vật chính) là chỗ v3 tiết kiệm nhiều nhất: chặn ở B4 thay vì ~4 giờ ở chương.

### 3.2 Nhịp sản xuất
- 1 tập/ngày: tầng C của tập N chạy cùng ngày với tầng B của tập N+1 ở phiên agent khác. Tập 17-20 phút: ~9-12 giờ công/ngày, tầng C 5,5-7,5 giờ → khả thi. Tập 22-26 phút: ~11,5-15,4 giờ công/ngày, tầng C tới gần 10 giờ → sát giới hạn, có thể phải xen tập ngắn. Chỉ cam kết nhịp sau khi đo E003. Hai phiên agent; máy render và GPT danh mục chạy nền. Cần MrBeast có mặt trả lời ≤ 1-2 lần/tập.
- Không đề xuất 2 tập/ngày. Nếu E003-E005 đo tầng C vượt mục tiêu thì giảm số khối minh họa (giữ sa bàn bắt buộc, giữ sàn 75%) trước khi giảm cổng.
- Rủi ro chính của ước tính: danh mục cảnh tốn GPT hơn dự kiến (E002 có ~95 phút tư liệu lõi; mỗi cảnh ~5 s thì ~1.100 cảnh, ~95 trang 12 cảnh, gần bằng 131 trang ảnh ghép E002 đã soi). Nếu quá 60 phút nền thì giới hạn danh mục ở các khúc Opus đã gắn cho đoạn lời.

### 3.3 Chi phí
| Khoản | E002 | Mục tiêu v3 | Ghi chú |
|---|---|---|---|
| GPT 6.2 sol (bản ghi) | 135 | 150-200 (thêm danh mục ~90, bớt ảnh ghép làm lại ~60) | tăng có chủ ý, đổi lấy ít lượt Neon High |
| Gemini (lượt) | 62 | 35-45 | chủ yếu bớt lượt chương |
| TTS | bộ đếm sai | ≤ 1,2 lần ký tự kịch bản | sửa bộ đếm trước |
| USD | không có | báo theo tập | MrBeast điền `cost_unit` |

---

## 4. Việc cần sửa, chia đợt

### Đợt 0: trước E003 (trên main, trong cửa sổ giữa E002 và E003)
- **0A, chặn mở E003** (~2-3 ngày công; tiền lệ: đợt 1 bản 5 viết gấp, 3 mục vẫn chưa chạy trên tập thật): 0.1-0.12, 0.14-0.16 và phần cách a + `kind: illus` + luật sa bàn trước 2:00 của 0.13.
- **0B, chặn C1 của E003** (làm song song tầng B của E003, ~1-1,5 ngày): phần 3D, tách nền ảnh, sổ `illus-used.tsv` và kiểm trùng giữa tập của 0.13 (E003 là tập đầu có minh họa nên chưa có tập cũ để so, nhưng sổ phải ghi từ E003).
Thứ tự theo giờ tiết kiệm.
| # | Việc | File | Chặn | Giờ/tập |
|---|---|---|---|---|
| 0.1 | Danh mục cảnh: `shots.py <mã>` (dò cảnh, 3 khung, GPT mô tả, `media/shots.jsonl`, `shots.md`); `plan_lint` LỖI khi đoạn cắt không nằm trong một cảnh đã mô tả (cờ `shots_from: 3`) | `core/scripts/shots.py` (mới), `plan_lint.py`, `gpt_review.py`, skill `tu-lieu`, `dung-tap` | H1, H4, H11 | 1-1,5 |
| 0.2 | Bảng phủ theo câu: `coverage.py` tách câu, đánh dấu câu khẳng định cụ thể, nhận mã cảnh danh mục, LỖI khi câu khẳng định chỉ đứng thay/thiếu, LỖI khi đứng thay dự kiến > 20%; brief GPT dùng `visual-policy.md` | `coverage.py`, `config.yaml`, skill `viet-kich-ban`, `docs/craft-playbook.md` (MrBeast duyệt) | H2, H5, H6, F1 | 1-1,5 |
| 0.3 | Đóng băng theo tập: `core_ver` (băm code + bộ mẫu, trừ dữ liệu dùng chung) trong `status.yaml`; `rz.guard()` so `core/` hiện tại; `status.py upgrade-core`; `new_episode.py` từ chối `core/` bẩn; quy ước nhánh `ep/` | `rz.py`, `status.py`, `new_episode.py`, `docs/pipeline.md` 5.4, skill `san-xuat-tap` | Q1-Q3, G8 | 1-2 (chờ) |
| 0.4 | `docs/visual-policy.md`; chèn vào lời nhắc GPT (ảnh ghép, bảng phủ, danh mục) và brief `qc-chapter.md`, `qc-chapter-scope.md`, `qc-final.md` | docs, `core/templates/briefs/`, `gpt_review.py` | H10 | 0,3 |
| 0.5 | Ảnh ghép vẽ như bản render (caption, thẻ); bỏ cảnh `black` cuối (49); sửa manifest (48) | `contact_sheet.py`, `gpt_review.py` | H9 | 0,5 |
| 0.6 | `plan_lint`: dHash mọi cặp cảnh kể cả cùng nguồn; trần đứng thay 20%; caption trong cảnh; `short_ok` ≤ 2; `beat` neo từ; SFX < 1/phút cảnh báo | `checks.py`, `plan_lint.py` | H2, H7, H11, H12, G7 | 0,3-0,5 |
| 0.7 | `voice.py`: chặn giọng cả tập khi còn tên chưa đạt; câu thử lấy từ kịch bản; dò tiếng thở | `voice.py` | G1-G4 | 0,2-2 |
| 0.8 | Lỗi công cụ mở: 30, 31, 32, 33 + 35, 36 thứ hai (và đánh lại số trùng), 51; luật 14 (ô `url` hồ sơ bắt buộc ở `footage.py add`) | `new_episode.py`, `footage.py`, `prep_assets.py`, `timeline.py`, `render.py` | Q5, F3, H13 | 0,5-1 |
| 0.9 | Bảng soạn sẵn sửa (mục 2.5); cổng vidIQ chỉ bản chính; metadata sau timeline | `policy.yaml`, `status.py`, skill `qc-tap`, `dong-goi` | H3, F2, F4, F5 | 0,5 |
| 0.10 | Đo lường: `metrics` theo thời gian làm thật và thời gian chờ; đếm TTS từ `voice/*.json`; MrBeast điền `cost_unit` | `status.py`, `config.yaml` | Q6 | — |
| 0.12 | Sàn 75%, sàn 6 phút đầu và đoạn sau (số MrBeast chốt), sa bàn trước 2:00 (`plan_lint`, `coverage.py`): ngưỡng vào `config.yaml`, `plan_lint`, `coverage.py`; đổi chữ ở các file mục 2.6.1 (hiến pháp và luật do MrBeast ghi) | `plan_lint.py`, `coverage.py`, `config.yaml`, docs mục 2.6.1 | Sếp bổ sung | — |
| 0.13 | Minh họa: cảnh `kind: illus` (`illus_method`, `illus_reason`, `look`) trong `types.ts`, `Scenes.tsx`, `timeline.py`; khối dựng tối thiểu (bản đồ + địa cầu, sa bàn 3D `@remotion/three`, tách nền ảnh trên máy); tắt hạt phim ở `illus`; `docs/illus-used.tsv` + kiểm trùng thông số và dHash giữa tập; dòng `ai_disclosure` trong gói đăng; GPT soi minh họa (`looks_photo`) | `core/remotion/src/illus/` (mới), `package.json`, `types.ts`, `timeline.py`, `render.py`, `plan_lint.py`, `contact_sheet.py`, `gpt_review.py`, `gen_images.py`, `meta_check.py`, skill `dang-tai` | H6, F1 (lối thoát thay đứng thay) | 0,5-1 (ít rút lời, ít chương trượt) |
| 0.14 | Trần cả tập: `status.py` đếm gỡ cờ và ngoại lệ cả tập (Q9); trần ngoại lệ ảnh ghép ≤ 5 dòng (H15); `reuse_ok` phải có GPT xác nhận, ≤ 3/tập, cấm cùng nguồn chồng mốc; `short_ok` ≤ 2 (H7, H12); `--by mrbeast` và ghi chú ngoại lệ chép nguyên kết luận cổng (Q10); lượt ĐẠT cuối của chương chấm toàn chương; ảnh ghép có phạm vi trước mỗi lượt chấm chương lại (V4) | `status.py`, `plan_lint.py`, `gemini_run.py`, `gpt_review.py`, `config.yaml` | Q9, Q10, H7, H12, H15, F1 | 0,5-1 |
| 0.15 | Thư viện nhạc: tải 40-60 bài YouTube Audio Library, sao lưu Drive; chặn bài dùng 2 lần trong 5 tập | `docs/music-library.md`, `music-used.tsv`, `mix_audio.py` | Q11 | — |
| 0.16 | Danh mục cảnh: chép lời phim gốc (mlx-whisper) gắn vào cảnh; `terms.txt` đối chiếu thực thể `facts.md` | `shots.py`, `names.py`, `voice.py` | V8, G1 | gộp 0.1, 0.7 |
| 0.17 | Không chữ nguồn trên hình (mục 2.7): bỏ màn hình QUELLEN, `sources_dur: 0`, sửa `qc-checklist.md`, `qc-final.md`; `plan_lint` quét từ khóa credit; `footage.py add` ô `credit_on_screen`; GPT thêm mục kiểm | `timeline.py`, `Sources.tsx`, `config.yaml`, `plan_lint.py`, `footage.py`, `gpt_review.py`, docs | Sếp làm rõ | — |
| 0.11 | Sổ lỗi: định nghĩa "đóng" (Q4); mở lại 50, 53 thành "bài học, chặn bởi 0.1/0.2"; thêm các lỗi mới tìm ở báo cáo này (H7 cùng nguồn, H9, H10, G4, G7, Q2, Q3, Q6) | `docs/error-log.md` | Q4 | — |

**Nghiệm thu đợt 0** (trên bản chép E002 và E001, không dựng lại, không đụng bản trong kho). **Media**: E001 đã qua hạn xóa (07:27 ngày 06/12); E002 xóa lúc 12:57 ngày 06/12. Phải tải lại nguồn từ link trong `footage.yaml` vào thư mục thử (ngoài `episodes/`), cộng ~1-2 giờ vào ước công; hoặc MrBeast quyết hoãn xóa E002 nếu còn kịp (worker này không đụng E002 hay Drive). Repo chưa có bộ test: các ca dưới đây ghi thành script thử trong `core/tests/` để chạy lại mỗi lần sửa `core/`.
- `plan_lint` với `reuse_ok` mới: 12 cảnh `reuse_ok` của E002 phải đi qua GPT; đếm báo giả của dHash cùng nguồn trên phim trời đêm F05.
- Trần gỡ cờ: phát lại `log.md` E002 phải gắn cờ "tập có vấn đề" ở lần gỡ thứ 7.
- `coverage.py` mới bắt: câu đèn đường Honolulu (E002 ch03), câu New Zealand mở ch04, đoạn Kazakhstan ch06, đoạn Hamilton E001 ch08; và **không** báo lỗi ở các câu đã ĐẠT chương với hình đúng (ví dụ Telstar ch05 E002).
- `plan_lint` bắt: vòng khói F01 lặp 3 lần, DOUGLAS LAUNCH CREW lặp 2 lần (E002 bản cuối); tỉ lệ đứng thay 38%; caption Kennedy lệch cảnh.
- `shots.py` chạy trên F01 của E002: tách được các "cảnh" dài ở sổ lỗi 50 (F01 568 s, F04 72 s, F12 511 s) và ghi được thẻ ATTENUATION, STAR FISH/MAUNA LOA là chữ trên hình.
- `rz.guard()` dừng khi `core/` khác `core_ver`; `upgrade-core` ghi log.
- `voice.py` cả tập từ chối khi `terms.txt` thiếu tên có trong `facts.md` (thử: xóa "Kwajalein" khỏi terms.txt của bản chép E002).
- `status.py metrics E002` ra thời gian làm thật ~7,8 giờ và chờ ~1,9 giờ (±15%).

### Đợt 1: trong E003-E005 (sửa `core/` chỉ giữa hai tập)
| # | Việc | Lý do |
|---|---|---|
| 1.1 | Thư viện cảnh dùng chung giữa tập (chỉ mục trong repo, media ở Drive) từ `shots.jsonl` của các tập | Bớt GPT danh mục ở đề trùng cuộn phim (Apollo, Gemini) |
| 1.2 | `script_check`: tiếng gốc mỗi phần ba khi có nguồn (cảnh báo → lỗi nếu E003-E005 cho thấy dùng được) | G6, F6 |
| 1.3 | Danh mục cảnh gắn thẻ âm thanh gợi ý SFX; brief viết kịch bản: câu hỏi lớn trong 60 s đầu | G7, F6 |
| 1.4 | Đo lại sau E003-E005 bằng `metrics`; chỉnh trần đứng thay (20%) và mục tiêu giờ | Mục 3 là ước tính |
| 1.5 | Thumbnail 2-3 bố cục luân phiên; chặn khuôn tiêu đề > 2 lần/5 tập (v2 đợt 2, chưa làm) | v2 |

### Đợt 2: sau số liệu đăng của 5-7 tập (giữ như v2 đợt 3)
Shorts, loạt chủ đề, A/B tiêu đề, nới "3 tập đầu kiểm chặt", kênh 2. MrBeast quyết.

### Tình trạng v2
- **Đã làm (đợt 1, ba phần, 2026-12-05)**: thử tên `--audition`, `lexicon_ok.md`, `plan_lint` bắt cảnh < 1,5 s, mặt bị cắt, bản sao khác nguồn, thẻ đè tên chương; `prep_assets --fix-edges`; chấm chương có phạm vi; `policy.yaml`; phiếu đề theo lô; `coverage.py`; `script_check` tiếng gốc 6 phút đầu và độ giống; `status.py metrics`.
- **Đã làm nhưng chưa chạy trên tập thật**: `coverage.py`, `audition_from: 3`, `script.v5_from: 3`. E003 là tập đầu tiên dùng. E002 chỉ dùng được chấm có phạm vi và bảng soạn sẵn (từ 21:19).
- **Chưa làm**: thư viện cảnh (v3 đưa phần trong tập lên đợt 0), sửa lỗi công cụ mở 14, 30-35, 36 thứ hai, đơn giá USD, 2-3 bố cục thumbnail, chặn khuôn tiêu đề.
- **Hở**: `coverage.py` theo đoạn và chỉ cảnh báo ngày (H6); `checks.copies` bỏ qua cùng nguồn (H7); `metrics` đo khoảng chồng nhau (Q6).

---

## 5. Luật giữ nguyên
- **Sếp chỉ duyệt chủ đề và tiêu đề**; MrBeast quyết mọi việc khác (kênh, thumbnail, `can_sep`, sửa luật, commit, push). v3 không thêm việc nào cho Sếp.
- **Không chữ nguồn, credit, giấy phép trên hình** (Sếp làm rõ 2026-12-06, mục 2.7); nguồn chỉ ở hồ sơ nội bộ và mô tả video.
- **Không câu, không nhãn báo AI trên video** (lời đọc, chữ, nhãn; kể cả "KI-Illustration"); **không thẻ Symbolbild hay nhãn ảnh minh họa trên hình**; hình đứng thay khai `stand_in` nội bộ; tính chất ảnh và việc dùng AI chỉ ghi ở mô tả video; ô nhãn nội dung tổng hợp của YouTube bật theo chính sách; thumbnail không nhãn. `visual-policy.md` nhắc lại đúng các luật này.
- **Chỉ nguồn hợp pháp**: không nhạc, footage, hình bản quyền chưa phép; NARA đọc Use Restriction; CC BY/BY-SA ghi tên; danh mục cảnh và thư viện cảnh chỉ gồm nguồn đã khai giấy phép trong `footage.yaml`.
- **Phân vai model giữ như AGENTS.md**: Opus 7 khâu (thêm việc gắn câu với mã cảnh ở B4 vẫn thuộc khâu kịch bản); Neon High 4 cổng tiếng Đức; GPT 6.2 sol soi toàn bộ hình (danh mục cảnh B1b là việc soi hình nên giao GPT, không đổi vai); Sonnet kéo vidIQ; người làm không tự chấm; chỉ Opus ghi ngoại lệ ngoài 4 cổng Neon High. **Không đổi model nào.**
- Hiến pháp, luật cứng 1-13, `card-rules.md`, `title-thumbnail-rules.md`: không đổi, trừ con số 80% → 75% (và 20% → 25% cho phần không phải tư liệu) theo quyết định của Sếp, liệt kê ở mục 2.6.1. Trần đứng thay 20% và luật "câu khẳng định cụ thể" là luật sổ tay (`craft-playbook.md`), MrBeast duyệt theo quyền Sếp giao.
- Không render lại cả tập; tư liệu thật ≥ 75% (Sếp hạ từ 80% ngày 2026-12-06; đây là thay đổi luật duy nhất về con số, do Sếp quyết, MrBeast ghi vào hiến pháp); đúng thời đại; tôn trọng đề có người chết; đề dính Quốc xã kể kèm phê phán; không giật tít.

## 6. Luật dọn media bị loại (giữ nguyên trong v3, bắt buộc)
- **Xóa ngay** video stock, ảnh, âm thanh bị cổng đánh rớt **khi đã có bản thay ĐẠT** và **không còn** trong danh sách cảnh (`edl.json`), `footage.yaml` (đang dùng), `oton.yaml`, `images.yaml` của tập. Lệnh: `core/scripts/prune.py <mã>` (chạy thử trước, `--apply` mới xóa); `prune.auto` tự chạy cuối `footage.py add/probe`, `voice.py`, `prep_assets.py`, `render.py` (đã có, sổ lỗi 45).
- **Trước khi xóa** ghi một dòng vào `episodes/<mã>/log.md`: tên file, nguồn hoặc link gốc, lý do loại (máy tự ghi). Nguồn bị loại trong `footage.yaml`, `images.yaml` **giữ dòng** với `rejected:` (lý do) và `deleted:` (ngày) để không tải lại.
- **Không xóa**: cache dựng của cảnh đã ĐẠT hoặc đang dùng; file tập khác đang dùng; thư viện nhạc chung; thứ ngoài thư mục tập. Luật xóa media 12 giờ sau giao kho (`deliver.py --purge-due`) giữ nguyên.
- Áp vào bước mới của v3:
  - Khung danh mục cảnh (`media/shots/*.jpg`) là bản làm việc, không phải media bị loại: giữ tới khi giao kho, xóa theo luật 12 giờ. Chỉ mục chữ `shots.md` ở git.
  - Câu thử tên (B6): xóa sau khi chốt, như bản 5.
  - Trả về in_sha ĐẠT (C7): clip của bản sửa thử bị trượt là media bị loại có bản thay ĐẠT → `prune.py` xóa, ghi log.
  - Thư viện cảnh dùng chung (đợt 1): bản gốc trên Drive là thư viện chung, không thuộc diện xóa; bản tải về thư mục tập theo luật trên.
  - **Đồ minh họa bị loại** (ảnh tách nền, vật thể 9router, bản render cảnh `illus` trượt, vân 3D không dùng): cùng luật — có bản thay ĐẠT và không còn trong `edl.json`/`images.yaml` thì `prune.py` xóa, ghi `log.md` (tên file, link gốc hoặc prompt + model, lý do); dòng trong `images.yaml` giữ với `rejected:`/`deleted:`. `prune.py` thêm kiểu `cutout`, `illus-render`. Khối dựng dùng chung trong `core/remotion/src/illus/` là code, không thuộc diện xóa.

---

## 7. Sửa sau QC

### Vòng 1 (Fable 5.2: 4 nặng, 14 vừa, 7 nhẹ) — `research/pipeline-v3-qc-r1.md`
Em kiểm lại hai điểm bằng lệnh: E002 đúng có 12 cảnh `reuse_ok` cùng lý do "dHash trùng giả"; `voice.py:198-205` đúng đã chặn tên chưa thử. Nhận cả 25 mục.
| Mục | Đã sửa |
|---|---|
| N1 gốc lỗi lặp | H7 viết lại: gốc là `reuse_ok` tự khai + bỏ qua cùng nguồn; `reuse_ok` phải GPT xác nhận, ≤ 3/tập, cấm cùng nguồn chồng mốc; nghiệm thu đếm báo giả; gốc rễ 6 ở tóm tắt |
| N2 kiểm trùng minh họa | 2.6.5 viết lại: sổ dùng chung ghi lúc render, commit thẳng main, đọc từ origin/main; `look` băm từ props với từ vựng đóng; so hình theo tập hợp bằng ảnh thu nhỏ màu (không dHash); ngưỡng đo ở 0B; thêm lượt GPT so 5 tập gần nhất |
| N3 gán sai nguồn quyết định | Tóm tắt tách [Sếp quyết] / [đề xuất]; giữ 6 phút đầu 85% (đề xuất), đoạn sau 70% (đề xuất); 2.6.1 chỉ ghi vào hiến pháp phần Sếp quyết; thêm vào danh sách MrBeast quyết |
| N4 ước giờ | 3.1 tính lại (17-20 phút: tầng C 5,5-7,5, tổng 9-11,8; 22-26 phút: tầng C 7-9,8, tổng 11,5-15,4); chấm chương ghi giả định 2-4/8 qua lượt 1; C1 tách 40-50 phút + minh họa; 3.2 nói rõ nhịp chỉ cam kết sau E003 |
| V1 khóa từ điển | `core_ver` chỉ băm code + bộ mẫu; dữ liệu dùng chung ghi thẳng main |
| V2 trần không là trần | Q9; trần gỡ cờ cả tập (0.14); ảnh ghép có phạm vi trước mỗi lượt chấm chương lại |
| V3 ảnh ghép kết thúc KHÔNG ĐẠT, 106/17 ngoại lệ | H15; trần ngoại lệ ảnh ghép ≤ 5 |
| V4 chấm có phạm vi bỏ lọt | C6: lượt ĐẠT cuối chấm toàn chương; C7 ghi rõ khi nào được ngoại lệ bản cuối |
| V5 `--by sep` cho quyết định MrBeast | Q10, 0.14 |
| V6 "do tập ngắn" sai | Sửa: hai tập dài gần bằng; vòng làm lại ~2,8 giờ (trừ lượt chấm đầu) |
| V7 G1 mô tả sai | G1, B6 viết lại: chỗ hở là `terms.txt` tay; đối chiếu thực thể `facts.md` |
| V8 danh mục không biết vụ/người | B1b: chép lời phim gốc, ô người/vụ chỉ điền khi có chú thích nguồn |
| V9 B4 khả thi | Định nghĩa hẹp câu khẳng định cụ thể; trần 20% là cảnh báo tới khi thử trên E002; tối đa 2 vòng rồi hạ nhóm/trả đề |
| V10 quan hệ `sabaan` | 2.6.3 thêm; "chiều sâu" theo props máy đọc + GPT xác nhận |
| V11 sửa `card-rules.md` | Ghi là đề xuất, MrBeast quyết; giới hạn 4 nhãn/8 chữ; chưa duyệt thì tính như thẻ |
| V12 media nghiệm thu | Ghi tải lại nguồn (+1-2 giờ) hoặc MrBeast hoãn xóa E002; ca thử ghi vào `core/tests/` |
| V13 thư viện nhạc | Q11, 0.15 |
| V14 CC BY-SA, quyền hình ảnh | Cách b chỉ PD/CC BY; người đứng yên, không ghép hành động |
| L1 nhãn YouTube | Ghi nguồn đọc, người đăng kiểm lại; hàng a/d có điều kiện; `looks_photo` chỉ xét cảnh minh họa/ảnh AI |
| L2 số lệch | Chờ E001 5,6 giờ; liệt kê commit và 3 lần gộp; tầng C E002 tách 1:39 + 2:23 + 0:55 + khe 11 phút |
| L3 dọn đồ minh họa | Mục 6 thêm dòng |
| L4 ai viết code minh họa | 2.6.6: Opus (khâu kế hoạch cảnh), MrBeast chốt |
| L5 áp từ tập nào | Q1 sửa |
| L6 đợt 0 lạc quan | Tách 0A (chặn E003, 2-3 ngày) và 0B (chặn C1 của E003) |
| L7 hiến pháp Điều 10 | Thêm vào danh sách MrBeast quyết |

Ngoài QC, sau vòng 1 có thêm lệnh của Sếp: không chữ nguồn/credit/giấy phép trên hình (mục 2.7, việc 0.17).
