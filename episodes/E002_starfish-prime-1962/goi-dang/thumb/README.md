# Thumbnail E002 (luật v5.0: Sếp chọn 1 trong 2; CHƯA giao kho)
Trình Sếp 2026-12-06 qua MrBeast (`status.py thumb-offer`, `goi-dang/thumb-chon.md`, ảnh ghép `goi-dang/thumb-chon.jpg`). Phiếu: `goi-dang/thumb-phieu.md`.

| PA | File | Chữ (nghĩa tiếng Việt) | Nhãn | Ảnh nền (giấy phép) | vidIQ | Carbon (v8) | GPT 6.2 sol |
|---|---|---|---|---|---|---|---|
| **1 (khuyên)** | `P1c-1450km.jpg` | „1.450 KM“ / „ZU SEHEN“ (nhìn thấy được từ cách 1.450 km) | „8. JULI 1962 · 23 UHR HAWAII“ | F01 giây 420,8, AEC „High Altitude Weapons Effects“ 1962, gemeinfrei (cùng đoạn hook mở video) | 87 | 91 | ĐẠT |
| 2 (khác hướng) | `PA2n-maunaloa-hiro.jpg` | „90×“ / „HIROSHIMA“ (gấp 90 lần Hiroshima) | „8. JULI 1962 · 23 UHR“ | F05 giây 643,4, DoD/JTF-8 „Starfish Prime Interim Report“ (STAR FISH MAUNA LOA), gemeinfrei (cùng đoạn cảnh s094) | 80 | 84 | ĐẠT |

- Cả hai bố cục C (khác E001 = A, luật 3.4); số và nhãn đều có trong 60 giây đầu video (luật 2.1.3). Cổng Carbon chung v8 ĐẠT 88, 0 lỗi nặng.
- Dự phòng không trình: `goi-dang/thumb-nhap/T1b-400km.jpg` (không còn trong kho Drive; kho có PA1 và PA2 để Sếp xem).
- Không chữ/nhãn AI, không ảnh AI, không logo.
- Sau khi Sếp chọn: `status.py thumb-choice E002 --pick 1|2|both`, rồi prune (xóa bản không chọn + nháp rejected), chốt lại, giao thumbnail vào kho.
- 2026-12-06: P1b (mép dọc cứng, Sếp nhận xét) thay bằng P1c: nền trải toàn khung, lớp tối chuyển mượt; trình lại Sếp; kho Drive ghi đè E002_thumb_PA1-1450km-zu-sehen.jpg (giữ tên). Carbon v8 ĐẠT 88 cho cặp.

## Lần trình 3 (2026-12-06 tối, luật v5.2 phép thử 1 giây) — bộ hiện hành
| PA | File | Chữ (nghĩa) | Nền (giấy phép) | vidIQ | Carbon v9 | GPT |
|---|---|---|---|---|---|---|
| **1 (khuyên)** | `PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg` | „ATOMBOMBE / 400 KM HOCH“ (bom nguyên tử / cao 400 km) | F02 giây 1354, USAF 1962, gemeinfrei | 94 | 91 | ĐẠT |
| 2 | `PA2-atombombe-strahlung-vidiq81-vi-bom-nguyen-tu-buc-xa-quanh-trai-dat.jpg` | „ATOMBOMBE / STRAHLUNG UM DIE ERDE“ (bom nguyên tử / bức xạ quanh Trái Đất) | F11 giây 44, NASA Goddard SVS, gemeinfrei | 81 | 85 | ĐẠT |

- P1c và PA2n (bảng trên) đã chuyển sang `thumb-nhap/` (rejected). Tên file mang điểm vidIQ và nghĩa tiếng Việt (luật v5.3, Sếp chốt 2026-12-06), trên Drive: `E002_thumb_PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg`, `E002_thumb_PA2-atombombe-strahlung-vidiq81-vi-bom-nguyen-tu-buc-xa-quanh-trai-dat.jpg`.

## Sếp chọn (2026-12-06)
- Thumbnail chính: PA1 `PA1-atombombe-400km-vidiq94-vi-bom-nguyen-tu-cao-400-km.jpg` („ATOMBOMBE / 400 KM HOCH“, vidIQ 94), đã giao kho (`deliver.py thumb`), Drive ID 1E3k-b4_VaASNBnmLdZujUegC-vdwfkIZ.
- PA2 đã xoá ở máy (prune, log.md), **giữ trên Drive** `E002_thumb_PA2-…-vidiq81-….jpg` (ID 1i8_6T_Mu0lPVwweDJoSkSleFQ8xdYkMu) làm phương án Test & Compare.

## Gđ 3 (2026-12-07): bộ hiện hành, thay bộ trên vì CTR thấp
| PA | File | Chữ (nghĩa) | vidIQ |
|---|---|---|---|
| **1 (khuyên)** | `E002_thumb_PA1-hawaiis-himmel-glueht-vidiq84-vi-bom-nguyen-tu-trong-vu-tru-bau-troi-hawaii-ruc-sang.jpg` | „ATOMBOMBE IM ALL / HAWAIIS HIMMEL GLÜHT“ (bom nguyên tử trong vũ trụ / bầu trời Hawaii rực sáng) | 84 |
| 2 | `E002_thumb_PA2-satelliten-sterben-vidiq81-vi-bom-nguyen-tu-trong-vu-tru-ve-tinh-chet-dan.jpg` | „ATOMBOMBE IM ALL / SATELLITEN STERBEN“ (bom nguyên tử trong vũ trụ / vệ tinh chết dần) | 81 |
Chi tiết: `goi-dang/thumb-phieu.md` mục 9.
