# Tổng kết 5 tập đầu (E001-E005) và kiểm luồng mới (v4 + phân vai v5)
Người viết: Opus 5.5 (worker phân tích, effort High), 2026-12-07. Việc chỉ đọc: không sửa `core/`, docs, skill; không dựng; không xóa gì.
Ưu tiên khi đánh đổi (Sếp đặt): **chất lượng > thời gian > token**. Mục tiêu sản lượng: tối thiểu 2 tập/ngày.
Trạng thái: **bản 2**, sửa theo phiếu Fable 5.2 vòng 1 (71/100, `research/retro-e001-e005-fable-v1.md`). Bảng sửa ở mục 7.

**Nguồn dữ liệu** (đọc tại nhánh/worktree của từng tập, vì main chỉ có E001-E003):
- Sổ cổng `qa/gates.jsonl`, lượt Gemini `qa/gemini_runs.jsonl`, `status.yaml`, `log.md` của E001 (worktree leatherjacket), E002 (pollock, nhánh `ep/E002-starfish-prime-1962`), E003 (wahoo, `ep/E003-hubble-spiegel`), E004 (tuna, `idohart1102/ep-e004-san-xuat`), E005 (leatherjacket, `ep/E005-apollo11-landung`).
- `docs/error-log.md`: trên main/nhánh này 86 dòng, đánh số tới 85 (số 36 dùng hai lần); **dòng 86, 87 chỉ có trên nhánh E005** (`leatherjacket/docs/error-log.md`). Bản này trích "sổ lỗi 86, 87" theo nhánh E005.
- `docs/decisions.md`, `docs/pipeline.md` mục 11-12, `AGENTS.md`, 12 skill, `research/pipeline-v4-proposal.md`, `research/model-roles-v5.md` và `research/model-roles-v5-data/metrics_E00x.yaml` (token Claude, phút làm thật), `git log` main và nhánh tập, `doctor.py --strict` (chạy 07/12, chỉ đọc), `df`, `vm_stat`, `core/config.yaml`.
- Bảng tự đếm: `research/retro-e001-e005-data/gates-5-tap.txt`, `tom-tat-so.txt`, `cham-lai-sau-dat.txt` (script `agg_gates.py`).

---

## Tóm tắt một trang

### Kết luận chính
1. **5 tập đều vào kho, điểm bản cuối nằm ở 84-91** (lượt cuối: 84,3 / 89,0 / 89,7 / 88,3 / 91,0; mọi lượt ở bảng số). Giá của chất lượng là vòng chấm: **180 lượt chấm chương cho 46 chương**, trong đó **128 lượt để tới lần ĐẠT đầu** và **52 lượt chấm lại chương đã ĐẠT** (17 lượt chấm lại đúng bản đã ĐẠT, cùng `in_sha`: thừa hoàn toàn).
2. **Gốc rễ chất lượng là chọn hình** (cảnh trượt lượt soi đầu 26% → 72% → 64% → 87% ở E002-E005; chương trượt lượt chấm đầu 36/46). v5 có lời giải đúng hướng (tờ ứng viên khung thật, một phiên mỗi chương, sổ tay đạo diễn) **nhưng chưa chạy trên tập nào**; không có bước người khác soi tờ khung đã render kèm câu lời trước khi tới Neon High.
3. **Gốc rễ thời gian là thay đổi giữa tập**: `upgrade-core` 11 / 18 / 23 lần ở E003 / E004 / E005. Đếm theo lý do ghi trong `log.md`: lần có nhắc "Sếp" 8 / 8 / 7, còn lại (0 / 10 / 16) là sửa lỗi công cụ hoặc thay đổi của MrBeast. Tức **ở E004-E005 phần lớn là lỗi công cụ lộ ra trên tập thật** (~30 dòng sổ lỗi), không phải luật Sếp.
4. **Đề thiếu hình đúng nghĩa**: E005 Apollo 11 xin Sếp hạ sàn 3 lần (65% → 60% → 55%), tập dài nhất (32,4 giờ đồng hồ, 153 lượt lint). Lần hạ đầu 3,5 giờ sau khi mở tập (ở bảng phủ), nên vấn đề không phải "phát hiện muộn" mà là đề được duyệt khi chưa có số đo; la bàn đề chỉ đòi "đủ ~75%" bằng phán đoán.
5. **Vòng kịch bản + bảng phủ là bước dài nhất theo đồng hồ** (E003 796 phút): cổng `coverage` GPT trượt 10/10 (E003), 9/14 (E004), 6/12 (E005); người chấm kịch bản đổi lỗi nặng mỗi lượt (E005 81 → 91 → 87).
6. **Tài nguyên đã từng chặn làn**: ổ dưới 20 GB chặn render E004, MrBeast phải rút hạn xóa E003 xuống sớm hơn luật 12 giờ (E003 `log.md` dòng 497). Hàng đợi nặng chờ quá 60 phút thì vẫn chạy (`config.yaml v4.heavy.wait_max_min`). Ổ 07/12 còn 22 GB, swap 2,7/4 GB khi không render.
7. **Đo lường thiếu**: `time_min` trống, `tokens_claude: null` ở cả 5 `status.yaml`; số "làm thật" E004/E005 chụp khi mới khoảng nửa vòng chương, nên **chỉ E003 có đường cơ sở đủ**. E002 đã đăng nhưng `published: ''`.
8. **2 tập/ngày**: một đợt thật (E003-E005 song song) giao 3 tập trong 32,7 giờ ≈ 2,2 tập/24 giờ trên máy hiện tại, kèm 33 lần gỡ cờ, 3 lần hạ sàn và ổ chạm ngưỡng. Nút chặn là máy (RAM/ổ, hàng đợi việc nặng), đầu vào đề, và vòng sửa, không phải số làn. Luồng v4 + v5 **chưa đủ** để không lặp lỗi: chặn tốt lỗi máy cũ, có hướng đúng cho chọn hình và token, nhưng còn hở ở chấm lại sau ĐẠT, công cụ mới chưa chạy khô, đề chưa đo hình, và soi khung render trước Neon High.

