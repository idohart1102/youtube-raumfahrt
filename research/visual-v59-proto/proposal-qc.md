# Đồ họa & thẻ thông tin v5.9: QC 3 vòng + phương án chốt + 4 khung dựng thử

- Người làm: Opus 5.5 Medium (worker Orca, worktree `visual-v59-proto`), 2026-12-09.
- Đầu vào: 3 ảnh chụp lỗi E006 Sếp gửi; đề xuất ban đầu của MrBeast; code `core/remotion` (Illus, Labels, CardView, OTonSub, Episode, theme, types); `core/config.yaml` (`captions`, `infocards`, `pace`, `doc_look`); `docs/card-rules.md`, `docs/visual-policy.md`; `episodes/E006_gemini6-7/facts.md` (worktree razorbill, chỉ đọc).
- Trạng thái: **đề xuất, chưa áp vào `core/` của main**. Code thử nằm trong worktree này (đánh dấu `[v59 thử nghiệm]`), không đổi băm cảnh của tập nào.

## 0. Gốc lỗi E006 (đọc code, không đoán)
| Ảnh | Lỗi Sếp thấy | Gốc trong code |
|---|---|---|
| 1 | `GEMINI 6`, `NEUES ZIEL: GEMINI 7` đè thân tàu | Chữ là phần tử SVG `IllusEl tag:'text'` (Mono 30 px) do người lập kế hoạch đặt bằng toạ độ tay. `Illus.tsx` vẽ y nguyên, **không có bước nào so chữ với vật**; `plan_lint` không kiểm. |
| 1, 2, 3 | Thanh dòng thời gian bị cắt nửa chữ ở mép dưới | `ChapterBar` `bottom: 18`, chữ 18 px: tâm chữ cách đáy ~29 px, nằm trong vùng trình phát YouTube phủ thanh tiến độ và vùng ảnh chụp/trình phát xén (ảnh 1 bị xén ~20 px đáy). |
| 2 | Thẻ `12. Dezember 1965 · Cape Kennedy` thấp, nhỏ, 3-4 s | `DocCaption` Mono **32 px**, đáy ở `SAFE.y + 6 = 58 px`; `infocards.dur_min/max = 3/4`. |
| 3 | Vòng tròn nét đứt khoanh thô, chữ `GASGENERATOR` đè 2 ống | `IllusEl circle dashed` (nét `14 10`) + `text` đặt tay; không có kiểu "chú thích kỹ thuật" nào trong bộ dựng. |
| (Sếp ý 2, 4) | Không thấy thẻ mốc năm, không có thẻ ấn tượng trong 8 s đầu | Luật hiện hành chỉ **cho phép** thẻ trong 5-8 s (`infocards.hook_from: 5.0`), không **bắt buộc**; chỉ có một cỡ thẻ (Mono 32 px) nên mốc lớn và chi tiết nhỏ trông như nhau. |

## 1. Vòng 1: QC đề xuất gốc của MrBeast (điểm 68/100, SỬA)
Đề xuất gốc: bộ `Callout` + `corner brackets`; kiểm va chạm bằng alpha bbox + lỗi nặng ở GPT/Neon High; thẻ 2 cấp, bắt buộc thẻ hook trong 8 s đầu, thời lượng 3-6 s; nâng `DocCaption` 58 → 88-96 px, `ChapterBar` 18 → 32-36 px.

