# La bàn đề tài Raumzeugen
Bản 1.10, 2026-12-23. Đây là **tầng 3** dưới hiến pháp (`docs/channel-dna.md` Điều 5).

La bàn **chỉ hướng, không chốt đề**. Sếp duyệt chủ đề từ danh sách đề xuất đã xếp hạng, qua MrBeast (người điều phối, từ 2026-12-05); MrBeast chốt kênh đích. Mọi đề phải nằm trong lời hứa của kênh (hiến pháp Điều 1) và không phạm Điều 3.

Căn cứ:
- `research/niche-dna-2026-12-04/topic-map.md`, `audience-demand.md`.
- `docs/reference-dna.md`: bài học về sóng nhện và sóng Voyager.
- `docs/topic-backlog.md`: 100 đề tham khảo.

## 1. Nguyên tắc
1. **Bám sóng.**
   - **[S]** Video nhiều view nhất của đối thủ chính (Nhện, 679k) ăn đúng sóng "nhện mùa thu" của YouTube Đức.
   - Video Voyager (252k) ăn sóng tin "Voyager cách Trái Đất 1 ngày ánh sáng".
   - Bản chép đề nhện đăng muộn 3 tuần chỉ được 604 view.
2. **Ưu tiên sóng mới nhất và nóng nhất.**
   - Lý tưởng: sóng xuất hiện **không quá 3 ngày** tính đến lúc bắt đầu làm.
   - Không có thì lùi khung (Bước 1), miễn là sóng **còn sống** (đang lên hoặc đi ngang) lúc bắt đầu làm.
   - Sản xuất nhắm tối thiểu 2 tập/ngày (Sếp đặt 2026-12-06, kèm điều kiện phần cứng), gối đầu 3 làn tập (`docs/pipeline.md` mục 6). Sóng tin tức chỉ sống 2-3 ngày nên khó kịp; sóng đề tài và sóng đoán trước an toàn hơn.
3. **Sóng có thể nằm ngoài ngách.** Kết hợp được thì kết hợp: động vật, hàng không, Chiến tranh Lạnh, DDR, công nghệ, thời tiết, kỷ niệm. **Mối nối phải nằm trong chính câu chuyện**, không chỉ trên tiêu đề (hiến pháp Điều 3 mục 7).
4. **Lời hứa và tư liệu chặn trước.** Sóng nóng mà không phải chuyện có thật của ngành vũ trụ, hoặc không có tư liệu hợp pháp, thì bỏ.
5. **Phải có góc mới.** Cùng đề với video khác thì phải có điều họ chưa kể (hiến pháp Điều 3 mục 10).
6. **Mỗi đề trong danh sách xếp hạng bắt buộc có số vidIQ** (bộ máy bản 4, bước 1): video vượt trội cùng đề tiếng Đức, lượng tìm từ khóa, độ bão hòa góc kể. Sonnet kéo số vì vidIQ chỉ nối vào Claude. **Hết credit thì báo MrBeast** (2026-12-05).

**Khi nào chạy la bàn**: theo lô 2 lần mỗi tuần, mỗi phiếu 5-6 đề kèm 3 tiêu đề mỗi đề; Sếp duyệt đề và tiêu đề cùng lúc, ít nhất 7 đề mỗi tuần (bộ máy bản 5, Sếp duyệt 2026-12-05; skill `quet-song`). Làn nhanh cho sóng tin tức nóng (1 đề, duyệt trong ngày), và bất cứ khi nào MrBeast yêu cầu. Hết credit vidIQ thì báo MrBeast. Kết quả ghi vào `research/sóng-<ngày>.md` để lần sau so được sóng nào còn sống.

## 2. Quy trình tìm và xếp hạng đề
### Bước 1. Quét sóng theo thứ tự thời gian
Luôn quét đủ **1 ngày → 3 ngày → 1 tuần** để so độ mới và đà. Chỉ mở tiếp **2 tuần → 1 tháng** khi chưa đủ 3-5 đề qua bước lọc.

