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

- E002 **có nhanh hơn** về đồng hồ (gần một nửa) dù hai tập dài gần bằng nhau (1.038 s và 1.069 s): chênh lệch đến từ ít chờ người và ít lượt chấm chương (29 so với 46). Trong 5,1 giờ tầng dựng của E002 có **~2,6 giờ là vòng làm lại** (không tính lượt chấm đầu bắt buộc, ~45 phút): ảnh ghép ~50 phút (lượt 2-6 và 14 lượt rải), chấm chương lượt 2 trở đi ~1,6 giờ, sửa thử sau bản cuối rồi trả về 10 phút. Cả hai tập đều phải cho qua bản cuối bằng ngoại lệ, và cổng ảnh ghép của cả hai tập cũng kết thúc KHÔNG ĐẠT, qua nhờ ngoại lệ (E001 106 dòng, E002 17 dòng `asset_override.md`). Nghĩa là trần vòng và cổng cuối đang thành thủ tục: E001 gỡ cờ dừng 28 lần, E002 14 lần (riêng ảnh ghép +8 dù trần là 2).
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
- **[Sếp quyết]** Logo chữ R 3 màu góc phải trên mọi tập từ E002, 85%, không ident, thumbnail không logo; bước cố định của khâu dựng (mục 2.8).
- **[Sếp quyết]** Không hiện dòng nguồn, credit, giấy phép nào trên hình (mục 2.7); nguồn chỉ ở hồ sơ nội bộ và mô tả; ảnh đòi credit trên hình thì không dùng. Hệ quả: bỏ màn hình QUELLEN cuối tập.
- **[Sếp quyết]** Bắt buộc ≥ 1 cảnh sa bàn hoặc tương đương có chiều sâu **trước 2:00**, máy kiểm; thư viện dùng lại chỉ khi thật tiết kiệm giờ và phải đẹp; cấm cảnh minh họa giống nhau giữa các tập, máy kiểm (mục 2.6.5); ghi khi nào bật ô nhãn nội dung tổng hợp lúc đăng (mục 2.6.4).
- **[Sếp chốt lại 2026-12-06]** Sàn tư liệu thật **6 phút đầu ≥ 75%**, bằng sàn cả tập (thay cho 85% chốt trước đó); mỗi đoạn 6 phút sau ≥ 70%; một khối minh họa liền ≤ 30 s; sa bàn mở đầu 6-15 s trước 2:00; chữ trong minh họa không tính vào ngân sách thẻ (tối đa 4 nhãn, 8 chữ mỗi khối).

**Mục tiêu v3** (ước tính, chưa đo; mục 3.1): tập 17-20 phút tầng dựng 6,3-8,8 giờ (gồm 1,5-2,5 giờ minh họa mới; không có minh họa thì 4,2-5,2 giờ), tổng một tập 9,9-13 giờ; tập chuẩn 22-26 phút tầng dựng 8,2-11,4 giờ, tổng 12,9-16,9 giờ. v3 **không làm tập ngắn giờ hơn E002**; nó làm giờ **đoán trước được** (bỏ vòng làm lại, bỏ ngoại lệ bản cuối) và thêm minh họa. Nhịp 1 tập/ngày **khả thi cho tập 17-20 phút**; với tập chuẩn 22-26 phút (tầng dựng tới 11 giờ) không đạt 1 tập/ngày. Nhóm độ dài vẫn chốt theo chất liệu lúc chọn đề (hiến pháp Điều 7), không chọn tập ngắn vì tốc độ; nhịp chỉ là "nhắm khoảng"; chỉ cam kết sau khi đo E003.

**Phải xong trước E003** (mục 4, đợt 0A): 5 thay đổi trên ở mức tối thiểu, sàn 75% và luật sa bàn trước 2:00, kiểu cảnh minh họa cơ bản (cách a và sa bàn có sẵn), sửa 9 lỗi công cụ còn mở (sổ lỗi 30-33, 35, 36 thứ hai, 48, 49, 51), mở rộng thư viện nhạc (đang 9 bài, E002 đã dùng lại 7 bài của E001), MrBeast điền đơn giá `cost_unit`, sửa bộ đếm, chạy thử. Ước công 2-3 ngày (tiền lệ: đợt 1 bản 5 viết gấp và 3 mục vẫn chưa chạy trên tập thật). Phần 3D, ảnh tách nền và kiểm trùng ảnh minh họa giữa tập (đợt 0B) phải xong trước C1 của E003.

**Đã chốt (MrBeast, 2026-12-06)**: (1) duyệt v3; (2) duyệt luật "câu khẳng định cụ thể không dùng hình đứng thay"; trần đứng thay 20% bắt đầu là cảnh báo, thành LỖI sau khi thử B4 trên kịch bản E002 đạt (không báo giả ở câu đã ĐẠT); sửa `craft-playbook.md`; (3) **6 phút đầu ≥ 75% tư liệu thật** (Sếp chốt lại 2026-12-06, thay cho 85%), mỗi đoạn 6 phút sau ≥ 70%, khối minh họa liền ≤ 30 s, sa bàn mở đầu 6-15 s trước 2:00, chữ trong minh họa không tính vào ngân sách thẻ (tối đa 4 nhãn, 8 chữ mỗi khối); (4) đóng băng `core/` theo tập (`core_ver`, dữ liệu dùng chung ở hub, sao lưu hub lên Drive mỗi lần giao kho, nhánh `ep/E00x-slug`, không merge main giữa tập trừ `upgrade-core`); (5) trần cứng gỡ cờ/ngoại lệ cả tập; **lượt xác nhận toàn chương GIỮ luật hiện hành: 0 lỗi nặng và ≥ 85**; sàn 80 chỉ cho lượt có phạm vi; (6) Opus viết code minh họa mỗi tập trong khâu kế hoạch cảnh, khối dựng dùng chung do worker code làm ở đợt 0; (7) `cost_unit` điền theo bảng giá công khai hiện hành, ghi nguồn giá và ngày, đánh dấu "ước tính" chỗ không có giá chính xác; (8) sửa hiến pháp Điều 10 (và Điều 8 chỗ ghi Sếp chọn kênh đích, duyệt sửa hiến pháp) cho khớp luật cứng 10 (Sếp giao MrBeast quyền sửa luật/hiến pháp từ 2026-12-05, trừ quyền duyệt chủ đề + tiêu đề của Sếp; mỗi lần sửa ghi `decisions.md` và báo trong bản 21:00); (9) không chữ nguồn trên hình và bỏ tiền tố "Foto:" áp từ E003; E002 sửa trong lượt dựng lại gộp (11); E001 không dựng lại (Sếp chốt), chỉ kiểm cắt màn hình QUELLEN ở đuôi bằng ffmpeg, chưa sửa bản trong kho; (10) trần tạm `reuse_ok` 3/tập, ngoại lệ ảnh ghép 5 dòng/tập, chốt số sau nghiệm thu trên nguồn E002; (11) logo: 88 px ở 1080p, lề phải 52 px, lề trên 44 px, 3 màu, 85%, không ident, thumbnail không logo; hiện sau hook (từ tên chương 1); ẩn khi tên chương, lời trích toàn màn, cảnh tư liệu có chữ góc phải trên (theo danh mục cảnh), vùng màn hình kết; có hiện trên sa bàn/minh họa; **không nằm trong chữ ký cổng chương** (cách làm theo worker logo E002, xem mục 2.8; quyết định gốc ghi "lớp phủ ghép ở bước ghép bản cuối" được thay bằng cách này để khớp code thật, báo MrBeast); là ô của bộ áo; file logo do worker logo giao; E002 dựng lại một lượt gộp (logo + bỏ QUELLEN + sửa chú thích kiểu credit), MrBeast ghi ngoại lệ luật render, chấm lại ảnh ghép có phạm vi cho cảnh đổi + bản cuối 3 đoạn; **việc này do worker logo E002 làm**, không thuộc đợt 0A; chỗ cắm logo của 0A phải khớp cách worker đó gắn logo khi lên main. Media E002 hoãn xóa tới 2026-12-12T12:00. Trong sản xuất không có việc nào cần Sếp: Sếp vẫn chỉ duyệt chủ đề và tiêu đề. **Ngoài sản xuất có một việc chờ tài khoản**: mở rộng thư viện nhạc cần một tài khoản Google có kênh YouTube (`decisions.md` mục Đang chờ; 9 bài hiện có tải bằng tài khoản của Sếp). Việc này không chặn mở E003 nhưng chặn nhịp 1 tập/ngày từ khoảng E004.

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
| H7 | Lặp đoạn tư liệu: E001 LM-3 3 lần, F01/F02 bản sao; E002 bản cuối: vụ nổ vòng khói 3 lần, DOUGLAS LAUNCH CREW 2 lần, người áo kaki cách 9 s, bầu trời cam 2 lần | cả hai | Kế hoạch cảnh | `plan_lint` | (1) **Opus tự gỡ máy kiểm**: E002 có 12 cảnh `reuse_ok` cùng lý do "dHash trùng giả", cờ này tắt cả luật chồng đoạn lẫn luật dùng 1 lần (`plan_lint.py:76`, `:129`); F05 605/612/620 và F02 1318-1376 nằm ở vùng bản cuối chê lặp. (2) `checks.copies` bỏ qua cặp cùng nguồn; phim gốc tự lặp cú máy ở mốc khác. Không xác nhận được từng cặp vì `build/` đã xóa | E001 2 lỗi nặng bản cuối; E002 5 lỗi nhẹ bản cuối | [máy] `reuse_ok` chỉ có hiệu lực khi GPT 6.2 sol xem cặp khung và phán "khác cảnh" (ghi vào `qa/reuse_ok.jsonl`), trần tạm 3 cảnh/tập (chốt sau nghiệm thu, mục quyết 10), cấm với cặp cùng nguồn chồng mốc; dHash so cả cặp cùng nguồn khác mốc, bỏ khung gần phẳng (trời đêm) để giảm báo giả. Nghiệm thu: chạy trên nguồn E002 tải lại, đếm báo giả | một phần (chỉ khác nguồn) |
| H8 | 6 phút đầu E001: 34,5% ảnh tĩnh, lặp ảnh | E001 | Kế hoạch cảnh | `plan_lint` | Không đo theo đoạn | 1 ngoại lệ bản cuối | đã có | có (sổ lỗi 45) |
| H9 | Ảnh ghép không vẽ chú thích thời điểm như bản render → GPT đòi nhãn đã có; 8 dòng ngoại lệ (s029k, s163, s165, s167t, s232); s247 màn đen cuối bị gửi soi mọi lượt, 6 lần gỡ cờ tay | E002 | Công cụ | Công cụ | `contact_sheet.py` đưa caption vào dòng chữ khai báo, GPT không phân biệt được chữ trên hình và chữ nội bộ; sổ lỗi 49 chưa sửa | ~40 phút gộp | [máy] Ảnh ghép vẽ caption/thẻ đúng vị trí như Remotion, chữ nội bộ để khung riêng ghi "không hiện trên hình"; bỏ cảnh `black` neo `end` | chưa |
| H10 | GPT và Neon High chê ngược nhau ở cùng cảnh (s088s); GPT chấp nhận nhưng Neon chê và ngược lại | E002 | Hai brief khác nhau | Viết luật | Brief `qc-chapter.md`, lời nhắc GPT ảnh ghép, `review-brief.md` mỗi chỗ một cách nói về hình đứng thay | ~20 phút + ngoại lệ | [luật] Một file `docs/visual-policy.md` (1 trang) chèn nguyên văn vào cả lời nhắc GPT và brief Neon (chương, bản cuối) | chưa |
| H11 | Chú thích "Kennedy, Pressekonferenz 23. Juli 1962" rơi vào cảnh kỹ thuật viên, tắt đúng lúc Kennedy xuất hiện | E002 | Kế hoạch cảnh | `plan_lint` | Caption gắn theo mốc chữ, không kiểm nằm trong cảnh có người/vật đó | lỗi nhẹ bản cuối | [máy] `plan_lint` LỖI khi caption vắt qua ranh giới cảnh; danh mục cảnh cho biết cảnh nào có người được nêu | chưa |
| H12 | Cảnh dưới 1,5 s vẫn có ở bản cuối E002 (03:58, 05:01) | E002 | Kế hoạch cảnh | `plan_lint` | `short_ok` không giới hạn (3 cảnh); vết cắt trong phim gốc tạo cảnh chớp mà lint không thấy | lỗi nhẹ | [máy] `short_ok` ≤ 2/tập, kèm lý do; chạy lại lint sau `--fix-edges` (đã có thứ tự nhưng không chặn) | một phần |
| H13 | Viền đen 4:3 còn ở mép (E002 bản cuối); cắt nhầm mô phỏng SVS 16:9 (E001) | cả hai | Công cụ | `prep_assets` | Sổ lỗi 33, 35 còn mở | ~20 phút mỗi tập | [máy] `no_crop`, chỉ dò viền khi tỉ lệ nguồn 4:3, ngưỡng 60; `prep_assets` báo viền còn lại > 1% | chưa |
| H14 | Ảnh AI DSKY qua 6 lượt rồi bỏ (E001) | E001 | Tư liệu | B1 | Ảnh AI bám ảnh tham chiếu của đúng cảnh | ~30 phút | giữ luật sổ lỗi 16 | có |
| H15 | Cổng ảnh ghép kết thúc KHÔNG ĐẠT ở cả hai tập (E001 lượt 24 còn 6 cảnh, E002 lượt 20 còn 2 cảnh), qua nhờ ngoại lệ Opus: E001 106 dòng, E002 17 dòng `asset_override.md`; E002 gỡ cờ ảnh ghép thêm 8 lượt dù trần là 2 (`cap_bonus.sheet: 8`); 14 lượt ảnh ghép rải sinh từ sửa sau chấm chương | cả hai | Mọi bước hình | Kế hoạch cảnh | Trần không có hiệu lực; ngoại lệ không giới hạn; ảnh ghép sau mỗi lượt sửa chương không có quy định | gộp trong H1, H4 | [luật][máy] Trần ngoại lệ ảnh ghép tạm ≤ 5 dòng/tập (chốt sau nghiệm thu, mục quyết 10), quá thì GPT chấm lại cảnh đó, không ghi thêm; ảnh ghép có phạm vi (chỉ cảnh đổi) là bước bắt buộc trước mỗi lượt chấm chương lại, tính trần riêng; trần cứng cả tập cho gỡ cờ (mục 2.5) | chưa |

