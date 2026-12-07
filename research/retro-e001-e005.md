# Tổng kết 5 tập đầu (E001-E005) và kiểm luồng mới (v4 + phân vai v5)
Người viết: Opus 5.5 (worker phân tích, effort High), 2026-12-07. Việc chỉ đọc: không sửa `core/`, docs, skill; không dựng; không xóa gì.
Ưu tiên khi đánh đổi (Sếp đặt): **chất lượng > thời gian > token**. Mục tiêu sản lượng: tối thiểu 2 tập/ngày.
Trạng thái: **bản 3** (vòng sửa thứ 2, vòng cuối), sửa theo phiếu Fable 5.2 vòng 1 (71/100) và vòng 2 (77/100); **Fable vòng 3: 84/100 ĐẠT**, lưu ý còn mở ở mục 7. Bảng sửa và điểm ở mục 7.

**Nguồn dữ liệu** (đọc tại nhánh/worktree của từng tập, vì main chỉ có E001-E003):
- Sổ cổng `qa/gates.jsonl`, lượt Gemini `qa/gemini_runs.jsonl`, `status.yaml`, `log.md` của E001 (worktree leatherjacket), E002 (pollock, nhánh `ep/E002-starfish-prime-1962`), E003 (wahoo, `ep/E003-hubble-spiegel`), E004 (tuna, `idohart1102/ep-e004-san-xuat`), E005 (leatherjacket, `ep/E005-apollo11-landung`).
- `docs/error-log.md`: trên main/nhánh này 86 dòng, đánh số tới 85 (số 36 dùng hai lần); **dòng 86, 87 chỉ có trên nhánh E005** (`leatherjacket/docs/error-log.md`). Bản này trích "sổ lỗi 86, 87" theo nhánh E005.
- `docs/decisions.md`, `docs/pipeline.md` mục 10-12, `AGENTS.md`, 12 skill, `research/pipeline-v4-proposal.md`, `research/model-roles-v5.md`, `research/model-roles-v5-data/metrics_E00x.yaml` (token Claude, phút làm thật), `git log` main và nhánh tập, `doctor.py --strict` (chạy 07/12, chỉ đọc), `df`, `vm_stat`, `core/config.yaml`, `core/scripts/rz.py`, `status.py`, `contact_sheet.py`.
- Bảng tự đếm: `research/retro-e001-e005-data/gates-5-tap.txt`, `tom-tat-so.txt`, `cham-lai-sau-dat.txt`, `nang-core-theo-loai.txt` (script `agg_gates.py`, phân loại tay).

---

## Tóm tắt một trang

### Kết luận chính
1. **5 tập đều vào kho, điểm bản cuối 84-91** (lượt cuối 84,3 / 89,0 / 89,7 / 88,3 / 91,0). Giá là vòng chấm: **180 lượt chấm chương cho 46 chương**; 128 lượt để tới lần ĐẠT đầu, 52 lượt sau đó. Trong 52 lượt sau ĐẠT: 12 là **lượt xác nhận toàn chương bắt buộc** (luồng v3, `rz.gate_state`; 3 trong số đó trượt, tức bắt lỗi thật), khoảng 16 là "ĐẠT rồi trượt" sau đổi cảnh/nâng core, phần còn lại là chấm lại sau đổi giọng, trộn âm hoặc nâng core. Lượt thừa thật (chấm lại đúng bản, không có lý do) **tối đa ~5 lượt trên 3 tập**.
2. **Gốc rễ chất lượng là chọn hình** (cảnh trượt lượt soi ảnh ghép đầu 26% → 72% → 64% → 87% ở E002-E005; chương trượt lượt chấm đầu 36/46). Đã có GPT soi ảnh ghép từng cảnh kèm câu lời và năm (`contact_sheet.py`), nhưng **E005 vẫn trượt 11/11 chương lượt đầu ở Neon High** (sai người, sai bối cảnh) dù cảnh đã qua ảnh ghép. Chưa ai phân tích vì sao hai người soi lệch nhau; đây là câu hỏi phải trả lời trước khi thêm cổng. v5 (tờ ứng viên khung thật, một phiên mỗi chương, sổ tay đạo diễn) **chưa chạy trọn một tập** (E005 chỉ chuyển sang v5 từ ch08, 07/12 11:29).
3. **Gốc rễ thời gian là thay đổi giữa tập**: `upgrade-core` 11 / 18 / 22 lần ở E003 / E004 / E005. Phân loại tay theo lý do: **luật Sếp 27, sửa lỗi công cụ 20, khác 4** (E003 8/2/1, E004 9/7/2, E005 10/11/1). Tức khoảng một nửa là luật "hiệu lực ngay", một nửa là lỗi công cụ lộ trên tập thật (~30 dòng sổ lỗi).
4. **Đề thiếu hình đúng nghĩa**: E005 Apollo 11 xin Sếp hạ sàn 3 lần (65% → 60% → 55%), tập dài nhất (32,4 giờ, 153 lượt lint). La bàn đề (`topic-compass.md:72`) đã đòi phiếu đề ghi 5-8 cảnh then chốt kèm nguồn hình; chỗ hở là **không ai kiểm bước này và không đo bằng khung**.
5. **Người chấm dao động trên cùng một bản**: E004 ch00 cùng `in_sha` 85 ĐẠT rồi 79 trượt; E003 ch04 lượt có phạm vi ĐẠT, lượt xác nhận 82 có lỗi nặng; E003 bản cuối 91,0 → 89,7; kịch bản E005 81 → 91 → 87. Với ngưỡng 85 và dao động khoảng ±6 điểm, lượt gần ngưỡng là may rủi; đây là nguồn vòng lặp độc lập với chọn hình.
6. **Vòng kịch bản + bảng phủ là bước dài nhất theo đồng hồ** (E003 796 phút): cổng `coverage` GPT trượt 10/10, 9/14, 6/12 (E003-E005).
7. **Tài nguyên đã từng chặn làn**: ổ dưới 20 GB chặn render E004, MrBeast phải rút hạn xóa E003 sớm hơn luật 12 giờ (E003 `log.md` dòng 497). Ổ 07/12 còn 22 GB, swap 2,7/4 GB khi không render. Đo lường thiếu: `time_min`, `tokens_claude` trống ở cả 5 tập; chỉ E003 có số "làm thật" đủ; E002 đã đăng nhưng `published: ''`.
8. **2 tập/ngày**: một đợt thật (E003-E005 song song) giao 3 tập trong 32,7 giờ ≈ 2,2 tập/24 giờ trên máy hiện tại, kèm 33 lần gỡ cờ, 3 lần hạ sàn và ổ chạm ngưỡng. Nút chặn là máy (RAM, ổ), đầu vào đề và vòng sửa, không phải số làn. **Luồng v4 + v5 chưa đủ để không lặp lỗi**: chặn tốt lỗi máy cũ và giảm mạnh token, nhưng còn hở ở đề chưa đo hình, công cụ mới chưa chạy khô, luật vào giữa tập, chưa hiểu vì sao ảnh ghép ĐẠT mà chương trượt, và người chấm dao động.