Công cụ vidIQ gợi ý:
- `vidiq_outliers` với `language: de`, `publishedWithin` theo khung thời gian, `sort: vph`.
  - Chạy với từ khóa trong ngách (Raumfahrt, NASA, Apollo, Astronaut…).
  - Chạy thêm với từ khóa ngách lân cận. Gợi ý từ khóa tiếng Đức:
    - Tiere (động vật), Spinne (nhện), Hund (chó), Affe (khỉ).
    - Flugzeugabsturz (rơi máy bay), Katastrophe, Unglück.
    - Kalter Krieg (Chiến tranh Lạnh), DDR, Sowjetunion.
    - Erfindung (phát minh), Technik, Rekord.
    - Wetter (thời tiết), Polarlicht (cực quang), Sonnensturm (bão Mặt Trời), Meteorit.
    - Jahrestag (kỷ niệm).
    - Mondlandung, Apollo.
- `vidiq_trending_videos` cho bức tranh chung của YouTube Đức.
- `vidiq_video_stats` theo giờ hoặc theo ngày, để xem đà của các video dẫn sóng.
- `vidiq_keyword_research`: lượng tìm và xu hướng tăng của từ khóa liên quan.

Ghi chú: vidIQ chỉ có khoảng 6 tháng dữ liệu tiếng Đức, và ít kết quả trong ngách. Trending trong ngày của ngách vũ trụ phần lớn là clip tin tức.

**Nguồn dự phòng** khi vidIQ thiếu dữ liệu, dùng theo thứ tự:
1. Tìm kiếm YouTube lọc 24 giờ và 1 tuần.
2. Tìm kiếm web về tin vũ trụ và tin ở ngách lân cận; Google Trends cho Đức, Áo, Thụy Sĩ nếu truy cập được.
3. Trang tin của NASA, ESA, DLR.
4. tagesschau, Spiegel.

Ghi rõ nguồn đã dùng trong phiếu đề xuất.

### Bước 2. Đánh giá đà của sóng
Một sóng đáng bám khi:
- Có **ít nhất 2-3 video ở 2 kênh trở lên** đang vượt trội.
- **View/giờ còn tăng hoặc đi ngang**, chưa rơi.

Phân loại sóng:
- **Sóng tin tức** (một sự kiện, một ngày): sống khoảng 2-3 ngày, phải làm cực nhanh.
- **Sóng đề tài** (một chủ đề nhiều kênh cùng làm): sống khoảng 2-4 tuần, ví dụ nhện tháng 11, cụm Apollo tháng 11.
- **Sóng đoán trước**: kỷ niệm, lịch phóng tàu, chương trình Artemis. Chuẩn bị trước 2-6 tuần.
  - Xác nhận bằng lịch sự kiện chính thức, cộng xu hướng từ khóa (vidIQ nếu có). **Không bắt buộc** phải đã có 2-3 video vượt trội.

Khi chọn giữa các sóng, **xét độ mới trước, rồi xét đà**. Một sóng 1 ngày yếu (chỉ 1 video, 1 kênh) xếp sau một sóng 1 tuần còn mạnh.

### Bước 3. Lọc
Đề phải qua cả 4 điều:
1. Nằm trong lời hứa: chuyện có thật của ngành vũ trụ (hiến pháp Điều 1).
2. Có kho video hợp pháp đủ cho khoảng 75% thời lượng (cả 6 phút đầu). Chỗ thiếu thì lấp bằng minh họa (4 cách) theo hiến pháp Điều 3 mục 3. Phiếu đề ghi 5-8 cảnh then chốt kèm nguồn hình; đề có hơn 2 cảnh then chốt không có hình phải ghi cách kể bằng minh họa. **Bảng cảnh then chốt phải đo bằng khung thật** (người chạy máy trích khung từng mốc, ghi nguồn, giấy phép, giây dùng được, đúng người/vật/năm, và "sàn ước (thô)"); đề không có bảng không vào phiếu trình (tổng kết E001-E005, A1, MrBeast chốt 2026-12-07; quy trình ở skill `quet-song` bước 3).
3. Có câu hỏi lớn và một nhân vật để thương (`craft-playbook.md` A.4).
4. Không trùng đề đã làm, tính trên **toàn kho** (`docs/kho.md`), không chỉ trên một kênh. Không trùng góc đã bão hòa: trong 6 tháng có hơn 3 video tiếng Đức vượt trội cùng góc kể thì phải đổi góc.

### Bước 4. Tìm góc mới
- Xem các video cùng đề đang có (vidIQ outliers, `seedVideoId`). Ghi họ đã kể gì.
- Tìm điều họ chưa kể. Ví dụ:
  - Một nhân vật bị bỏ quên.
  - Tiếng gốc chưa ai dùng.
  - Góc DACH có thật.
  - Một sự thật đã được gỡ khỏi huyền thoại.
  - Một hệ quả còn thấy được hôm nay.