### 1.2 Lỗi về lời, giọng, âm thanh
| # | Lỗi | Tập | Phát sinh | Lẽ ra bắt | Gốc rễ | Tốn | Biện pháp v3 | v2 |
|---|---|---|---|---|---|---|---|---|
| G1 | Tên tiếng Anh đọc sai (Houston, Lovell, Slayton, Laitin, MIT, Genesis); 11 lượt giọng, TTS 2,5 lần | E001 | Từ điển | Thử tên trước giọng | Phiên âm chưa nghe thử; sửa theo cụm làm các đoạn lệch nhau | ~2 giờ làm + ~5,6 giờ chờ | Đã có: `voice.py` từ chối tạo giọng cả tập khi còn tên chưa đạt (`voice.py:198-205`). **Chỗ hở** là danh sách tên lạ do Opus chép tay vào `terms.txt` và được để rỗng; máy chỉ gợi ý vì tiếng Đức viết hoa mọi danh từ (`names.py:4-7`). v3: [máy] `facts.md` (viết tiếng Việt) thêm **khối thực thể** ghi tên đúng như trong kịch bản Đức (ví dụ "Neuseeland", "Kasachstan", "sowjetisch") kèm loại (người/nơi/tàu/tổ chức); Opus khai, Neon Med soát khi chấm facts; máy chỉ khớp trên khối này (không khớp chuỗi tiếng Việt với tiếng Đức). Tên trong khối mà vắng ở `terms.txt` là LỖI; `terms.txt` rỗng phải có người chấm `qc-lexicon` xác nhận | có (từ E003), hở ở danh sách tay |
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
| Q2 | Sửa `core/` giữa tập: d0025d8 (mở khóa giữa E002), 99dbc13, 9a52901 + 752dfde merge vào nhánh E002 lúc đang ảnh ghép (20:48, 20:55), f512c23 (gate_state) | E002 | Một `core/` dùng chung cho mọi tập; khóa code gắn với tập khác (E001) | ~1,9 giờ chờ; đổi bộ mẫu làm đổi mã băm, render lại phần bị ảnh hưởng | [luật][máy] `status.yaml` ghi `core_ver` = băm của **code và bộ mẫu** (`core/scripts`, `core/remotion`, `core/templates`, `config.yaml`, `policy.yaml`) khi mở tập; **dữ liệu dùng chung không tính** (`lexicon.yaml`, `lexicon-heard.yaml`, các sổ `docs/*-used.tsv`, `kho.md`, sổ minh họa): bản làm việc ở thư mục hub (`RZ_HUB`, như mục 2.6.5), mọi worktree đọc cùng một file, thử tên giữa tập không phải nâng phiên bản; về main qua commit giao kho (MrBeast giữ quyền commit/push, máy không tự push); hub sao lưu lên Drive mỗi lần giao kho để tập bỏ dở hay hỏng máy không mất; script so với `core/` hiện tại, khác thì dừng trừ khi `status.py upgrade-core <mã> --reason` (MrBeast duyệt, ghi log); sửa `core/` chỉ trên main, giữa hai tập ở tầng dựng | một phần (khóa code bản 4 mục 5.4) |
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
| B4 | **Bảng phủ theo câu**: máy tách câu và đánh dấu câu "khẳng định cụ thể" = câu có **tên riêng nơi/người/tàu thuộc khối thực thể của `facts.md` (tên Đức như trong kịch bản) và kể một sự việc xảy ra ở đó** (không phải mọi câu có ngày hay tên; tiêu chí thử trên kịch bản E002 trước khi chốt). Máy đánh dấu mọi câu có thực thể nơi/người/tàu; **GPT 6.2 sol phán câu đó có khẳng định một sự việc cụ thể không**, trong cùng lượt soi B4; Opus gắn mỗi câu với mã cảnh trong danh mục **hoặc với một minh họa** (loại `minh họa`, ghi cách a-d và dữ liệu, ví dụ `a: bản đồ Johnston→Christchurch`); GPT 6.2 sol xem khung của cảnh đó kèm câu, phán ĐÚNG / ĐỨNG THAY / SAI; dòng minh họa thì máy kiểm có cách làm, lý do và dữ liệu có nguồn trong `facts.md` | Opus + máy | **[CHẶN]** máy + GPT, cổng `coverage` | 30-40 phút | không có (Opus tự chấm theo đoạn) | Siết `coverage.py`: theo câu, chọn từ danh mục hoặc gán minh họa; câu khẳng định cụ thể mà chỉ ĐỨNG THAY hoặc "thiếu" = LỖI (sửa: gán minh họa, hoặc viết lại câu); đứng thay dự kiến > 20% thời lượng tư liệu = cảnh báo ở E003, thành LỖI khi MrBeast chốt sau khi thử trên E002 (E002 đang 38% theo số cảnh; phần vượt phải đi đâu đó trong 25% không phải tư liệu, có thể không đủ chỗ); tư liệu thật dự kiến < 75% cả tập hoặc dưới sàn 6 phút đầu = LỖI; chưa có câu nào trước 2:00 gán sa bàn = LỖI. Sửa xong chạy lại B3-B4, **tối đa 2 vòng**; vẫn LỖI thì hạ nhóm độ dài hoặc trả đề về MrBeast |
| B5 | Cổng kịch bản | — | Neon High (đòi `coverage` ĐẠT đúng bản) | 15-25 phút | 2 lượt | Giữ |
| B6 | Thử tên: Opus ghi `terms.txt`, máy đối chiếu với thực thể trong `facts.md` và gợi ý của `names.py`; câu thử là **chính câu trong kịch bản** | Opus + máy | Neon High nghe mù | 15 phút | làm tay, sau giọng | **[CHẶN]** đã có: `voice.py` từ chối khi còn tên chưa đạt; mới: thiếu tên có trong facts là LỖI (G1, G2, G3) |
| B7 | Giọng cả tập; máy so chữ, **máy dò tiếng thở/âm rác** | máy | Neon High cổng giọng | 20 phút | ~10 phút (có cache) | Thêm G4 |
| C1 | Kế hoạch cảnh từ danh mục; cảnh minh họa (`kind: illus`, `illus_method`, `illus_reason`, `look`), dữ liệu từ dòng B4 | **Opus** | **[CHẶN]** `plan_lint` mở rộng: tư liệu thật ≥ 75% cả tập, ≥ 75% đoạn 0-6 phút, ≥ 70% mỗi đoạn 6 phút sau; ≥ 1 cảnh sa bàn/3D/bản đồ có chiều sâu (6-15 s) bắt đầu trước 2:00; một khối minh họa liền ≤ 30 s; minh họa trùng thông số với tập cũ (mục 2.6.5); đoạn cắt nằm trọn trong một cảnh đã mô tả; đứng thay ≤ 20%; lặp đoạn mọi cặp cảnh (kể cả cùng nguồn); caption nằm trong cảnh; `short_ok` ≤ 2; cảnh có thẻ `beat` (nổ, phóng) bắt đầu không sớm hơn từ neo; SFX ≥ 1/phút (cảnh báo) | 40-50 phút | 37 phút + 72 lượt lint | H1, H2, H4, H7, H11, H12, G7 |
| C2 | Máy: cắt clip, hai đầu clip, viền | máy | máy (`prep_assets` báo viền còn lại) | 15 phút | ~10 phút | Sửa 33, 35 |
| C3 | Ảnh ghép **vẽ đúng như bản render** (caption, thẻ, vùng cắt, khung minh họa đã render); chữ nội bộ ở khung riêng; bỏ cảnh `black` cuối | máy | GPT 6.2 sol theo `visual-policy.md`; cảnh minh họa soi thêm: đúng vật (dáng tên lửa/vệ tinh đúng loại), đúng địa lý và tỉ lệ, số liệu khớp `facts.md`, không trông như ảnh/phim thật | 20-30 phút | 62 phút (6 lượt) | H9, H10, sửa 48, 49; minh họa không tự chấm |
| C4 | Pha 2 sửa gộp, tối đa 2 lượt ảnh ghép; cảnh trượt 2 lượt chỉ được bỏ/kéo cảnh kề/đồ họa tự làm | Neon Med; Opus khi cần | lại C3 có phạm vi | 20 phút | gộp ở C3 | H3 |
| C5 | Trộn âm, render chương (gồm logo R góc phải trên, 85%, bước cố định theo Sếp; logo vẽ trong cảnh bằng `LogoBug`, ngoài chữ ký cổng) | máy | `audio-master` | 20 phút (nền) | ~15 phút | Giữ; thêm logo |
| C6 | Chấm chương: lượt 1 song song ≤ 3; lượt sau có phạm vi, trước mỗi lượt sau có **ảnh ghép có phạm vi** cho cảnh vừa đổi; **chương qua bằng lượt có phạm vi phải có thêm một lượt xác nhận toàn chương** (E002 ch03/ch04 qua chấm có phạm vi 84 điểm, bản cuối lại thấy 2 lỗi nặng; Honolulu từng bị ghi "nhẹ" ở ch03 lượt 1); người chấm nhận `lexicon_ok.md` và `visual-policy.md` | — | Neon High | 1,5-2,5 giờ (giả định 2-4/8 chương qua lượt 1; lịch sử 0/18; sàn xác nhận 85 nên có thể thêm 1 lượt sửa cho chương 80-84 điểm như ch03/ch04 E002) | 2 giờ 23 | Siết luật ĐẠT bản 5. **Lượt xác nhận toàn chương** (chỉ cho chương đã qua bằng lượt có phạm vi) **giữ luật hiện hành: 0 lỗi nặng và ≥ 85** (`config.yaml:64-65`; MrBeast chốt 2026-12-06, không hạ). Mục đích là bắt lỗi nặng bị bỏ lọt (ch03/ch04 E002 84 điểm vẫn qua); **không tính vào trần chương** (là lượt xác nhận). Xác nhận trượt **chỉ vì điểm** (0 lỗi nặng, 80-84): áp mục mới `chuong-xac-nhan-diem` của `policy.yaml` (sửa gộp lỗi nhẹ một lần, xác nhận lại một lần; vẫn dưới 85 thì hỏi MrBeast). E002 có 3/8 chương ĐẠT dưới 85 (ch03 84, ch04 84, ch06 80) nên mục này sẽ dùng thường xuyên, nhưng nếu nó ra lỗi nặng thì lượt sửa sau tính trần như thường. Ước thêm ~5-8 phút/chương máy chấm, chạy song song |
| C7 | Bản cuối 3 đoạn; **sửa sau bản cuối**: chỉ 1 lần, chỉ cảnh lẻ, GPT soi cảnh đổi + chấm chương đó toàn chương; trượt thì máy trả về in_sha ĐẠT gần nhất. Ngoại lệ bản cuối chỉ MrBeast ghi (`--by mrbeast`), chỉ khi lỗi còn lại không làm người xem hiểu sai sự việc, và tính vào trần gỡ cờ cả tập | máy | Neon High | 30-40 phút | 30 phút + 10 phút thử sửa | F1, F2, Q10 |
| C8 | So kênh mẫu (E003, rồi mỗi 5 tập) | — | Neon High | 10 phút | 10 phút | Giữ |
| C9 | Thumbnail sớm (song song C1-C6); **metadata chốt sau timeline**; cổng vidIQ chỉ xét bản chính | **Opus** | GPT, Carbon, vidIQ ≥ 80, Neon Med gói | 30 phút (song song) | 24 phút + 1 lượt trượt | F4, F5 |
| C10 | Opus chốt, Điều 9; giao kho; xóa media sau 12 giờ | **Opus**; máy | Neon Med gói | 20 phút | 16 phút | Giữ |

