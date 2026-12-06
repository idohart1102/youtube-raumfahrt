---
name: dat-tieu-de
description: Đặt và chọn tiêu đề video cho kênh Raumzeugen (và kênh/ngôn ngữ khác theo tham số thị trường) bằng mẫu thắng thật từ vidIQ - lấy video dài cùng ngách từ 100.000 view, rút khung tiêu đề đang thắng, viết 6-8 nháp đúng sự thật, chấm vidiq_score_title, trình Sếp top 3 qua MrBeast. Dùng mỗi khi cần tiêu đề - phiếu đề theo lô (quet-song), phiếu lời hứa (dong-goi gđ 1), đổi tiêu đề sau dựng (dong-goi gđ 2) hoặc sửa sau đăng (dong-goi gđ 3). Không dùng cho thumbnail.
---

# Đặt tiêu đề từ mẫu thắng thật (Sếp duyệt phương pháp 2026-12-06)
Đây là **chỗ duy nhất** quy định cách đặt và chọn tiêu đề. `quet-song`, `dong-goi`, `san-xuat-tap`, `docs/pipeline.md` trỏ về đây. Cách cũ (tự nghĩ vài tiêu đề rồi chấm điểm) bỏ.

Luật gốc vẫn là `docs/title-thumbnail-rules.md` v4.8 (độ dài, từ cấm, khuôn K1-K10, xoay vòng, mục 1 điểm 6 về chép công thức và cụm mở đầu phổ thông). Skill mâu thuẫn với file luật thì **file luật thắng**; đổi file luật phải hỏi MrBeast.

Vai: **Sonnet** chạy lệnh vidIQ (vidIQ chỉ nối vào Claude), **Opus** lọc mẫu, viết và chọn tiêu đề. Hết credit vidIQ ở bất kỳ bước nào: báo MrBeast nạp thêm, không tự bỏ qua.

## 0. Tham số thị trường
Đặt các tham số này ở đầu bảng ghi (phiếu đề / phiếu lời hứa). Kênh mới hay ngôn ngữ mới chỉ thêm một dòng ở bảng dưới, phần quy trình giữ nguyên.

| Kênh | `LANG` | Vùng (`REGION`) | `MIN_VIEWS` | Keyword rộng của ngách (`NICHE_KW`) | Thương hiệu lớn coi nhẹ (`BIG_BRANDS`) |
|---|---|---|---|---|---|
| Raumzeugen | `de` | DE (cả AT, CH) | 100000 | Raumfahrt, Weltraum, NASA, Teleskop, Mond, Mars… (chọn cái gần đề nhất) | WELT, Terra X, ARTE, ZDF, tagesschau, Galileo, Harald Lesch… |

- `TOPIC_KW`: từ khóa chủ đề tập bằng ngôn ngữ `LANG` (vd "Hubble Weltraumteleskop"). Thêm 1-2 biến thể (vd "Hubble Spiegel", "Hubble Fehler").
- Chỉ lấy **video dài** (bỏ Shorts: thời lượng < 60 s, `#shorts`, khung dọc).

## 1. Lấy mẫu (Sonnet chạy, ghi số thô vào phiếu)
1. `vidiq_outliers`: `language=LANG`, `minViews=MIN_VIEWS`, `publishedWithin=allTime`, `sort=viewCount`, chạy với `keyword=TOPIC_KW` và với `keyword=NICHE_KW`. Chạy lại cả hai với `sort=breakoutScore`.
2. `vidiq_youtube_search`: `order=viewCount`, `type=video`, `q=TOPIC_KW` (vùng `REGION`). Kết quả lớn thì lọc bằng `jq`: `viewCount >= MIN_VIEWS`, tiêu đề đúng ngôn ngữ `LANG`, bỏ Shorts. Ví dụ:
   ```sh
   jq '[.items[] | select((.viewCount|tonumber) >= 100000 and (.durationSeconds // 999) >= 60)
        | {title, channel: .channelTitle, views: .viewCount, id: .videoId}]' ket-qua.json
   ```
   (Tên trường theo kết quả thật của lệnh; xem một bản ghi trước khi lọc.)