| # | Khía cạnh | Phát hiện | Sửa |
|---|---|---|---|
| V1.1 | (c) cỡ chữ | Số gốc nhầm: `DocCaption` thật là **32 px** (58 px là `CardView` thẻ lớn). Mono 88-96 px rộng ~55 px/ký tự → một dòng chỉ chứa ~31 ký tự, phá `chars_max 70`, thẻ "12. Dezember 1965 · Cape Kennedy" (33 ký tự) đã tràn 1 dòng. | Tách cỡ theo cấp: Cấp 2 (thẻ thường) Mono **38 px**; cỡ 88-104 px chỉ dùng cho **dòng chính Cấp 1** bằng Barlow Condensed (hẹp ~0,45 em). |
| V1.2 | (a) vùng an toàn | `ChapterBar` 32-36 px vẫn ở `bottom 18` thì vẫn bị xén; to lên còn thành "dòng phụ đề thứ hai" cạnh tranh thẻ. | Đáy thanh lên **40 px**, chữ **26 px** (≥ sàn 24 px của card-rules mục 4). Cấm mọi chữ trong 0-40 px đáy. |
| V1.3 | (e) chống đè | Alpha **bbox** quá thô: tàu xoay chéo làm bbox chiếm cả góc trống → báo sai, buộc đẩy nhãn ra xa vô lý. Ảnh nền `under` (ảnh full khung, sa bàn 9router có phông) không có alpha → bbox vô nghĩa. | Dùng **mặt nạ alpha từng điểm** (alpha > 32) cho PNG nền trong; ảnh nền phông phẳng → **tách vật tự động** (khác màu phông); ảnh thật phức tạp → **vùng cấm `keepout` khai tay** (đa giác/hộp), GPT soi xác nhận. |
| V1.4 | (d) hook 8 s | "Thẻ hook 4-8 s" trái quyết định Sếp 2026-12-08 (điểm a: **cảnh mở sạch**, thẻ chỉ từ giây 5-8 ở cảnh sau lần chuyển cảnh đầu). Nếu cắt cảnh đầu ở 7,8 s thì thẻ hook rơi ra ngoài 8 s → "bắt buộc" không thực hiện được. | Giữ cảnh mở sạch. Khi bắt buộc thẻ hook: lần chuyển cảnh đầu **5,0-6,5 s** (thu hẹp từ 5-8), thẻ Cấp 1 bật ở **cut + 0,3 s, chậm nhất 7,0 s**. |
| V1.5 | Sự thật | Ví dụ "1,2 SEKUNDEN VOR DEM ABBRUCH" **sai `facts.md`**: F19 = 1,2 s là lúc phích cắm đuôi tuột; F20 ghi rõ không gắn 1,2 s với lúc tắt máy. | Đổi thành "1,2 Sekunden · nach der Zündung fällt am Heck ein Stecker heraus" (khớp F18, F19 và lời kịch bản E006). Luật: chữ Cấp 1 qua cùng cổng `facts.md` như thẻ thông tin. |
| V1.6 | (f) thiết kế | Chưa định nghĩa hình: dễ thành "PowerPoint/AI" (bo góc, phát sáng, mũi tên, icon, đổ bóng dày). | Định nghĩa cứng: không bo góc, không phát sáng, không mũi tên, không icon; một lần gập 45°; viền tối dưới nét để đọc trên vỏ trắng. |
| V1.7 | (b) phụ đề gốc | Thẻ Cấp 2 nâng lên đáy 104 px sẽ chạm hộp `OTonSub` (đáy 96 px). | Giữ luật hiện hành: có phụ đề tiếng gốc → thẻ lên góc trên trái; Cấp 1 không được chồng phụ đề tiếng gốc (máy chặn). |
| V1.8 | Lỗi nặng | "Lỗi nặng ở GPT/Neon" chưa đo được. | Định nghĩa đo: chữ/nhãn chạm vật chính (≥ 1 điểm vật trong hộp chữ nới 8 px) = **lỗi nặng**, chặn cổng chương. |