### 2.3 Cổng chặn sớm (tóm)
1. **A2**: đề thiếu hình ở > 2 cảnh then chốt không được trình nếu không có cách kể thay.
2. **B1b**: chưa có danh mục cảnh thì không viết được bảng phủ và kế hoạch cảnh (máy kiểm mã cảnh tồn tại).
3. **B4**: câu khẳng định cụ thể không có hình "đúng" hoặc minh họa = LỖI; đứng thay dự kiến > 20% = cảnh báo (thành LỖI khi MrBeast chốt sau thử trên E002). Cổng kịch bản đòi B4 ĐẠT (bản 5 đã nối, v3 siết luật).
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
| **mới** `chuong-xac-nhan-diem` | Lượt xác nhận toàn chương 0 lỗi nặng nhưng 80-84 điểm: sửa gộp lỗi nhẹ một lần, xác nhận lại một lần; vẫn dưới 85 thì hỏi MrBeast |
| **mới** `ban-cuoi-sua-1-lan` | Bản cuối có lỗi nặng ở cảnh lẻ: sửa 1 lần có phạm vi; trượt thì trả về in_sha ĐẠT gần nhất, hỏi MrBeast |
| **mới** `doi-luat-giua-tap` | Khi Sếp/MrBeast ghi "áp ngay": chấm lại cổng bị ảnh hưởng, cộng 1 lượt cho cổng đó, không tính vào trần |

### 2.6 Sàn tư liệu 75% và minh họa dựng bằng code (Sếp bổ sung 2026-12-06)

#### 2.6.1 Mọi chỗ đang ghi 80% (đổi thành 75%; chưa sửa main)
| File | Dòng | Hiện ghi | Đổi thành | Ai duyệt |
|---|---|---|---|---|
| `docs/channel-dna.md` (hiến pháp) | 25 (Điều 3 mục 3), 97 (Điều 9 câu 3) | "ít nhất khoảng 80%" | "ít nhất khoảng 75%; phần còn lại là minh họa dựng bằng code, ảnh tư liệu, ảnh AI (chỉ khi không có cách khác)"; Điều 9: "từ khoảng 75%; có sa bàn trước 2:00" | 75% và sa bàn: Sếp đã quyết, MrBeast ghi (luật cứng 10), ghi `docs/decisions.md`. Ghi thêm 6 phút đầu ≥ 75% |
| `AGENTS.md` | 68 (luật cứng 1), 52 (ảnh AI "tối đa khoảng 20% không phải video") | 80% / 20% | 75% / 25%; thêm "≥ 1 sa bàn trước 2:00", "6 phút đầu ≥ 75%", "đoạn 6 phút sau ≥ 70%" (Sếp/MrBeast chốt 2026-12-06) và "minh họa (4 cách) là lựa chọn đầu cho phần không phải tư liệu; ảnh AI trông như thật là cách cuối" | MrBeast |
| `docs/decisions.md` | 61 (ảnh AI trong "khoảng 20%") | 20% | 25%; thêm dòng quyết định 2026-12-06 | MrBeast |
| `core/scripts/plan_lint.py` | 46-49 (cả tập: lỗi < 0.78, cảnh báo "sát 80%"), 61-64 (đoạn 6 phút) | 0.78 / 80% | đưa ngưỡng ra `config.yaml` (`video.min_total: 0.75`, `video.min_first6: 0.75`, `video.min_window: 0.70`, đã chốt); cảnh `illus` tính vào phần không phải tư liệu; cảnh báo khi sát ngưỡng +2 điểm | máy |
| `core/templates/episode/status.yaml` | 14 | "từ khoảng 80%" | 75% | máy |
| `core/templates/episode/images.yaml` | 1 | "tối đa khoảng 20%" | 25% | máy |
| `core/templates/briefs/footage-scout.md` | 5 | "đủ khoảng 80% video" | 75% | máy |
| `docs/craft-playbook.md` | 139, 224, 262, 304 | 80% / 20% | 75% / 25%; dòng 262 thêm sa bàn trước 2:00, 6 phút đầu ≥ 75%, đoạn sau ≥ 70%; B.3 sa bàn mở rộng thành mục minh họa 4 cách | MrBeast |
| `docs/pipeline.md` | 14, 76, 102 | "khoảng 80% video" | 75% | MrBeast |
| `docs/topic-compass.md` | 72 | "đủ cho khoảng 80%" | 75% | MrBeast |
| `docs/title-thumbnail-rules.md` | 60, 95 | "trên 80% / từ 80% tư liệu thật" | 75% (dòng 60 là lời mô tả lợi thế, dòng 95 là điều kiện của lời hứa "Echte Aufnahmen") | MrBeast (luật cứng 10) |
| `.agents/skills/tu-lieu/SKILL.md` | 11, 21 | 80% | 75% | máy |
| `.agents/skills/quet-song/SKILL.md` | 19 | 80% | 75% | máy |
| `docs/error-log.md` | 45 ("lỗi dưới 78%") | 78% | ghi chú: ngưỡng chuyển ra `config.yaml` | máy |
| Không thấy số 80% (đã grep): `core/policy.yaml`, `coverage.py`, `gpt_review.py`, các brief `qc-chapter*`, `qc-final.md`, `qc-checklist.md`, `review-brief.md` | — | — | `coverage.py` thêm kiểm 75% và sàn 6 phút đầu dự kiến và sa bàn trước 2:00 (B4); brief `qc-final.md` thêm "tư liệu thật ≥ 75%, 6 phút đầu ≥ 75%, sa bàn trước 2:00" để người chấm biết sàn mới | máy |

Lưu ý: `plan_lint` hiện tính "video" là mọi cảnh `clip`, kể cả clip đứng thay. Sàn 75% vẫn tính như vậy; trần đứng thay 20% (mục 2.2) chặn riêng việc dùng clip khác vật để "đủ số".

#### 2.6.2 Khi nào dùng minh họa
- Thứ tự ưu tiên cho một câu: (1) tư liệu đúng; (2) **minh họa** khi câu khẳng định nơi/người/sự việc cụ thể mà không có tư liệu đúng, hoặc khi câu giải thích cơ chế, khoảng cách, quỹ đạo, số liệu; (3) tư liệu đứng thay chỉ dưới câu không khẳng định cụ thể; (4) ảnh AI trông như thật chỉ khi ba cách trên không được (luật cũ, nằm trong phần 25%).
- Gán ở **B4**, trước cổng kịch bản: mỗi câu dùng minh họa ghi cách làm (a-d, mục 2.6.3) và dữ liệu có nguồn. Ví dụ E002: "300 đèn đường Honolulu tắt" → bản đồ động Hawaii/Johnston, vòng EMP, số 300; "Christchurch 9 giờ tối" → bản đồ Thái Bình Dương có New Zealand và đường sức từ nối Johnston với Christchurch; Kazakhstan K-3 → bản đồ Liên Xô với tuyến cáp 570 km và 1.000 km.
- **Bắt buộc (Sếp chốt): trước mốc 2:00 có ít nhất 1 cảnh minh hoạ dạng sa bàn hoặc tương đương có chiều sâu** (mô hình 3D, bản đồ động có chiều sâu/nghiêng máy, sa bàn ghép asset). Dài 6-15 giây, dùng để đặt người xem vào bối cảnh (ở đâu, cái gì bay đi đâu, vì sao nguy hiểm). Khuyên đặt ở 0:20-1:45, sau cảnh mở bằng tư liệu thật. Cảnh này phải gắn với một câu trong lời, không là đoạn chèn trang trí.
- **Sàn 6 phút đầu** (Sếp chốt lại 2026-12-06): **≥ 75%** tư liệu thật, bằng sàn cả tập. Sa bàn bắt buộc 6-15 s chỉ chiếm 2-4% của 360 s, nên còn ~75 s cho minh họa/ảnh khác trong 6 phút đầu. Lưu ý (không đổi quyết định): E001 bị chê ở mức 66% của 6 phút đầu; sàn 75% vẫn chặn mức đó, và vs-reference theo dõi giữ chân ở E003-E005. Cả tập ≥ 75% [Sếp quyết]; mỗi đoạn 6 phút sau ≥ 70% [đã chốt] (máy hiện chặn dưới 78% theo luật 80%); một khối minh họa liền ≤ 30 s [đã chốt].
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
- Chữ trong minh họa ngắn, tiếng Đức, không chép lời đọc; `plan_lint` kiểm trùng lời như thẻ. Đã chốt (MrBeast 2026-12-06, sửa `card-rules.md`): chữ trong minh họa không tính vào ngân sách thẻ, tối đa 4 nhãn và 8 chữ mỗi khối.

