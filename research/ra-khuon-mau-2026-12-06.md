# Rà chi tiết trên hình lộ "khuôn mẫu / kênh AI" (2026-12-06)
MrBeast giao; Opus rà, Fable 5.2 quyết (1 vòng). Bằng chứng ở `research/runs/khuon-mau-2026-12-06/` (gitignore, chỉ trên máy):
- `sheet_01..06.jpg`: 172 khung E002 bản kho (1 khung/6 s, mỗi tờ 3 phút).
- `e002_tNNNN.jpg`: khung 1080p tại giây NNNN. `c_*.jpg`: ảnh cắt.
- `truoc-sau.jpg`: so sánh trước/sau quan trọng nhất (trên: phụ đề Kennedy; dưới: tên chương).
- `m12-truoc-sau.jpg`: ảnh cho kiến nghị Sếp M12.
- `danh-sach.md`: danh sách gửi Fable. `fable-r1.md`: phiếu Fable.

Nguồn E002: bản final trên Drive Kho (17:12), vì media trên máy đã xóa. Chuẩn so: phim tài liệu truyền hình Đức (Terra X, ZDF History, ARTE). Họ ghi tên người một lần bằng Bauchbinde (dòng tên chân hình), chèn nơi và thời điểm một lần bằng chữ sans gọn, chạy tư liệu thẳng, viết phụ đề 1-2 dòng không ngoặc kép. Logo đài là bản trắng một màu, mờ. Phần so sánh này dựa trên hiểu biết chung về các đài đó, chưa đo lại trên bản phát sóng cụ thể.

## A. Sếp chốt, đã sửa (commit 1)
| Mục | Sửa |
|---|---|
| S1 Logo | Độ đậm 0,85 → 0,80 (`skins.ts`). |
| S2 Nhãn loại hình, nhãn trên hình đứng thay | `plan_lint.label_checks` báo lỗi. Lời ở cảnh đứng thay không được chỉ thẳng vào hình. |
| S3 Dấu FALSCH / X đỏ | Tối đa 1 dấu mỗi tập (`labels.stamp_max`). |
| S4 Nhãn Mono | Chỉ ở lần đầu, không lặp. |

Máy bắt được trên dữ liệu thật:
- **E002 bản kho**: 12 lỗi.
- **E001**: 18 nhãn loại hình, 71 nhãn lặp, 3 dấu X.