### Số liệu 5 tập
| | E001 | E002 | E003 | E004 | E005 |
|---|---|---|---|---|---|
| Đề | Apollo 8 | Starfish Prime | Hubble | Skylab 4 | Apollo 11 hạ cánh |
| Độ dài video | 17,8 ph | 17,2 ph | 15,4 ph | 16,8 ph | 21,7 ph |
| Đồng hồ (lượt cổng đầu → cuối) | 16,8 giờ | 27,9 giờ (gồm dựng lại sau kho) | 14,8 giờ | 23,7 giờ | 32,4 giờ |
| Làm thật (metrics, phút) | 551 | 534 | **668 (đủ)** | 532 (chụp dở) | 519 (chụp dở: 22/41 lượt chương, 12/36 ảnh ghép) |
| Token Opus đọc ngữ cảnh | — | 357 tr | 431 tr | 433 tr (dở) | 547 tr (dở) |
| Chấm chương: tổng / tới ĐẠT đầu / sau ĐẠT (cùng bản) | 46 / 46 / 0 | 32 / 25 / 7 (0) | 32 / 16 / 16 (8) | 29 / 10 / 19 (7) | 41 / 31 / 10 (2) |
| Chương / trượt lượt đầu | 10 / 10 | 8 / 8 | 9 / 5 | 8 / 2 | 11 / 11 |
| `plan_lint` lượt / trượt | 43 / 11 | 86 / 37 | 104 / 54 | 75 / 32 | 153 / 100 |
| Soi ảnh ghép lượt / trượt; cảnh trượt lượt đầu | 24 / 12; 46% | 24 / 22; 26% | 32 / 18; 72% | 19 / 14; 64% | 36 / 24; 87% |
| Bảng phủ GPT lượt / trượt | — | — | 10 / 10 | 14 / 9 | 12 / 6 |
| Lượt Neon High / phút Gemini | 67 / 306 | 48 / 279 | 53 / 217 | 42 / 185 | 57 / 271 |
| Gỡ cờ (gồm máy tự áp bảng soạn sẵn) / ngoại lệ | 28 / 3 | 18 / 10 | 11 / 4 | 9 / 6 | 13 / 1 |
| `upgrade-core` (nhắc "Sếp" / khác) | 0 | 3 | 11 (8 / 3) | 18 (8 / 10) | 23 (7 / 16) |
| Bản cuối Neon High, mọi lượt | 84,3 (ngoại lệ) | 86 → 89,7 → 89,0 | 91,0 → 89,7 | 88,3 | 89 → 91,0 |
| Sàn tư liệu (video / thật) | 79,6% video | 89,1% | 77,1% | 68,1% / 83,1% | 47,8% / 57,9% (sàn hạ 55%) |

### Nhóm lỗi và mức chặn (chi tiết mục 2-3)
| # | Nhóm gốc rễ | Tập | Mức chặn |
|---|---|---|---|
| G1 | Chọn hình sai nghĩa / sai thời điểm | cả 5 | Chặn một phần |
| G2 | Đề thiếu hình đúng nghĩa, duyệt khi chưa đo | E002, E004, E005 | Còn hở |
| G3 | Thay đổi `core/` và luật giữa tập | E002-E005 | Chặn một phần |
| G4 | Lỗi công cụ lộ trên tập thật | cả 5 | Chặn một phần |
| G5 | Vòng chấm không hội tụ, trần gỡ cờ không có hiệu lực | cả 5 | Còn hở |
| **G15** | **Chấm lại chương đã ĐẠT** (52/180 lượt) | E002-E005 | **Còn hở** |
| **G16** | **Vòng kịch bản + bảng phủ không hội tụ** | E003-E005 | **Chặn một phần** |
| G6 | Phát âm tên | E001, E003-E005 | Chặn một phần |
| G7 | Thumbnail làm lại; vòng sau đăng lệch luật | E002, E004, E005 | Còn hở |
| G8 | Dọn xóa nhầm / ghi đè | E001, E003, E005 | Đã chặn |
| G9 | Quyền worker bị chặn | E003, E004 | Chặn một phần |
| G10 | Ổ / RAM chặn làn | E001, E003-E004 | Chặn một phần |
| G11 | Đo lường và sổ đăng thiếu | cả 5 | Chặn một phần |
| G12 | Tài liệu lệch nhau | thường trực | Chặn một phần |
| G13 | Sổ chung tách theo nhánh (kho, nhạc, sổ lỗi, mã tập) | E004, E005 | Chặn một phần |
| G14 | Thư viện nhạc mỏng | E002-E005 | Còn hở |

### Đề xuất chính
- **(A) MrBeast tự quyết**, 12 mục (mục 4.1). Ưu tiên: **A0** chặn chấm lại bản đã ĐẠT + `carry` mặc định sau nâng core; **A3** chạy khô công cụ v5 trước E006; **A2** GPT soi tờ khung render kèm câu lời trước Neon High; **A4** tách "lỗi chặn" và "cải tiến" khi nâng core; **A5** sửa 12 chỗ tài liệu lệch; **A6** đo lường + sổ đăng bắt buộc; **A9** ổ: dưới 30 GB tự dọn đến hạn, dưới 20 GB chặn cứng; **A1** phiếu đề có bảng cảnh then chốt đo bằng khung (ước thô); **A13** nạp credit vidIQ khi < 150.
- **(B) Cần Sếp quyết**, 5 mục (mục 4.2): B1 phần cứng / SSD (K1); B2 luật mới mặc định áp từ tập mở sau; B3 ≥ 8 đề mỗi lô (K4); B4 nguyên tắc chung cho đề có sàn dự kiến < 75%; B6 tài khoản thư viện nhạc + quyền dùng chung worker (K5).