### Số liệu 5 tập
| | E001 | E002 | E003 | E004 | E005 |
|---|---|---|---|---|---|
| Đề | Apollo 8 | Starfish Prime | Hubble | Skylab 4 | Apollo 11 hạ cánh |
| Độ dài video | 17,8 ph | 17,2 ph | 15,4 ph | 16,8 ph | 21,7 ph |
| Đồng hồ (lượt cổng đầu → cuối) | 16,8 giờ | 27,9 giờ (gồm dựng lại sau kho) | 14,8 giờ | 23,7 giờ | 32,4 giờ |
| Làm thật (metrics, phút) | 551 | 534 | **668 (đủ)** | 532 (chụp dở) | 519 (chụp dở: 22/41 lượt chương) |
| Token Opus đọc ngữ cảnh | — | 357 tr | 431 tr | 433 tr (dở) | 547 tr (dở) |
| Chấm chương: tổng / tới ĐẠT đầu / sau ĐẠT | 46 / 46 / 0 | 32 / 25 / 7 | 32 / 16 / 16 | 29 / 10 / 19 | 41 / 31 / 10 |
| Chương / trượt lượt đầu | 10 / 10 | 8 / 8 | 9 / 5 | 8 / 2 | 11 / 11 |
| `plan_lint` lượt / trượt | 43 / 11 | 86 / 37 | 104 / 54 | 75 / 32 | 153 / 100 |
| Soi ảnh ghép lượt / trượt; cảnh trượt lượt đầu | 24 / 12; 46% | 24 / 22; 26% | 32 / 18; 72% | 19 / 14; 64% | 36 / 24; 87% |
| Bảng phủ GPT lượt / trượt | — | — | 10 / 10 | 14 / 9 | 12 / 6 |
| Lượt Neon High / phút Gemini | 67 / 306 | 48 / 279 | 53 / 217 | 42 / 185 | 57 / 271 |
| Gỡ cờ (gồm máy tự áp bảng soạn sẵn) / ngoại lệ | 28 / 3 | 18 / 10 | 11 / 4 | 9 / 6 | 13 / 1 |
| `upgrade-core` (luật Sếp / lỗi công cụ / khác) | 0 | 3 | 11 (8/2/1) | 18 (9/7/2) | 22 (10/11/1) |
| Bản cuối Neon High, mọi lượt | 84,3 (ngoại lệ) | 86 → 89,7 → 89,0 | 91,0 → 89,7 | 88,3 | 89 → 91,0 |
| Sàn tư liệu (video / thật) | 79,6% video | 89,1% | 77,1% | 68,1% / 83,1% | 47,8% / 57,9% (sàn hạ 55%) |

### Nhóm lỗi và mức chặn (chi tiết mục 2-3)
| # | Nhóm gốc rễ | Tập | Mức chặn |
|---|---|---|---|
| G1 | Chọn hình sai nghĩa / sai thời điểm; ảnh ghép ĐẠT mà chương trượt | cả 5 | Chặn một phần |
| G2 | Đề thiếu hình đúng nghĩa, bước kiểm cảnh then chốt không được làm | E002, E004, E005 | Còn hở |
| G3 | Luật Sếp và `core/` vào giữa tập | E002-E005 | Chặn một phần |
| G4 | Lỗi công cụ lộ trên tập thật | cả 5 | Chặn một phần |
| G5 | Vòng chấm không hội tụ; trần gỡ cờ sau lần 7 không có hệ quả | cả 5 | Chặn một phần |
| G15 | Chấm lại chương sau ĐẠT (phần thừa nhỏ) | E002-E005 | Chặn một phần |
| G16 | Vòng kịch bản + bảng phủ không hội tụ | E003-E005 | Chặn một phần |
| G17 | Người chấm dao động trên cùng bản | E003-E005 | Còn hở |
| G6 | Phát âm tên | E001, E003-E005 | Chặn một phần |
| G7 | Thumbnail làm lại; vòng sau đăng lệch luật | E002, E004, E005 | Còn hở |
| G8 | Dọn xóa nhầm / ghi đè | E001, E003, E005 | Đã chặn |
| G9 | Quyền worker bị chặn | E003, E004 | Chặn một phần |
| G10 | Ổ / RAM chặn làn | E001, E003-E004 | Chặn một phần |
| G11 | Đo lường và sổ đăng thiếu | cả 5 | Chặn một phần |
| G12 | Tài liệu lệch nhau | thường trực | Chặn một phần |
| G13 | Sổ chung tách theo nhánh | E004, E005 | Chặn một phần |
| G14 | Thư viện nhạc mỏng | E002-E005 | Còn hở |

### Đề xuất chính
- **(A) MrBeast tự quyết** (mục 4.1). Ưu tiên: **A3** chạy khô công cụ v5 trước E006; **A2** phân tích "ảnh ghép ĐẠT, chương trượt" trên 11 phiếu chương E005 rồi mới chọn cách sửa; **A1** bắt buộc và đo bằng khung bảng cảnh then chốt mà la bàn đã đòi; **A4** nâng core giữa tập chỉ cho lỗi chặn; **A14** đo độ dao động người chấm ở E006 trước khi bàn luật quanh ngưỡng; **A5** sửa 15 chỗ tài liệu lệch; **A6** đo lường + sổ đăng bắt buộc; **A9** ổ dưới 30 GB tự dọn đến hạn.
- **(B) Cần Sếp quyết** (mục 4.2): B1 phần cứng / SSD (K1); B2 luật mới mặc định áp từ tập mở sau; B3 ≥ 8 đề mỗi lô (K4); B4 nguyên tắc chung cho đề có sàn ước < 75%; B6 tài khoản thư viện nhạc + quyền dùng chung worker (K5); B7 cho xóa media sớm hơn 12 giờ khi Drive đã đối chiếu và ổ dưới ngưỡng.

### Ước tính (mục 5)
| | Làm thật / tập chuẩn 22-26 ph | Token Opus đọc / tập | Neon High / tập | Sản lượng máy hiện tại |
|---|---|---|---|---|
| Như E003-E005 (chưa sửa) | ~13-18 giờ | 430-550 triệu | 50-65 | ~1/ngày ổn định; 2,2/24 giờ một đợt, giá cao |
| v4 + v5 đã chốt (E006, chưa đo) | 9-12 giờ (v5 tự ước) | 27-65 triệu (giữa 45) | 30-40 | ~1-1,5/ngày |
| v4 + v5 + nhóm A | **8,5-11 giờ** | 25-60 triệu | 28-38 | ~1,5-2/ngày, rủi ro ổ/RAM; **2-2,5/ngày khi có B1** |

---

## 1. Số liệu thật từng tập

### 1.1 Dòng thời gian
| Tập | Mở → kho | Bối cảnh |
|---|---|---|
| E001 | 05/12 02:09 → 18:58 | Bộ máy bản 4/5 đợt 1; xen phiên dựng hệ thống. 3 ngoại lệ (Sếp cho qua ch08 và bản cuối 84,3; Opus cho vs-reference 67,3). |
| E002 | 05/12 15:18 → kho lần 1 ~06/12 03:00; dựng lại theo logo/nhãn/nhịp tới 06/12 19:10; thumbnail làm lại lần 3 ngày 07/12 17:34 sau khi đăng | Luật đổi giữa tập: bỏ câu báo giọng tổng hợp (3 ngoại lệ script-machine), logo R, nhãn kiểu phim tài liệu, thumbnail v5.0 → v5.2 → v5.4. Đã đăng (videoId ở `log.md` dòng 512) nhưng `status.yaml published: ''`. |
| E003 | 06/12 10:16 → 07/12 01:06 | Luồng v3; song song E004, E005; 11 lần nâng core. Hạn xóa media bị rút sớm vì ổ < 20 GB chặn render E004. |
| E004 | 06/12 10:35 → 07/12 10:16 | 18 lần nâng core; id cảnh đổi làm 213/246 cảnh soi lại (sổ lỗi 74); chờ quyết cách tính sàn ~2 giờ (20:53 → 23:07). |
| E005 | 06/12 10:33 → 07/12 18:56 | 22 lần nâng core (23 dòng, 1 dòng ghi lại); sàn hạ 3 lần; chuyển phân vai v5 cho cảnh chưa đạt từ 07/12 11:29 (`log.md` 556); vượt trần gỡ cờ (sổ lỗi 86, nhánh E005). |