## 2. Vòng 2: QC bản đã sửa (điểm 86/100, SỬA nhẹ)
| # | Khía cạnh | Phát hiện | Sửa |
|---|---|---|---|
| V2.1 | (a) nền sáng | Dựng thử khung 03: thanh chương và thẻ Cấp 2 nằm trên đế sa bàn trắng / sàn xưởng sáng → chữ trắng chìm. | Thêm **màn tối mờ dần ở đáy** cao 170 px (0,78 → 0) đi kèm thanh chương; thẻ Cấp 2 vẽ trên màn này. |
| V2.2 | Bố cục sa bàn | Vật trên sa bàn kéo xuống tận mép dưới thì thanh/thẻ không còn chỗ, buộc đè. | Luật bố cục mới: **vật chính của sa bàn/minh họa không xuống dưới 180 px đáy** (camera/scale do Opus khai; máy đo bằng mặt nạ vật). Khung 03 đã co sa bàn để đạt. |
| V2.3 | (e) chữ chồng chữ | Hai callout cạnh nhau có thể chạm góc (khung 03 bản nháp: hai hộp cách < 12 px). | Máy kiểm thêm: hai hộp chữ bất kỳ cách nhau ≥ 12 px; đoạn ngang của đường dẫn không chạm vật. |
| V2.4 | Mật độ | Chưa rõ callout tính vào trần 4 lớp chữ/phút không. | Callout/khung góc là **một phần minh họa** (không tính trần thẻ), nhưng: tối đa **2 callout cùng lúc, 3 mỗi cảnh**; Cấp 1 tính 1 lớp, tối đa 1 mỗi 120 s ngoài thẻ hook. |
| V2.5 | Thời lượng 3-6 s | "Tùy cảnh" chưa thành công thức máy làm được. | `dur = clamp(2,0 + số ký tự / 15, 3,0, 6,0)` cho Cấp 2; Cấp 1 cố định 4,5 s (4-6); thẻ luôn nằm gọn trong cảnh. |
| V2.6 | (g) khả thi | Đổi cỡ/vị trí ngay trong `DocCaption`/`ChapterBar` cũ sẽ đổi băm mọi cảnh đã đạt của tập đang chạy. | Thêm **cờ `cards59`** trong `episode.json` + component mới (`InfoCard2`, `ChapterBar59`, `HeroCard`, `Callout`, `CornerBracket`); tập cũ không đổi. Áp từ **E008+** (luật cứng 17: E007 đang chạy không nhận). |

## 3. Vòng 3: soi trên 4 khung đã render + bản 480p (điểm 92/100, DUYỆT)
| # | Phát hiện | Sửa |
|---|---|---|
| V3.1 | Dòng phụ callout 22 px = 9,8 px ở 480p, **dưới sàn "nhãn nhỏ ≥ 24 px"** của card-rules mục 4. | Nâng lên 24 px (≈ 10,7 px ở 480p). |
| V3.2 | Nhãn `TURBINE` bản nháp chạm vỏ buồng đốt; đường dẫn Gemini 7 bản nháp dốc 63° (không đúng 45°). | Dời nhãn lên dải trống trên; đường dẫn luôn đúng 45° (máy chặn góc khác). |
| V3.3 | Ảnh cắt nền Gemini 6A có quầng xám răng cưa (khóa sáng cắt cứng). | Lõi vật đặc, vành quầng mờ theo độ sáng: quầng nắng mềm như ảnh gốc. |
| V3.4 | Kiểm máy cả 4 khung: **0 điểm vật trong mọi hộp chữ, 0 điểm vật trên đoạn ngang, 0 chữ dưới 40 px đáy, 0 cặp hộp chữ < 12 px** (`check_overlap.txt`). | Đạt. |
| V3.5 | Còn hở (không chặn): phụ đề tự động (CC) của YouTube do người xem bật nằm giữa-dưới, có thể chồng thẻ Cấp 2 dưới trái khi CC dài. Không điều khiển được từ video. | Ghi nhận; giữ thẻ ở nửa trái (≤ 60% bề ngang) để giảm chồng. |

Điểm còn trừ (8): chưa thử trên tập dài thật (mật độ, nhịp vào/ra); khung hook chỉ có 1 phương án vị trí đã thử (trên trái).