3. **Lọc tay (Opus)**:
   - Bỏ kết quả lạc ngách: phim/khoa học viễn tưởng (Star Wars…), chính trị, tin tức ngắn, video nhạc, bản dịch máy.
   - **Ưu tiên kênh vừa và nhỏ có breakout cao**: video đó thắng nhờ tiêu đề và đề, không nhờ tên thương hiệu. Video của `BIG_BRANDS` giữ để tham khảo nhưng không dùng làm khung chính.
   - Giữ 5-10 video mẫu. Ít hơn 3 video đạt ngưỡng thì nới keyword rộng hơn (vd từ "Hubble" sang "Teleskop", rồi "Weltraum"), ghi rõ đã nới.
4. Ghi **bảng video mẫu**: tiêu đề (kèm nghĩa tiếng Việt), kênh, số người theo dõi, lượt xem, breakout (x lần), link.

## 2. Rút khung đang thắng (Opus)
Từ bảng mẫu, rút 3-5 **khung** (cấu trúc câu), không lấy nguyên câu. Các loại hay gặp:
- Khung so sánh nhất + chi tiết lật: "Das wichtigste / mächtigste / teuerste [vật] der Welt …".
- Con số cụ thể gây bất ngờ: thời gian, kích thước, tiền ("lief genau zwei Wochen", "wegen 2 Mikrometern").
- Cú ngoặt sau gạch ngang: "[mệnh đề lớn] – [nguyên nhân nhỏ bất ngờ]".
- Hé lộ nguyên nhân: "… verrät den wahren Grund", "Warum … wirklich …" (phải trả lời được bằng một câu trong `facts.md`).

Ghi mỗi khung kèm video mẫu nó lấy từ đó. **Ranh giới chép** (file luật mục 1 điểm 6, v4.8 "Cụm mở đầu phổ thông"): được dùng lại cụm mở đầu phổ thông của tiếng Đức (vd "Das wichtigste Teleskop der Welt", "Das mächtigste …"); phần ngoặt, con số, chi tiết phải là của mình, lấy từ nghiên cứu của tập; không trùng nguyên tiêu đề mẫu, không trùng phần lật/chi tiết của họ; không dùng khuôn câu đặc trưng của Sternenakte (`docs/craft-playbook.md` A.1 mục 7-8) hay các công thức file luật đã cấm.

## 3. Viết 6-8 nháp (Opus)
- Mỗi nháp gắn một khung ở bước 2 và một khuôn K của file luật (ghi "khuôn tiêu đề K…").
- **Đúng sự thật** với kịch bản/nghiên cứu: không câu view sai sự thật (luật cứng 7). Con số phải kiểm được và có (hoặc sẽ có) trong `facts.md` (vd lỗi gương Hubble khoảng 2,2 µm); mốc thời gian phải đúng. Số chưa kiểm thì đánh dấu "chưa kiểm" và không được chọn.
- Chạy máy kiểm cho từng nháp: `python3 .claude/skills/dong-goi/scripts/check_title.py "<tiêu đề>" --anchor "<tên neo>" --khuon K<n> --register research/so-dong-goi.md --skin <bộ áo>`. Trượt máy kiểm thì sửa hoặc bỏ.
- Mỗi nháp luôn kèm **bản dịch tiếng Việt**.

## 4. Chấm điểm (Sonnet)
- `vidiq_score_title` cho **tất cả** nháp, `type=long`. Có tiêu đề cũ (tiêu đề dự kiến trước đó, tiêu đề đã duyệt cần đổi, tiêu đề đang đăng) thì chấm luôn để so.
- Giữ **top 3**, mục tiêu **≥ 85**. Không nháp nào đạt 85: viết thêm 2-3 nháp theo nhận xét của vidIQ rồi chấm lại (tối đa 2 vòng); vẫn chưa đạt thì trình top 3 hiện có và ghi rõ.
- Điểm vidIQ chỉ là một tín hiệu: không chọn tiêu đề điểm cao mà sai sự thật, phạm file luật hoặc lặp khuôn của kênh mình.