### Ước tính (mục 5)
| | Làm thật / tập chuẩn 22-26 ph | Token Opus đọc / tập | Sản lượng máy hiện tại |
|---|---|---|---|
| Như E003-E005 (chưa sửa) | ~11-15 giờ (E003 đủ: 11,1 giờ cho 15,4 ph; v4 ước v3 12,9-16,9) | 430-550 triệu | ~1/ngày ổn định; 2,2/24 giờ một đợt, giá cao |
| v4 + v5 đã chốt (E006, chưa đo) | 9-12 giờ (v5 tự ghi) | 27-65 triệu (giữa 45) | ~1-1,5/ngày |
| v4 + v5 + nhóm A | **8-10,5 giờ** | **25-55 triệu (giữa 38)** | ~1,5-2/ngày, rủi ro ổ/RAM; **2-2,5/ngày khi có B1** |

---

## 1. Số liệu thật từng tập

### 1.1 Dòng thời gian
| Tập | Mở → kho | Bối cảnh |
|---|---|---|
| E001 | 05/12 02:09 → 18:58 | Bộ máy bản 4/5 đợt 1; xen phiên dựng hệ thống. 3 ngoại lệ (Sếp cho qua ch08 và bản cuối 84,3; Opus cho vs-reference 67,3). |
| E002 | 05/12 15:18 → kho lần 1 ~06/12 03:00; dựng lại theo logo/nhãn/nhịp tới 06/12 19:10; thumbnail làm lại lần 3 ngày 07/12 17:34 sau khi đăng | Luật đổi giữa tập: bỏ câu báo giọng tổng hợp (3 ngoại lệ script-machine), logo R, nhãn kiểu phim tài liệu, thumbnail v5.0 → v5.2 → v5.4. Đã đăng (videoId ở `log.md` dòng 512) nhưng `status.yaml published: ''`. |
| E003 | 06/12 10:16 → 07/12 01:06 | Luồng v3; song song E004, E005; 11 lần nâng core. Hạn xóa media bị rút sớm vì ổ < 20 GB chặn render E004. |
| E004 | 06/12 10:35 → 07/12 10:16 | 18 lần nâng core; id cảnh đổi làm 213/246 cảnh soi lại (sổ lỗi 74); chờ quyết cách tính sàn ~2 giờ (20:53 → 23:07). |
| E005 | 06/12 10:33 → 07/12 18:56 | 23 lần nâng core; sàn hạ 3 lần; chạy phân vai v5 một phần từ ch08; vượt trần gỡ cờ (sổ lỗi 86, nhánh E005). |

### 1.2 Thời gian theo bước (E003, `metrics_E003.yaml`; khoảng chồng nhau vì chạy song song)
| Bước | Khoảng đồng hồ | Lượt cổng / trượt | Token Opus (số MrBeast gán bước, khoảng rộng hơn: tổng 447 tr; đo hẹp 431 tr) |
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
- `upgrade-core` mỗi tập (dòng sự kiện trong `log.md`, khác core cũ): E002 3, E003 11, E004 18, E005 23. Lý do có nhắc "Sếp" chiếm 8/11, 8/18, 7/23; phần còn lại là sửa lỗi máy (id cảnh, khóa chấm, dò viền, ảnh ghép vẽ logo, plan_lint đọc `speed`, so lặp vùng động, trường nguồn ảnh...) và thay đổi của MrBeast.
- Thay đổi chạm `core/remotion` làm mất chữ ký cảnh/chương (sổ lỗi 54, 63, 68 phải `carry`).

### 1.4 Chi phí ngoài Claude (đã biết)
- TTS 8,7-33,8 nghìn ký tự/tập; E003 tạo giọng gấp 1,81 lần kịch bản.
- Gemini 54-86 lượt, 185-306 phút/tập; hạn mức tuần còn 91% lúc 07/12 sáng, chưa đo % mỗi tập.
- vidIQ 6-10 lệnh/tập; một vòng thumbnail ~35 credit; credit 629 (06/12) → 204 (07/12 17:34).
- GPT 6.2 sol 122-449 bản ghi/tập.

### 1.5 Giới hạn của số liệu
- Chỉ E003 có metrics đủ; E004, E005 chụp dở (E005 mới 22/41 lượt chương, 107/153 lint). E001 lẫn phiên dựng hệ thống. E002 có dựng lại sau kho.
- 4/5 tập dài 15,4-17,8 phút, ngắn hơn tập chuẩn 22-26 phút; quy đổi ở mục 5 là ước.
- "Đồng hồ" tính từ lượt cổng đầu tới cuối, không gồm quét đề, chờ duyệt, giao kho.
- Gán "tốn bao nhiêu" cho từng nhóm là ước tay, ±30%; quan hệ nhân quả ở G1, G2 (vd E004 ít trượt lượt đầu nhờ trích khung trước khi chấm) là **giả thuyết từ một điểm dữ liệu**, cần đo ở E006-E008.

---

## 2. Lỗi đã gặp, gom theo gốc rễ