#### 2.6.4 Khi nào bật ô nhãn nội dung tổng hợp lúc đăng
Theo trợ giúp YouTube "Disclosing use of GenAI content" (support.google.com/youtube/answer/14328491; **đã mở trang gốc ngày 2026-12-06** sau QC vòng 3; trang không ghi ngày cập nhật; ô khai nằm ở YouTube Studio, mục Attributes, "AI use" Có/Không; luật có thể đổi, **người đăng mở trang này kiểm lại mỗi lần đăng**, skill `dang-tai` ghi bước này). Trang ghi thêm hai điểm: phải khai cả **nhạc AI là trọng tâm video** (kênh dùng YouTube Audio Library nên không dính); và YouTube **có thể tự gắn nhãn** khi hệ thống phát hiện nội dung AI hoặc có siêu dữ liệu C2PA, chủ kênh thường sửa được bằng cách chọn Không. Trang có ví dụ "hoạt hình tên lửa làm bằng AI trong video hoạt hình hoàn toàn" là không phải khai, nhưng **không có ví dụ cho minh họa chèn trong phim tư liệu**; bảng dưới là suy luận theo luật "trông như thật" của trang: phải khai khi nội dung **trông như thật** và (1) cho người thật nói/làm điều họ không làm, (2) sửa phim/ảnh của sự kiện hoặc nơi có thật, hoặc (3) tạo cảnh trông như thật chưa từng xảy ra. Không phải khai với nội dung rõ là không thật, hoạt hình, hiệu ứng, hoặc AI chỉ hỗ trợ sản xuất; YouTube có thể tự gắn nhãn nếu nội dung dễ gây hiểu nhầm.
| Trường hợp trong tập | Bật ô khi đăng? |
|---|---|
| Minh họa cách a hoặc d rõ là đồ họa/mô hình (GPT phán `looks_photo: false`) | Không. Nếu 3D dùng vân ảnh thật (Blue Marble) mà GPT phán trông như thật về nơi có thật: xét như hàng cuối |
| Cách b ảnh thật tách nền đặt trên sa bàn/nền đồ họa, không đổi hành động của người | Không (không trông như cảnh thật) |
| Cách c asset 9router kiểu đất sét/mô hình, GPT phán không giống ảnh | Không; vẫn ghi dòng minh bạch trong mô tả (luật kênh) |
| Bất kỳ cảnh **minh họa hoặc ảnh AI** nào GPT phán `looks_photo: true` về người, nơi hay sự kiện có thật (cờ này chỉ xét ở cảnh `illus`, `ai`, `sabaan`; tư liệu thật luôn trông như thật nên không xét) (ảnh AI trông như thật, ảnh thật bị ghép thành cảnh như thật) | **Có** (luật hiện có: "ảnh AI trông như thật về người hoặc sự kiện có thật thì bật nhãn") |
| Giọng đọc tổng hợp (Konrad, không phải giọng người thật) | Không: trang không nêu giọng đọc tổng hợp không bắt chước người thật là điều kiện phải khai (suy luận; trang có nói nhãn có thể hiện ở mô tả cho âm thanh AI không phải nhạc, và YouTube có thể tự gắn); vẫn ghi trong mô tả theo luật kênh |
- Máy: `plan_lint`/`meta_check` ghi vào gói đăng một dòng `ai_disclosure: bật/không` kèm lý do, lấy từ `images.yaml` và kết quả GPT; skill `dang-tai` đọc dòng này.

#### 2.6.5 Thư viện dùng lại và chặn trùng giữa các tập
- **Chỉ làm phần thật sự tiết kiệm giờ** (Sếp chốt): thư viện là **khối dựng** chứ không phải cảnh mẫu thành phẩm: dữ liệu đường bờ và phép chiếu bản đồ, quả địa cầu, bộ khung máy quay 3D, bộ dáng xe (Thor, Delta, Atlas, Saturn, vệ tinh tiêu biểu), bộ màu theo bộ áo. Mỗi tập tự dựng bố cục, góc máy, chuyển động, ánh sáng riêng. Ước dựng khối: ~1-1,5 ngày công một lần (bản đồ + địa cầu ~6 giờ, 3D sa bàn và 4-6 dáng xe ~1 ngày); tiết kiệm ước 1-2 giờ mỗi tập so với dựng từ đầu. Không làm "cảnh mẫu" dùng y nguyên.
- **Phải đẹp**: mỗi khối dựng ra một cảnh thử, Neon High xem và GPT soi trước khi dùng thật; MrBeast duyệt mẫu nhìn (không phải Sếp).
- **Cấm cảnh minh họa giống nhau giữa các tập**; máy kiểm ba lớp:
  0. **Sổ dùng chung ngoài nhánh**: sổ minh họa nằm ở **thư mục hub** (`RZ_HUB/raumfahrt-shared/illus-used.tsv`, cơ chế `RZ_HUB` đã có từ a2ea8f1), không trong nhánh tập, nên mọi worktree đọc cùng một file mà không cần commit hay push. Mỗi dòng có cột mã tập, mã cảnh, trạng thái (`dang-dung` / `bi-loai` / `trong-kho`); `render.py` ghi khi render, `prune.py` đổi thành `bi-loai` khi cảnh bị bỏ (để bản làm lại của chính tập không bị chặn), `deliver.py` đổi thành `trong-kho`. Ghi có khóa file (hai phiên cùng lúc). Khi giao kho, một bản chép sang `docs/illus-used.tsv` đi theo commit giao kho bình thường của tập (MrBeast vẫn giữ quyền commit/push; máy không tự push). Từ điển phát âm và các sổ dùng chung khác (V1) theo cùng cách: bản làm việc ở hub, đồng bộ về main ở commit giao kho.
  1. **Thông số** (lúc `plan_lint`, trước render): `look` **không do người dựng tự viết**; máy băm từ props thật của component theo từ vựng đóng: `block` (khối dựng), `cam` (một trong ~8 kiểu đường máy), `motion` (~6 kiểu), `palette` (biến thể bộ áo), `layout` (~6 bố cục), cộng dữ liệu (tọa độ, xe). Dữ liệu (vùng, tuyến, xe) tính là trục thứ 5. Cùng `block` mà trùng ≥ 4/5 trục với một cảnh `dang-dung`/`trong-kho` trong **20 tập gần nhất** là LỖI (cửa sổ để khối bản đồ không cạn tổ hợp). Props ngoài từ vựng đóng thì `plan_lint` báo lỗi (buộc khai đúng).
  2. **Hình** (sau render cảnh, trước ảnh ghép): dHash **không** dùng một mình vì bỏ khung gần phẳng (nền tối) và đòi cùng độ lệch thời gian. Thay bằng: ảnh thu nhỏ màu 32×18 của 1 khung/giây, **lưu dạng chữ (hex) trong sổ ở hub và Drive** (~0,5 MB/tập) để còn so được khi media tập cũ đã xóa sau 12 giờ; bản chép vào git (`docs/illus-used.tsv`) chỉ giữ thông số, không giữ dãy màu (luật cứng 9); so **theo tập hợp** (mỗi khung mới tìm khung gần nhất trong cảnh cũ, không cần cùng độ lệch), khoảng cách màu trung bình; tỉ lệ khung "gần" vượt ngưỡng là LỖI. Ngưỡng **chưa có**: đo ở đợt 0B trên bộ thử (cùng thông số render hai lần phải bị chặn; cùng khối khác `cam` và `layout` phải qua; hai bản đồ nền tối khác vùng phải qua) rồi MrBeast chốt.
  3. **Mắt** (một lượt GPT 6.2 sol mỗi tập): ảnh ghép các cảnh `illus` của tập (lưu lên Drive cùng gói kho và bản ở hub, nằm trong danh sách không xóa ở mục 6) đặt cạnh ảnh ghép `illus` của 5 tập gần nhất; GPT chỉ ra cặp "người xem sẽ thấy là cùng một đoạn". Cặp bị chỉ ra phải đổi ≥ 2 trục.
  - Trong cùng tập, cảnh `illus` cũng qua kiểm lặp như clip (H7).

#### 2.6.6 Ai làm, ai chấm
- **Ai viết code minh họa mỗi tập** (việc mới, chưa có trong phân vai AGENTS.md): **Opus**, trong khâu "kế hoạch cảnh"; khối dựng dùng chung do worker code làm ở đợt 0 (MrBeast chốt 2026-12-06). Không đổi model nào; ghi vào AGENTS.md mục phân vai.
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
  | `core/scripts/timeline.py:302-312`, `core/remotion/src/components/Sources.tsx`, `core/config.yaml:21` (`sources_dur: 6.0`) | Màn hình **QUELLEN** 6 s cuối tập in "Bild- und Tonmaterial: …", "Musik: YouTube Audio Library" | Bỏ màn hình nguồn **từ E003** (mục quyết 9). E002 sửa trong lượt dựng lại có logo (worker logo). E001 không dựng lại; màn hình QUELLEN của E001 nằm ở 1044,83-1050,83 s (giữa lời cuối và vùng màn hình kết 18 s), cắt được bằng ffmpeg (mục 7, kiểm 2026-12-06), chưa sửa bản trong kho; `sources_dur: 0`; phần này dồn vào mô tả video (đã có mục Quellen, Bild- und Tonmaterial theo `craft-playbook.md` C.1) |
  | `docs/qc-checklist.md:52`, `core/templates/briefs/qc-final.md:5` | Chấm "Màn hình nguồn có" (5 điểm) | Đổi thành "không có chữ nguồn/credit/giấy phép trên hình"; mục 62 (Quellen trong mô tả) giữ |
  | Sổ lỗi 36 thứ hai (QUELLEN in hai lần) | lỗi của màn hình nguồn (sổ lỗi 44 về dòng tên người nói dưới tiếng gốc thì giữ, vì 2.7 giữ dòng đó) | đóng theo luật mới khi bỏ màn hình |
  | `docs/craft-playbook.md:124`, `:135`, `:263`, `:578` (màn hình ghi nguồn) và `docs/pipeline.md:103` (logo, watermark) | còn nhắc màn hình nguồn | sửa cùng đợt |
  | `docs/review-brief.md:59`, skill `tu-lieu` dòng 12, `core/scripts/footage.py:113`, `core/remotion/src/types.ts:51`, `:74`, `Episode.tsx:101-106`, `core/scripts/render.py:68`, `docs/craft-playbook.md:248` (mẫu "Foto: …") | còn đòi/vẽ màn hình nguồn hoặc mẫu chú thích kiểu credit | sửa cùng đợt; `qc-checklist.md:52` chia lại 5 điểm cho "15-20 giây cuối trống, không chữ nguồn trên hình" |
  | Giấy phép CC BY | ghi công "phù hợp phương tiện"; kênh đang ghi ở mô tả | Giữ: ghi công ở mô tả; **bảng giấy phép đóng** trong `config.yaml` (PD-USGov, PD-NASA, NARA Unrestricted, CC0, CC BY 2.0/3.0/4.0); `footage.py add` từ chối giấy phép ngoài bảng tới khi Opus đọc điều khoản, ghi link và kết luận "không đòi credit trên hình"; nguồn có điều khoản đòi credit trên hình thì không dùng |
- **Được giữ** (không phải chữ nguồn): chú thích thời điểm/nơi chốn ("Kennedy, Pressekonferenz 23. Juli 1962"), tên người nói dưới tiếng gốc (`OTonSub` ô `who`), nhãn trong minh họa. Đã chốt: bỏ tiền tố "Foto:" khỏi chú thích thời điểm từ E003 (sổ lỗi 13).
- **Máy kiểm** (`plan_lint`, lỗi chặn): quét mọi chữ ta đặt lên hình (thẻ, caption, `who`, nhãn minh họa, chữ trong sa bàn, màn hình kết) theo **mẫu credit**, không theo tên tổ chức đứng riêng (để "NASA-Pressekonferenz, 1968" hay "Startkommentator, NASA Public Affairs" vẫn hợp lệ): tiền tố `Foto:`, `Bild:`, `Quelle(n):`, `Video:`, `Archiv:`, `Credit`, `Courtesy`, `Mit freundlicher Genehmigung`, `©`, `(c)`; chuỗi giấy phép (`CC BY`, `CC0`, `Public Domain`, `gemeinfrei`, `Lizenz`); tên kho/công cụ (`Wikimedia`, `archive.org`, `9router`, tên model ảnh); và dòng chỉ gồm tên tổ chức (`NASA`, `NARA`, `U.S. Air Force`, `Bundesarchiv`…, danh sách mở rộng trong `config.yaml`). Thêm mẫu **"tiền tố bất kỳ + tên tổ chức hoặc mã ảnh"** (bắt "Simulation: NASA SVS, 2013", "Rekonstruktion: NASA SVS, 2013", "Foto: AS08-16-2593…"). `Foto:` là LỖI từ E003 (mục quyết 9 đã chốt), kể cả kèm ngày. Trước khi bật, chạy thử trên toàn bộ chữ của E001, E002, đếm báo giả và báo sót. GPT 6.2 sol khi soi ảnh ghép thêm mục "chữ credit/nguồn do người dựng thêm" (chữ có sẵn trong phim gốc như thẻ tiêu đề thì xét theo luật rác tư liệu). Neon High ở bản cuối kiểm lại.