### 1.2 Thời gian theo bước (E003, `metrics_E003.yaml`; khoảng chồng nhau vì chạy song song)
| Bước | Khoảng đồng hồ | Lượt cổng / trượt | Token Opus (số MrBeast gán bước, khoảng rộng: tổng 447 tr; đo hẹp 431 tr) |
|---|---|---|---|
| Kịch bản (raw, facts, bảng phủ, qc-script) | 796 ph | 15 / 4 (+30 lượt bảng phủ máy, 10 GPT) | 38 tr |
| Thử tên + giọng | 222 ph | 17 / 9 | 18 tr |
| Kế hoạch cảnh + ảnh ghép | 466 ph | 141 / 76 | **253 tr (57% của 447)** |
| Thumbnail + metadata | 681 ph (xen kẽ) | 14 / 3 | 52 tr |
| Chấm chương | 258 ph | 32 / 11 | 60 tr |
| Bản cuối + chốt | 348 ph | 11 / 0 | 26 tr |
| **Làm thật** | **668 ph** | | |

### 1.3 Thay đổi giữa chừng
- `docs/decisions.md`: 11 dòng quyết định ngày 05/12, **38 dòng ngày 06/12**, 4 dòng ngày 07/12; riêng 06/12 có ít nhất 10 mục "Sếp chốt trực tiếp, hiệu lực ngay". Main: 34 / **151** / 32 commit ngày 05 / 06 / 07.
- `upgrade-core` phân loại tay (`nang-core-theo-loai.txt`): luật Sếp (thumbnail v5.0/v5.2/v5.3/v5.4, KAPITEL, chữ trên hình, chú thích, sa bàn, sàn tính ảnh thật, hạ sàn E005, v5, bản dịch) 27 lần; lỗi công cụ (ảnh ghép vẽ logo, id cảnh, khóa chấm, chặn soi khi chưa chuẩn bị, dò viền, frame-check và sửa báo sai, `speed`, so lặp vùng động, nguồn ảnh, cổng asset) 20 lần; khác (gộp main trước đóng gói, luồng v4) 4 lần.
- Thay đổi chạm `core/remotion` làm mất chữ ký cảnh/chương (sổ lỗi 54, 63, 68 phải `carry`).

### 1.4 Chi phí ngoài Claude (đã biết)
- TTS 8,7-33,8 nghìn ký tự/tập; E003 tạo giọng gấp 1,81 lần kịch bản.
- Gemini 52-82 lượt, 185-306 phút/tập; hạn mức tuần còn 91% sáng 07/12, chưa đo % mỗi tập.
- vidIQ 6-10 lệnh/tập; một vòng thumbnail ~35 credit; credit 629 (06/12) → 204 (07/12 17:34).
- GPT 6.2 sol 122-449 bản ghi/tập.

### 1.5 Giới hạn của số liệu
- Chỉ E003 có metrics đủ; E004, E005 chụp dở. E001 lẫn phiên dựng hệ thống. E002 có dựng lại sau kho.
- 4/5 tập dài 15,4-17,8 phút, ngắn hơn tập chuẩn 22-26 phút; quy đổi ở mục 5 là ước.
- "Đồng hồ" tính từ lượt cổng đầu tới cuối, không gồm quét đề, chờ duyệt, giao kho.
- Gán "tốn bao nhiêu" cho từng nhóm là ước tay, ±30%; quan hệ nhân quả ở G1, G2 (vd E004 ít trượt lượt đầu) là **giả thuyết**, cần đo ở E006-E008.
- Em chạy test core ở worktree này (không có media): `test_labels` 23/24, `test_carry_overlay` và `test_chapter_carry` lỗi `epi is None` trong `render.plan_chunks` (cần `build/` của tập). Fable chưa kiểm lại điểm này.

---

## 2. Lỗi đã gặp, gom theo gốc rễ