### Bước 5. Xếp hạng đề xuất
Mỗi lần đề xuất, gửi MrBeast **3-5 đề đã xếp hạng** để trình Sếp duyệt. Mỗi đề có đủ các mục:

```
#1 [Tên đề] – điểm [x/10]
Tiêu đề tạm (theo title-thumbnail-rules.md v4.6, chốt sau bằng dong-goi): …
Có số vidIQ: có (bắt buộc; hết credit thì báo MrBeast)
Sóng đang bám:
  - Tên sóng: …   Loại: tin tức / đề tài / đoán trước   Khung: 1 ngày / 3 ngày / 1 tuần / 2 tuần / 1 tháng
  - Tuổi sóng lúc bắt đầu làm: … ngày (≤3 ngày là lý tưởng)
  - Bằng chứng:
    - Sóng tin tức hoặc sóng đề tài: [videoId, kênh, view, ngày đăng, view/giờ] × 2-3.
    - Sóng đoán trước: lịch sự kiện chính thức cộng xu hướng từ khóa.
  - Đà: đang lên / đi ngang / đang xuống
  - Mối nối: câu chuyện có thật nối vào sóng thế nào (nằm trong câu chuyện, không chỉ ở tiêu đề)
  - Rủi ro gượng ép: …
Góc mới: điều các video khác chưa kể
Tư liệu: kho video dự kiến (nguồn, số phút ước tính), chỗ phải dùng ảnh AI
Tiếng gốc (O-Ton): dày / mỏng / không có
Độ dài dự kiến: 12-16 phút (chuẩn từ E014), kèm số bậc câu hỏi (3-4) và cách thu hẹp góc kể cho vừa
Kiểu cấu trúc gợi ý: K1-K4 (craft-playbook.md A.6)
Kênh đích đề xuất: [kênh / bộ áo] (docs/bo-ao.md; MrBeast chốt cùng lúc Sếp duyệt đề)
Vì sao xếp hạng này: 1-2 câu
```

**Thang điểm 10** (gợi ý, dùng để giải thích thứ hạng, không phải để máy móc):
| Tiêu chí | Điểm tối đa |
|---|---|
| Độ mới và độ nóng của sóng | 3 |
| Đà của sóng | 2 |
| Độ chặt của mối nối với câu chuyện | 2 |
| Góc mới, ít trùng | 2 |
| Kịp sóng: nhóm độ dài dự kiến dựng kịp tuổi thọ của sóng (từ E014 mọi tập 12-16 phút) | 1 |

### Bước 6. Đóng gói
Sếp duyệt đề và MrBeast chốt kênh đích thì mở tập bằng `new_episode.py` và chuyển sang skill `san-xuat-tap`: kiểm kê tư liệu (`tu-lieu`) cùng lúc với `dong-goi` giai đoạn 1 (tiêu đề, thumbnail, phiếu lời hứa).

## 3. Vùng đề (bản đồ, không phải tỉ lệ)
Dùng để biết mình đang đứng ở đâu, và để thêm từ khóa quét sóng.

| Vùng | Ví dụ | Ghi chú từ dữ liệu |
|---|---|---|
| Thảm họa và suýt hỏng | Apollo 1, Apollo 13, Challenger, Columbia, Gemini 8, Soyuz 1 và 11, cháy trạm Mir | Ít video vượt trội tiếng Đức trong 6 tháng qua. Challenger vừa có Akte Ernstfall làm (10/2026) |
| Apollo và phi hành gia | Chuyện ít người biết của các sứ mệnh Apollo | Cụm mạnh nhất trong mẫu. Đề Duke đã bão hòa |
| Tàu thăm dò và chuyện lạ | Venera, Pioneer, thí nghiệm lạ, động vật | Hit lớn nhất của ngách ở dạng 9-13 phút. Sternenakte đã làm Voyager, Opportunity, Psyche, Mars 3, nhện Skylab |
| Góc Đức, Áo, Thụy Sĩ | Spacelab D1, Sigmund Jähn, Reinhold Ewald, DLR, ESA | Hợp để kết hợp với sóng tin tức Đức |
| Cuộc đua và Chiến tranh Lạnh | Sputnik, Gagarin, N1, V2 (phê phán) | Tư liệu Liên Xô phải kiểm giấy phép (`footage-sources.md`) |