### 2.8 Logo chữ R trên video (Sếp chốt 2026-12-06)
- **[Sếp quyết]** Logo chữ R **bản 3 màu**, **góc phải trên**, độ đậm **85%**, **mọi tập từ E002**, **không ident**, thumbnail không logo. Bước cố định của khâu dựng (C5); v3 không đề xuất bỏ hay đổi. Worker khác đang đưa vào `core/remotion` trên main; khi gộp mà xung đột thì giữ phần logo.
- **Lệch cần biết**: phương án của worker logo (nhánh `raumzeugen-logo-design`, commit 3771ba6, `research/brand/logo-r/on-video.md`) ghi trắng một màu, độ đậm 0,72, có ident, không đụng E002. Bốn điểm này **ngược quyết định của Sếp**; khi áp phải theo Sếp (3 màu, 85%, không ident, từ E002). MrBeast kiểm khi duyệt nhánh logo.
- **Thông số đã chốt** (MrBeast 2026-12-06, mục quyết 11), lấy từ phương án worker logo những gì không trái Sếp: cỡ 88 px ở 1080p, lề phải 52 px, lề trên 44 px; 3 màu, 85%, không ident; hiện **sau hook**, từ lúc vào tên chương 1; ẩn khi tên chương, lời trích toàn màn, cảnh tư liệu có chữ ở góc phải trên (theo danh mục cảnh), và **vùng màn hình kết**; **có** hiện trên sa bàn/minh họa. **Cách gắn (khớp worker logo E002, thay đổi chưa commit ở worktree `pollock`)**: thành phần Remotion `LogoBug` vẽ logo trong lúc render cảnh, thông số ở bộ áo (`skins.ts` ô `logo`), lúc hiện/ẩn do `core/scripts/logo.py` tính vào `episode.json` (`logo: {start, end, hide}`), cờ `brand.logo` trong `config.yaml`, E001 luôn tắt. Băm cache cảnh có logo (cảnh trong vùng logo render lại khi logo đổi), nhưng **chữ ký cổng chương** (`code_sha(neutral=True)`, bỏ mọi dòng mang dấu `[logo]`) **không đổi**, nên thêm/sửa logo không làm mất ĐẠT của cổng chương (sổ lỗi 54 của worker đó). Chương được chấm và 3 đoạn 480p đều thấy logo vì logo nằm trong cảnh. Không mã hóa lại bản cuối. Đợt 0A **không** tự làm logo; chỉ giữ dấu `[logo]` khi gộp và thêm kiểm chồng vùng (thẻ, caption, nhãn minh họa) đọc vùng logo từ bộ áo.
- **Logo là ô của bộ áo** (`skins.ts`, `docs/bo-ao.md`): kênh 2-3 có logo riêng; bộ áo khác mà hiện logo R là LỖI.
- **Chỗ phải đổi**: `docs/bo-ao.md`, `core/remotion/src/skins.ts`, `Episode.tsx`, `contact_sheet.py` (vẽ logo như bản render), `plan_lint.py` (thẻ, caption, nhãn minh họa không chồng vùng logo; cảnh tư liệu có chữ ở góc phải trên theo danh mục cảnh B1b thì cảnh báo, tự ẩn logo), `gpt_review.py:196` và `review-brief.md:22`, `:27`, `:65`, `pipeline.md:56` (đổi "logo, watermark" thành "logo của bên khác"; logo R của kênh hợp lệ), `qc-checklist.md`, `AGENTS.md`, `docs/decisions.md`. Máy quét chữ credit (2.7) không tính logo.
- **E002 (và E001)**: thêm logo vào bộ mẫu làm đổi mã băm mọi cảnh (`render.py:32-35`, `:74` băm toàn bộ `core/remotion/src`), nên muốn E002 có logo thì phải render lại toàn bộ cảnh, ngược luật "không render lại cả tập", và mất hiệu lực các cổng chương, ngoại lệ bản cuối. **Đã chốt** (mục quyết 11): E002 dựng lại một lượt gộp (logo + bỏ QUELLEN + sửa chú thích kiểu credit), do **worker logo E002** làm, không thuộc đợt 0A; MrBeast ghi ngoại lệ luật render; chấm lại ảnh ghép có phạm vi cho cảnh đổi + bản cuối 3 đoạn. Thực tế băm cache sẽ đổi ở **cả 213 cảnh** (0A sửa `core/remotion/src` cho `kind: illus`, cộng logo), nên E002 render lại toàn bộ cảnh; chữ ký cổng chương vẫn giữ nếu bộ mẫu chỉ thêm phần không vẽ cảnh cũ (cần kiểm khi gộp). Bản cuối E002 chấm lại sẽ còn 2 lỗi nặng cũ (Honolulu, New Zealand): MrBeast giữ ngoại lệ cho 2 lỗi đó, chỉ xét lỗi mới. E002 không có danh mục cảnh: dò chữ góc phải trên bằng ảnh ghép. Thứ tự gộp: 0A lên main trước, worker logo gộp sau (giữ `[logo]`). Media E002 hoãn xóa tới 2026-12-12T12:00.
- **Nghiệm thu**: ảnh ghép vẽ logo đúng góc, đúng 85%; `plan_lint` bắt một thẻ cố ý đặt vào góc phải trên; bộ áo thử không có logo thì không hiện.

### 2.9 Nhịp hình mở đầu: hình đẹp nhất trong 5 giây đầu, cắt trong giây 3-5, cấm cảnh dưới 3 giây (Sếp chốt 2026-12-06, từ E003)
**Quyết định của Sếp** (MrBeast sửa lại lệnh đầu, đã hiểu sai thành nhịp cả tập): (1) 5 giây đầu đặt hình đẹp nhất tập; (2) **trong khoảng giây 3,0-5,0 của video có đúng 1 điểm cắt**: cảnh mở đầu (hình đẹp nhất) dài 3-5 s rồi cắt sang cảnh kế. Đây là luật cho phần mở đầu, **không** phải nhịp cả tập; nhịp phần còn lại giữ theo sổ tay hiện hành (B.1: clip 3-10 s, máy cảnh báo trên 12 s); (3) **không có cảnh dưới 3 s trên toàn tập**, bỏ ngoại lệ `short_ok`, kể cả sau `prep_assets --fix-edges`.

**Số đo hiện tại** (từ `build/episode.json`, bỏ màn đen cuối):
| | Cảnh | Trung bình | Dưới 3 s | Cảnh đầu |
|---|---|---|---|---|
| E001 | 154 | 6,8 s | 0 | 1 clip 6,0 s (không cắt trong 3-5 s) |
| E002 | 212 | 4,8 s | 55 | 1 clip 7,4 s (không cắt trong 3-5 s) |
Cả hai tập đều trái hai luật mở đầu; E002 trái luật 3 s ở 55 cảnh.

**Cách áp (ngưỡng vào `config.yaml` `v3`; sửa theo Fable vòng 4b, MrBeast chọn V33 (b))**
| Luật | Máy kiểm (LỖI chặn) | Ghi chú |
|---|---|---|
| Cắt trong giây 3-5 | `plan_lint`: cảnh đầu tập kết thúc trong [3,0; 5,0] s. Mốc cắt neo theo lời, lời bắt đầu sau `lead_in` 0,8 s, nên điểm cắt rơi vào giây 2,2-4,2 của lời đầu. Cảnh 1 và cảnh 2 phải **khác cú máy**: khác nguồn, hoặc cùng nguồn nhưng không nối tiếp (hở ≥ 2,5 s trong nguồn); khi có danh mục cảnh (0.1) thì phải khác mã cảnh danh mục (E002: s001 và s002 cùng F02 nối tiếp, người xem không thấy chuyển cảnh) | `fadeIn` đầu tập không dời điểm cắt |
| Không cảnh dưới 3 s | `plan_lint`: mọi cảnh trước màn hình kết < 3,0 s là LỖI; bỏ `short_ok` (luật cũ "`short_ok` ≤ 2" bỏ). `--fix-edges` chỉ dời điểm vào, không đổi độ dài cảnh (`prep_assets.py:165-168`), và `prep_assets` chỉ chạy khi `plan_lint` ĐẠT đúng bản hiện tại, nên luật giữ nguyên sau `--fix-edges`; nguồn không đủ dài thì `prep_assets` báo lỗi | Ngoại lệ duy nhất: màn đen cuối tập. Cảnh chớp do vết cắt nằm sẵn trong phim gốc chỉ chặn được khi đoạn cắt nằm trọn trong một cảnh danh mục (việc 0.1) |
| Hình đẹp nhất ở 0-5 s | (1) Ở **B3** Opus lập `hook.yaml`: 8-12 ứng viên (cảnh danh mục có điểm `dep` cao, ảnh tĩnh, hoặc khung minh họa), mỗi ứng viên `{id, src, in, dur}`. (2) `gpt_review.py hook`: GPT 6.2 sol xếp hạng **trên một trang** (1 bản ghi) theo tiêu chí ghi sẵn: nét, bố cục mạnh, sức gợi đúng chuyện, không chữ phim gốc, không cảnh tử nạn (luật cứng 5) → `qa/hook_rank.json` (chỉ GPT ghi). (3) **B4** (`coverage.py`): đoạn lời đầu phải gán một ứng viên trong 3 hạng đầu. (4) **C1** (`plan_lint`): cảnh 1 và cảnh 2 đều thuộc 3 hạng đầu (cùng nguồn, mốc trong khoảng ứng viên). Không có `hook_rank.json` là LỖI, không hạ thành cảnh báo | Chọn hình mở trước khi chốt kịch bản và giọng, để câu mở khớp hình (V32) |
| Dùng lại hình mở ở cao trào | cờ `hook_reuse: true` **đúng 1 cảnh mỗi tập**, ngoài trần `reuse_ok` 3 (MrBeast chọn 2026-12-06). Điều kiện: đoạn cao trào và đoạn 0-5 s **không trùng hoàn toàn** (khác mốc của cùng cú máy, hoặc khác cách cắt khung); trùng hoàn toàn chỉ khi nguồn quá ngắn, ghi `source_short: true`. GPT 6.2 sol xác nhận (`gpt_review.py reuse`, câu hỏi riêng cho hình mở); `plan_lint` ghi một dòng `log.md` khi thấy cờ | |
| Sa bàn trước 2:00 | giữ (mục 2.6). Sa bàn bắt buộc dài 6-15 s nên không thể là cảnh đầu 3-5 s; ngoại lệ "trừ khi là hình đẹp nhất" chỉ áp cho cảnh thứ hai | |
| Neon High | brief `qc-chapter.md` (chương đầu), `qc-final.md` (đoạn 1/3): 5 giây đầu có phải hình mạnh nhất, có cắt trong giây 3-5 không, có cảnh chớp dưới 3 s không | Người chấm vẫn là cổng cuối |

