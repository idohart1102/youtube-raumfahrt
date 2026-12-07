# Tổng kết 5 tập đầu (E001-E005) và kiểm luồng mới (v4 + phân vai v5)
Người viết: Opus 5.5 (worker phân tích, effort High), 2026-12-07. Việc chỉ đọc: không sửa `core/`, docs, skill; không dựng; không xóa gì.
Ưu tiên khi đánh đổi (Sếp đặt): **chất lượng > thời gian > token**. Mục tiêu sản lượng: tối thiểu 2 tập/ngày.
Trạng thái: bản 1, chờ Fable 5.2 chấm độc lập (mục 7).

**Nguồn dữ liệu** (đọc tại nhánh/worktree của từng tập, vì main chỉ có E001-E003):
- Sổ cổng `qa/gates.jsonl`, lượt Gemini `qa/gemini_runs.jsonl`, `status.yaml`, `log.md` của E001 (worktree leatherjacket), E002 (pollock, nhánh `ep/E002-starfish-prime-1962`), E003 (wahoo, `ep/E003-hubble-spiegel`), E004 (tuna, `idohart1102/ep-e004-san-xuat`), E005 (leatherjacket, `ep/E005-apollo11-landung`).
- `docs/error-log.md` (87 dòng), `docs/decisions.md`, `docs/pipeline.md` mục 11-12, `AGENTS.md`, 12 skill, `research/pipeline-v4-proposal.md`, `research/model-roles-v5.md` và `research/model-roles-v5-data/metrics_E00x.yaml` (số token Claude, phút làm thật), `git log` main và các nhánh tập, `doctor.py --strict` (chạy 2026-12-07, chỉ đọc), `df`, `vm_stat`.
- Bảng tự đếm: `research/retro-e001-e005-data/gates-5-tap.txt`, `tom-tat-so.txt` (script `agg_gates.py`).

---

## Tóm tắt một trang

### Kết luận chính
1. **5 tập đều vào kho, điểm bản cuối tăng** (84,3 → 89,0 → 89,7 → 88,3 → 91,0), nhưng **giá của chất lượng là vòng sửa**: 180 lượt chấm chương cho 46 chương (trung bình 3,9 lượt/chương), 79 lần gỡ cờ dừng, 461 lượt `plan_lint` (234 trượt). Tập chuẩn vẫn tốn 8,7-11,1 giờ làm thật và 357-547 triệu token Opus đọc ngữ cảnh.
2. **Gốc rễ số 1 là chọn hình**: cảnh trượt lượt soi đầu 26% → 72% → 64% → 87% (E002-E005); chương trượt lượt chấm đầu 10/10, 8/8, 5/9, 2/8, 11/11. Kế hoạch cảnh + ảnh ghép chiếm 57% token Opus (E003). Luồng v5 đã có lời giải đúng hướng (tờ ứng viên khung thật, một phiên mỗi chương, sổ tay đạo diễn) **nhưng chưa chạy trên tập nào**, và việc tự rà trước khi chấm (sổ lỗi 86, cách đã làm E004 tụt còn 2/8 chương trượt lượt đầu) **chưa thành cổng**.
3. **Gốc rễ số 2 là luật và `core/` đổi giữa tập**: main có 151 commit ngày 2026-12-06; E003, E004, E005 phải `upgrade-core` 14, 18, 23 lần; E002 phải dựng lại sau khi đã vào kho. Luật cứng 16 ("một tập một bản core") trên thực tế không giữ được vì luật Sếp chốt mặc định "hiệu lực ngay".
4. **Gốc rễ số 3 là đề thiếu tư liệu thật được duyệt trước khi đo**: E005 Apollo 11 phải xin Sếp hạ sàn 2 lần (65% → 55%), là tập dài nhất (32,4 giờ đồng hồ, 153 lượt lint). La bàn đề đã ghi điều kiện "đủ ~75% tư liệu" nhưng chỉ là phán đoán trên giấy, không có số đo.
5. **Khoảng 30/87 dòng sổ lỗi là lỗi công cụ lộ ra ngay trên tập thật** (dò viền 3 lần viết lại, id cảnh không ổn định, ảnh ghép thiếu logo, người chấm không nhận tờ luật, dọn xóa nhầm...). Từng lỗi đã chặn có test, nhưng **mẫu hình vẫn còn**: các script mới của v5 (`candidates.py`, `pack.py`, `roles.py`, `runner.py`, `facts_xcheck.py`) sẽ chạy lần đầu trên E006.
6. **Tài nguyên sát mép**: ổ còn 22 GB, swap 2,7/4 GB khi không render, 12 tiến trình claude + 21 codex; media E002/E003 quá hạn xóa mà chưa xóa; credit vidIQ 629 → 204 trong khoảng 1,5 ngày; thư viện nhạc 17 bài dùng lặp tới 4 lần qua 4 tập.
7. **Đo lường còn thiếu**: `status.yaml` cả 5 tập có `time_min` trống (trừ E002 một phần) và `tokens_claude: null`; số token chỉ có nhờ đo tay cho `model-roles-v5`. Không đo thì không chứng minh được v5 nhanh hơn.
8. **2 tập/ngày**: dữ liệu thật cho thấy máy hiện tại chạy được 3 làn (E003-E005 song song, 3 tập trong 32,7 giờ ≈ 2,2 tập/24 giờ) nhưng với 79 gỡ cờ, luật đổi liên tục và ổ/RAM sát trần. Để **ổn định** 2 tập/ngày cần: nhóm A dưới đây (giảm vòng sửa), cộng 4 việc của Sếp (phần cứng/ổ, luật mới áp từ tập sau, lô đề đủ dày đã đo tư liệu, credit vidIQ + nhạc).