| # | Nhóm | Bằng chứng | Tập | Tốn (ước) | Nguyên nhân gốc |
|---|---|---|---|---|---|
| G1 | **Chọn hình sai nghĩa, sai thời điểm, sai trạng thái** | Sổ lỗi 38, 39, 40(42), 47, 53, 58, 64(2), 81, 86; cảnh trượt lượt soi đầu 26-87%; chương trượt lượt đầu 36/46 | Cả 5 | Kế hoạch cảnh + ảnh ghép 466 ph, 253 tr token (E003); 128 lượt chấm chương tới ĐẠT đầu | Chọn theo mô tả danh mục/mã ảnh thay vì xem khung; một phiên kéo dài 186-251 cảnh ở ~500 nghìn token; vá từng cảnh theo phiếu |
| G2 | **Đề thiếu hình đúng nghĩa, duyệt khi chưa đo** | E002: Honolulu, Christchurch, Kazakhstan không có hình (53, 58); E004 video 68%, chờ quyết cách tính sàn; E005 sàn hạ 65 → 60 → 55% (06/12 14:10, 23:08; 07/12 06:38) | E002, E004, E005 | E005 153 lượt lint, 32,4 giờ (không chỉ do G2); 3-4 quyết định của Sếp | La bàn đề đòi "~75%" bằng phán đoán; đếm giây theo nguồn chưa đủ, phải đếm hình đúng nghĩa theo câu |
| G3 | **Thay đổi `core/`, luật giữa tập** | 0 / 3 / 11 / 18 / 23 lần nâng core; E002 chờ mở khóa 1,9 giờ (57), dựng lại sau kho (+414 lượt Opus, 132 tr token); mất ĐẠT khi đổi mã bộ mẫu (54, 63, 68) | E002-E005 | 1-3 giờ/tập | Hai nguồn: luật Sếp "hiệu lực ngay" (khoảng 1/3-2/3 tùy tập) và sửa lỗi công cụ ngay trên tập (G4); luật cứng 16 có cửa ngoại lệ dùng thường xuyên |
| G4 | **Lỗi công cụ lộ trên tập thật** | ~30 dòng sổ lỗi: dò viền (33, 35, 73, 76, 82), ảnh ghép (48, 49, 56, 70, 72, 75, 79), id cảnh (74, 78), chữ ký/băm (22, 24, 28, 52, 54, 63, 68, 85), frame-check báo sai (84), lệch tiếng 67 ms (51), meta_check coi ảnh thật là AI (80) | Cả 5 | E003 35 cảnh, E004 122/143 cảnh trượt chỉ vì ảnh ghép thiếu logo; E004 213/246 cảnh soi lại | Công cụ viết/sửa trong lúc tập chạy; test viết sau khi lỗi lộ; không chạy thử trên dữ liệu tập cũ |
| G5 | **Vòng chấm không hội tụ** | Gỡ cờ 28 / 18 / 11 / 9 / 13 (có lần máy tự áp bảng soạn sẵn, vd E003 `log.md` 56, 72, 319); trần cả tập 6 (từ E003) bị vượt ở **E003 (11), E004 (9), E005 (13)**: `status.py` chỉ in lưu ý; chương nhiều nhất 13 lượt (E001 ch08) | Cả 5 | Mỗi gỡ cờ ngoài bảng là một lượt chờ MrBeast/Sếp | Hệ quả G1, G4, G15; trần không có hệ quả máy |
| G15 | **Chấm lại chương đã ĐẠT** | 52/180 lượt sau ĐẠT đầu (E002 7, E003 16, E004 19, E005 10); **17 lượt cùng `in_sha` với bản đã ĐẠT** (E003 8, E004 7, E005 2; vd E004 `gates.jsonl` ch01 `63340e912deb` 92 rồi 92); ~16 lượt "ĐẠT rồi trượt" sau đổi cảnh/nâng core | E002-E005 | ~52 × 3,5 ph Neon High ≈ 3 giờ Gemini + sửa/render | Sổ lỗi 28 chỉ chặn chấm lại bản KHÔNG ĐẠT; nâng core đổi chữ ký chương, `carry` phải chạy tay |
| G16 | **Vòng kịch bản + bảng phủ** | `coverage` GPT 10/10, 9/14, 6/12 trượt; `coverage-machine` 30/8, 34/6, 32/14; cổng `script` trượt 2-3 lượt/tập, lỗi nặng đổi mỗi lượt (E005 `log.md` 47: 81 → 91 → 87) | E003-E005 | Bước dài nhất theo đồng hồ (E003 796 ph) | Câu khẳng định cụ thể viết trước khi biết có hình; lý do trượt bảng phủ không được ghi theo loại |
| G6 | **Phát âm tên** | Sổ lỗi 7, 34, 37, 46, 71; E001 giọng 11 lượt; E003 thử tên 9 lượt (78 → 40 điểm); E004 5/4; E005 5/3 | E001, E003-E005 | ~1 giờ/tập; TTS gấp 1,8 lần | Đức hóa tên Anh không ổn định; sổ lỗi 71 (thử chữ gốc trước) thiếu trạng thái, chưa thành máy |
| G7 | **Thumbnail làm lại; vòng sau đăng lệch luật** | E002 3 bộ (v5.0, v5.2, gđ 3); gđ 3 làm sau < 24 giờ đăng trong khi `dang-tai` quy định 48 giờ, chạy 3 vòng vượt luật 2 vòng; E004 8 nháp loại; E005 20 lượt cổng thumbnail, 14 trượt | E002, E004, E005 | ~35 credit/vòng; 1-2 giờ/tập | Luật thumbnail 5 bản trong 2 ngày; chưa có CTR thật để hiệu chỉnh điểm vidIQ/Carbon (1 điểm dữ liệu, < 24 giờ: chưa phải bằng chứng) |
| G8 | **Dọn xóa nhầm / ghi đè** | Sổ lỗi 40 (`voice.py --redo` ghi đè giọng đã chấm), 77 (prune xóa media người chấm đang dùng → chấm 0), 87 (nhánh E005: prune khớp tiền tố) | E001, E003, E005 | 1 lượt chấm hỏng | Khớp theo tiền tố; không khóa giữa dọn và chấm |
| G9 | **Quyền worker bị chặn** | Sổ lỗi 67; E003 `log.md` 26 (`status.py resume` bị chặn) | E003, E004 | Chờ MrBeast | Quyền chỉ ở repo chính; K5 chưa quyết |
| G10 | **Ổ / RAM chặn làn** | Sổ lỗi 36 (mix.wav 24,6 GB); E003 `log.md` 497 (ổ < 20 GB chặn render E004, rút hạn xóa E003); 07/12: ổ 22 GB, swap 2,7/4 GB, 12 claude + 21 codex | E001, E003-E004 | Một làn dừng chờ ổ; luật 12 giờ bị bẻ | Máy dùng chung; một tập dở 4-15 GB; hàng đợi nặng chờ 60 phút rồi vẫn chạy |
| G11 | **Đo lường và sổ đăng thiếu** | Sổ lỗi 61 (mở); `time_min`, `tokens_claude` trống; E002 `published: ''` dù đã đăng | Cả 5 | Không chứng minh được cải tiến; không đọc được số sau đăng | Không bước nào buộc ghi |
| G12 | **Tài liệu lệch nhau** | Sổ lỗi 66; 12 chỗ ở mục 3.2; `doctor --strict` báo 0 | Thường trực | Đọc sai luật | Luật đổi dồn dập, sửa tay nhiều file |
| G13 | **Sổ chung tách theo nhánh** | Cấp trùng mã E004 (pipeline 12.9); `docs/kho.md` main chỉ E001-E003; `music-used.tsv` (nhánh E005) thiếu E004; sổ lỗi 86-87 chỉ ở nhánh E005, trùng số 36 | E004, E005 | Rủi ro trùng nhạc/tư liệu/biến thể; mất bài học | Sổ dùng chung ghi trên nhánh tập |
| G14 | **Thư viện nhạc mỏng** | Sổ nhạc đã dùng: 17 bài khác nhau cho 41 lượt ở 4 tập, 3 bài dùng 4 lần; "Đang chờ" từ 05/12 | E002-E005 | Rủi ro luật cứng 8 | Cần tài khoản Google có kênh YouTube |