## 5. Trình Sếp (qua MrBeast)
Gửi MrBeast, tiếng Việt, ngắn:
1. **Bảng video mẫu**: tiêu đề + nghĩa tiếng Việt, kênh, số người theo dõi, lượt xem, breakout.
2. **Các phương án** (top 3 + tiêu đề cũ nếu có): tiêu đề tiếng Đức, **bản dịch tiếng Việt (bắt buộc với mọi tiêu đề)**, điểm vidIQ, khung/khuôn, lý do, ghi chú độ chính xác (con số, mốc, nguồn trong `facts.md`).
3. **Khuyên 1 phương án**, nói vì sao.

Không chốt khi chưa có duyệt. Thumbnail không chờ Sếp (MrBeast quyết).

## 6. Từ khóa chính vắng khỏi tiêu đề
Nếu từ khóa chính (tên neo, vd "Hubble") không có trong tiêu đề được chọn thì **bắt buộc** đưa nó vào: chữ hoặc chủ thể nhận ra được trên thumbnail, câu đầu mô tả video, và thẻ (tags). `dong-goi` gđ 2 và `qc-tap` kiểm điểm này.

## 7. Ghi lại
Ghi vào phiếu đề của tập (phiếu đề theo lô `research/phieu-de-<ngày>.md` của `quet-song`, và mục 2 của `episodes/<mã>/promise.md`):
- Tham số thị trường đã dùng, keyword đã chạy (kể cả lần nới).
- Bảng video mẫu.
- Khung đã rút.
- Mọi nháp với điểm vidIQ, kết quả máy kiểm.
- Tiêu đề được duyệt, ai duyệt, ngày (`new_episode.py --title-approved "…" --title-by "Sếp, <ngày>, <phiếu>"`).

Sổ đóng gói `research/so-dong-goi.md` ghi như cũ (dòng "đang làm" khi chốt).

## Ví dụ chuẩn (E003 Hubble, Sếp duyệt 2026-12-06)
- Mẫu: „Das wichtigste Teleskop der Welt lief genau zwei Wochen“ (Kính thiên văn quan trọng nhất thế giới chạy được đúng hai tuần), kênh Mars Chroniken, 64K người theo dõi, 150K view, breakout 2,8x. Kênh nhỏ, breakout cao: thắng nhờ tiêu đề.
- Khung rút ra: so sánh nhất "Das wichtigste Teleskop der Welt" + chi tiết lật nhỏ, cụ thể.
- Tiêu đề được duyệt: **„Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“** (Kính thiên văn quan trọng nhất thế giới bị mù, chỉ vì 2 micromet). vidIQ **88**, hơn tiêu đề cũ (**83**).
- Độ chính xác: lỗi gương chính khoảng 2,2 µm (làm tròn "2 Mikrometer" đúng bậc); "blind" là cách nói cho ảnh mờ, kịch bản phải giải thích trong 60 giây đầu.
- Phần lật ("war blind – wegen 2 Mikrometern") là của mình, không lấy chi tiết "zwei Wochen" của mẫu. Đây là ví dụ hợp lệ ghi trong file luật mục 1 điểm 6 (v4.8).
- "Hubble" không có trong tiêu đề → đưa vào thumbnail, câu đầu mô tả, thẻ.

## Luật studio đi kèm
- **Dọn media bị loại ngay** khi đã có bản thay ĐẠT (luật cứng 13, `core/scripts/prune.py <mã>`, chạy thử rồi `--apply`). Trước khi xóa ghi một dòng vào `episodes/<mã>/log.md`: tên file, nguồn hoặc link gốc, lý do loại. Bước tiêu đề thường không sinh media; nếu có (ảnh chụp kết quả, file tải về) thì theo đúng luật này.
- Kết quả vidIQ thô (JSON) để trong thư mục tập hoặc `research/`, không đưa media vào Git (luật cứng 9).