### Số liệu 5 tập
| | E001 | E002 | E003 | E004 | E005 |
|---|---|---|---|---|---|
| Đề | Apollo 8 | Starfish Prime | Hubble | Skylab 4 | Apollo 11 hạ cánh |
| Độ dài video | 17,8 ph | 17,2 ph | 15,4 ph | 16,8 ph | 21,7 ph |
| Đồng hồ (lượt cổng đầu → cuối) | 16,8 giờ | 27,9 giờ (gồm dựng lại sau kho) | 14,8 giờ | 23,7 giờ | 32,4 giờ |
| Làm thật (metrics, phút) | 551 | 534 | 668 | 532* | 519* |
| Token Opus đọc ngữ cảnh | — | 357 tr | 431 tr | 433 tr* | 547 tr* |
| Lượt chấm chương / chương / trượt lượt đầu | 46 / 10 / 10 | 32 / 8 / 8 | 32 / 9 / 5 | 29 / 8 / 2 | 41 / 11 / 11 |
| `plan_lint` lượt / trượt | 43 / 11 | 86 / 37 | 104 / 54 | 75 / 32 | 153 / 100 |
| Soi ảnh ghép lượt / trượt; cảnh trượt lượt đầu | 24 / 12; 46% | 24 / 22; 26% | 32 / 18; 72% | 19 / 14; 64% | 36 / 24; 87% |
| Lượt Neon High / phút Gemini | 67 / 306 | 48 / 279 | 53 / 217 | 42 / 185 | 57 / 271 |
| Gỡ cờ dừng / ngoại lệ ghi sổ | 28 / 3 | 18 / 10 | 11 / 4 | 9 / 6 | 13 / 1 |
| `upgrade-core` giữa tập | 0 | 3 | 14 | 18 | 23 |
| Bản cuối Neon High | 84,3 (ngoại lệ) | 89,0 | 89,7 | 88,3 | 91,0 |
| Sàn tư liệu (video / thật) | 79,6% video | 89,1% | 77,1% | 68,1% / 83,1% | 47,8% / 57,9% (sàn hạ 55%) |

\* E004, E005: số metrics chụp trước khi xong (khoảng 70-90% đường), số thật cao hơn.

### Nhóm lỗi và mức chặn của luồng hiện tại (chi tiết mục 2-3)
| # | Nhóm gốc rễ | Tập | Tốn (ước) | Mức chặn |
|---|---|---|---|---|
| G1 | Chọn hình sai nghĩa / sai thời điểm (chọn theo mô tả, phiên phình, vá từng cảnh) | cả 5 | 3-5 giờ + 150-250 tr token mỗi tập | **Chặn một phần** |
| G2 | Đề thiếu tư liệu thật, phát hiện muộn (sàn 75%) | E002, E004, E005 | E005 ~8-10 giờ, E004 ~2 giờ chờ | **Còn hở** |
| G3 | Luật / `core/` đổi giữa tập, mất ĐẠT, dựng lại | E002-E005 | 1-3 giờ/tập; E002 thêm 414 lượt, 132 tr token | **Chặn một phần** |
| G4 | Lỗi công cụ lộ trên tập thật | cả 5 (~30 dòng sổ lỗi) | mỗi lỗi 1-3 lượt chấm lại; E004 213/246 cảnh soi lại | **Chặn một phần** |
| G5 | Vòng chấm không hội tụ, trần gỡ cờ bị vượt | cả 5 | 79 lần gỡ cờ | **Còn hở** |
| G6 | Phát âm tên (lexicon) | E001, E003-E005 | E001 11 lượt giọng; E003 9 lượt thử tên | **Chặn một phần** |
| G7 | Thumbnail làm lại; điểm vidIQ không báo trước CTR | E002, E004, E005 | E005 20 lượt cổng; E002 3 bộ | **Còn hở** |
| G8 | Công cụ dọn xóa nhầm / ghi đè | E001, E003, E005 | 1 lượt chấm 0 điểm; suýt xóa ảnh đang dùng | **Đã chặn** |
| G9 | Quyền worker bị chặn | E003, E004 | chờ MrBeast mỗi lần | **Chặn một phần** |
| G10 | Máy: ổ, RAM, swap | E001 (ổ đầy 24,6 GB), mọi lúc | rủi ro dừng cả làn | **Chặn một phần** |
| G11 | Đo lường thiếu (giờ, token, credit) | cả 5 | không chứng minh được cải tiến | **Chặn một phần** |
| G12 | Tài liệu lệch nhau sau đợt đổi luật | thường trực | người làm đọc sai luật | **Chặn một phần** |
| G13 | Sổ chung tách theo nhánh (kho, nhạc, mã tập) | E004, E005 | cấp trùng mã E004; sổ kho main thiếu E004-E005 | **Chặn một phần** |
| G14 | Thư viện nhạc mỏng (luật cứng 8) | E002-E005 | rủi ro chính sách nội dung lặp | **Còn hở** |

### Đề xuất chính
- **(A) MrBeast tự quyết**, 11 mục (mục 4.1): A1 cổng đo tư liệu trước khi trình đề; A2 tự rà chương thành cổng trước `qc-chapter`; A3 chạy khô công cụ v5 trên dữ liệu E003/E005 trước khi mở E006; A4 đóng băng `core/` thật sự cho luật MrBeast; A5 sửa 6 chỗ tài liệu lệch; A6 đo lường bắt buộc khi giao kho; A7 sổ chung về main; A8 tiết kiệm credit vidIQ + ghi CTR thật; A9 ngưỡng ổ chặn render + dọn quá hạn; A10 thử tên chữ gốc trước; A11 kho tư liệu dùng lại theo lô.
- **(B) Cần Sếp quyết**, 6 mục (mục 4.2): B1 phần cứng/SSD (K1); B2 luật mới mặc định áp từ tập mở sau; B3 lô đề ≥ 8 đề, duyệt đề + tiêu đề cùng lúc (K4); B4 đề có sàn dự kiến < 75% không trình; B5 nạp credit vidIQ theo nhịp 2 tập/ngày; B6 tài khoản thư viện nhạc + quyền dùng chung worker (K5).

### Ước tính (mục 5)
| | Làm thật / tập | Token Opus đọc / tập | Sản lượng |
|---|---|---|---|
| Như E003-E005 (v3, chưa sửa) | 8,7-11,1 giờ | 430-550 triệu | ~1 tập/ngày ổn định; 2,2/ngày đạt được 1 lần với giá cao |
| v4 + v5 đã chốt (E006, chưa đo) | 9-12 giờ (v5 tự ghi "không rút ngắn") | 27-65 triệu (giữa 45) | ~1-1,5 tập/ngày trên máy hiện tại |
| v4 + v5 + nhóm A | **6,5-9 giờ** | **30-50 triệu** | 2 tập/ngày khi đủ B1-B3, B5 |