Đề biên tập không bám sóng vẫn được đề xuất (Điều 4: tự do đề tài), nhưng ghi rõ "không có sóng" trong phiếu.

## 4. Mốc đoán trước năm 2027
Đây là lịch tham khảo để quét sóng đoán trước, **không phải đề đã chốt**. Mỗi mốc phải kiểm ngày trong `facts.md` trước khi dùng:
- 27/01: 60 năm Apollo 1.
- 23-24/04: 60 năm Soyuz 1.
- Giữa đến cuối 2027: Artemis III.
- 20/08 và 05/09: 50 năm phóng Voyager 2 và Voyager 1 (đề Sternenakte đã làm, phải có góc khác hẳn).
- 04/10: 70 năm Sputnik.
- 03/11: 70 năm Laika.

## 5. Không đề xuất
- Đề Sternenakte đã làm, trừ khi có móc tin tức mới và góc khác hẳn (`AGENTS.md`):
  - Voyager.
  - Ảnh cuối của Opportunity.
  - Psyche.
  - Mars 3.
  - Nhện trên Skylab.
  - SpaceX suýt phá sản và lần phóng Falcon 1 năm 2008.

  SpaceX nói chung thì không bị cấm.
- "NASA bestätigt Signal", James Webb "erschreckend" (đáng sợ), Beteigeuze "Erde in Gefahr" (Trái Đất gặp nguy), và các đề giật tít tương tự (hiến pháp Điều 3 mục 7).
- Người ngoài hành tinh, UFO, thuyết âm mưu làm đề chính.
- Tin tức không có câu chuyện lịch sử đi kèm.

## Lịch sử la bàn
- 1.10 (2026-12-23): Sếp chốt chuẩn 12-16 phút từ E014: sửa ô độ dài và tiêu chí kịp sóng trong phiếu.
- 1.9 (2026-12-05): MrBeast điều phối thay Sếp; Sếp chỉ duyệt chủ đề (và tiêu đề) qua MrBeast; hết credit báo MrBeast.
- 1.8 (2026-12-05): hết credit vidIQ thì nhắn Sếp nâng gói; mỗi đề đề xuất kèm kênh đích (bộ áo); quét bằng skill `quet-song`.
- 1.7 (2026-12-04): khớp bộ máy bản 4: vidIQ bắt buộc ở bước 1 (hết credit thì dừng, nhắn Sếp); nhịp khoảng 1 tập/ngày.
- 1.6 (2026-12-04): chống trùng đề trên toàn kho; nhịp quét theo sản lượng khoảng 1 tập/ngày; hết credit vidIQ thì báo Sếp; sửa tham chiếu ảnh AI và luật tiêu đề v4.4.
- 1.5 (2026-12-04): độ dài 15-30 phút theo hiến pháp 4.4: phiếu ghi nhóm độ dài và số bậc câu hỏi; điểm "kịp sóng" tính theo nhóm độ dài.
- 1.4 (2026-12-04): vá sau vòng chấm 2: ô bằng chứng có nhánh riêng cho sóng đoán trước; thêm Google Trends vào nguồn dự phòng.
- 1.3 (2026-12-04): nâng cấp theo đánh giá Gemini:
  - Luôn quét đủ 3 khung đầu.
  - Tiêu chí riêng cho sóng đoán trước.
  - Thêm nguồn dự phòng khi vidIQ thiếu dữ liệu.
  - Thang điểm: đổi "kho tư liệu" thành "kịp sóng". Phiếu thêm ô tiếng gốc và độ dài.
  - Ghi rõ đề SpaceX đã làm.
- 1.2 (2026-12-04): Opus soát lại: thêm thời điểm chạy la bàn và nơi lưu kết quả quét sóng; thêm từ khóa gợi ý cho ngách lân cận.
- 1.1 (2026-12-04): sửa sau QC: làm rõ "sóng ≤3 ngày" là lý tưởng, không có thì lùi khung; thêm ô "tuổi sóng" và "có số vidIQ" vào phiếu; ghi rõ mốc 2027 chỉ để tham khảo.
- 1.0 (2026-12-04): Sếp chốt: bám sóng mới nhất; quét theo thứ tự 1 ngày → 1 tháng; kết hợp sóng ngoài ngách; đề xuất phải xếp hạng và giải thích sóng; vidIQ dùng khi lấy được dữ liệu.