## B. Fable 5.2 vòng 1 (11 SỬA / 2 GIỮ), không đụng luật Sếp chốt
| Mục | Ảnh chứng | Quyết | Đã làm (commit 2) |
|---|---|---|---|
| M1 Dòng dưới phụ đề tiếng gốc là tên phim dài, lặp ở mọi khối | `c_oton.jpg` | SỬA | Sếp chỉnh 2026-12-06: tên + ngày ở khối đầu của lời trích đầu tiên, lời trích then chốt (≤ 3) và khi người nói quay lại; ẩn người đọc vô danh (`OTonSub`, `Episode`). `plan_lint` báo lỗi khi tên người nói dài quá 32 ký tự hoặc mang tên phim. |
| M2 Phụ đề trong ngoặc kép, 4-5 dòng | `e002_t0867.jpg` | SỬA | Bỏ ngoặc kép. Tự chia khối ≤ 84 ký tự (2 dòng), khung rộng tối đa 1100 px. |
| M3 Tiếng gốc Kennedy trên hình không phải Kennedy | `e002_t0867.jpg` | SỬA | 3 giây đầu khối phải là cảnh khai `speaker: true`, hoặc khai `speaker_absent` kèm lý do (`plan_lint`, từ E003). |
| M4 Mọi clip zoom chậm và có viền tối đồng loạt | 172 khung | SỬA | Clip đứng yên ở 1,03, chỉ đẩy chậm khi khai `push` (cảnh từ 6 s, tối đa 1/5 số clip). Viền tối giảm 0,55 → 0,25. |
| M5 Hạt phim, lọc màu trên hình hiện đại | `e002_t0951.jpg` | SỬA | Nguồn từ năm 1990 hoặc mô phỏng thì không hạt phim, không viền tối, không lọc màu (`timeline` gắn cờ `modern`). |
| M6 Nhãn chồng lên tên chương | `c_chapter.jpg` | SỬA | Bộ dựng ẩn nhãn góc khi tên chương đang hiện. `plan_lint` cảnh báo. |
| M7 Tài liệu là tờ giấy nhỏ giữa nền đen | `e002_t0849.jpg` | SỬA | Bắt buộc `focus` phóng ≥ 2,2 trong 1,5 s đầu. Tối đa 2 cảnh tài liệu mỗi chương. Bỏ sepia. |
| M8 Bảng chữ tiếng Anh của phim nguồn chiếm cả khung | `e002_t0159.jpg`, `e002_t0069.jpg` | SỬA | Thêm vào luật soi hình (`review-brief` Soi hình mục 10, `visual-policy`). |
| M9 Một hoạt hình đứng thay lặp khoảng 30 cảnh | `sheet_03`, `sheet_04` | SỬA | `stand_in_error: true`. Mỗi nguồn đứng thay ≤ 8% thời lượng, ≤ 3 cảnh liền nhau. |
| M10 Dấu X vẽ tay trong minh họa máy không đếm được | `e002_t0051.jpg` | GIỮ | Chỉ thêm một việc cho GPT: đếm dấu X / FALSCH trên ảnh ghép. |
| M13 Đoạn kết dựng lại hình mở | `sheet_06` | GIỮ | Giữ nguyên. |
| N1 Dải đen sót ở mép (20-50 px) | `e002_t0837.jpg`, `e002_t0867.jpg` | SỬA | `prep_assets` dò viền đen ở từng cảnh, lấy khung chặt hơn, cắt thêm 1% mép. |
| N2 Hình nhòe ở hook và nền tên chương | `e002_t0033.jpg`, `e002_t0837.jpg` | SỬA | Thêm luật soi hình (GPT chấm "nhận ra chủ thể"). Ngưỡng độ nét đo bằng máy để sau, chờ hiệu chỉnh trên E002. |

Lệch so với phiếu Fable:
- M9: Fable đề xuất "mọi nguồn tối đa 4 lần mỗi tập". Em chỉ áp trần cho nguồn **đứng thay**, vì phim nguồn chính dài (ví dụ F01 của E002) cắt thành nhiều cảnh là hợp lệ. Mô phỏng rác vũ trụ (F14-F17) đều khai đứng thay nên vẫn bị bắt.
## C. Kiến nghị Sếp (đụng luật Sếp chốt, không sửa)
- **M12 Nhãn góc dùng chữ Mono trong hộp tối**, trông như terminal hoặc chữ máy đánh. Đề xuất đổi sang IBM Plex Sans 500, cỡ 32 px, không hộp, bóng mềm; vị trí và luật "chỉ lần đầu" giữ nguyên. Ảnh `m12-truoc-sau.jpg` (trên: hiện tại; dưới: đề xuất). Fable: KIẾN NGHỊ.
- **M11 Logo 88 px**: Fable KHÔNG KIẾN NGHỊ đổi, vì Sếp vừa chỉnh độ đậm hôm nay và đổi cỡ không ảnh hưởng tới giữ chân.

## D. Áp cho tập nào
- **Bộ dựng** (Remotion: phụ đề, nhãn khi có tên chương, viền tối, đứng yên, hình hiện đại) áp cho mọi tập render bằng core mới, gồm cả E002 bản dựng lại.
- **Máy kiểm `doc_look`** áp từ E003.
- **E003-E005** nhận qua `status.py upgrade-core` ở ranh giới bước, trước khi render chương. Lệnh này đổi mã băm cảnh và clip (`prep_assets`), nên render lại theo cảnh, không render lại cả tập.
- **Dữ liệu E003-E005 cần bổ sung**:
  - `speaker_shot: true` cho cảnh người nói (M3); `edl.json` `otons.<id>.speaker: true` cho tối đa 3 lời trích then chốt (Sếp chốt 2026-12-06).
  - `focus` cho cảnh tài liệu.
  - `who` gọn (để trống với người đọc vô danh).