---

## 1. Số liệu thật từng tập

### 1.1 Dòng thời gian
| Tập | Mở → kho | Bối cảnh luồng |
|---|---|---|
| E001 | 2026-12-05 02:09 → 18:58 | Bộ máy bản 4/5 đợt 1; nhiều phiên dựng hệ thống chen vào. 3 ngoại lệ (Sếp cho qua chương ch08 và bản cuối 84,3; Opus cho vs-reference 67,3). |
| E002 | 12-05 15:18 → kho lần 1 khoảng 12-06 03:00 (v4 đo 9 giờ 44); dựng lại theo luật logo/nhãn/nhịp tới 12-06 19:10; thumbnail làm lại lần 3 ngày 12-07 17:34 sau khi đăng (CTR thấp) | Luật đổi giữa tập: bỏ câu báo giọng tổng hợp (3 ngoại lệ script-machine), logo R, nhãn kiểu phim tài liệu, thumbnail v5.0 → v5.2 → v5.4. |
| E003 | 12-06 10:16 → 12-07 01:06 | Luồng v3; chạy song song E004, E005; 14 lần `upgrade-core` trong ngày. |
| E004 | 12-06 10:35 → 12-07 10:16 | 18 lần `upgrade-core`; id cảnh đổi làm 213/246 cảnh soi lại (sổ lỗi 74); chờ Sếp quyết cách tính sàn ~2 giờ (20:53 → 23:07). |
| E005 | 12-06 10:33 → 12-07 18:56 | 23 lần `upgrade-core`; sàn hạ 2 lần; chạy phân vai v5 một phần (`phan_vai: v5`) từ ch08; vượt trần gỡ cờ (sổ lỗi 86). |

3 tập E003-E005 chạy song song trên một Mac mini M2 16 GB, cùng lúc E002 dựng lại: **3 tập giao kho trong 32,7 giờ đồng hồ ≈ 2,2 tập/24 giờ**. Đây là bằng chứng máy chịu được 3 làn, nhưng là thông lượng của một đợt, có 33 lần gỡ cờ và 2 quyết định hạ sàn, không phải nhịp ổn định.

### 1.2 Thời gian theo bước (E003, đo trong `metrics_E003.yaml`; các khoảng chồng nhau vì chạy song song)
| Bước | Khoảng đồng hồ | Lượt cổng / trượt | Token Opus (mục 1.2 `model-roles-v5`) |
|---|---|---|---|
| Kịch bản (raw, facts, bảng phủ, qc-script) | 796 ph | 15 / 4 (+30 lượt bảng phủ máy, 10 GPT) | 38 tr |
| Thử tên + giọng | 222 ph | 17 / 9 | 18 tr |
| Kế hoạch cảnh + ảnh ghép | 466 ph | 141 / 76 | **253 tr (57%)** |
| Thumbnail + metadata | 681 ph (xen kẽ) | 14 / 3 | 52 tr |
| Chấm chương | 258 ph | 32 / 11 | 60 tr |
| Bản cuối + chốt | 348 ph | 11 / 0 | 26 tr |
| **Làm thật** | **668 ph** | | **431 tr** |

### 1.3 Số lần luật đổi giữa chừng
- `docs/decisions.md`: 11 dòng quyết định ngày 05/12, **38 dòng ngày 06/12**, 4 dòng ngày 07/12. Riêng 06/12 có ít nhất 10 mục "Sếp chốt trực tiếp, hiệu lực ngay" (thẻ chương bỏ KAPITEL (chương), logo 0,80 + nhãn, chú thích hình 6 → 10 chữ, mô tả không link, thumbnail v5.0 → v5.2 → v5.3 → v5.4, luật sa bàn, sàn tính ảnh có chuyển động).
- Main: 34 commit ngày 05/12, **151 commit ngày 06/12**, 32 commit ngày 07/12.
- Mỗi luật "hiệu lực ngay" kéo theo 1 lần `upgrade-core` ở mỗi tập đang chạy, và với luật chạm `core/remotion` thì mất chữ ký cảnh/chương (sổ lỗi 54, 63, 68 phải làm `carry`).

### 1.4 Chi phí ngoài Claude (đã biết)
- TTS: 8,7-33,8 nghìn ký tự/tập; E003 tạo giọng gấp 1,81 lần kịch bản (thử tên + tạo lại đoạn).
- Gemini: 54-86 lượt/tập, 185-306 phút; Neon High 42-67 lượt. Hạn mức tuần còn 91% lúc 07/12 07:2x (`model-roles-v5` mục 6), chưa đo % mỗi tập.
- vidIQ: 6-10 lệnh/tập; một vòng thumbnail ~35 credit (E002 gđ 3: 239 → 204). Credit 629 (06/12) → 204 (07/12 17:34).
- GPT 6.2 sol: 122-449 bản ghi/tập.

### 1.5 Giới hạn của số liệu
- Không có giờ theo bước cho E001, E002, E004, E005 (`time_min` trống); token Claude chỉ có từ đo tay của MrBeast/`model-roles-v5`.
- "Đồng hồ" là từ lượt cổng đầu tới lượt cổng cuối, không gồm thời gian quét đề, chờ Sếp duyệt và giao kho.
- Ước tính "tốn bao nhiêu" ở mục 2 là gán bằng tay từ khoảng thời gian và số lượt, sai số ±30%.

---

## 2. Lỗi đã gặp, gom theo gốc rễ