**Ảnh hưởng**
- Số cảnh: gộp các cảnh dưới 3 s làm giảm số cảnh (E002: 55 cảnh dưới 3 s → khoảng **160-190** cảnh thay vì 212). Cảnh nguồn dưới 3 s thành không dùng được; danh mục cảnh (0.1) báo tỉ lệ này.
- Giờ: B3/B4 +10-15 phút (lập `hook.yaml`, câu mở theo hình) và 1 bản ghi GPT xếp hạng; kế hoạch cảnh +5-10 phút (gộp cảnh ngắn). Tầng B cộng ~0,2 giờ, tầng C giữ 6,3-8,8 giờ. Công 0A thêm ~0,5 ngày cho phần code 2.9 (việc 0.19).
- Lợi: chặn lỗi "cảnh chớp" ở máy (E002 bản cuối còn 2 cảnh chớp 1 s; 3 cờ `short_ok`), và mở đầu mạnh hơn (vs-reference E002 chê 60 giây đầu kể biên niên).
- Mâu thuẫn đã xử lý: luật v3 cũ "`short_ok` ≤ 2" bỏ; `plan_lint` lỗi dưới 3 s thay cho 1,5 s ở tập v3; bảng soạn sẵn `anh-ghep` "bỏ cảnh, kéo cảnh kề" vẫn dùng được nhưng không được tạo cảnh dưới 3 s.
- Chỗ phải đổi (việc 0.19): `config.yaml` (`v3.hook_cut`, `v3.min_scene`, `v3.hook_top`), `plan_lint.py`, `coverage.py`, `gpt_review.py` (chế độ `hook`, câu hỏi `hook_reuse`), mẫu tập `hook.yaml`, brief `qc-chapter.md`, `qc-final.md`, sổ tay B.1 và B.4, `review-brief.md:79`, `docs/pipeline.md`, `decisions.md` (ghi trước), `AGENTS.md` luật cứng 1.
- Áp cho: từ E003. E001-E002 giữ luật cũ.

---

## 3. Thời gian mục tiêu

### 3.1 Theo bước (tập 17-20 phút, làm thật)
| Tầng | Bước | Mục tiêu | E002 đo (làm thật) |
|---|---|---|---|
| Chuẩn bị (B) | B0-B1b tư liệu + danh mục | 1 giờ (Opus ~50 phút; GPT nền) | 40 phút (không có danh mục) |
| | B2-B5 facts, kịch bản, bảng phủ, cổng kịch bản | 2-2,5 giờ | ~1 giờ 50 (cộng 30 phút mở lại kịch bản) |
| | B6-B7 thử tên, giọng | 35-45 phút | ~25 phút (cộng 15 phút tạo lại sau thử tên muộn) |
| | **Cộng tầng B** | **3,5-4,3 giờ** | ~3 giờ (cộng ~1,9 giờ chờ) |
| Dựng (C) | C1-C4 kế hoạch (40-50 phút) + dựng minh họa (1,5-2,5 giờ, mục 2.6.7) + máy (15) + ảnh ghép (20-30) + Pha 2 (20) + GPT so minh họa 5 tập (~10) | 3,3-4,6 giờ | 1 giờ 39 (19:51-21:30, không có minh họa) |
| | C5-C6 render, chấm chương (giả định 2-4/8 chương qua lượt 1; lịch sử 0/18; gồm lượt xác nhận toàn chương ≥ 85 và lượt sửa điểm) | 2-3,2 giờ | 2 giờ 23 |
| | C7-C10 bản cuối, so mẫu, chốt, kho | 1 giờ | 55 phút (00:02-00:57) |
| | **Cộng tầng C** | **6,3-8,8 giờ** | 5 giờ 08 (đồng hồ, gồm ~11 phút khe giữa các bước) |
| | **Tổng một tập** | **9,9-13 giờ** | 9 giờ 44 (đồng hồ), ~7,8 giờ làm thật |

- Tổng làm thật của v3 **không nhỏ hơn** E002 (v3 thêm danh mục cảnh, bảng phủ theo câu ~1 giờ, và minh họa 1,5-2,5 giờ theo yêu cầu mới của Sếp). Phần lợi là **dời công từ tầng C sang tầng B** (làm trước được, song song tập khác) và **bỏ vòng làm lại** (ảnh ghép, chương, bản cuối) vốn không đoán trước được. Tầng C là đường găng của nhịp 1 tập/ngày: **dài hơn** E002 (5,1 giờ → 6,3-8,8 giờ) vì minh họa là việc mới; không có minh họa thì 4,2-5,2 giờ. Lợi chính là **ít biến động** (E001 11,4 giờ vì vòng làm lại). Lợi về chất lượng: bản cuối không còn lỗi nặng do thiếu tư liệu, không phải cho qua bằng ngoại lệ.
- Với tập 22-26 phút (mức chuẩn): nhân khoảng 1,3: tầng B ~4,7-5,5 giờ, tầng C ~8,2-11,4 giờ, tổng ~12,9-16,9 giờ.
- Tập kiểu E001 (thiếu hình nhân vật chính) là chỗ v3 tiết kiệm nhiều nhất: chặn ở B4 thay vì ~4 giờ ở chương.

### 3.2 Nhịp sản xuất
- 1 tập/ngày: tầng C của tập N chạy cùng ngày với tầng B của tập N+1 ở phiên agent khác. Tập 17-20 phút: ~9,9-13 giờ công/ngày, tầng C 6,3-8,8 giờ → khả thi. Tập 22-26 phút: ~12,9-16,9 giờ công/ngày, tầng C tới 11 giờ → không đạt 1 tập/ngày; độ dài vẫn theo chất liệu (Điều 7), nhịp là "nhắm khoảng". Chỉ cam kết nhịp sau khi đo E003. Hai phiên agent; máy render và GPT danh mục chạy nền. Số lần MrBeast phải trả lời: E003-E005 dự kiến 3-5 lần/tập (duyệt mẫu nhìn minh họa, chốt ngưỡng, `upgrade-core`, trả đề ở B4, quá trần gỡ cờ); khi ngưỡng và mẫu đã chốt thì nhắm 1-2 lần/tập. Các tình huống lặp lại sẽ được thêm vào `policy.yaml`.
- Không đề xuất 2 tập/ngày. Nếu E003-E005 đo tầng C vượt mục tiêu thì giảm số khối minh họa (giữ sa bàn bắt buộc, giữ sàn 75%) trước khi giảm cổng.
- Rủi ro chính của ước tính: danh mục cảnh tốn GPT hơn dự kiến (E002 có ~95 phút tư liệu lõi; mỗi cảnh ~5 s thì ~1.100 cảnh, ~95 trang 12 cảnh, gần bằng 131 trang ảnh ghép E002 đã soi). Nếu quá 60 phút nền thì giới hạn danh mục ở các khúc Opus đã gắn cho đoạn lời.

### 3.3 Chi phí
| Khoản | E002 | Mục tiêu v3 | Ghi chú |
|---|---|---|---|
| GPT 6.2 sol (bản ghi) | 135 | 150-200 (thêm danh mục ~90, bớt ảnh ghép làm lại ~60) | tăng có chủ ý, đổi lấy ít lượt Neon High |
| Gemini (lượt) | 58 lượt chạy (`status.yaml` ghi 62, gồm lượt lỗi/thử lại) | 40-55 | bớt lượt chương làm lại, nhưng thêm 1 lượt chấm toàn chương cuối cho các chương qua bằng lượt có phạm vi |
| TTS | bộ đếm sai | ≤ 1,2 lần ký tự kịch bản | sửa bộ đếm trước |
| USD | không có | báo theo tập | MrBeast điền `cost_unit` |

---

## 4. Việc cần sửa, chia đợt