| # | Nhóm | Bằng chứng | Tập | Tốn (ước) | Nguyên nhân gốc |
|---|---|---|---|---|---|
| G1 | **Chọn hình sai nghĩa, sai thời điểm, sai trạng thái; ảnh ghép ĐẠT mà chương trượt** | Sổ lỗi 38, 39, 40(42), 47, 53, 58, 64(2), 81, 86; cảnh trượt lượt soi đầu 26-87%; chương trượt lượt đầu 36/46; E005 `qc-chapter_ch01_v1.md`, `ch03_v1` (3 lỗi nặng) sai người/bối cảnh ở cảnh đã qua ảnh ghép | Cả 5 | Kế hoạch cảnh + ảnh ghép 466 ph, 253 tr token (E003); 128 lượt chấm chương tới ĐẠT đầu | Chọn theo mô tả danh mục/mã ảnh thay vì xem khung; một phiên kéo dài 186-251 cảnh ở ~500 nghìn token; vá từng cảnh; chưa rõ vì sao GPT soi ảnh ghép và Neon High lệch nhau |
| G2 | **Đề thiếu hình đúng nghĩa** | E002: Honolulu, Christchurch, Kazakhstan không có hình (53, 58); E004 video 68%, chờ quyết cách tính sàn; E005 sàn hạ 65 → 60 → 55% (06/12 14:10, 23:08; 07/12 06:38) | E002, E004, E005 | E005 153 lượt lint, 32,4 giờ (không chỉ do G2); 3-4 quyết định của Sếp | `topic-compass.md:72` đòi 5-8 cảnh then chốt kèm nguồn hình nhưng không ai kiểm, không đo bằng khung |
| G3 | **Luật Sếp và `core/` vào giữa tập** | 0 / 3 / 11 / 18 / 22 lần nâng core (27 luật Sếp, 20 lỗi công cụ, 4 khác); E002 chờ mở khóa 1,9 giờ (57), dựng lại sau kho (+414 lượt Opus, 132 tr token); mất ĐẠT khi đổi mã bộ mẫu (54, 63, 68) | E002-E005 | 1-3 giờ/tập | Luật Sếp mặc định "hiệu lực ngay"; sửa lỗi công cụ ngay trên tập (G4) |
| G4 | **Lỗi công cụ lộ trên tập thật** | ~30 dòng sổ lỗi: dò viền (33, 35, 73, 76, 82), ảnh ghép (48, 49, 56, 70, 72, 75, 79), id cảnh (74, 78), chữ ký/băm (22, 24, 28, 52, 54, 63, 68, 85), frame-check báo sai (84), lệch tiếng 67 ms (51), meta_check coi ảnh thật là AI (80) | Cả 5 | E003 35 cảnh, E004 122/143 cảnh trượt chỉ vì ảnh ghép thiếu logo; E004 213/246 cảnh soi lại; 20 lần nâng core | Công cụ viết/sửa trong lúc tập chạy; test viết sau khi lỗi lộ; không chạy thử trên dữ liệu tập cũ |
| G5 | **Vòng chấm không hội tụ** | Gỡ cờ 28 / 18 / 11 / 9 / 13 (có lần máy tự áp bảng soạn sẵn, vd E003 `log.md` 56, 72, 319); trần cả tập 6 vượt ở E003 (11), E004 (9), E005 (13), mỗi lần qua MrBeast duyệt đúng thiết kế (`status.py` 732-737, `pipeline.md:247`); chương nhiều nhất 13 lượt (E001 ch08) | Cả 5 | Mỗi gỡ cờ ngoài bảng là một lượt chờ MrBeast | Hệ quả G1, G4, G17; sau lần 7 không có hệ quả thêm |
| G15 | **Chấm lại chương sau ĐẠT** | 52/180 lượt sau ĐẠT đầu; 17 lượt cùng `in_sha` với bản đã ĐẠT, trong đó 12 là lượt xác nhận toàn chương bắt buộc (`rz.py` 330-337, `pipeline.md:246`; 3 trượt), 4 ở E004 sau tạo lại giọng + trộn lại âm (`gates.jsonl` 164, 168 → 169-172), 1 ở E003 ch04; ~16 lượt "ĐẠT rồi trượt" sau đổi cảnh/nâng core | E002-E005 | Phần thừa thật ≤ 5 lượt ≈ 20 phút Gemini trên 3 tập | Nâng core và đổi giọng/âm kéo chấm lại; lượt xác nhận là thiết kế, đang bắt lỗi thật |
| G16 | **Vòng kịch bản + bảng phủ** | `coverage` GPT 10/10, 9/14, 6/12 trượt; `coverage-machine` 30/8, 34/6, 32/14; cổng `script` trượt 2-3 lượt/tập (E005 `log.md` 47: 81 → 91 → 87) | E003-E005 | Bước dài nhất theo đồng hồ (E003 796 ph) | Câu khẳng định cụ thể viết trước khi biết có hình; `coverage_check.md` ghi kết luận từng dòng nhưng không phân loại lỗi |
| G17 | **Người chấm dao động trên cùng bản** | E004 ch00 `in_sha 63df9a008da0`: 85 ĐẠT rồi 79 KHÔNG ĐẠT (`gates.jsonl` 152, 170); E003 ch04 `3b86ac9ead0e` có phạm vi ĐẠT, xác nhận 82 + 1 lỗi nặng; E003 bản cuối 91,0 → 89,7 | E003-E005 | Mỗi lượt gần ngưỡng 85 thêm một vòng | Chưa đo độ dao động của Neon High; ngưỡng đặt khi chưa biết sai số |
| G6 | **Phát âm tên** | Sổ lỗi 7, 34, 37, 46, 71; E001 giọng 11 lượt; E003 thử tên 9 lượt (78 → 40 điểm); E004 5/4; E005 5/3 | E001, E003-E005 | ~1 giờ/tập; TTS gấp 1,8 lần | Đức hóa tên Anh không ổn định; thử chữ gốc trước (34, 71) chưa thành máy |
| G7 | **Thumbnail làm lại; vòng sau đăng lệch luật** | E002 3 bộ (v5.0, v5.2, gđ 3); gđ 3 làm sau < 24 giờ đăng (skill `dang-tai` quy định 48 giờ) và 3 vòng (`log.md` E002 dòng 512 tự ghi "vượt luật 2 vòng"); E004 8 nháp loại; E005 20 lượt cổng thumbnail, 14 trượt | E002, E004, E005 | ~35 credit/vòng; 1-2 giờ/tập | Luật thumbnail 5 bản trong 2 ngày; chưa có CTR thật để hiệu chỉnh điểm (1 điểm dữ liệu, < 24 giờ: chưa phải bằng chứng) |
| G8 | **Dọn xóa nhầm / ghi đè** | Sổ lỗi 40 (`voice.py --redo` ghi đè giọng đã chấm), 77 (prune xóa media người chấm đang dùng → chấm 0), 87 (nhánh E005: prune khớp tiền tố) | E001, E003, E005 | 1 lượt chấm hỏng | Khớp theo tiền tố; không khóa giữa dọn và chấm |
| G9 | **Quyền worker bị chặn** | Sổ lỗi 67; E003 `log.md` 26 (`status.py resume` bị chặn) | E003, E004 | Chờ MrBeast | Quyền chỉ ở repo chính; K5 chưa quyết |
| G10 | **Ổ / RAM chặn làn** | Sổ lỗi 36 (mix.wav 24,6 GB); E003 `log.md` 497 (ổ < 20 GB chặn render E004, rút hạn xóa E003); 07/12: ổ 22 GB, swap 2,7/4 GB, 12 claude + 21 codex | E001, E003-E004 | Một làn dừng chờ ổ; luật 12 giờ bị bẻ | Máy dùng chung; một tập dở 4-15 GB |
| G11 | **Đo lường và sổ đăng thiếu** | Sổ lỗi 61 (mở); `time_min`, `tokens_claude` trống; E002 `published: ''` dù đã đăng (`deliver.py published` có, không ai chạy) | Cả 5 | Không chứng minh được cải tiến | Không bước nào buộc ghi |
| G12 | **Tài liệu lệch nhau** | Sổ lỗi 66; 15 chỗ ở mục 3.2; `doctor --strict` báo 0 | Thường trực | Đọc sai luật | Luật đổi dồn dập, sửa tay nhiều file |
| G13 | **Sổ chung tách theo nhánh** | Cấp trùng mã E004 (pipeline 12.9); `docs/kho.md` main chỉ E001-E003; `music-used.tsv` (nhánh E005) thiếu E004; sổ lỗi 86-87 chỉ ở nhánh E005, trùng số 36 | E004, E005 | Rủi ro trùng nhạc/tư liệu/biến thể; mất bài học | Sổ dùng chung ghi trên nhánh tập |
| G14 | **Thư viện nhạc mỏng** | Sổ nhạc đã dùng: 17 bài khác nhau cho 41 lượt ở 4 tập, 3 bài dùng 4 lần; "Đang chờ" từ 05/12 | E002-E005 | Rủi ro luật cứng 8 | Cần tài khoản Google có kênh YouTube |

---

## 3. Đối chiếu với luồng hiện tại (v4 + v5 + luật mới nhất)

### 3.1 Từng nhóm
| # | Chốt chặn hiện có (đã kiểm có thật) | Còn hở | Mức |
|---|---|---|---|
| G1 | GPT soi ảnh ghép từng cảnh 3-4 khung kèm lời đang đọc, năm sự kiện, chú thích, logo (`contact_sheet.py`); `candidates.py` (tờ ứng viên khung thật), `pack.py`, sổ tay H; `coverage.py` theo câu; `frame_check.py` (lỗi hình học sau render) | Ảnh ghép ĐẠT mà Neon High vẫn trượt 11/11 ở E005: chưa phân tích nguyên nhân; v5 chưa chạy trọn tập; sổ lỗi 86 còn mở | Chặn một phần |
| G2 | `topic-compass.md:72` (5-8 cảnh then chốt kèm nguồn hình); `quet-song`; `coverage.py`; `policy.yaml phu-khong-tu-lieu-hop-phap`; `status.py floor` (phải "Sếp quyết") | Không ai kiểm bước của la bàn; không đo bằng khung; `floor_override` mở đường hạ sàn từng tập | Còn hở |
| G3 | Luật cứng 16 + `core_ver`; V14/M2 gộp main 2 đợt/ngày; `carry --mode code/overlay`; `code_sha(neutral)`, `[optin]` | Luật Sếp đi ngoài nhịp (27 lần); ngoại lệ "lỗi máy chặn tập" dùng cả cho sửa không chặn | Chặn một phần |
| G4 | 29 file test `core/tests`; `doctor.py`; cổng `prep-assets`; `scene_ids.py`; tiền kiểm ảnh ghép (79) | Script v5 chưa chạy trên dữ liệu thật; test carry chưa chạy được ở worktree sạch | Chặn một phần |
| G5 | `status.py resume` chặn cứng từ lần gỡ thứ 7 trừ "MrBeast quyết" + ghi sổ lỗi; caps chương 3 lượt; `sheet_rounds` | Sau lần 7 không có hệ quả thêm (không buộc rà lại nguyên nhân) | Chặn một phần |
| G15 | Lượt xác nhận toàn chương (thiết kế, bắt lỗi thật); sổ lỗi 28 chặn chấm lại bản KHÔNG ĐẠT; `carry` (tay) | Sau nâng core, `carry` phải chạy tay; phần thừa nhỏ | Chặn một phần |
| G16 | V9 bảng phủ chấm lại có phạm vi; V10/M4; V11; v5 `facts_xcheck.py`, sổ tay H.5 | Lý do trượt bảng phủ không phân loại; V9 chưa đo trên tập chạy đủ v4 | Chặn một phần |
| G17 | — | Chưa đo dao động người chấm | Còn hở |
| G6 | `voice.py --audition`, cổng `lexicon`, `core/lexicon-heard.yaml` | Thử chữ gốc trước chưa thành máy | Chặn một phần |
| G7 | `tao-thumbnail` (V6), V5, V5b; `dang-tai` (CTR ngày 7/28, 48 giờ) | Luật sau đăng có nhưng E002 không theo; chưa có bảng CTR so điểm | Còn hở |
| G8 | `rz.review_lock` + `test_review_lock.py` (77); `prune.py` khớp đúng tên + `test_prune_exact.py` (87, main 4d5e22f); chạy thử trước `--apply` | Sao lưu giọng trước `--redo` (40) vẫn tay | Chặn một phần (Fable vòng 3) |
| G9 | V15 `rz.HUB`; v5 `core/runner_perms.yaml`, `runner.py` | K5 chưa quyết; `doctor` báo "thiếu nối tắt: 0" trong khi worktree darter không có `.venv` | Chặn một phần |
| G10 | `config v4.heavy.disk_free_min_gb: 20` (`rz.py` 778, đã chặn thật); `heavy.py`; `doctor.py`; `mix_audio.py` cắt theo mẫu; `deliver.py --purge-due` | Chờ 60 phút rồi vẫn chạy dưới ngưỡng; `--purge-due` chỉ xóa thứ đã tới hạn nên không cứu được lúc ổ đầy (E003 phải rút hạn tay) | Chặn một phần |
| G11 | `status.py metrics` (có `token_claude`); `deliver.py published`; v5 mục 8 chỉ tiêu | Không bước nào buộc ghi; không đo người điều phối/người chạy máy Gemini, Codex | Chặn một phần |
| G12 | `doctor.py --strict` + `v4.retired` | Báo 0 khi còn 15 chỗ | Chặn một phần |
| G13 | `new_episode.py` cấp mã nhìn mọi worktree và nhánh `ep/` | Sổ kho, nhạc, tư liệu đã dùng, sổ lỗi vẫn ghi trên nhánh tập | Chặn một phần |
| G14 | — | Chưa có tài khoản | Còn hở |