| # | Nhóm | Số lần / bằng chứng | Tập | Tốn | Nguyên nhân gốc |
|---|---|---|---|---|---|
| G1 | **Chọn hình sai nghĩa, sai thời điểm, sai trạng thái** (ảnh máy bay thay máy tính, bể tập 1981 cho 1993, ảnh LRO hiện đại cho 1969, cận cảnh Kranz cho vai Guidance Officer, cửa sổ 16 mm chiếm 60% chương, khung nền trống) | Sổ lỗi 38, 39, 41, 47, 53, 58, 64(2), 81, 86; cảnh trượt lượt soi đầu 26-87%; chương trượt lượt đầu 36/46 | Cả 5 | Kế hoạch cảnh + ảnh ghép 466 ph, 253 tr token (E003); vòng chương thêm 21-36 lượt/tập (~2-3 giờ) | Opus chọn theo mô tả danh mục và mã ảnh thay vì xem khung; một phiên kéo dài 186-251 cảnh với ngữ cảnh ~500 nghìn; sửa từng cảnh theo phiếu thay vì rà cả chương; không bước tự rà trước khi chấm |
| G2 | **Đề thiếu tư liệu thật, phát hiện muộn** | E002: Honolulu, Christchurch, Kazakhstan không có hình (sổ lỗi 53, 58); E004: video 68%, chờ Sếp quyết cách tính sàn; E005: Sếp hạ sàn 06/12 (65%) rồi 07/12 (55%) | E002, E004, E005 | E005 153 lượt lint (100 trượt), 32,4 giờ đồng hồ; E004 ~2 giờ chờ; 3 quyết định của Sếp | La bàn đề yêu cầu "đủ ~75% tư liệu" nhưng không có số đo trước khi trình; kiểm kê tư liệu (2a) chạy sau khi đề đã duyệt; bảng phủ theo câu chỉ có từ E003 |
| G3 | **Luật / `core/` đổi giữa tập** | 0 / 3 / 14 / 18 / 23 lần `upgrade-core`; E002 chờ mở khóa 1,9 giờ (sổ lỗi 57), dựng lại sau kho (+414 lượt Opus, 132 tr token); mất ĐẠT do đổi mã bộ mẫu (54, 63, 68) | E002-E005 | 1-3 giờ/tập + dựng lại E002 | Luật Sếp chốt mặc định "hiệu lực ngay, tập đang làm nhận qua upgrade-core"; MrBeast đẩy cả sửa lỗi máy lẫn luật vào tập đang chạy; luật cứng 16 có cửa ngoại lệ dùng thường xuyên |
| G4 | **Lỗi công cụ lộ trên tập thật** | ~30/87 dòng sổ lỗi: dò viền (33, 35, 73, 76, 82), ảnh ghép (48, 49, 56, 70, 72, 75, 79), id cảnh (74, 78), chữ ký/băm (22, 24, 28, 52, 54, 63, 68, 85), frame-check báo sai (84), lệch tiếng 67 ms (51), meta_check coi ảnh thật là AI (80), drawtext/UA (31, 32) | Cả 5 | E003 35 cảnh, E004 122/143 cảnh trượt chỉ vì ảnh ghép thiếu logo; E004 213/246 cảnh soi lại; mỗi lỗi kéo 1-3 lượt chấm | Công cụ viết và sửa ngay trong lúc tập chạy; test chỉ viết sau khi lỗi lộ; không chạy thử trên dữ liệu tập cũ trước khi đưa vào tập mới |
| G5 | **Vòng chấm không hội tụ** | Gỡ cờ 28 / 18 / 11 / 9 / 13; trần cả tập 6 (từ E003) bị vượt ở E005 (lần 12, sổ lỗi 86); chương nhiều nhất 13 lượt (E001 ch08) | Cả 5 | Mỗi gỡ cờ là một lượt chờ MrBeast/Sếp | Hệ quả của G1 + G4; vá từng lỗi người chấm nêu, người chấm bắt lỗi mới ở cảnh khác mỗi lượt; trần là quy ước, quyết định gỡ dễ |
| G6 | **Phát âm tên (lexicon)** | Sổ lỗi 7, 34, 37, 46, 71; E001 giọng 11 lượt (6 trượt); E003 thử tên 9 lượt (6 trượt, 78 → 40 điểm); E004 5/4; E005 5/3 | E001, E003-E005 | ~1 giờ/tập; TTS gấp 1,8 lần | Đức hóa tên Anh bằng chính tả Đức cho kết quả không ổn định; sổ lỗi 71 ("thử chữ gốc trước") chưa có trạng thái, chưa thành máy |
| G7 | **Thumbnail làm lại; vidIQ không báo trước CTR** | E002: 3 bộ (v5.0, v5.2, gđ 3 sau CTR thấp; bản vidIQ 94 cho CTR thấp); E004: 8 nháp loại (3 chỉ vì xoay vòng); E005: 20 lượt cổng thumbnail, 14 trượt | E002, E004, E005 | ~35 credit/vòng; 1-2 giờ/tập | Luật thumbnail đổi 5 bản trong 2 ngày; điểm vidIQ được dùng làm tiêu chí chọn nhưng chưa có số CTR thật để hiệu chỉnh (1 điểm dữ liệu: 94 → CTR thấp) |
| G8 | **Dọn xóa nhầm / ghi đè** | 41 (`voice.py --redo` ghi đè giọng đã chấm), 77 (prune xóa media người chấm đang dùng → chấm 0), 87 (prune khớp tiền tố, suýt xóa 4 ảnh đang dùng) | E001, E003, E005 | 1 lượt chấm hỏng; E005 bắt kịp ở chạy thử | Khớp tên theo tiền tố; không có khóa giữa dọn và chấm |
| G9 | **Quyền worker bị chặn** | Sổ lỗi 67; E003 log 12:40 (`status.py resume` bị bộ phân loại quyền chặn) | E003, E004 | chờ MrBeast mỗi lần | `.claude/settings.local.json` chỉ ở repo chính; K5 chưa quyết |
| G10 | **Máy: ổ, RAM, swap** | Sổ lỗi 36 (mix.wav 24,6 GB làm đầy ổ); 07/12: ổ trống 22 GB, swap 2,7/4 GB, 12 claude + 21 codex; `doctor` báo E002, E003 "XÓA MEDIA ĐẾN HẠN" chưa xóa; E004 3,7 GB, E005 5,0 GB đang chờ hạn | E001; thường trực | Rủi ro dừng làn khi 3 tập cùng render | Máy dùng chung với dự án khác; hạn xóa 12 giờ phụ thuộc người chạy `--purge-due` |
| G11 | **Đo lường thiếu** | Sổ lỗi 61 (mở); `time_min` trống, `tokens_claude: null` ở cả 5 `status.yaml`; `cost_unit` trống | Cả 5 | Không chứng minh được cải tiến | `status.py metrics` có cột token nhưng không ai buộc ghi khi giao kho |
| G12 | **Tài liệu lệch nhau** | Sổ lỗi 66; kiểm 07/12 thấy 6 chỗ (mục 3.2), `doctor --strict` báo 0 | thường trực | Người làm đọc sai luật (vd chú thích ≤ 6 chữ) | Luật đổi dồn dập, sửa nhiều file tay; danh sách chữ cũ `v4.retired` chỉ bắt mẫu đã khai |
| G13 | **Sổ chung tách theo nhánh** | `new_episode` cấp trùng mã E004 (pipeline 12.9); `docs/kho.md` trên main chỉ có E001-E003; `docs/music-used.tsv` (nhánh E005) thiếu E004 | E004, E005 | Rủi ro trùng mã, trùng nhạc/tư liệu giữa tập | Sổ dùng chung ghi trên nhánh tập, chỉ về main khi gộp |
| G14 | **Thư viện nhạc mỏng** | 17 bài cho 4 tập (41 lượt dùng), 3 bài dùng 4 lần; mục "Đang chờ" từ 05/12 | E002-E005 | Rủi ro luật cứng 8 (nội dung lặp) | Cần tài khoản Google có kênh YouTube để vào Audio Library |