---

## 3. Đối chiếu với luồng hiện tại (v4 + v5 + luật mới nhất)

### 3.1 Từng nhóm
| # | Chốt chặn hiện có (đã kiểm có thật) | Còn hở | Mức |
|---|---|---|---|
| G1 | `candidates.py` (tờ ứng viên khung thật), `pack.py` (≤ 60 nghìn token), sổ tay H, `coverage.py` theo câu, `frame_check.py` (từ E004), GPT soi ảnh ghép | Chưa tập nào chạy v5; E005 có `frame-check` (79 lượt) vẫn trượt 11/11 chương lượt đầu: `frame_check` chỉ bắt lỗi hình học (đen, cắt mép), không bắt hình lệch lời; không người soi nào xem khung **đã render** cạnh câu lời trước Neon High; sổ lỗi 86 còn mở | Chặn một phần |
| G2 | La bàn đề bước 4, mục 72; `quet-song`; `coverage.py`; `policy.yaml phu-khong-tu-lieu-hop-phap`; `status.py floor` (phải "Sếp quyết") | Không có bảng cảnh then chốt đo bằng khung trước khi trình đề; `floor_override` mở đường hạ sàn từng tập | Còn hở |
| G3 | Luật cứng 16 + `core_ver`; V14/M2 gộp main 2 đợt/ngày; `carry --mode code/overlay`; `code_sha(neutral)`, `[optin]` | V14(b) đã có nhịp cho thay đổi không do Sếp, nhưng ngoại lệ "lỗi máy chặn tập" bị dùng cho cả sửa không chặn; luật Sếp đi ngoài nhịp | Chặn một phần |
| G4 | 29 file test `core/tests`; `doctor.py`; cổng `prep-assets`; `scene_ids.py`; tiền kiểm ảnh ghép (79) | Script v5 chưa chạy trên dữ liệu thật; 2/3 test trượt ghi ngày 06/12 (`test_carry_overlay`, `test_chapter_carry`) không chạy được ở worktree sạch (`epi is None`, cần `build/` của tập), `test_labels` 23/24 | Chặn một phần |
| G5 | `v3.unflag_max` 6; caps chương 3 lượt; `sheet_rounds` | Trần chỉ in lưu ý (`status.py`), vượt ở 3/3 tập từ E003 | Còn hở |
| G15 | Sổ lỗi 28: `gemini_run` từ chối chấm lại bản đã KHÔNG ĐẠT; `carry` (tay) | Không chặn chấm lại bản đã ĐẠT; sau nâng core không tự `carry` khi nội dung chương không đổi | Còn hở |
| G16 | V9 bảng phủ chấm lại có phạm vi (`coverage_cache.json`); V10/M4 lối thoát câu không có hình; V11 6 tiêu chí kênh mẫu; v5 `facts_xcheck.py`, sổ tay H.5 | Không ghi lý do trượt bảng phủ theo loại; chưa đo V9 trên tập nào chạy đủ v4 | Chặn một phần |
| G6 | `voice.py --audition`, cổng `lexicon`, `core/lexicon-heard.yaml` | Thử chữ gốc trước (34, 71) chưa thành máy | Chặn một phần |
| G7 | `tao-thumbnail` (V6), V5, V5b; `dang-tai` (CTR ngày 7/28, 48 giờ, 2 vòng) | Luật sau đăng có nhưng E002 không theo; chưa có bảng CTR so điểm | Còn hở |
| G8 | `rz.review_lock` + `test_review_lock.py` (77); `prune.py` khớp đúng tên + `test_prune_exact.py` (87, main 4d5e22f); chạy thử trước `--apply` | Sao lưu giọng trước `--redo` (40) vẫn tay | Đã chặn |
| G9 | V15 `rz.HUB`; v5 `core/runner_perms.yaml`, `runner.py` | K5 chưa quyết; `doctor` báo "thiếu nối tắt: 0" trong khi worktree darter không có `.venv` | Chặn một phần |
| G10 | `config v4.heavy.disk_free_min_gb: 20` (`rz.py` 778, đã chặn thật); `heavy.py`; `doctor.py`; `mix_audio.py` cắt theo mẫu; `deliver.py --purge-due` (E002, E003 đã `purged`) | Chờ 60 phút rồi vẫn chạy dưới ngưỡng; không tự dọn đến hạn khi ổ thấp; K1 chưa quyết | Chặn một phần |
| G11 | `status.py metrics` (có `token_claude`); v5 mục 8 chỉ tiêu E006-E007 | Không bước nào buộc ghi; không đo token/hạn mức của người điều phối và người chạy máy (Gemini, Codex) | Chặn một phần |
| G12 | `doctor.py --strict` + `v4.retired` | Báo 0 khi còn 12 chỗ | Chặn một phần |
| G13 | `new_episode.py` cấp mã nhìn mọi worktree và nhánh `ep/` | Sổ kho, nhạc, tư liệu đã dùng, sổ lỗi vẫn ghi trên nhánh tập | Chặn một phần |
| G14 | — | Chưa có tài khoản | Còn hở |