## 4. Phương án chốt (thông số tại khung 1920x1080)
### 4.1 Vùng và lớp
| Mục | Thông số |
|---|---|
| Vùng cấm chữ đáy | 0-40 px (thanh điều khiển/tiến độ YouTube web và di động, ảnh chụp/trình phát xén) |
| Màn tối đáy | cao 170 px, `rgba(5,8,15,.78)` ở đáy → 0 ở đỉnh, chỉ khi có thanh chương |
| Vật chính sa bàn/minh họa | không xuống dưới 180 px đáy; không vào hộp logo (phải trên, 52/44 px lề, 88 px) |
| Logo R | giữ nguyên: 3 màu, 80%, phải trên, hiện liên tục |

### 4.2 Thanh dòng thời gian chương (`ChapterBar59`)
| Thông số | Cũ | Mới |
|---|---|---|
| Đáy | 18 px | **40 px** (chiếm 40-70 px) |
| Chữ hai đầu | Mono 18 px | **Mono Medium 26 px**, trắng 90%, bóng chữ |
| Đường | 2 px trắng 28% / 75% | 2 px trắng 30%, phần đã chạy **xanh băng `#8fd3ff`** |
| Chấm tiến độ | 8 px | 10 px trắng, viền tối 2 px |

### 4.3 Thẻ Cấp 2: thẻ thông tin người/mốc/vật + chú thích hình (`InfoCard2`)
| Thông số | Cũ | Mới |
|---|---|---|
| Chữ | Mono Medium 32 px | **Mono Medium 38 px** (≈ 16,9 px ở 480p) |
| Đáy chữ (khối) | 58 px | **104 px** (khe 34 px trên thanh chương) |
| Lề trái chữ | 64 px | 64 px (khối bắt đầu 42 px) |
| Nền | dải tối 0,55 → 0 | dải tối **0,74 → 0,55 → 0**, đệm 10/84/10/22 px |
| Vạch nhấn | không | **3 px xanh băng bên trái** (thẻ thông tin); chú thích hình khó hiểu giữ không vạch |
| Độ dài | ≤ 70 ký tự | ≤ 70 ký tự (70 × 22,8 px ≈ 1.596 px < 1.792 px) |
| Thời lượng | 3-4 s (3,5) | **3-6 s**: `clamp(2,0 + ký tự/15, 3,0, 6,0)`; mờ vào/ra 0,4 s |
| Có phụ đề tiếng gốc | lên trên trái | giữ (trên trái, top 60 px) |

### 4.4 Thẻ Cấp 1: thẻ hook + mốc năm/con số trọng đại (`HeroCard`)
| Thông số | Giá trị |
|---|---|
| Dòng trên (ngày · giờ · nơi) | Mono Medium **30 px**, xanh băng, in hoa, giãn chữ 3 px |
| Dòng chính (mốc/con số) | **Barlow Condensed SemiBold 104 px**, trắng, in hoa, ≤ 26 ký tự |
| Dòng phụ | IBM Plex Sans 36 px, trắng 92%, ≤ 60 ký tự |
| Vạch | 4 px xanh băng đứng trái cả khối (mọc 0,3 s); đỏ `#ff5a4f` nếu nguy hiểm/chết |
| Nền | không hộp; màn tối mờ dần hình elip từ góc (0,62 → 0) |
| Vị trí | dưới trái (trái 96, đáy 150) mặc định; **trên trái (trái 96, đỉnh 132)** khi dưới trái chạm vật; không bao giờ phải trên (logo) |
| Thời lượng | 4,5 s (4-6), vào: vạch 0,3 s + chữ trượt 12 px/mờ 0,4 s; ra 0,4 s |
| Thẻ hook (bắt buộc mỗi tập) | cảnh mở sạch; lần chuyển cảnh đầu **5,0-6,5 s**; thẻ bật **cut + 0,3 s, ≤ 7,0 s** |
| Mốc năm trọng đại | mỗi mốc then chốt 1 lần, tối đa 1 Cấp 1 mỗi 120 s ngoài hook; tính 1 lớp trong trần 4 lớp chữ/phút |
| Sự thật | mọi chữ có trong `facts.md` (máy chặn như thẻ thông tin) |