---

## 3. Đối chiếu với luồng hiện tại (v4 + v5 + luật mới nhất)

### 3.1 Từng nhóm
| # | Chốt chặn hiện có (file / bước / script) | Chặn tới đâu | Còn hở | Mức |
|---|---|---|---|---|
| G1 | `candidates.py` tờ ứng viên khung thật là đầu vào duy nhất của phiên chương (pipeline 12.7, skill `dung-tap` v5); `pack.py` ≤ 60 nghìn token; sổ tay đạo diễn `craft-playbook.md` H; `coverage.py` theo câu (v3); `frame_check.py` sau render (từ E004); GPT soi ảnh ghép | Đúng gốc "chọn theo mô tả" và "phiên phình" | (1) Chưa tập nào chạy v5: không có số đo cảnh trượt lượt đầu với tờ ứng viên. (2) Sổ lỗi 86 còn **mở**: không có cổng buộc tự rà cả chương trước `qc-chapter`; bằng chứng E004 (worker tự trích khung trước khi chấm → 2/8 chương trượt lượt đầu, so 10/10, 8/8, 11/11) chưa thành máy. (3) Không máy nào xác nhận Opus đã mở trang của mọi mốc | **Chặn một phần** |
| G2 | La bàn đề bước 4 và mục 72 ("đủ ~75%, 5-8 cảnh then chốt có nguồn hình"); skill `quet-song` mục 25; `coverage.py` + `policy.yaml phu-khong-tu-lieu-hop-phap` (M4); `status.py floor` (sàn riêng phải "Sếp quyết") | Bắt được ở bước kịch bản (sau khi đề đã duyệt và tư liệu đã tải) | Không có số đo giây tư liệu dùng được **trước khi trình đề**; `floor_override` mở đường hạ sàn từng tập thay vì chặn từ đầu; v4/v5 không đụng tới | **Còn hở** |
| G3 | Luật cứng 16 + `core_ver`; V14/M2 (gộp main 2 đợt/ngày); `carry --mode code/overlay`; `code_sha(neutral)`, dấu `[optin]` | Giữ được ĐẠT khi đổi lớp phủ/logo; số commit vào main có nhịp | Luật Sếp chốt "hiệu lực ngay" đi ngoài nhịp M2; MrBeast cho `upgrade-core` 14-23 lần/tập (gồm cả sửa lỗi máy). Không có trần số lần nâng core mỗi tập | **Chặn một phần** |
| G4 | Từng lỗi có test (`core/tests` 30 file); `doctor.py`; `prep-assets` gate; `scene_ids.py`; tiền kiểm ảnh ghép (79) | Lỗi cũ không quay lại | Script mới của v5 (`candidates.py`, `pack.py`, `roles.py`, `runner.py`, `facts_xcheck.py`, `gemini_run --role script-vi`) chưa chạy trên dữ liệu thật; `decisions.md` ghi 3 test core trượt trên main (`test_carry_overlay`, `test_chapter_carry`, `test_labels`, 06/12); em chạy lại 07/12 trên worktree không có media: `test_labels` 23/24, hai test carry lỗi `epi is None` trong `render.plan_chunks` (cần `build/` của tập), nên bộ test chưa chạy được ở worktree sạch và không phân biệt được lỗi test với lỗi môi trường | **Chặn một phần** |
| G5 | `v3.unflag_max` 6; caps chương 3 lượt; trần theo cảnh `sheet_rounds` | Đếm được, buộc người quyết | E005 vượt trần 6 (13 lần); trần không có hệ quả ngoài "MrBeast quyết". Gốc là G1/G4 | **Còn hở** |
| G6 | `voice.py --audition` + cổng `lexicon` (từ E003); `core/lexicon-heard.yaml` dùng lại tên đã nghe | Tên đã nghe đúng không phải thử lại | Sổ lỗi 71 (thử chữ gốc trước khi Đức hóa) chưa có trạng thái, không có trong `voice.py`; E004-E005 vẫn trượt 3-4 lượt thử tên | **Chặn một phần** |
| G7 | Skill `tao-thumbnail` (V6: máy → tự kiểm → vidIQ ≥ 80 → GPT → Carbon chỉ 2 bản cuối); V5 thumbnail sớm; V5b xoay vòng | Bớt lượt Carbon trượt | Không có vòng phản hồi CTR → luật (E002 vidIQ 94 cho CTR thấp, chưa ghi bài học vào `research/so-dong-goi.md`); không có quy tắc chi credit | **Còn hở** |
| G8 | `rz.review_lock` (77); `prune.py` khớp đúng tên + kiểm lại tham chiếu, `test_prune_exact.py` (87, main 4d5e22f); chạy thử trước `--apply` (luật 13) | Hai lỗi đã xảy ra đều có máy + test | Sổ lỗi 41 (sao lưu giọng trước `--redo`) chỉ là bài học tay | **Đã chặn** (41 còn tay) |
| G9 | V15 `rz.HUB` tự suy; v5 `core/runner_perms.yaml`, `runner.py settings` | Lệnh thường không cần tiền tố | K5 chưa quyết; `status.py resume/override` cố ý không cho worker (đúng), nên mỗi gỡ cờ vẫn qua MrBeast; `doctor` báo "worktree thiếu nối tắt: 0" trong khi worktree darter không có `.venv` (báo sót) | **Chặn một phần** |
| G10 | V12 `heavy.py` hàng đợi việc nặng; V13 `doctor.py` (RAM, swap, ổ); `mix_audio.py` cắt theo số mẫu (36); `deliver.py --purge-due` | Không còn file phình vô hạn; render không chồng nhau | Không có ngưỡng ổ **chặn** mở tập/render mới; xóa đến hạn phụ thuộc người chạy (E002/E003 đang quá hạn); K1 chưa quyết | **Chặn một phần** |
| G11 | `status.py metrics` (cột `token_claude`); v5 mục 8 đặt chỉ tiêu đo E006-E007 | Có công cụ | Không bước nào buộc ghi; `deliver.py` không chặn khi thiếu số | **Chặn một phần** |
| G12 | `doctor.py --strict` + `config v4.retired` | Bắt mẫu chữ cũ đã khai | Báo 0 trong khi còn 6 chỗ lệch (3.2) | **Chặn một phần** |
| G13 | `new_episode.py` cấp mã nhìn cả worktree và nhánh `ep/` (07/12) | Hết cấp trùng mã | Sổ kho, sổ nhạc, `footage-used.tsv` vẫn ghi trên nhánh tập | **Chặn một phần** |
| G14 | — (mục "Đang chờ" từ 05/12) | — | Chưa có tài khoản | **Còn hở** |