### 3.2 Mâu thuẫn giữa các tài liệu (kiểm 07/12; Fable xác nhận M1-M12, thêm M13-M15)
| # | Chỗ lệch | Bản đúng |
|---|---|---|
| M1 | `dung-tap/SKILL.md:25`: chú thích "≤ 6 chữ" | `card-rules.md:63`, `config.yaml captions.words_max: 10`: ≤ 10 chữ, ≤ 70 ký tự |
| M2 | `AGENTS.md:26`: luồng v4 "áp đầy đủ từ E006: … Sonnet chạy vòng máy" | `pipeline.md` 12: từ E006 người chạy máy Neon Medium → Codex → Sonnet |
| M3 | `dung-tap/SKILL.md:53`: "Vòng chương do Sonnet 5.5 chạy (luồng v4)", không ghi E004-E005 | Như M2 |
| M4 | `decisions.md:327`: v5 "Chưa làm: sổ tay đạo diễn, `candidates.py`, `pack.py`…" | Đã có (`core/scripts`, sổ tay H, `pipeline.md` 12.7) |
| M5 | `decisions.md:335`: mục luật sa bàn 07/12 (Sếp chốt) nằm dưới "Đang chờ" (329) | Đã chốt |
| M6 | `pipeline.md` mục 2: Opus Med cho kịch bản, kế hoạch cảnh | v5: Opus High (12.1) |
| M7 | `san-xuat-tap/SKILL.md:67, 70`: "Sonnet chạy vòng chương (v4)", giao kho "Sonnet 5.5 (v4)" không ghi phạm vi | Như M2 |
| M8 | Mô tả skill `giao-kho` dòng 3: "luồng v4: Sonnet 5.5 chạy" | Như M2 |
| M9 | `pipeline.md:278`: ước v4 120-220 triệu token, không ghi đã thay | v5: 27-65 triệu |
| M10 | `AGENTS.md` "Đang chờ": thư viện nhạc "đang 9 bài" | Sổ nhạc đã dùng có 17 bài khác nhau |
| M11 | `AGENTS.md` "Ai điều phối": dòng "Sếp chọn thumbnail… MrBeast trình Sếp" ngay trên dòng v5.4 "không chờ Sếp chọn" | v5.4 |
| M12 | `dung-tap/SKILL.md:56, 58`: "tối đa 2 vòng sửa", sàn 80 cạnh ngưỡng lượt đầu 85 | Ghi rõ: lượt đầu ≥ 85 là mục tiêu, ĐẠT theo `qc-checklist` |
| M13 | `decisions.md:330` "phải xong trước tập thật đầu tiên", `:332` "đang 9 bài" | Đã qua 5 tập; 17 bài |
| M14 | `AGENTS.md`, `san-xuat-tap` (mô tả): "luồng v4 áp đầy đủ từ E006" cùng lúc "v5 áp từ E006" mà không nói phần nào của v4 bị thay | `pipeline.md` 12 (V3 bị thay) |
| M15 | Sổ lỗi: số 36 dùng hai lần; dòng 71, 72, 73, 81 thiếu trạng thái; 86-87 chưa về main | (G13) |

Luật nội dung lớn (sàn 75/75/70, logo 0,80, không nhãn AI, thumbnail v5.4) không lệch giữa AGENTS, hiến pháp, card-rules, title-thumbnail-rules và skill.

---

### 3.3 Mức chặn sau khi áp nhóm A (2026-12-07, MrBeast duyệt; nhánh `idohart1102/raumfahrt-tong-ket-5`)
Mức mới chỉ là mức của chốt chặn máy/luật; số đo thật đến từ E006 (cột cuối).