### 3.2 Mâu thuẫn giữa các tài liệu (kiểm 07/12; Fable xác nhận M1-M6 và thêm M7-M12)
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
| M12 | `dung-tap/SKILL.md:56, 58`: "tối đa 2 vòng sửa", sàn 80 đặt cạnh ngưỡng lượt đầu 85 | Ghi rõ: lượt đầu ≥ 85 là mục tiêu, ĐẠT theo `qc-checklist` |
| — | Sổ lỗi: số 36 dùng hai lần; dòng 71, 72, 73, 81 thiếu trạng thái; 86-87 chưa về main | (G13) |

Luật nội dung lớn (sàn 75/75/70, logo 0,80, không nhãn AI, thumbnail v5.4) không lệch giữa AGENTS, hiến pháp, card-rules, title-thumbnail-rules và skill.

---

## 4. Đề xuất tối ưu
Không hạ chất lượng; bỏ vòng sửa trước, token sau. Lợi ích ước cho tập chuẩn so với cách chạy E003-E005, ±30%; mọi số ghi "ước" phải đo lại ở E006-E008 (A6).

### 4.1 Nhóm A: MrBeast tự quyết
| # | Việc | Cách làm | Lợi ích ước | Rủi ro chất lượng |
|---|---|---|---|---|
| **A0** | **Chặn chấm lại bản đã ĐẠT; `carry` mặc định sau nâng core** (G15) | `gemini_run.py --role qc-chapter`/`qc-final` từ chối `in_sha` đã ĐẠT (trừ `--full --reason`, ghi log); `status.py upgrade-core` tự chạy `carry --mode code` cho chương có nội dung không đổi và in danh sách chương phải chấm lại | Bớt ~17 lượt thừa + phần lớn ~16 lượt sau nâng core: ~0,5-1 giờ Gemini và 1-2 lượt render mỗi tập; bớt chờ người | Không (bản đã ĐẠT giữ nguyên) |
| A1 | **Phiếu đề có bảng cảnh then chốt đo bằng khung** (G2; trùng một phần `topic-compass.md:72`, đây là phần máy) | Mỗi đề trong lô: Neon Low tìm, người chạy máy trích khung, lập 5-8 câu then chốt × hình đúng nghĩa (nguồn, giấy phép, giây dùng được); ghi "sàn ước (thô)". Chi phí ~20-30 phút máy mỗi đề, ~16 đề/tuần | Lộ đề kiểu E005 trước khi Sếp duyệt; là ước thô, không dự báo hết lỗ "đúng nghĩa theo câu" | Tăng |
| A2 | **Người khác soi tờ khung render kèm câu lời trước Neon High** (G1, G5; sổ lỗi 86) | Sau `frame_check`: máy ghép tờ khung đã render (đầu/giữa/cuối mỗi cảnh) + câu lời của cảnh; **GPT 6.2 sol** soi theo danh mục sổ tay H.4 (người, thời điểm, trạng thái, chữ lạ, một góc máy, khung trống); Opus sửa theo lô cả chương; máy chặn `qc-chapter` khi chưa có lượt soi ĐẠT đúng chữ ký chương. Không phải Opus tự chấm | Bớt ~8-12 lượt chấm chương mỗi tập (~0,5-1 giờ Neon High, 1-1,5 giờ sửa/render); tốn thêm ~1 lượt GPT/chương | Tăng |
| A3 | **Chạy khô v5 trước E006** (G4) | Trên bản sao dữ liệu E003/E005 trong thư mục tạm (symlink, không ghi vào tập): `candidates.py` 2 chương, `pack.py --list` mọi phiên, `roles.py check`, `runner.py settings/cmd` mỗi bước, `facts_xcheck.py`, `gemini_run --role script-vi`; đo token ảnh/trang và cỡ gói; sửa trước khi mở E006. Cho test core chạy được ở worktree sạch (dữ liệu mẫu trong `core/tests`) | Mỗi lỗi bắt sớm tiết kiệm 1-3 lượt chấm và 1 lần nâng core giữa tập (E004-E005: 10-16 lần nâng không do luật Sếp) | Không |
| A4 | **Nâng core giữa tập chỉ cho lỗi chặn** (G3; cụ thể hóa V14(b), phụ thuộc A3) | `status.py upgrade-core` đòi `--kind chan|sep|cai-tien`; `cai-tien` bị từ chối sau bước 4b; báo đếm theo loại trong `metrics` | 0,5-1,5 giờ/tập | Không |
| A5 | **Sửa M1-M12 + sổ lỗi** (G12, G13) | Sửa chữ; thêm mẫu "≤ 6 chữ", "Sonnet chạy vòng máy/vòng chương (v4)" không kèm E004-E005 vào `v4.retired`; `doctor` kiểm `.venv`/`node_modules` mọi worktree; đánh lại số sổ lỗi 36 trùng, điền trạng thái 71-73, 81 | Tránh đọc sai luật; vài nghìn token | Tăng |
| A6 | **Đo lường + sổ đăng bắt buộc** (G11) | `deliver.py` chặn khi thiếu `metrics` (phút từng bước, lượt/trượt từng cổng, token Claude, phút/lượt của người điều phối và người chạy máy Gemini/Codex, credit vidIQ, TTS); `dang-tai` ghi `published` + videoId ngay khi Sếp báo đăng | Điều kiện để biết v5 + A có hiệu quả | Không |
| A7 | **Sổ chung về main khi giao kho** (G13) | `giao-kho` commit riêng `docs/kho.md`, `music-used.tsv`, `footage-used.tsv`, `research/so-dong-goi.md`, dòng sổ lỗi mới lên main (nhánh sổ hoặc cherry-pick) | Tránh trùng nhạc/tư liệu/biến thể giữa làn | Tăng (luật cứng 8) |
| A8 | **Theo đúng luật sau đăng, ghi CTR** (G7) | Thumbnail gđ 3 chỉ sau 48 giờ, ≤ 2 vòng (`dang-tai`); ghi CTR ngày 7/28 của cả 2 phương án vào `research/so-dong-goi.md`; sau 5 tập so CTR với điểm vidIQ/Carbon. Không đặt trần chi (Sếp cho chi không giới hạn) | Bớt vòng thumbnail theo điểm chưa kiểm chứng | Tăng |
| A9 | **Ổ: dọn trước, chặn cứng sau** (G10) | Ổ < 30 GB: tự chạy `deliver.py --purge-due` (đúng luật 12 giờ) và báo MrBeast; < 20 GB: chặn cứng render/mở tập (bỏ "chờ 60 phút rồi vẫn chạy") | Không dừng làn giữa render; không phải bẻ luật 12 giờ | Không |
| A10 | **Thử tên chữ gốc trước** (G6; máy hóa sổ lỗi 34, 71) | `voice.py --audition`: tên Anh/Mỹ thử chữ gốc trước, chỉ Đức hóa khi Neon High nghe sai | Thử tên 5-9 → 2-3 lượt; ~0,5 giờ, ~20% ký tự TTS | Không |
| A11 | **Ghi lý do trượt bảng phủ theo loại** (G16) | `coverage.py --review` ghi loại lỗi (câu không có hình, hình sai thời điểm, đứng thay cho câu cụ thể…) vào `qa/coverage_check.md`; tổng hợp sau E006-E008 để sửa đúng chỗ (kịch bản hay tư liệu) | Chưa ước được; điều kiện để rút ngắn bước dài nhất | Không |
| A13 | **Nạp credit vidIQ** (theo AGENTS: hết credit báo MrBeast; chi không giới hạn) | Cảnh báo khi < 150; nạp theo nhịp ~60-100 credit/tập (~850-1.400/tuần ở 2 tập/ngày) | Không rơi sang nhánh B chậm hơn | Không |