### Đợt 0: trước E003 (trên main, trong cửa sổ giữa E002 và E003)
- **0.0 (làm đầu tiên của 0A)**: chép vào `docs/decisions.md` các quyết định của Sếp và MrBeast ngày 2026-12-06 (sàn 75% cả tập và 6 phút đầu, 70% đoạn sau, 4 cách minh họa, sa bàn trước 2:00, không chữ nguồn trên hình, bỏ "Foto:", logo R, 11 mục đã chốt, hoãn xóa media E001/E002 tới 2026-12-12), ghi "áp từ E003" (logo từ E002); sau đó mới sửa `AGENTS.md`, hiến pháp (Điều 3, 8, 9, 10), sổ tay. Worker không push main: MrBeast gộp.
- **0A, chặn mở E003** (~2-3 ngày công; tiền lệ: đợt 1 bản 5 viết gấp, 3 mục vẫn chưa chạy trên tập thật): 0.1-0.12, 0.14, 0.16, 0.17, 0.18 và phần cách a + `kind: illus` + luật sa bàn trước 2:00 của 0.13. **0.15 (nhạc) không chặn E003** vì cần tài khoản (xem trên).
- Sa bàn có sẵn (`Sabaan.tsx`) chưa có thuộc tính chiều sâu nào (không parallax/tilt), nên cảnh bắt buộc trước 2:00 của E003 phụ thuộc phần 0B (parallax hoặc 3D) hoặc bản đồ có `tilt` của 0A; 0A phải có ít nhất bản đồ `tilt`.
- **0B, chặn C1 của E003** (làm song song tầng B của E003, ~1-1,5 ngày): phần 3D, tách nền ảnh, sổ `illus-used.tsv` và kiểm trùng giữa tập của 0.13 (E003 là tập đầu có minh họa nên chưa có tập cũ để so, nhưng sổ phải ghi từ E003).
Thứ tự theo giờ tiết kiệm.
| # | Việc | File | Chặn | Giờ/tập |
|---|---|---|---|---|
| 0.1 | Danh mục cảnh: `shots.py <mã>` (dò cảnh, 3 khung, GPT mô tả, `media/shots.jsonl`, `shots.md`); `plan_lint` LỖI khi đoạn cắt không nằm trong một cảnh đã mô tả (cờ `shots_from: 3`) | `core/scripts/shots.py` (mới), `plan_lint.py`, `gpt_review.py`, skill `tu-lieu`, `dung-tap` | H1, H4, H11 | 1-1,5 |
| 0.2 | Bảng phủ theo câu: `coverage.py` tách câu, đánh dấu câu khẳng định cụ thể, nhận mã cảnh danh mục, LỖI khi câu khẳng định chỉ đứng thay/thiếu, cảnh báo khi đứng thay dự kiến > 20% (LỖI sau khi MrBeast chốt); brief GPT dùng `visual-policy.md` | `coverage.py`, `config.yaml`, skill `viet-kich-ban`, `docs/craft-playbook.md` (MrBeast duyệt) | H2, H5, H6, F1 | 1-1,5 |
| 0.3 | Đóng băng theo tập: `core_ver` (băm code + bộ mẫu, trừ dữ liệu dùng chung) trong `status.yaml`; chuyển dữ liệu dùng chung sang hub (`voice.py`, `names.py`, `rz.load_lexicon`, `plan_lint`, `deliver.py` đọc/ghi ở hub; `deliver.py` chép về repo khi giao kho và sao lưu hub lên Drive); `rz.guard()` so `core/` hiện tại; `status.py upgrade-core`; `new_episode.py` từ chối `core/` bẩn; quy ước nhánh `ep/` | `rz.py`, `status.py`, `new_episode.py`, `docs/pipeline.md` 5.4, skill `san-xuat-tap` | Q1-Q3, G8 | 1-2 (chờ) |
| 0.4 | `docs/visual-policy.md`; chèn vào lời nhắc GPT (ảnh ghép, bảng phủ, danh mục) và brief `qc-chapter.md`, `qc-chapter-scope.md`, `qc-final.md` | docs, `core/templates/briefs/`, `gpt_review.py` | H10 | 0,3 |
| 0.5 | Ảnh ghép vẽ như bản render (caption, thẻ); bỏ cảnh `black` cuối (49); sửa manifest (48) | `contact_sheet.py`, `gpt_review.py` | H9 | 0,5 |
| 0.6 | `plan_lint`: dHash mọi cặp cảnh kể cả cùng nguồn; trần đứng thay 20%; caption trong cảnh; cấm cảnh dưới 3 s (bỏ `short_ok`, mục 2.9); `beat` neo từ; SFX < 1/phút cảnh báo | `checks.py`, `plan_lint.py` | H2, H7, H11, H12, G7 | 0,3-0,5 |
| 0.7 | `voice.py` (đã chặn tên chưa đạt từ bản 5): thêm đối chiếu `terms.txt` với khối thực thể của `facts.md` (V19), câu thử lấy từ kịch bản, dò tiếng thở | `voice.py` | G1-G4 | 0,2-2 |
| 0.8 | Lỗi công cụ mở: 30, 31, 32, 33 + 35, 36 thứ hai (và đánh lại số trùng), 51; luật 14 (ô `url` hồ sơ bắt buộc ở `footage.py add`) | `new_episode.py`, `footage.py`, `prep_assets.py`, `timeline.py`, `render.py` | Q5, F3, H13 | 0,5-1 |
| 0.9 | Bảng soạn sẵn sửa (mục 2.5); cổng vidIQ chỉ bản chính; metadata sau timeline | `policy.yaml`, `status.py`, skill `qc-tap`, `dong-goi` | H3, F2, F4, F5 | 0,5 |
| 0.10 | Đo lường: `metrics` theo thời gian làm thật và thời gian chờ; đếm TTS từ `voice/*.json`; MrBeast điền `cost_unit` | `status.py`, `config.yaml` | Q6 | — |
| 0.12 | Sàn 75% cả tập và 6 phút đầu, 70% đoạn sau, sa bàn trước 2:00 (`plan_lint`, `coverage.py`): ngưỡng vào `config.yaml`, `plan_lint`, `coverage.py`; đổi chữ ở các file mục 2.6.1 (hiến pháp và luật do MrBeast ghi) | `plan_lint.py`, `coverage.py`, `config.yaml`, docs mục 2.6.1 | Sếp bổ sung | — |
| 0.13 | Minh họa: cảnh `kind: illus` (`illus_method`, `illus_reason`, `look`) trong `types.ts`, `Scenes.tsx`, `timeline.py`; khối dựng tối thiểu (bản đồ + địa cầu, sa bàn 3D `@remotion/three`, tách nền ảnh trên máy); tắt hạt phim ở `illus`; sổ minh họa dùng chung + kiểm trùng thông số, dãy màu và GPT giữa tập (mục 2.6.5); dòng `ai_disclosure` trong gói đăng; GPT soi minh họa (`looks_photo`) | `core/remotion/src/illus/` (mới), `package.json`, `types.ts`, `timeline.py`, `render.py`, `plan_lint.py`, `contact_sheet.py`, `gpt_review.py`, `gen_images.py`, `meta_check.py`, skill `dang-tai` | H6, F1 (lối thoát thay đứng thay) | 0,5-1 (ít rút lời, ít chương trượt) |
| 0.14 | Trần cả tập: `status.py` đếm gỡ cờ và ngoại lệ cả tập (Q9); trần ngoại lệ ảnh ghép tạm ≤ 5 dòng (H15, chốt sau nghiệm thu); `reuse_ok` phải có GPT xác nhận, ≤ 3/tập, cấm cùng nguồn chồng mốc; `short_ok` ≤ 2 (H7, H12); `--by mrbeast` và ghi chú ngoại lệ chép nguyên kết luận cổng (Q10); lượt ĐẠT cuối của chương chấm toàn chương; ảnh ghép có phạm vi trước mỗi lượt chấm chương lại (V4) | `status.py`, `plan_lint.py`, `gemini_run.py`, `gpt_review.py`, `config.yaml` | Q9, Q10, H7, H12, H15, F1 | 0,5-1 |
| 0.15 | Thư viện nhạc: tải 40-60 bài YouTube Audio Library, sao lưu Drive; chặn bài dùng 2 lần trong 5 tập | `docs/music-library.md`, `music-used.tsv`, `mix_audio.py` | Q11 | — |
| 0.16 | Danh mục cảnh: chép lời phim gốc (mlx-whisper) gắn vào cảnh; `terms.txt` đối chiếu thực thể `facts.md` | `shots.py`, `names.py`, `voice.py` | V8, G1 | gộp 0.1, 0.7 |
| 0.17 | Không chữ nguồn trên hình (mục 2.7): bỏ màn hình QUELLEN, `sources_dur: 0`, sửa `qc-checklist.md`, `qc-final.md`; `plan_lint` quét từ khóa credit; `footage.py add` ô `credit_on_screen`; GPT thêm mục kiểm | `timeline.py`, `Sources.tsx`, `config.yaml`, `plan_lint.py`, `footage.py`, `gpt_review.py`, docs | Sếp làm rõ | — |
| 0.18 | Logo R theo Sếp (mục 2.8): kiểm nhánh logo khớp quyết định Sếp (3 màu, 85%, không ident, từ E002); ảnh ghép vẽ logo; `plan_lint` kiểm chồng vùng; sửa lời nhắc "logo, watermark"; logo là ô bộ áo. Phải vào main trước B0 của E003 | `skins.ts`, `Episode.tsx`, `contact_sheet.py`, `plan_lint.py`, `gpt_review.py`, docs | Sếp quyết | — |
| 0.19 | Nhịp mở đầu (mục 2.9): cắt trong giây 3-5, cảnh 1 và 2 khác cú máy, cấm cảnh dưới 3 s, `hook.yaml` + `gpt_review.py hook` + `qa/hook_rank.json`, `hook_reuse` 1 lần có GPT xác nhận | `plan_lint.py`, `coverage.py`, `gpt_review.py`, `config.yaml`, mẫu tập, brief | Sếp chốt 2026-12-06 | — |
| 0.11 | Sổ lỗi: định nghĩa "đóng" (Q4); mở lại 50, 53 thành "bài học, chặn bởi 0.1/0.2"; thêm các lỗi mới tìm ở báo cáo này (H7 cùng nguồn, H9, H10, G4, G7, Q2, Q3, Q6) | `docs/error-log.md` | Q4 | — |

**Nghiệm thu đợt 0** (trên bản chép E002 và E001, không dựng lại, không đụng bản trong kho). **Media**: MrBeast hoãn xóa cả E001 và E002 tới 2026-12-12T12:00 (đã đổi `purge_at` lúc 01:53-01:55 ngày 06/12, trước hạn cũ). Media E001 ở checkout main (13 GB), E002 ở worktree `pollock` (2,8 GB). Nghiệm thu đọc nguồn ở đó, chép phần cần sang thư mục thử ngoài `episodes/`, không ghi vào thư mục tập; ổ dưới 15 GB thì báo MrBeast trước khi chép. Repo chưa có bộ test: các ca dưới đây ghi thành script thử trong `core/tests/` để chạy lại mỗi lần sửa `core/`.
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
- **Logo chữ R bản 3 màu ở góc phải trên mọi tập từ E002**, độ đậm 85%, không ident, thumbnail không logo (Sếp chốt 2026-12-06; worker khác đưa vào `core/remotion` trên main). Đây là **bước cố định của khâu dựng** (C5), v3 không đề xuất bỏ hay đổi; khi gộp main mà xung đột thì giữ phần logo. Hệ quả trong v3: ảnh ghép (C3) vẽ logo như bản render để GPT không chê; thẻ, caption, nhãn minh họa tránh vùng góc phải trên (`plan_lint` kiểm chồng vùng); máy quét chữ credit (2.7) không tính logo; `visual-policy.md` ghi logo là thành phần hợp lệ.
- **Không chữ nguồn, credit, giấy phép trên hình** (Sếp làm rõ 2026-12-06, mục 2.7); nguồn chỉ ở hồ sơ nội bộ và mô tả video.
- **Không câu, không nhãn báo AI trên video** (lời đọc, chữ, nhãn; kể cả "KI-Illustration"); **không thẻ Symbolbild hay nhãn ảnh minh họa trên hình**; hình đứng thay khai `stand_in` nội bộ; tính chất ảnh và việc dùng AI chỉ ghi ở mô tả video; ô nhãn nội dung tổng hợp của YouTube bật theo chính sách; thumbnail không nhãn. `visual-policy.md` nhắc lại đúng các luật này.
- **Chỉ nguồn hợp pháp**: không nhạc, footage, hình bản quyền chưa phép; NARA đọc Use Restriction; CC BY/BY-SA ghi tên; danh mục cảnh và thư viện cảnh chỉ gồm nguồn đã khai giấy phép trong `footage.yaml`.
- **Phân vai model giữ như AGENTS.md**: Opus 7 khâu (thêm việc gắn câu với mã cảnh ở B4 vẫn thuộc khâu kịch bản); Neon High 4 cổng tiếng Đức; GPT 6.2 sol soi toàn bộ hình (danh mục cảnh B1b là việc soi hình nên giao GPT, không đổi vai); Sonnet kéo vidIQ; người làm không tự chấm; chỉ Opus ghi ngoại lệ ngoài 4 cổng Neon High. **Không đổi model nào.**
- Hiến pháp, luật cứng 1-13, `card-rules.md`, `title-thumbnail-rules.md`: không đổi, trừ (1) con số 80% → 75% (và 20% → 25%) theo quyết định của Sếp, mục 2.6.1; (2) không chữ nguồn trên hình theo Sếp, mục 2.7; (3) chữ trong minh họa ngoài ngân sách thẻ (`card-rules.md`, đã chốt). Trần đứng thay 20% và luật "câu khẳng định cụ thể" là luật sổ tay (`craft-playbook.md`), MrBeast duyệt theo quyền Sếp giao.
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
  - **Đồ minh họa bị loại** (ảnh tách nền, vật thể 9router, bản render cảnh `illus` trượt, vân 3D không dùng): cùng luật — có bản thay ĐẠT và không còn trong `edl.json`/`images.yaml` thì `prune.py` xóa, ghi `log.md` (tên file, link gốc hoặc prompt + model, lý do); dòng trong `images.yaml` giữ với `rejected:`/`deleted:`. `prune.py` thêm kiểu `cutout`, `illus-render`. Khối dựng dùng chung trong `core/remotion/src/illus/` là code, không thuộc diện xóa. **Không xóa** ảnh ghép minh họa đã giao kho và sổ minh họa ở hub (dùng cho kiểm trùng giữa tập, mục 2.6.5).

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