### 3.2 Mâu thuẫn giữa các tài liệu (kiểm 2026-12-07)
| # | Chỗ lệch | Bản đúng | Rủi ro |
|---|---|---|---|
| M1 | Skill `dung-tap` Pha 1: chú thích hình "`caption` một dòng **≤ 6 chữ**" | `card-rules.md` 6.7, `config.yaml words_max: 10`, `pipeline.md` 248: **≤ 10 chữ, ≤ 70 ký tự** (Sếp sửa 06/12) | Opus viết chú thích quá ngắn; `doctor --strict` không bắt |
| M2 | `AGENTS.md` "Bộ máy sản xuất": luồng v4 "áp đầy đủ từ E006: … **Sonnet chạy vòng máy**" | `pipeline.md` 12: từ E006 người chạy máy Neon Medium → Codex → Sonnet, thay V3 | Điều phối E006 đọc AGENTS sẽ giao vòng máy cho Sonnet |
| M3 | Skill `dung-tap` mục 9: "**Vòng chương do Sonnet 5.5 chạy** (luồng v4, phiên 7)", không ghi "E004-E005" | Như M2 | Như M2 |
| M4 | `decisions.md` dòng phân vai v5: "**Chưa làm** (lượt sau): sổ tay đạo diễn, `candidates.py`, `pack.py`, cảnh báo nguồn tập trung, vai `script-vi`/`facts-xcheck`, mở E006" | Các script đã có trong `core/scripts`, sổ tay H đã duyệt (playbook 1.26), `pipeline.md` 12.7 | Người đọc decisions nghĩ v5 chưa có máy |
| M5 | `decisions.md`: mục "2026-12-07: luật sa bàn / minh họa, nới 9router (Sếp chốt)" nằm **dưới tiêu đề "Đang chờ"** | Đã chốt (AGENTS, playbook B.5) | Đọc nhầm là chưa hiệu lực |
| M6 | `pipeline.md` mục 2 (bảng bản 4): Opus **Med** cho kịch bản, kế hoạch cảnh | v5: Opus **High** ở chọn hình, viết, chốt (mục 12.1); mục 12 ghi "mục 2 được thay từ E006" | Thấp (có ghi thay), nhưng bảng cũ vẫn đứng đầu file |

Không tìm thấy mâu thuẫn ở luật nội dung lớn (sàn 75/75/70, logo 0,80, không nhãn AI, thumbnail v5.4 2 phương án) giữa AGENTS, hiến pháp, card-rules, title-thumbnail-rules và skill.

---

## 4. Đề xuất tối ưu

Nguyên tắc: không hạ chất lượng; bỏ vòng sửa trước, sau đó mới tới token. Ước lượng lợi ích cho tập chuẩn 22-26 phút, so với cách chạy E003-E005; sai số ±30%.