### 4.5 Chú thích kỹ thuật trên sa bàn/minh họa (`Callout`, `CornerBracket`; thay `text` + `circle dashed` đặt tay)
| Thông số | Giá trị |
|---|---|
| Điểm neo | chấm 6 px xanh băng + vòng 15 px nét 1,5 (75%), quầng tối; bỏ chấm khi neo ở góc khung 4 góc |
| Đường dẫn | 2,5 px xanh băng trên viền tối 7 px (60%); **một đoạn chéo đúng 45°** (60-180 px) + **một đoạn ngang** (40-180 px); không mũi tên |
| Hộp nhãn | nền `rgba(5,8,15,.68)` + mờ phông 8 px, **không bo góc**; vạch nhấn 3 px ở cạnh đường dẫn chạm; đệm 10/18 px |
| Chữ nhãn | Mono Medium **32 px** in hoa, giãn 2,5 px, trắng; dòng phụ Mono **24 px** xanh băng (≤ 26 ký tự) |
| Khung 4 góc | nét 3 px xanh băng trên viền tối 7 px; cạnh chữ L = `clamp(0,22 × cạnh ngắn, 16, 44)` px; đệm 14 px ngoài vật; tâm ngắm "+" 18 px tùy chọn |
| Chuyển động | khung khép từ 112% vào 0,35 s → chấm 0,25 s → đường vẽ dần 0,4 s → hộp trượt 10 px/mờ 0,3 s; lệch nhau 0,2-0,3 s |
| Mật độ | ≤ 2 callout cùng lúc, ≤ 3 mỗi cảnh, ≤ 22 ký tự dòng chính |
| Cấm | chữ SVG đặt tay trên vật; vòng nét đứt; mũi tên cong; icon; phát sáng; màu cam/vàng hổ phách |

### 4.6 Máy kiểm chống đè (nguyên mẫu `src/check_overlap.py` → `plan_lint.callout_checks`, đề xuất)
1. **Mặt nạ vật**: lớp PNG nền trong → alpha > 32 đặt đúng vị trí/xoay/scale của cảnh; ảnh nền phông phẳng → điểm khác phông + lấp lỗ; ảnh thật/phông phức tạp → `keepout` đa giác khai trong `edl.json` (Opus/Neon Medium khai, GPT soi xác nhận trên ảnh ghép).
2. **Hộp chữ**: mọi callout, Cấp 1, Cấp 2, chú thích, thanh chương đo theo cỡ chữ (Mono 0,6 em + giãn chữ + đệm), nới 8 px.
3. **Chặn** khi: có điểm vật trong hộp chữ (dung sai 0,5% chỉ cho quầng alpha thấp); đoạn ngang đường dẫn chạm vật; đoạn chéo đi trong vật > 120 px; góc đường dẫn ≠ 45°; chữ dưới 40 px đáy; hai hộp chữ cách < 12 px; vật chính dưới 180 px đáy.
4. **Người chấm**: GPT 6.2 sol (ảnh ghép) và Neon High (chấm chương, bản cuối) nhận tiêu chí "chữ/nhãn đè vật chính" = **lỗi nặng**; "khoanh nét đứt, chữ đặt tay trên vật" = lỗi nặng từ E008.

### 4.7 Đường vào `core/` (E008+, theo luật cứng 16-17)
- `theme.ts V59`; `components/Callout.tsx`; `Labels.tsx InfoCard2, ChapterBar59`; `CardView.tsx HeroCard` (đã có ở worktree này, chạy được, `tsc` sạch).
- `types.ts`: `Scene.callouts[]`, `Scene.brackets[]`, `Scene.keepout[]`, `Scene.hero` (Cấp 1), `Episode.cards59`.
- `Episode.tsx`: khi `cards59` dùng 3 component mới, thứ tự lớp `ChapterBar59` → thẻ Cấp 2 → Cấp 1.
- `config.yaml`: `infocards.dur_min 3.0 / dur_max 6.0 / chars_per_s 15`, `infocards.hook_required: true`, `pace.hook_cut: [5.0, 6.5]` (khi có hook card), `cards59: {from: 8, bottom_safe: 40, subject_floor: 180}`.
- `plan_lint.py`: `callout_checks` (mục 4.6), cấm `IllusEl text` trên mặt nạ vật và `circle dashed` từ E008; `infocard_checks` thêm hook bắt buộc ≤ 7,0 s.
- `docs/card-rules.md` mục 7 + `docs/visual-policy.md`: cần MrBeast duyệt (luật cứng 10).