Ghi chú: tải trước tư liệu cả lô (bản 1 A11) **hoãn tới khi có B1**, vì mâu thuẫn với ổ 22 GB.

Tổng ước nhóm A: **làm thật −1,5 đến −3 giờ mỗi tập** (A0 0,5-1; A2 1-2; A4 0,5-1,5; A10 0,5; trừ chồng lấn và chi phí thêm của A2), **Neon High −15 đến −25 lượt**, token Opus −5 đến −10 triệu so với v5 chưa có A (vòng sửa ít hơn; v5 cả tập chỉ 27-65 triệu).

### 4.2 Nhóm B: cần Sếp quyết
| # | Việc | Vì sao cần Sếp | Lợi ích | Nếu không làm |
|---|---|---|---|---|
| B1 | **Phần cứng (K1)**: SSD rời 2 TB ngay; để chắc 2 tập/ngày: máy riêng ≥ 32 GB RAM (khuyên 48 GB) | Tiền, phần cứng | Hết chặn ổ/RAM khi 3 làn + render; mở được tải trước tư liệu cả lô | ~1,5-2 tập/ngày với rủi ro dừng làn |
| B2 | **Luật mới mặc định áp từ tập mở sau**; áp cho tập đang làm chỉ khi Sếp ghi rõ | Đổi cách hiệu lực luật Sếp chốt | Bớt các lần nâng core có lý do "Sếp" (7-8 lần/tập ở E003-E005) và dựng lại sau kho (E002) | Mỗi đợt luật mới cộng 0,5-2 giờ cho mỗi tập đang chạy |
| B3 | **≥ 8 đề mỗi lô, 2 lô/tuần (K4)** (duyệt đề + tiêu đề cùng lúc đã là V4) | Đề là quyền Sếp | 2 tập/ngày cần 14 đề/tuần; nhịp hiện 10-12 | Làn rảnh chờ đề |
| B4 | **Nguyên tắc chung cho đề có sàn ước < 75%** (từ A1): không trình, hoặc trình kèm phương án minh họa và mức sàn đề nghị để Sếp duyệt một lần cùng đề | Sàn là luật Sếp chốt. Đánh đổi: đề kiểu Apollo có sóng tốt, Sếp đã tự hạ sàn E005 3 lần | Một quyết định thay vì 3-4 lần giữa tập | Lặp E005 |
| B6 | **Tài khoản Google có kênh YouTube cho thư viện nhạc** và **quyền dùng chung worker** `.claude/settings.json` (K5) | Tài khoản/cấu hình thuộc Sếp | Nhạc 40-60 bài; worker không bị chặn lệnh hợp lệ | Rủi ro luật cứng 8; chờ MrBeast |

(B5 bản 1 chuyển thành A13: AGENTS cho chi vidIQ không giới hạn, hết credit báo MrBeast.)
Không đề xuất: hạ ngưỡng chấm, bỏ cổng Neon High hay GPT, nới sàn 75%, gộp cổng có người chấm khác nhau, đặt trần chi.

---

## 5. Ước tính thời gian, token, sản lượng