| # | Đã áp (commit) | Mức sau áp | E006 đo gì |
|---|---|---|---|
| G1 | A2: luật soi hình mục 13 "Khớp lời" (sai người, trạng thái ngược, hình chung cho câu then chốt); bảng nhận diện người `qa/people_refs.jpg` từ ô `person:`; `frame_check` bắt khung chỉ còn nền > 2 s; `plan_lint` kiểm tiếng gốc bằng Whisper và cắt A-B-A cùng cảnh danh mục trong 120 s (lỗi từ E006) (4ef23cd) | Chặn một phần (nhóm sai thời đại/sai người cần nhận diện, cắt lệch nhịp vẫn chỉ người chấm chương thấy) | Tỉ lệ chương trượt lượt đầu (E005 11/11) và số dòng "hình không khớp lời" mỗi chương |
| G2 | A1: bảng cảnh then chốt đo bằng khung thật, bắt buộc mọi đề trong lô, đề thiếu bảng không vào phiếu (`quet-song` bước 3, `topic-compass.md` Bước 3) | Chặn một phần (máy chưa kiểm phiếu; `floor_override` vẫn mở, việc B) | Sàn ước thô ở phiếu so sàn thật sau dựng |
| G3/G15 | A0: `upgrade-core` dò chương chỉ đổi mã bộ mẫu, render lại là máy đo khung (ngưỡng 3,0) và carry; `gemini_run` từ chối chấm lại toàn chương bản đã ĐẠT; A4: `--kind sep\|chan\|cai-tien`, `cai-tien` bị từ chối sau 4b, metrics đếm theo loại trước/sau lần render đầu (bedbf64 + commit nhóm A) | Chặn một phần → gần đủ (luật Sếp đi ngoài nhịp là việc B2) | Số lần nâng sau render đầu theo loại; số chương carry tự động thay vì chấm lại |
| G4 | A3: chạy khô v5 trên bản sao E003/E005, sửa 6 lỗi; test carry bỏ qua khi thiếu build; `render.plan_chunks` báo rõ khi thiếu `episode.json` (bedbf64) | Đã chặn (với dữ liệu cũ; script v5 vẫn chưa chạy trọn một tập thật) | Lỗi công cụ v5 lộ ra ở E006 |
| G5 | A15: từ lần gỡ cờ thứ 7 phải `status.py ra-nguyen-nhan` (rà nguyên nhân cả tập) ghi sau lúc chạm trần, `resume` mới nhận (E006+) | Đã chặn | Số lần gỡ cờ cả tập |
| G6 | A10: thử giọng tên Anh-Mỹ có bản Đức hóa kèm mẫu "chữ gốc" (e9031ed) | Chặn một phần (người nghe vẫn là Neon High) | Số lượt `voice --redo` vì phát âm tên |
| G7 | A8: luật v5.5 mục 2.4 điểm 7 (sửa thumbnail sau đăng ≥ 48 giờ, tối đa 2 vòng, vòng 3 MrBeast duyệt), CTR ngày 7/28 cả 2 phương án (`dong-goi` gđ 3, `dang-tai`); A13 cảnh báo vidIQ < 150 | Chặn một phần (vẫn là luật cho người, máy không đếm vòng) | Bảng CTR so điểm vidIQ sau 5 tập |
| G8 | Sao lưu giọng tự động trước `voice.py --redo` vào `build/voice_before_redo/<giờ>/` (e9031ed) | Đã chặn | — |
| G10 | A9: ổ < 30 GB thì `doctor.py` và hàng đợi nặng tự chạy `deliver.py --purge-due` ở mọi worktree có tập đến hạn | Chặn một phần (chặn cứng < 20 GB và xóa sớm hơn 12 giờ chờ B7) | Số lần ổ dưới 30/20 GB |
| G11 | A6: `deliver.py` chặn khi thiếu `status.yaml metrics` (E006+); `deliver.py published --video-id` bắt buộc | Chặn một phần (chưa đo người điều phối/người chạy máy theo model) | Đủ số đo mọi tập |
| G12 | A5: sửa M1-M15 + 4 chỗ lệch Fable vòng 3; thêm mẫu luật cũ cho `doctor` (e9031ed) | Chặn một phần (mẫu chỉ bắt chỗ đã biết) | — |
| G13 | A7: `ledger_main.py <mã> --push` đưa dòng sổ chung của tập lên main sau giao kho (`giao-kho` bước 6) | Đã chặn (khi bước 6 được chạy) | Sổ chung trên main đủ dòng E006 |
| G16 | A11: `coverage.py --review` ghi cột "Loại lỗi" + dòng đếm theo loại | Chặn một phần | Phân bố loại lỗi bảng phủ |
| G17 | A14: `gemini_run.py --measure` (chấm đủ bản, không ghi cổng, ghi `qa/judge_variance.jsonl`); kế hoạch đo ở `docs/pipeline.md` mục 12 điểm 10 | Còn hở (chưa có số) | Chênh điểm và lỗi nặng trùng/khác của 3-4 chương + 1 kịch bản chấm 2 lần cùng bản |
| Nhóm "người chấm thiếu luật" (sổ lỗi 15, 44, 65, 69, 70, 84) | `gemini_run` dừng khi tờ luật hoặc mục `## …` của vai không có; `doctor` kiểm mục của mọi vai (115d3a6) | Đã chặn (thiếu file/mục); brief mơ hồ vẫn chỉ sửa theo từng ca | — |
| Nhóm "lặp hình" (sổ lỗi 41, 45, 55, 64) | `plan_lint` 3c: cùng cảnh danh mục cắt 2 lần trong 120 s có cảnh khác xen giữa là lỗi từ E006 (E005 bắt 5 cặp dạng cảnh báo) (4ef23cd) | Chặn một phần (lặp khác nguồn cùng nội dung vẫn dựa vào người soi) | Số dòng "lặp hình" ở phiếu chương |

Không áp (nhóm B, chờ Sếp): phần cứng, luật mới áp từ tập sau, đề có sàn ước < 75%, xóa media sớm hơn 12 giờ, lô đề, nhạc, quyền dùng chung; A9 chặn cứng dưới 20 GB chờ B7.

## 4. Đề xuất tối ưu
Không hạ chất lượng; bỏ vòng sửa trước, token sau. Lợi ích ước cho tập chuẩn so với cách chạy E003-E005, ±30%; mọi số ghi "ước" phải đo lại ở E006-E008 (A6).

### 4.1 Nhóm A: MrBeast tự quyết
| # | Việc | Cách làm | Lợi ích ước | Rủi ro chất lượng |
|---|---|---|---|---|
| A0 | **`carry` tự động sau nâng core** (G15; thu hẹp so bản 2) | `status.py upgrade-core` tự chạy `carry --mode code` cho chương có nội dung không đổi (giữ `chapter_carry_check`) và in danh sách chương phải chấm lại. **Không** chặn chấm lại theo `in_sha`: sẽ đụng lượt xác nhận bắt buộc và lượt chấm sau đổi giọng/âm | ~2 lượt/tập (5-10 phút Gemini) + bớt thao tác tay | Thấp, nhờ giữ kiểm carry |
| A1 | **Bắt buộc và đo bằng khung bảng cảnh then chốt mà la bàn đã đòi** (G2; `topic-compass.md:72`) | Mỗi đề trong lô: Neon Low tìm, người chạy máy trích khung, lập 5-8 câu then chốt × hình đúng nghĩa (nguồn, giấy phép, giây dùng được); ghi "sàn ước (thô)". Đề thiếu bảng không vào phiếu trình. Chi phí ~20-30 phút máy mỗi đề, 5-8 giờ máy/tuần | Lộ đề kiểu E005 trước khi Sếp duyệt; là ước thô, không bắt hết lỗ "đúng nghĩa theo câu" | Tăng |
| A2 | **Phân tích "ảnh ghép ĐẠT, chương trượt"** (G1; thay A2 bản 2) | Đọc 11 phiếu `qc-chapter_*_v1` của E005 (và E003, E004); đối chiếu từng lỗi nặng với kết luận soi ảnh ghép của đúng cảnh; xếp loại nguyên nhân (GPT không có ngữ cảnh nhận diện người, lỗi chỉ lộ sau render/trong chuyển động, lỗi do câu lời đổi sau ảnh ghép, Neon High khắt hơn). Rồi mới chọn cách sửa: sửa brief GPT, thêm ảnh tham chiếu nhận diện nhân vật, hay soi bản render | Chưa ước được số lượt cho tới khi có kết quả; một phiên phân tích ~1-2 giờ | Tăng |
| A3 | **Chạy khô v5 trước E006** (G4) | Trên bản sao dữ liệu E003/E005 trong thư mục tạm (symlink, không ghi vào tập): `candidates.py` 2 chương, `pack.py --list` mọi phiên, `roles.py check`, `runner.py settings/cmd` mỗi bước, `facts_xcheck.py`, `gemini_run --role script-vi`; đo token ảnh/trang và cỡ gói; sửa trước khi mở E006. Cho test core chạy được ở worktree sạch | Mỗi lỗi bắt sớm tiết kiệm 1-3 lượt chấm và 1 lần nâng core giữa tập (E004-E005: 7-11 lần/tập do lỗi công cụ) | Không |
| A4 | **Nâng core giữa tập chỉ cho lỗi chặn** (G3; cụ thể hóa V14(b), sau A3) | `status.py upgrade-core` đòi `--kind sep|chan|cai-tien`; `cai-tien` bị từ chối sau bước 4b; `metrics` đếm theo loại | 0,3-1 giờ/tập | Không |
| A5 | **Sửa M1-M15** (G12, G13) | Sửa chữ; thêm mẫu "≤ 6 chữ", "Sonnet chạy vòng máy/vòng chương (v4)" không kèm E004-E005 vào `v4.retired`; `doctor` kiểm `.venv`/`node_modules` mọi worktree; đánh lại số sổ lỗi 36 trùng, điền trạng thái 71-73, 81 | Tránh đọc sai luật | Tăng |
| A6 | **Đo lường + sổ đăng bắt buộc** (G11) | `deliver.py` chặn khi thiếu `metrics` (phút từng bước, lượt/trượt từng cổng, token Claude, phút/lượt của người điều phối và người chạy máy Gemini/Codex, credit vidIQ, TTS); `dang-tai` chạy `deliver.py published` + videoId ngay khi Sếp báo đăng (lệnh đã có) | Điều kiện để biết v5 + A có hiệu quả | Không |
| A7 | **Sổ chung về main khi giao kho** (G13) | `giao-kho` commit riêng `docs/kho.md`, `music-used.tsv`, `footage-used.tsv`, `research/so-dong-goi.md`, dòng sổ lỗi mới lên main | Tránh trùng nhạc/tư liệu/biến thể giữa làn | Tăng (luật cứng 8) |
| A8 | **Theo đúng luật sau đăng, ghi CTR** (G7) | Thumbnail gđ 3 chỉ sau 48 giờ, ≤ 2 vòng; ghi CTR ngày 7/28 của cả 2 phương án vào `research/so-dong-goi.md`; sau 5 tập so CTR với điểm vidIQ/Carbon. Không đặt trần chi | Bớt vòng thumbnail theo điểm chưa kiểm chứng | Tăng |
| A9 | **Ổ dưới 30 GB tự dọn đến hạn** (G10) | `doctor`/`heavy.py`: ổ < 30 GB thì chạy `deliver.py --purge-due` và báo MrBeast. Chặn cứng dưới 20 GB (bỏ "chờ 60 phút rồi vẫn chạy") **chỉ sau khi có B7**, để không dừng làn khi chưa có đường dọn | Giảm số lần ổ chạm ngưỡng | Không |
| A10 | **Thử tên chữ gốc trước** (G6; máy hóa sổ lỗi 34, 71) | `voice.py --audition`: tên Anh/Mỹ thử chữ gốc trước, chỉ Đức hóa khi Neon High nghe sai | Thử tên 5-9 → 2-3 lượt; ~0,5 giờ, ~20% ký tự TTS | Không |
| A11 | **Phân loại lý do trượt bảng phủ** (G16) | `coverage.py` đã ghi kết luận từng dòng (`coverage_check.md`); thêm cột loại (câu không có hình, sai thời điểm, đứng thay cho câu cụ thể…); tổng hợp sau E006-E008 | Chưa ước được; điều kiện để rút bước dài nhất | Không |
| A13 | **Nạp credit vidIQ** (AGENTS: chi không giới hạn, hết báo MrBeast) | Cảnh báo khi < 150; nạp theo nhịp ~60-100 credit/tập (~850-1.400/tuần ở 2 tập/ngày) | Không rơi sang nhánh B chậm hơn | Không |
| A14 | **Đo dao động người chấm** (G17) | Ở E006: chấm 2 lần cùng bản cho 3-4 chương và 1 kịch bản (Neon High), ghi chênh điểm và lỗi nặng trùng/khác. Chỉ sau khi có số mới bàn luật quanh ngưỡng (đổi ngưỡng là việc khác, có thể cần Sếp) | Tốn ~6-8 lượt Neon High một lần; tránh sửa theo nhiễu | Không |
| A15 | **Hệ quả sau lần gỡ cờ thứ 7** (G5) | Từ lần 7: trước khi gỡ tiếp phải có một lượt rà nguyên nhân cả tập (theo A2, A14) ghi `log.md`, không chỉ một dòng sổ lỗi | Bớt vòng vá từng cảnh | Tăng |