### Vòng 2 (Fable 5.2: 0 nặng, 9 vừa, 7 nhẹ) — `research/pipeline-v3-qc-r2.md`
Đạt mục tiêu 0 lỗi nặng. Nhận cả 16 mục, sửa trước vòng 3:
| Mục | Đã sửa |
|---|---|
| V15 máy quét chữ nguồn chặn nhầm/bỏ sót | Quét theo mẫu credit, không theo tên tổ chức đứng riêng; chạy thử trên chữ E001, E002 trước khi bật |
| V16 sót file | Bảng 2.7 thêm `review-brief.md:59`, skill `tu-lieu`, `footage.py:113`, `types.ts`, `Episode.tsx`, `render.py:68`, `craft-playbook.md:248`; chia lại điểm `qc-checklist.md:52` |
| V17 tự miễn E001/E002 | Bỏ; thành mục quyết 9 của MrBeast |
| V18 `credit_on_screen` tự khai | Bảng giấy phép đóng trong `config.yaml`; ngoài bảng thì Opus đọc điều khoản trước |
| V19 facts tiếng Việt, kịch bản tiếng Đức | Khối thực thể tên Đức trong `facts.md`, Neon Med soát; B4, B6 khớp trên khối này |
| V20 máy tự push main | Sổ dùng chung ở thư mục hub (`RZ_HUB`), có cột trạng thái và khóa file; về main qua commit giao kho, máy không tự push |
| V21 hình tập cũ bị xóa | Dãy màu lưu dạng chữ trong sổ; ảnh ghép minh họa lên Drive/hub, thêm vào danh sách không xóa |
| V22 C6 thiếu chi phí lượt toàn chương | Lượt xác nhận toàn chương sàn 80/0 nặng, không tính trần; C6 1,7-2,7 giờ, tầng C 5,7-7,7, tổng 9,3-12; Gemini 40-55 |
| V23 nhạc cần tài khoản | Ghi là việc chờ tài khoản, không chặn E003 |
| L8 chữ chưa đồng bộ | Sửa dòng 162, 202, 316, 321, 326, 369 |
| L9 0.17 và phụ thuộc sa bàn | 0.17 vào 0A; ghi rõ sa bàn có sẵn chưa có chiều sâu, 0A phải có bản đồ `tilt` |
| L10 sổ lỗi 44 | Bỏ khỏi danh sách đóng |
| L11 trần đặt trước khi đo | Chốt sau nghiệm thu (mục quyết 10) |
| L12 số lần hỏi MrBeast | Ước lại 3-5 lần/tập ở E003-E005 |
| L13 cạn tổ hợp | Dữ liệu là trục thứ 5; LỖI khi trùng ≥ 4/5 trục trong 20 tập gần nhất |
| L14 trang YouTube | Người viết đọc trang trợ giúp qua kết quả tìm kiếm (không mở trực tiếp); giữ yêu cầu người đăng mở trang kiểm lại mỗi lần đăng |
| Số lệch | Vòng làm lại 2,6 giờ; Gemini 58 lượt chạy (62 theo `status.yaml`) |

Ngoài QC, sau vòng 2 có thêm quyết định của Sếp: logo chữ R góc phải trên mọi tập (bước cố định, mục 5).

### Vòng 3 (Fable 5.2: 0 nặng, 4 vừa, 6 nhẹ) — `research/pipeline-v3-qc-r3.md`
Hết 3 vòng, 0 lỗi nặng từ vòng 2. Các mục vòng 3 đã sửa như sau; sau đó MrBeast yêu cầu thêm vòng 4 xác nhận và chấm duyệt:
| Mục | Đã sửa |
|---|---|
| V24 logo từ E002 không có đường làm | Mục 2.8: nêu rõ phải render lại toàn bộ cảnh E002, mất hiệu lực cổng; thành mục quyết 11; đề xuất logo là lớp phủ ngoài băm cảnh cho tập sau |
| V25 thiếu thông số logo, phương án worker logo lệch Sếp | Mục 2.8: bảng chỗ đổi, 4 điểm lệch (trắng/0,72/ident/không E002), thông số chờ MrBeast; việc 0.18 thuộc 0A |
| V26 dữ liệu dùng chung còn ghi "thẳng vào main" | Q2 và 0.3 sửa theo hub; sao lưu hub lên Drive khi giao kho |
| V27 hạ sàn chấm toàn chương | Đưa thành mục quyết 5; MrBeast chốt **giữ 85** cho lượt xác nhận toàn chương (không hạ) |
| L15 số chưa đồng bộ | Sửa tóm tắt, 3.1, 3.2; tập chuẩn 22-26 phút ghi thẳng không khả thi 1 tập/ngày nếu không xen tập ngắn |
| L16 mẫu credit | Thêm mẫu "tiền tố + tổ chức/mã ảnh"; "Foto:" + ngày chỉ cảnh báo tới khi MrBeast chốt |
| L17 logo trong lời nhắc người chấm | Mục 2.8: sửa thành "logo của bên khác"; logo là ô bộ áo; B1b/`plan_lint` xét chữ góc phải trên |
| L18 dãy màu làm phình git | Dãy màu chỉ ở hub và Drive; git giữ thông số |
| L19 ai phán "kể sự việc" | GPT phán trong cùng lượt soi B4 |
| L20 trang YouTube chưa ai mở | Người viết đã mở trang gốc (support.google.com/youtube/answer/14328491) sau vòng 3: khớp bảng 2.6.4; bổ sung nhạc AI là trọng tâm, YouTube tự gắn nhãn (C2PA, hệ thống phát hiện), ô "AI use" trong Studio; ghi rõ không có ví dụ cho minh họa trong phim tư liệu nên bảng là suy luận |
| L11 trần ghi cứng | Ghi là trần tạm, chốt sau nghiệm thu |

**Kết quả QC**: vòng 1: 4 nặng, 14 vừa, 7 nhẹ; vòng 2: 0 nặng, 9 vừa, 7 nhẹ; vòng 3: 0 nặng, 4 vừa, 6 nhẹ. Các mục vòng 3 đã sửa nhưng chưa được Fable chấm lại.

### Quyết định của MrBeast (2026-12-06) và chuẩn bị vòng 4
- 11 mục quyết đã chốt, ghi ở phần "Đã chốt" đầu file; các chỗ trong thân bài đổi từ [đề xuất] sang [đã chốt]. Khác đề xuất ở một điểm: lượt xác nhận toàn chương giữ 0 lỗi nặng và ≥ 85 (đề xuất cũ là ≥ 80).
- MrBeast hoãn xóa media E001 và E002 tới 2026-12-12T12:00 để nghiệm thu đợt 0 trên nguồn thật.
- Sếp chốt lại (2026-12-06): 6 phút đầu **≥ 75%** (không phải 85%); đoạn 6 phút sau giữ ≥ 70%; sa bàn trước 2:00 giữ. Đã sửa mọi chỗ trong đề xuất và việc 0.12. Lượt dựng lại E002 có logo do worker logo E002 làm; 0.18 chỉ làm chỗ cắm khớp với cách worker đó gắn logo.
- Vòng 4 của Fable chấm điểm thang 100 theo 4 phần (bắt lỗi cũ, tốc độ, chất lượng video, khớp luật kênh) và kết luận DUYỆT / KHÔNG DUYỆT; chỉ áp 0A khi DUYỆT và 0 lỗi nặng.

### Vòng 4 (Fable 5.2, xác nhận và chấm duyệt: 0 nặng, 3 vừa, 6 nhẹ; **80/100, DUYỆT** có điều kiện sửa V28-V30 trước commit đầu của 0A) — `research/pipeline-v3-qc-r4.md`
Điểm từng phần: bắt lỗi cũ 25/30, tốc độ 14/20, chất lượng video 20/25, khớp luật 21/25.
| Mục | Đã sửa |
|---|---|
| V28 chỗ đặt logo tự mâu thuẫn | Theo lệnh MrBeast "chỗ cắm phải khớp worker logo": logo vẽ trong cảnh bằng `LogoBug`, ngoài chữ ký cổng chương (dấu `[logo]`), không mã hóa lại bản cuối; sửa mục quyết 11, 2.8, C5. Khác câu chữ quyết định gốc ("lớp phủ ghép ở bản cuối"): báo MrBeast. E002 render lại cả 213 cảnh |
| V29 xác nhận ≥ 85 không có lối đi | Mục `chuong-xac-nhan-diem` mới; C6 2-3,2 giờ; tầng C 6,3-8,8 giờ; tổng 9,9-13 giờ |
| V30 quyết định chưa vào `decisions.md` | Việc 0.0 làm đầu tiên của 0A |
| L21 | C1-C4 3,3-4,6 giờ |
| L22 | Sửa chữ cũ: QUELLEN từ E003, "Foto:" là LỖI từ E003, chữ minh họa đã chốt |
| L23 | Thêm `pipeline.md:76`, `:103`, `craft-playbook.md:124/135/263/578`, Điều 8 |
| L24 | Độ dài theo chất liệu, nhịp "nhắm khoảng" |
| L25 | Ghi E002: giữ ngoại lệ 2 lỗi cũ, dò chữ góc bằng ảnh ghép, 0A gộp trước |
| L26 | Giữ: người đăng kiểm trang YouTube mỗi lần đăng; bảng 2.6.4 không chép vào `visual-policy.md` như luật chắc chắn |

**Kiểm màn hình QUELLEN E001** (mục quyết 9, chỉ kiểm): bản `render/final.mp4` trên máy (13 GB media E001 còn, hoãn xóa) đúng bản đã chốt (sha c64f3ea0bee6a5a5). QUELLEN **không** nằm ở đúng đuôi: ở 1044,83-1050,83 s (mốc tập 1044,77 + 0,067 s bù khung đầu), sau đó là vùng màn hình kết 18 s (nền tối) tới 1068,86 s. Nhạc nền chạy liên tục qua QUELLEN và màn hình kết ở khoảng -25 dB. Cắt được bằng ffmpeg mà không render lại cảnh: bỏ đoạn [1044,833; 1050,833), nối hai phần, âm thanh mờ ra/vào 0,2 s ở hai bên điểm nối (giữ độ dài hình và tiếng bằng nhau), mã hóa lại hình bằng x264 (CRF 16, chất lượng thế hệ hai gần như không đổi) hoặc cắt thông minh chỉ mã hóa lại hai nhóm khung 0,5 s quanh điểm nối (khung chính mỗi 0,5 s ở 1044,55 và 1050,55). Thử trên đoạn trích 60 giây cuối: khung trước điểm nối là nền tối, sau điểm nối là nền màn hình kết, không chớp; video mới dài 1062,86 s, màn hình kết vẫn đủ 18 s. Lưu ý: phải giữ thời lượng hình bằng tiếng (lần thử dùng crossfade làm tiếng ngắn hơn 0,38 s, nên dùng fade thay crossfade); mốc chương và phụ đề không đổi vì đều trước 1044 s. Chưa sửa bản trong kho Drive.

### Vòng 4b (Fable 5.2, nhịp hình mở đầu: 0 nặng, 5 vừa, 5 nhẹ; **70/100, DUYỆT** có điều kiện sửa V31-V35 trước khi viết code; MrBeast quyết V33) — `research/pipeline-v3-qc-r4b.md`
| Mục | Đã sửa |
|---|---|
| V31 "top 3 điểm dep" không phân biệt được | `hook.yaml` 8-12 ứng viên, GPT xếp hạng trên một trang, tiêu chí ghi sẵn, `qa/hook_rank.json` chỉ GPT ghi |
| V32 chọn hình mở quá muộn | Đưa lên B3/B4; `coverage.py` đòi đoạn đầu gán ứng viên top 3; ghi mốc cắt 2,2-4,2 s của lời |
| V33 hình mở trùng cao trào | MrBeast chọn (b): `hook_reuse` 1 lần/tập, ngoài trần 3, GPT xác nhận, không trùng hoàn toàn trừ `source_short`, ghi log |
| V34 điểm cắt giả | Cảnh 1 và 2 phải khác cú máy (khác nguồn hoặc không nối tiếp; có danh mục thì khác mã cảnh) |
| V35 thiếu việc, chữ cũ | Việc 0.19, danh sách chỗ đổi; sửa H12, 0.6; quyết định ghi `decisions.md` trước khi viết code |
| L27 | Ảnh tĩnh và minh họa làm ứng viên được (`hook.yaml` nhận `src` ảnh) |
| L28 | Bỏ câu "chưa có danh mục thì chỉ cảnh báo" |
| L29 | Ghi rõ sa bàn không thể là cảnh đầu |
| L30 | Số cảnh 160-190, giờ B +0,2 giờ, công 0A +0,5 ngày |
| L31 | Sửa chữ về `--fix-edges` cho khớp code |