### 5.1 Một tập chuẩn 22-26 phút
Cơ sở duy nhất đủ là E003 (668 phút làm thật cho 15,4 phút video, 9 chương). Số cảnh, chương, lượt chấm tăng theo độ dài nên quy đổi lên 22-26 phút cho **~11-15 giờ** (v4 ước v3 12,9-16,9 giờ; E005 21,7 phút đã quá 519 phút khi mới nửa vòng chương).

| Kịch bản | Làm thật | Token Opus đọc | Neon High | Cơ sở |
|---|---|---|---|---|
| Như E003-E005 | ~11-15 giờ | 430-550 triệu | 50-65 | E003 đủ + quy đổi |
| v4 + v5 đã chốt (E006) | 9-12 giờ | 27-65 triệu, giữa 45 | 30-40 | `model-roles-v5` mục 5-6, chưa đo |
| v4 + v5 + nhóm A | **8-10,5 giờ** | **25-55 triệu, giữa 38** | 20-30 | Ước mục 4.1 |

Thời gian nằm ở render, Neon High, GPT soi và chờ người; v5 giảm mạnh token nhưng ít giờ. Giờ chỉ giảm khi bớt vòng sửa (A0, A2, A4) và bớt chờ quyết định (B2, B4).

### 5.2 Hai tập/ngày cần gì (một phép tính)
- **Việc**: 2 × 8-10,5 = 16-21 giờ làm thật/ngày. Mỗi làn làm được ~8-10 giờ làm thật/ngày (phần còn lại là chờ render, chờ chấm, chờ người, đêm), nên **cần 2-3 làn** (v4 mục 3.2: 3 làn + MrBeast).
- **Máy là nút chặn**: việc nặng (render, Whisper, nén) ~2,5 giờ máy/tập chạy tuần tự qua `heavy.py` → ~5 giờ/ngày, CPU đủ; RAM và ổ thì không: 3 làn + render ~15,9/16 GB (v4), ổ 22 GB với 4-15 GB mỗi tập dở. Đợt E003-E005 đạt 2,2 tập/24 giờ nhưng đã chạm ngưỡng ổ.
- **Đầu vào**: ≥ 14 đề/tuần đã duyệt cả tiêu đề, có bảng cảnh then chốt (A1 + B3 + B4).
- **Hạn mức**: Gemini mỗi tập ≤ ~7% hạn mức tuần (chưa đo, A6); vidIQ A13; token Claude 2 × 25-55 triệu/ngày, thấp hơn một tập E003 hiện nay.
- **Kết luận**: máy hiện tại + nhóm A: **~1,5-2 tập/ngày**, 2 tập chỉ được khi không có đợt luật mới và ổ được dọn đúng hạn. Thêm B1 (ít nhất SSD 2 TB; chắc chắn với máy ≥ 32 GB) + B2 + B3: **2-2,5 tập/ngày ổn định**.

---

## 6. Việc tiếp theo đề xuất cho MrBeast (thứ tự)
1. A5 (sửa M1-M12, sổ lỗi) + A3 (chạy khô v5, test chạy ở worktree sạch) trước khi mở E006.
2. A0 + A2 + A4 + A9 lên main trong đợt gộp kế tiếp, áp từ E006.
3. A1 cho lô đề kế tiếp; trình Sếp B2, B3, B4 cùng lô đề.
4. A6 đo E006-E008, so bảng 5.1; A7, A8, A10, A11, A13 theo nhịp.
5. Trình Sếp B1, B6.

---

## 7. Phiếu Fable 5.2
| Vòng | Bản chấm | Điểm | Phiếu |
|---|---|---|---|
| 1 | commit efc92eb (bản 1) | **71/100**, chưa đạt (6 nặng, 6 vừa, 4 nhẹ) | `research/retro-e001-e005-fable-v1.md` |
| 2 | bản 2 (file này) | (điền sau khi chấm) | `research/retro-e001-e005-fable-v2.md` |

Sửa theo vòng 1 (em đã kiểm lại bằng dữ liệu gốc trước khi sửa):
| Lỗi Fable | Sửa |
|---|---|
| N1 bỏ sót chấm lại chương đã ĐẠT | Thêm G15 (đếm lại: 52 sau ĐẠT, 17 cùng `in_sha`; `cham-lai-sau-dat.txt`), A0 |
| N2 A2 tính quá cao, là tự chấm | A2 thiết kế lại: GPT soi tờ khung render + câu lời; ước lại 8-12 lượt |
| N3 G10 sai dữ kiện, A9 ngược | G10 viết lại theo `config v4.heavy`, E003 log 497, `purged:`; A9 dọn ở 30 GB, chặn cứng ở 20 GB |
| N4 sổ lỗi 86/87 không ở HEAD | Ghi rõ nhánh nguồn; đưa vào G13, A5, A7 |
| N5 ước tính token/sản lượng tự mâu thuẫn | Bỏ "−20 đến −60 triệu"; tính lại một phép tính làn (5.2) |
| N6 đường cơ sở dở dang, tập ngắn | Chỉ dùng E003 đủ + quy đổi; ghi giới hạn 1.5 |
| V7 số sai | `upgrade-core` E003 11; sàn E005 hạ 3 lần |
| V8 G3 sai nguyên nhân | Tách lý do nâng core (nhắc "Sếp" / khác) |
| V9 G5 | Trần vượt ở E003, E004, E005; gỡ cờ gồm máy tự áp |
| V10 thiếu nhóm kịch bản/bảng phủ | Thêm G16, A11 |
| V11 xếp nhóm/trùng | A8 bỏ trần credit; B5 → A13; A11 cũ hoãn tới B1; A4 cụ thể hóa V14(b); B3 chỉ còn K4 |
| V12 suy diễn từ 1 điểm | Ghi là giả thuyết (1.5) |
| Nhẹ 13-16 | Sổ lỗi 40; 29 file test; 57% của 447; mọi lượt bản cuối; M7-M12; giới hạn CTR < 24 giờ, `published` trống |