## 5. Bốn khung dựng thử (`frames/`, 1920x1080, Remotion `still`, logo R 3 màu 80%)
| File | Sửa lỗi | Nền (nguồn hợp pháp) |
|---|---|---|
| `01_sabaan-callout-no-overlap.png` | Ảnh 1: 2 callout ra vùng trống, gập 45°, **0 điểm chữ trên thân tàu**; thanh chương lên 40 px, không bị xén | Gemini 6A: NASA S65-64040; Gemini 7: NASA S65-63194 (PD), cắt nền bằng khóa sáng (`src/make_cutouts.py`) trên nền lưới tối |
| `02_caption-height-size.png` | Ảnh 2: thẻ Cấp 2 Mono 38 px, đáy 104 px (cao hơn 46 px), vạch nhấn, cách thanh chương 34 px, không chạm máy bơm | Ảnh 2 của Sếp, gỡ thẻ/thanh cũ (`src/clean_bg.py`) |
| `03_tech-callout-style.png` | Ảnh 3: khung 4 góc + tâm ngắm thay vòng nét đứt; 2 nhãn kỹ thuật (`GASGENERATOR`, `TURBINE`) ở phông trống, không chạm ống/vỏ; sa bàn co để đế không lấn vùng đáy | Ảnh 3 tạo lại sạch qua 9router `cx/gpt-image-2.6-sunburst` với ảnh 3 làm tham chiếu (`src/regen_cutaway.py`; chữ/nét cũ in cháy không gỡ sạch được bằng xử lý ảnh) |
| `04_hook-and-year-card.png` | Thẻ Cấp 1 hook / mốc: `12. DEZEMBER 1965 · 9:54 UHR · STARTKOMPLEX 19` + `1,2 SEKUNDEN` + dòng phụ; ở trên trái vì dưới trái chạm bệ phóng | NASA S65-59967 (PD), sáng 12/12/1965 sau tắt máy, xử lý màu phim + hạt như cảnh tư liệu |
| `05_mobile-480p-check.png` | Ảnh kiểm thêm: 4 khung hạ về 854x480 (cỡ điện thoại) đặt đúng điểm ảnh: mọi chữ đọc được | — |

Kiểm máy: `check_overlap.txt` (tất cả ĐẠT). Lệnh dựng lại: `cd core/remotion && npx remotion still src/index.ts ProtoV59 <out>.png --props='{"f":"01"}' --frame=45 --public-dir=../../research/visual-v59-proto/public`.

## 6. Cần Sếp duyệt trước khi đóng gói vào `origin/main` cho E008+
1. **Thẻ hook bắt buộc + thu hẹp lần chuyển cảnh đầu từ 5-8 s xuống 5,0-6,5 s** (để thẻ hook luôn bật ≤ 7,0 s mà cảnh mở vẫn sạch theo quyết định 2026-12-08). Phương án khác, không khuyên: cho thẻ Cấp 1 ngay trên cảnh mở từ giây 4 (đổi quyết định "cảnh mở sạch").
2. **Bỏ hẳn chữ đặt tay trên sa bàn/minh họa** (mọi nhãn phải qua `Callout` có máy kiểm đè vật) và **luật bố cục "vật chính không xuống dưới 180 px đáy"**: tăng chút việc cho khâu kế hoạch cảnh (Neon Medium khai `keepout` cho ảnh nền phức tạp), đổi lại không còn lỗi kiểu ảnh 1 và 3.