Hoãn: tải trước tư liệu cả lô (tới khi có B1, vì ổ 22 GB).

**Tổng ước nhóm A: làm thật −0,5 đến −1,5 giờ mỗi tập** khi chưa có kết quả A2/A14 (A0 ~0,1; A4 0,3-1; A10 0,5; A3 tránh lỗi chưa ước được), **Neon High −2 đến −5 lượt**, token Opus gần như không đổi so với v5. Phần lớn lợi ích lớn hơn phụ thuộc A2 và A14 (hiểu vì sao chương trượt), chỉ ước được sau E006.

### 4.2 Nhóm B: cần Sếp quyết
| # | Việc | Vì sao cần Sếp | Lợi ích | Nếu không làm |
|---|---|---|---|---|
| B1 | **Phần cứng (K1)**: SSD rời 2 TB ngay; để chắc 2 tập/ngày: máy riêng ≥ 32 GB RAM (khuyên 48 GB) | Tiền, phần cứng | Hết chặn ổ/RAM khi 3 làn + render; mở được tải trước tư liệu cả lô | ~1,5-2 tập/ngày với rủi ro dừng làn |
| B2 | **Luật mới mặc định áp từ tập mở sau**; áp cho tập đang làm chỉ khi Sếp ghi rõ | Đổi cách hiệu lực luật Sếp chốt | Bớt 8-10 lần nâng core/tập (27 lần trên 3 tập do luật Sếp) và dựng lại sau kho (E002) | Mỗi đợt luật mới cộng 0,5-2 giờ cho mỗi tập đang chạy |
| B3 | **≥ 8 đề mỗi lô, 2 lô/tuần (K4)** (duyệt đề + tiêu đề cùng lúc đã là V4) | Đề là quyền Sếp | 2 tập/ngày cần 14 đề/tuần; nhịp hiện 10-12 | Làn rảnh chờ đề |
| B4 | **Nguyên tắc chung cho đề có sàn ước < 75%** (từ A1): không trình, hoặc trình kèm phương án minh họa và mức sàn đề nghị để Sếp duyệt một lần cùng đề | Sàn là luật Sếp chốt. Đánh đổi: đề kiểu Apollo có sóng tốt, Sếp đã tự hạ sàn E005 3 lần | Một quyết định thay vì 3-4 lần giữa tập | Lặp E005 |
| B6 | **Tài khoản Google có kênh YouTube cho thư viện nhạc** và **quyền dùng chung worker** `.claude/settings.json` (K5) | Tài khoản/cấu hình thuộc Sếp | Nhạc 40-60 bài; worker không bị chặn lệnh hợp lệ | Rủi ro luật cứng 8; chờ MrBeast |
| B7 | **Cho xóa media sớm hơn 12 giờ** khi video đã trên Drive và đối chiếu dung lượng/md5 xong, và ổ dưới 30 GB | Luật 12 giờ do Sếp duyệt (luật cứng 13) | Hợp thức hóa việc E003 đã phải làm; cho phép chặn cứng ổ < 20 GB (A9) | Lần sau ổ đầy lại phải bẻ luật hoặc dừng làn |

Không đề xuất: hạ ngưỡng chấm, bỏ cổng Neon High hay GPT, nới sàn 75%, gộp cổng có người chấm khác nhau, đặt trần chi.

---

## 5. Ước tính thời gian, token, sản lượng

### 5.1 Một tập chuẩn 22-26 phút
Cơ sở duy nhất đủ là E003 (668 phút làm thật cho 15,4 phút video). Quy đổi tuyến tính ra 22-26 phút được 15,9-18,8 giờ; một phần việc (thumbnail, metadata, giao kho) không tăng theo độ dài nên lấy **~13-18 giờ** (v4 ước v3 12,9-16,9 giờ).

| Kịch bản | Làm thật | Token Opus đọc | Neon High | Cơ sở |
|---|---|---|---|---|
| Như E003-E005 | ~13-18 giờ | 430-550 triệu | 50-65 | E003 đủ + quy đổi |
| v4 + v5 đã chốt (E006) | 9-12 giờ | 27-65 triệu, giữa 45 | 30-40 | `model-roles-v5` mục 5-6, chưa đo |
| v4 + v5 + nhóm A | **8,5-11 giờ** | 25-60 triệu | 28-38 | Mục 4.1: −0,5 đến −1,5 giờ, −2 đến −5 lượt |

Thời gian nằm ở render, Neon High, GPT soi và chờ người; v5 giảm mạnh token nhưng ít giờ. Giờ chỉ giảm thêm khi bớt vòng sửa (cần A2, A14 để biết sửa chỗ nào) và bớt chờ quyết định (B2, B4).