### 4.1 Nhóm A: MrBeast tự quyết
| # | Việc | Cách làm cụ thể | Lợi ích ước | Rủi ro chất lượng |
|---|---|---|---|---|
| A1 | **Đo tư liệu trước khi trình đề** (G2) | Mỗi đề trong phiếu lô: Neon Low `footage-scout` + người chạy máy lập "bảng 8 cảnh then chốt" với nguồn, giấy phép, **giây dùng được** (xem khung, không theo tiêu đề); ước sàn tư liệu thật. Đề dưới 75% thì ghi rõ trong phiếu, kèm phương án minh họa. Phiếu đề có cột "sàn dự kiến" (`quet-song` bước lọc). Không đổi luật: la bàn đã đòi, chỉ biến thành số | Tránh tập kiểu E005: 6-10 giờ đồng hồ, 1-2 quyết định Sếp; 2a của tập ngắn lại 0,5-1 giờ vì đã kiểm kê | Tăng (đề yếu tư liệu bị lộ sớm) |
| A2 | **Tự rà chương thành cổng trước `qc-chapter`** (G1, G5; sổ lỗi 86) | Cổng mới `self-check:chNN`: máy ghép tờ khung render (đầu/giữa/cuối mọi cảnh, từ `frame_check`) kèm câu lời của cảnh; Opus phiên chương rà theo danh sách lỗi hay bị bắt (sổ tay H.4: người, thời điểm, chữ tiếng Anh/mã lưu trữ, dải tối, một góc máy, khung trống, đồ họa lệch nhịp lời); ghi ĐẠT kèm số cảnh đã sửa. `gemini_run --role qc-chapter` từ chối khi chưa có cổng này cho đúng chữ ký chương. Sửa theo lô cả chương, không vá từng cảnh | Lượt chấm chương 3,9 → ≤ 2,2/chương: bớt ~15-20 lượt Neon High (~1-1,5 giờ Gemini) và 1,5-2,5 giờ sửa/render mỗi tập; bớt 20-40 tr token (theo E004: 2/8 trượt lượt đầu) | Tăng |
| A3 | **Chạy khô v5 trước E006** (G4) | Trên bản sao dữ liệu E003 hoặc E005 trong scratch (symlink, không ghi vào tập): `candidates.py` 2 chương, `pack.py --list` mọi phiên, `roles.py check`, `runner.py settings/cmd` mỗi bước, `facts_xcheck.py`, `gemini_run --role script-vi`; đo token ảnh mỗi trang và kích thước gói; sửa lỗi trước khi mở E006 | Mỗi lỗi công cụ bắt sớm tiết kiệm 1-3 lượt chấm và một lần `upgrade-core` giữa tập; giữ đường cơ sở đo v5 sạch | Không |
| A4 | **Đóng băng `core/` thật sự cho thay đổi không do Sếp chốt** (G3) | Tập đang chạy chỉ nhận: lỗi máy **chặn** tập (không đi tiếp được) hoặc lỗi gây sai nội dung. Cải tiến, tối ưu, luật MrBeast: chỉ từ tập mở sau. Trần 3 lần `upgrade-core` mỗi tập, quá thì ghi sổ lỗi lý do | 1-2 giờ/tập (lint, carry, soi lại sau mỗi lần nâng); bớt lỗi kiểu 74/78 | Không (luật Sếp chốt vẫn theo B2) |
| A5 | **Sửa 6 chỗ tài liệu lệch** (G12, mục 3.2) | Sửa M1-M6; thêm mẫu "≤ 6 chữ" (chú thích), "Sonnet chạy vòng máy" (không kèm E004-E005) vào `config v4.retired`; `doctor` kiểm `.venv`/`node_modules` của mọi worktree dự án | Tránh một lần đọc sai luật mỗi tập; vài nghìn token | Tăng |
| A6 | **Đo lường bắt buộc khi giao kho** (G11) | `deliver.py` chặn khi `status.py metrics` chưa ghi: phút từng bước, lượt/trượt từng cổng, token Claude (lượt, đọc, ghi, ra), Gemini phút, credit vidIQ, TTS ký tự. Bảng so E006-E008 với E003-E005 | Không tiết kiệm trực tiếp; là điều kiện để biết v5 + A có hiệu quả (mục 8 `model-roles-v5`) | Không |
| A7 | **Sổ chung về main ngay khi giao kho** (G13) | `giao-kho`: commit riêng `docs/kho.md`, `music-used.tsv`, `footage-used.tsv`, `research/so-dong-goi.md` lên main (cherry-pick hoặc nhánh sổ) ngay sau `deliver.py`, không chờ gộp nhánh tập | Tránh trùng nhạc/tư liệu/biến thể thumbnail giữa làn song song | Tăng (luật cứng 8) |
| A8 | **Credit vidIQ có ngân sách; CTR thật vào sổ** (G7) | Mỗi tập ≤ 60 credit (tiêu đề + thumbnail), chỉ chấm vidIQ cho bản qua tự kiểm + GPT; dùng chung danh sách mẫu theo lô; báo MrBeast khi < 150. Sau đăng: ghi CTR ngày 7 của cả 2 phương án (Test & Compare) vào `research/so-dong-goi.md`, sau 5 tập so CTR với điểm vidIQ/Carbon để biết điểm nào đáng tin | Bớt 30-50% credit/tập; dừng việc tối ưu theo điểm không dự báo CTR | Tăng (dựa CTR thật) |
| A9 | **Ổ có ngưỡng chặn** (G10) | `doctor`/`heavy.py`: ổ trống < 30 GB thì không mở tập mới, không render; < 20 GB thì chạy `deliver.py --purge-due` (đúng luật 12 giờ) và báo MrBeast. Chạy ngay `--purge-due` cho E002/E003 đang quá hạn (việc này em không làm vì chỉ đọc) | Tránh dừng làn giữa render; giải phóng vài GB ngay | Không |
| A10 | **Thử tên chữ gốc trước** (G6; sổ lỗi 71) | `voice.py --audition`: tên người Anh/Mỹ thử chữ gốc trước, chỉ Đức hóa khi Neon High nghe sai; ghi kết quả vào `lexicon-heard.yaml` | Thử tên 5-9 lượt → 2-3 lượt; ~0,5 giờ và ~20% ký tự TTS mỗi tập | Không |
| A11 | **Kho tư liệu dùng lại theo lô** (G2, thời gian 2a) | Khi lô đề được duyệt: tải trước nguồn chính của cả lô ở làn rảnh (ban đêm, qua `heavy.py`), ghi `footage-used.tsv` để tránh dùng lại cùng đoạn; nén nguồn > 1,5 GB (V12 đã có) | 2a mỗi tập 25-60 phút → ~10-20 phút; tận dụng giờ máy rảnh | Không |

Tổng ước nhóm A: **làm thật −2 đến −3 giờ mỗi tập** (A2 1,5-2,5; A4 1-2; A1/A11 0,5-1; A10 0,5; trừ chồng lấn), **token Opus −20 đến −60 triệu mỗi tập** so với v5 chưa có A (chủ yếu từ vòng chương), Neon High −15 đến −20 lượt, credit vidIQ −30-50%.