### 5.2 Hai tập/ngày cần gì (một phép tính)
- **Việc**: 2 × 8,5-11 = 17-22 giờ làm thật/ngày. Mỗi làn làm được ~8-10 giờ làm thật/ngày (còn lại là chờ render, chấm, người), nên **cần 2-3 làn** (v4 mục 3.2: 3 làn + MrBeast).
- **Máy là nút chặn**: việc nặng ~2,5 giờ máy/tập qua `heavy.py` → ~5 giờ/ngày, CPU đủ; RAM (3 làn + render ~15,9/16 GB theo v4) và ổ (22 GB, 4-15 GB mỗi tập dở) thì không. Đợt E003-E005 đạt 2,2 tập/24 giờ nhưng đã chạm ngưỡng ổ.
- **Đầu vào**: ≥ 14 đề/tuần đã duyệt cả tiêu đề, có bảng cảnh then chốt (A1 + B3 + B4).
- **Hạn mức**: Gemini mỗi tập ≤ ~7% hạn mức tuần (chưa đo, A6); vidIQ A13; token Claude 2 × 25-60 triệu/ngày, thấp hơn một tập E003 hiện nay.
- **Kết luận**: máy hiện tại + nhóm A: **~1,5-2 tập/ngày**, 2 tập chỉ được khi không có đợt luật mới và ổ được dọn kịp. Thêm B1 (ít nhất SSD 2 TB; chắc chắn với máy ≥ 32 GB) + B2 + B3 + B7: **2-2,5 tập/ngày ổn định** (ước thô).

---

## 6. Việc tiếp theo đề xuất cho MrBeast (thứ tự)
1. A5 (sửa M1-M15, sổ lỗi) + A3 (chạy khô v5, test chạy ở worktree sạch) trước khi mở E006.
2. A2 (phân tích ảnh ghép ĐẠT/chương trượt trên E003-E005) trước khi lập kế hoạch cảnh E006.
3. A0, A4, A9 lên main trong đợt gộp kế tiếp, áp từ E006; A14 chạy trong E006.
4. A1 cho lô đề kế tiếp; trình Sếp B2, B3, B4, B7 cùng lô đề.
5. A6 đo E006-E008, so bảng 5.1; A7, A8, A10, A11, A13, A15 theo nhịp.
6. Trình Sếp B1, B6.

---

## 7. Phiếu Fable 5.2
| Vòng | Bản chấm | Điểm | Phiếu |
|---|---|---|---|
| 1 | commit efc92eb (bản 1) | **71/100**, chưa đạt (6 nặng, 6 vừa, 4 nhẹ) | `research/retro-e001-e005-fable-v1.md` |
| 2 | commit 900a656 (bản 2) | **77/100**, chưa đạt (2 nặng, 6 vừa, 3 nhẹ) | `research/retro-e001-e005-fable-v2.md` |
| 3 | commit bc43125 (bản 3, sau vòng sửa cuối) | **84/100, ĐẠT** (0 nặng, 4 vừa, 6 nhẹ) | `research/retro-e001-e005-fable-v3.md` |

**Lưu ý còn mở theo vòng 3** (không sửa thêm vì đã hết 2 vòng sửa; MrBeast đọc trước khi làm A0, A4 và trình B2):
- G17: chỉ 2 cặp cùng bản (E004 ch00 85 → 79, E003 ch04); E003 bản cuối và kịch bản E005 là khác bản; "±6 điểm" chưa có cơ sở, chờ A14 đo.
- A0: chữ ký chương đã gồm tiếng (`sigs.py` 137-170); 4 lượt E004 cùng `in_sha` là chấm lại đúng bản không đổi (một lượt lật 85 → 79). Nên thêm: `gemini_run.py` từ chối chấm lại toàn chương bản đã ĐẠT, trừ lượt xác nhận `--full` sau lượt có phạm vi.
- Kết luận 3, G3, B2, A4: đang đếm số lần nâng core, chưa tách trước/sau lần render đầu (nhiều lần nâng khi chưa có cache, V14(b) cho phép); các số giờ của G3/B2/A4 chưa có cơ sở; A4 không có lần nào thuộc loại "cải tiến" trong dữ liệu.
- Thiếu 2 nhóm: người chấm thiếu luật / brief mơ hồ (sổ lỗi 15, 44, 65, 69, 70, 84) và lặp hình (41, 45, 55, 64); nên đưa "brief người chấm" vào A2.
- Nhẹ: G8 nên là "Chặn một phần" (sao lưu trước `--redo` còn tay); thêm vào A5: hiến pháp "5.4" ở AGENTS so `channel-dna.md` "5.5", `dong-goi/SKILL.md:14` ghi luật v5.0, `quet-song/SKILL.md:15` "ít nhất 7 đề mỗi tuần (1 tập/ngày)"; "luật 2 vòng" thumbnail gđ 3 chưa thấy trong file luật nào (chỉ log E002 tự ghi); bộ đếm trần G5 gồm cả ngoại lệ; `vs-reference` E002 73,3/72,7, E003 73,7/75,3, E004-E005 không chạy (chỉ bắt buộc 3 tập đầu); "8-10 giờ làm thật mỗi làn/ngày" là ước (E003: ~45% đồng hồ là làm thật).

Sửa theo vòng 1: thêm G15, G16; A2 bỏ tự chấm; G10 theo `config v4.heavy`; nguồn sổ lỗi 86/87; ước tính một phép tính; đường cơ sở chỉ E003; số nâng core E003, số lần hạ sàn; G5 vượt trần ở 3 tập; xếp lại A8/B5/A11/A4/B3; ghi giả thuyết; sổ lỗi 40, 29 file test, 57% của 447, mọi lượt bản cuối, M7-M12.

Sửa theo vòng 2 (em kiểm lại bằng `rz.py` 330-337, `status.py` 728-737, `contact_sheet.py` 1-6, `pipeline.md` 246-247 và phân loại tay từng dòng nâng core trước khi sửa):
| Lỗi Fable vòng 2 | Sửa |
|---|---|
| N1 G15/A0 coi 17 lượt cùng bản là thừa | Tách 12 lượt xác nhận bắt buộc (3 trượt), 4 sau đổi giọng/âm, 1 khác; A0 thu hẹp còn `carry` tự động, không chặn theo `in_sha`; ước lại ~2 lượt/tập |
| N2 A2 trùng `sheet-run`; G1 nêu thiếu chốt chặn | A2 thành phân tích "ảnh ghép ĐẠT, chương trượt"; G1 ghi đúng chốt chặn ảnh ghép; bỏ số 8-12 lượt |
| V3 G5 trần có chặn cứng | G5 → Chặn một phần; thêm A15 (hệ quả sau lần 7) |
| V4 tách lý do nâng core bằng từ khóa | Phân loại tay: 27 luật Sếp / 20 công cụ / 4 khác; sửa kết luận 3, B2, A3 |
| V5 thiếu nhóm người chấm dao động | Thêm G17, A14 |
| V6 đường cơ sở và tổng A lệch | Cơ sở 13-18 giờ; một bộ số A (−0,5 đến −1,5 giờ, −2 đến −5 lượt) dùng chung mục 4.1, 5.1 |
| V7 A9 chưa giải sự cố | A9 chỉ tự dọn; chặn cứng sau B7 (mới: xóa sớm có điều kiện) |
| V8 G2/A1 mô tả sai luật; "v5 chưa chạy" mâu thuẫn | Viết lại theo `topic-compass.md:72`; ghi E005 chạy v5 từ ch08 |
| Nhẹ | `tom-tat-so.txt` sửa số E003; E005 22 lần; Gemini 52-82; bỏ trích sai file luật 2 vòng; A6, A11 ghi phần đã có; M13-M15 |