### 4.2 Nhóm B: cần Sếp quyết
| # | Việc | Vì sao cần Sếp | Lợi ích | Nếu không làm |
|---|---|---|---|---|
| B1 | **Phần cứng (K1)**: tối thiểu SSD rời 2 TB ngay; để chắc 2 tập/ngày: máy riêng Raumfahrt ≥ 32 GB RAM (khuyên 48 GB) | Tiền ngoài công cụ sẵn có | Hết sát trần RAM/ổ khi 3 làn + render; 2-2,5 tập/ngày có dư (`pipeline-v4-proposal` mục 3.2) | ~1-1,5 tập/ngày ổn định; 2/ngày chỉ được từng đợt với rủi ro dừng làn |
| B2 | **Luật mới mặc định áp từ tập mở sau**; chỉ áp cho tập đang làm khi Sếp ghi rõ "kể cả tập đang dựng" | Đổi cách hiệu lực của luật Sếp chốt | Bớt phần lớn 14-23 lần nâng core/tập, không dựng lại sau kho (E002) | Mỗi đợt luật mới tiếp tục cộng 1-3 giờ/tập đang chạy |
| B3 | **Lô đề ≥ 8 đề, 2 lô/tuần (K4); duyệt đề + tiêu đề cùng lúc** | Đề và tiêu đề là quyền Sếp | 2 tập/ngày cần 14 đề/tuần; hiện 10-12; làn không phải chờ duyệt tiêu đề ~43 phút/tập | Làn rảnh chờ đề |
| B4 | **Không trình đề có sàn dự kiến < 75%** (A1 đo) thay vì hạ sàn từng tập | Sàn và ngoại lệ sàn là luật Sếp chốt (`floor_override` ghi "Sếp quyết") | Giữ chất lượng, tránh tập kiểu E005 | Mỗi đề Apollo-kiểu tốn 6-10 giờ và 1-2 quyết định Sếp |
| B5 | **Nạp credit vidIQ theo nhịp 2 tập/ngày** | Tiền | Còn 204 credit; ~60-100/tập (sau A8 ~50-60) → ~700-1.400/tuần ở 14 tập | Hết credit trong ~2 ngày, đi nhánh B (chậm hơn, chấm bù sau) |
| B6 | **Tài khoản Google có kênh YouTube cho thư viện nhạc** (đang chờ từ 05/12) và **quyền dùng chung worker** `.claude/settings.json` (K5) | Tài khoản/cấu hình thuộc Sếp | Nhạc 40-60 bài, hết lặp 3-4 lần; worker không bị chặn lệnh hợp lệ | Rủi ro luật cứng 8; chờ MrBeast mỗi lần chặn quyền |

Không đề xuất: hạ ngưỡng chấm, bỏ cổng Neon High, bỏ GPT soi, nới sàn 75%, gộp cổng chấm có người chấm khác nhau.

---

## 5. Ước tính thời gian, token, sản lượng

### 5.1 Một tập chuẩn (22-26 phút)
| Kịch bản | Làm thật | Đồng hồ (3 làn) | Token Opus đọc | Neon High | Cơ sở |
|---|---|---|---|---|---|
| Luồng như E003-E005 (chưa sửa) | 8,7-11,1 giờ (E005 tập dài nhất, số chụp sớm) | 15-32 giờ | 430-550 triệu (~$120 quy đổi, E003) | 42-57 lượt | Số đo mục 1 |
| v4 + v5 đã chốt, chưa có A | 9-12 giờ (`model-roles-v5` mục 6: "không rút ngắn đáng kể") | 14-24 giờ | 27-65 triệu, giữa 45 (−90%) | 30-40 | Ước, chưa đo |
| v4 + v5 + nhóm A | **6,5-9 giờ** | 12-18 giờ | **30-50 triệu** | 20-30 | Ước: A2 + A4 bớt vòng sửa, A1 bỏ tập kiểu E005 |

Ghi chú: phần lớn thời gian nằm ở render, Neon High, GPT soi và chờ người, không ở Opus; vì vậy v5 giảm mạnh token nhưng không giảm giờ. Giờ chỉ giảm khi **bớt vòng sửa** (A1, A2, A4) và **bớt chờ quyết định** (B2, B4).

### 5.2 Hai tập/ngày cần gì
- **Làn**: 2 tập/ngày × 6,5-9 giờ làm thật = 13-18 giờ việc/ngày, chia 3 làn so le; cần 3 làn + MrBeast như v4 mục 3.2.
- **Đầu vào**: ≥ 14 đề/tuần đã duyệt cả tiêu đề và đã đo tư liệu (A1 + B3 + B4).
- **Máy**: RAM và ổ (B1). Với máy hiện tại: E003-E005 cho thấy 3 làn chạy được, nhưng ổ còn 22 GB (một tập dở 4-15 GB) và swap đã dùng 2,7/4 GB khi không render. Tối thiểu SSD 2 TB + A9.
- **Hạn mức/credit**: Gemini mỗi tập phải ≤ ~7% hạn mức tuần (chưa đo, A6 đo); vidIQ B5; token Claude: 2 × 30-50 triệu/ngày sau v5 + A, tức thấp hơn **một** tập E003 hiện nay.
- **Ổn định luật**: B2 + A4; nếu tuần nào cũng có 10 luật "hiệu lực ngay" như 06/12 thì không đạt 2 tập/ngày dù đủ máy.
- **Kết luận**: luồng v4 + v5 hiện tại **chưa đủ** để không lặp lỗi của 5 tập: đã chặn tốt nhóm lỗi máy cũ (G8) và có hướng đúng cho G1 (token, khung thật), nhưng còn hở ở 4 chỗ gây tốn nhất: đề thiếu tư liệu (G2), vòng chấm không hội tụ (G5, thiếu cổng tự rà), luật đổi giữa tập (G3, phụ thuộc B2), và chưa chạy khô công cụ mới (G4). Áp nhóm A + B1-B5 thì 2 tập/ngày khả thi; chỉ áp A trên máy hiện tại thì khoảng 1,5 tập/ngày ổn định.

---

## 6. Việc tiếp theo đề xuất cho MrBeast (thứ tự)
1. A5 (sửa 6 chỗ lệch) + A3 (chạy khô v5) trước khi mở E006.
2. A2 (cổng tự rà chương) + A4 (đóng băng core) lên main trong đợt gộp kế tiếp, áp từ E006.
3. A1 + A11 cho lô đề kế tiếp; trình Sếp B2, B3, B4 cùng lúc với lô đề.
4. A6 đo E006-E008, so bảng mục 5.1; A9 chạy ngay `--purge-due`.
5. Trình Sếp B1, B5, B6.

---

## 7. Phiếu Fable 5.2
(Điền sau khi chấm: điểm từng vòng, việc đã sửa theo phiếu.)
