# Gói phiên Opus: dong-goi · E012
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **14,734 token** / trần 60,000.
Luật cứng chống nổ ngữ cảnh (v5.3): tối đa **35 lượt/phiên** (1 chương hoặc tối đa 2 chương/phiên); cấm gom 8-10 chương hay toàn bộ ảnh ghép vào 1 phiên dài. Lỗi cơ học (plan_lint, căn đáy ≥ 180 px, YAML/JSON): chạy `plan_lint.py --auto-fix` trước, còn sót mới gọi `gemini-4-neon-medium`, cấm gọi Opus.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 176 |  |
| Trạng thái | 524 |  |
| Brief | 9,433 |  |
| Tư liệu (footage.yaml tóm tắt) | 0 | chưa có |
| Luật tiêu đề/thumbnail (2.1 + 2.3 + 3.8 E008) | 4,601 |  |

## Đề đã duyệt
- topic: Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden
- angle: Gỡ huyền thoại bị bỏ rơi trên vũ trụ; bài toán kỹ thuật động cơ đẩy RCS quá nhiệt & rò heli, căng thẳng quản trị rủi ro NASA-Boeing, đưa Starliner hạ cánh không người lái 09/2024, chuyển Butch Wilmore & Suni Williams sang Crew-9 (SpaceX) trở về 03/2025, kết nối mạch thời sự Starliner-1 chuẩn bị bay lại đầu năm 2027
- length_group: 22-26
- skin: raumzeugen
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Trạng thái
E012_starliner-iss: bước 2-tu-lieu, bộ áo raumzeugen, can_sep=False 
| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |
|---|---|---|---|---|---|
| promise | CHƯA: chưa chấm | /3 |  |  |  |
| facts | CHƯA: chưa chấm | /3 |  |  |  |
| script-machine | CHƯA: chưa chấm | /- |  |  |  |
| script | CHƯA: chưa chấm | /3 |  |  |  |
| voice-machine | CHƯA: chưa chấm | /- |  |  |  |
| voice | CHƯA: chưa chấm | /3 |  |  |  |
| plan-lint | CHƯA: chưa chấm | /3 |  |  |  |
| sheet | CHƯA: 1 cảnh chưa duyệt ở bản hiện tại | /2 |  |  |  |
| audio-master | CHƯA: chưa chấm | /- |  |  |  |
| render-check | CHƯA: chưa chấm | /- |  |  |  |
| final | CHƯA: chưa chấm | /3 |  |  |  |
| meta | CHƯA: chưa chấm | /3 |  |  |  |
| package | CHƯA: chưa chấm | /3 |  |  |  |
| thumbnail | CHƯA: chưa chấm | /3 |  |  |  |
| thumbnail-gpt | CHƯA: chưa ĐẠT: (chưa có thumbnail) | /3 |  |  |  |
| thumbnail-vidiq | CHƯA: chưa chấm | /3 |  |  |  |

tư liệu thật None (video thuần None, ảnh/tài liệu gốc None), None cảnh, thẻ None, ảnh AI {'ki': 0, 'illustration': 0}, điểm cuối None, chi phí {'tts_chars': 0, 'images': 0, 'vidiq_calls': 0, 'gpt_calls': 1, 'gemini_calls': 1}
Quỹ lượt Opus (v1.2.0): [OK] 25 lượt (cảnh báo ≥ 400, dừng cứng ≥ 600)
Còn thiếu để chốt: promise, facts, script-machine, script, voice-machine, voice, plan-lint, sheet, audio-master, render-check, final, meta, package, thumbnail, thumbnail-gpt, thumbnail-vidiq
Thumbnail (v5.4, 2 phương án): chưa thumb-offer

## Brief
# Brief E012: Boeing Starliner & die ISS (8 ngày thành 286 ngày)
- **Đề (Sếp chọn 2026-12-16, `status.yaml topic`)**: „Boeing Starliner & die ISS: Wie aus 8 Tagen im All neun Monate wurden“ (Boeing Starliner và ISS: 8 ngày trên vũ trụ thành chín tháng như thế nào). Đây là **tên làm việc**, không phải tiêu đề. Luật 2.1 mục 9 cấm cặp "dự tính → thực tế" trên tiêu đề và thumbnail (xem `research/vidiq_outliers_e012.md` mục 3).
- **Kênh / bộ áo**: raumzeugen. Kênh đích MrBeast chốt.
- **Nhóm độ dài**: 22-26 phút, nhắm **khoảng 24:00-24:40**. Lời đọc **2.850-2.950 chữ Đức** (130 chữ/phút ≈ 22:00-22:40). Cộng khoảng 1:40 tiếng gốc (8-9 đoạn) và khoảng 25 s nghỉ / end screen.
- **Kiểu cấu trúc (A.6)**: **K3 Câu hỏi lớn**, dạng điều tra gỡ huyền thoại "bị bỏ rơi trên vũ trụ" (gestrandet / im Stich gelassen). E011 dùng K2 Giải cứu (Voyager 1), nên E012 đổi kiểu đúng mặc định "hai tập liền nhau hai kiểu khác nhau". K3 gần video Nhện nhất, nên soát kỹ A.1 mục 7 (xem mục 11).
- **Hook**: ngắn, mở giữa cảnh khoảng 60 s, rồi đảo khung và nêu 3 câu hỏi. Đảo khung xong trước 1:45.
- **Thí nghiệm (hiến pháp Điều 6)**: không.
- **Độ nhạy**: không ai chết trong sứ mệnh. Challenger 1986 và Columbia 2003 chỉ xuất hiện qua lời Bill Nelson (F24): một câu, **không hình tai nạn, không âm thanh tai nạn** (luật cứng 5).

---

## 1. Câu hỏi lớn
**„Wurden Butch Wilmore und Suni Williams im All zurückgelassen, und wenn nicht: was ist dann wirklich passiert?“** (Wilmore và Williams có bị bỏ lại trên vũ trụ không, và nếu không thì chuyện thật là gì?)

Câu trả lời thật (trả dần, chốt ở chương 7-8):
- Họ không bị bỏ rơi. Họ được giữ lại vì tàu của họ không còn đáng tin để chở người về.
- Lỗi không nằm ở một người. Lỗi nằm ở một hộp cách nhiệt, một gioăng Teflon, và một mục tiêu chương trình ("phải có hai nhà cung cấp") đã đè lên quyết định kỹ thuật (F20, F39, Q08).

Điều câu chuyện nói về thế giới của người xem: an toàn đôi khi trông giống như "bỏ mặc", và một lời "Ja, ich habe versagt" (vâng, tôi đã thất bại) của người chỉ huy nặng hơn mọi tít báo.

## 2. Thang câu hỏi (7 bậc, leo thang) và re-hook
Mỗi bậc trả lời xong thì mở bậc sau lớn hơn. Mỗi bậc là **một câu hỏi thật có dấu "?"** trong lời đọc. Tổng 8-10 câu hỏi thật cả tập.

| Bậc | Mốc | Câu hỏi (DE → nghĩa VI) | Trả ở | Leo thang vì |
|---|---|---|---|---|
| 1 | 0:25 | „Warum fallen an einem nagelneuen Raumschiff 200 Meter vor der Station die Triebwerke aus?“ (vì sao tàu mới tinh mất động cơ cách trạm 200 m?) | Ch4 (cơ chế) | Câu hỏi kỹ thuật, ở mức một chuyến bay |
| 2 | 2:00 | „Wie konnte ein Vertrag über 4,2 Milliarden Dollar hierher führen, und wusste man es vorher?“ (hợp đồng 4,2 tỷ USD dẫn tới đây thế nào, người ta có biết trước không?) | Ch1-Ch2 | Mở từ một chuyến bay ra cả chương trình |
| 3 | 7:00 | „Warum können die Ingenieure das kaputte Teil nicht einfach anschauen?“ (vì sao kỹ sư không thể xem phần hỏng?) | Ch3 | Bằng chứng tự cháy, nên phải giữ tàu ở trạm |
| 4 | 9:40 | „Was genau schnürt die Triebwerke ab, und halten sie auf dem Heimweg?“ (cái gì bóp nghẹt động cơ, đường về có trụ không?) | Ch4 | Từ "vì sao hỏng" sang "có chở người về được không" |
| 5 | 12:10 | „Wer entscheidet, und warum schickt niemand sofort einen Dragon?“ (ai quyết, sao không phóng ngay một tàu Dragon?) | Ch5 | Xung đột NASA–Boeing, mạng người |
| 6 | 14:40 | „Sind die beiden jetzt gestrandet?“ (giờ hai người có bị mắc kẹt không?) | Ch6-Ch7 | Đúng huyền thoại cả thế giới tin |
| 7 | 19:00 | „Wer hat versagt?“ (ai đã thất bại?) | Ch8 (đỉnh, khoảng 78-86%) | Từ kỹ thuật sang trách nhiệm, lật bằng chính lời Wilmore |
| Kết | 22:30 | „Soll Starliner je wieder Menschen fliegen?“ (Starliner có nên chở người lần nữa?) | Ch9, mở cho người xem | Thành câu hỏi tranh luận (CTA 2) |

**Lịch re-hook chống "thung lũng chán" phút 5-15** (bảng chấm E010+, mục hấp dẫn + giữ chân 45/100). Không để quá 2:30 không có móc. Cú rẽ nhỏ (doch / aber / allerdings) khoảng 30-60 s một cú.

| Mốc | Loại re-hook | Nội dung |
|---|---|---|
| 0:55 | Vòng mở | Teaser: „Und Ende August kommt aus dem Lautsprecher ein Geräusch, das um die Welt geht.“ (cuối tháng Tám, từ loa phát ra một âm thanh lan khắp thế giới), trả ở 14:40 |
| 1:40 | 3 câu hỏi | Đảo khung: triệu chứng → hợp đồng → "bị bỏ rơi?" |
| 4:20 | Câu móc cuối chương | „Und dieses eine Leck lassen sie drin.“ (và họ để nguyên chỗ rò đó) |
| 5:45 | Bộ đếm leo thang | Rò heli 1 → 3 trong đêm đầu (thẻ đếm, F14) |
| 6:50 | Kết thúc giả #1 | Ghép nối xong, Q01 đã nghe ở mở đầu → „Angedockt. Aber Calypso kann nicht mehr nach Hause.“ (đã ghép nối, nhưng Calypso không về được nữa); lúc này đã đủ 5 chỗ rò |
| 8:10 | Hé lộ | Module Dịch vụ tự cháy, bằng chứng mất. Tàu thử trong sa mạc New Mexico làm lại lỗi (F19) |
| 9:30 | Câu móc | „In der Wüste passiert dasselbe wie im Orbit.“ (trong sa mạc xảy ra đúng như trên quỹ đạo) |
| 10:40 | Nghịch lý | Bình giữ nhiệt tự bóp nghẹt mình (F20a) |
| 11:30 | Kết thúc giả #2 | 27/07: 27 động cơ chạy gần bình thường (F21). Boeing: an toàn → „Die NASA-Ingenieure sehen das anders.“ (kỹ sư NASA thấy khác) |
| 12:10 | Đếm ngược quyết định | 24/08, họp ở Houston |
| 13:40 | Tiếng gốc | Nelson / Stich (OT03) |
| 14:40 | Trả vòng mở | Tiếng "sonar" (OT04) |
| 15:40 | Kết thúc giả #3 | Calypso hạ cánh an toàn, nhưng lỗi mới ở chính khoang lái (F28) |
| 16:45 | Giải tỏa | Crew-9 ghép nối với 2 ghế trống và 2 bộ đồ, có đường về → **CTA 1** |
| 17:30 | Gỡ huyền thoại | Chỉ huy trạm, đi bộ ngoài trạm, kỷ lục (F33, F34), Q05 |
| 19:00 | Lật lớn | „Hat Boeing versagt? Ja. … Habe ich versagt? Ja.“ (Q07) |
| 20:30 | Trả cài #1 | Báo cáo PIT 02/2026: mất điều khiển 6 bậc tự do, Type-A |
| 22:30 | Thời sự | Starliner-1 không người, sớm nhất đầu 2027 |

## 3. Cài trước, trả sau (5 cặp; 2 cặp chính đúng A.5, 3 cặp phụ ngắn)
| # | Cài (chương, mốc) | Trả (chương, mốc) | Mã |
|---|---|---|---|
| **#1 (chính)** | Mở đầu 0:45: „Was in diesen Minuten wirklich passiert, schreibt die NASA erst knapp zwei Jahre später offiziell auf.“ (những phút này thật ra ra sao, gần hai năm sau NASA mới ghi chính thức) | Ch8 khoảng 20:30: báo cáo PIT xác nhận mất điều khiển 6 bậc tự do; đối chứng cách nói 06/2024 („damals hieß es …“) | F16, F16a, F38 (khóa M4) |
| **#2 (chính)** | Mở đầu và Ch5: tít báo „gestrandet“ / „im Stich gelassen“ (mắc kẹt / bị bỏ rơi) | Ch7 khoảng 18:20: Wilmore „Wir fühlen uns nicht im Stich gelassen …“ (Q05) | Q05, F30, F32-F34 |
| #3 | Ch2 4:00: Williams đặt tên tàu „Calypso“ theo tàu của Cousteau (12/2019) | Ch6 khoảng 15:30: „Touchdown, Calypso“. Tàu hạ cánh mà không có người đặt tên cho nó | F07, F29, OT05 |
| #4 | Ch5 13:50: bộ đồ xanh của Boeing không cắm được vào Dragon; chỗ nằm tạm trên sàn Crew-8 | Ch6 16:30: Crew-9 mang 2 bộ đồ SpaceX may theo số đo và 2 ghế trống | F22, F23, F31 |
| #5 | Ch2 4:10: trước phóng, chấp nhận 1 chỗ rò heli, "vẫn bay an toàn dù rò tệ hơn 100 lần" | Ch8 21:10: báo cáo không đổ cho một chỗ rò; nó nêu một **mục tiêu** đã chi phối quyết định "nhất là trong và ngay sau sứ mệnh". Lời không nói việc chấp nhận chỗ rò trước phóng là do mục tiêu đó (PIT không nói vậy) | F11, F39, Q08 |

## 4. Bố cục từng chương
Tên chương trên hình chỉ ghi tên, không "KAPITEL" hay số. Ước chữ là lời đọc, không gồm tiếng gốc.

| Chương | Mốc | Chữ | Mã facts | Tiếng gốc | Giữ chân / cài-trả |
|---|---|---|---|---|---|
| Mở: **Zweihundert Meter** (hai trăm mét) | 0:00-1:45 | 190 | F12, F15, F16, F17, F36, (Q02 chữ) | **OT02 (Q01)** khoảng 0:40, 6 s | Hook, cài #1, cài #2, vòng mở "sonar", sa bàn 3D trước 2:00 |
| 1 **Der Festpreis** (giá cố định) | 1:45-4:15 | 300 | F01, F02, F03, F04, F05, F06 | — | Bậc 2; cú rẽ: SpaceX bay từ 2020, Boeing thì chưa |
| 2 **Ein akzeptiertes Leck** (một chỗ rò được chấp nhận) | 4:15-7:00 | 310 | F07, F08, F09, F10, F11, F12, F14, F14a, F14b, F17 | **OT01** khoảng 5:20, 8 s | Cài #3, cài #5, bộ đếm rò heli, kết thúc giả #1 |
| 3 **Beweise, die verglühen** (bằng chứng cháy rụi) | 7:00-9:35 | 290 | F18, F19, F13 (phần cấu tạo) | — | Bậc 3; hé lộ White Sands |
| 4 **Die Thermoskanne** (bình giữ nhiệt) | 9:35-12:05 | 320 | F13, F20, F20a, F20b, F21 | — | Bậc 4, trả bậc 1; nghịch lý; kết thúc giả #2 |
| 5 **Der 24. August** (ngày 24 tháng Tám) | 12:05-14:35 | 290 | F24, F25, F21, F22, F23, F30 | **OT03 (Q03 + Q04)** khoảng 13:20, 18 s + 7 s | Bậc 5; cài #4; đổi sắc thái sang nghiêm |
| 6 **Calypso fliegt allein** (Calypso bay một mình) | 14:35-17:05 | 310 | F26, F27, F28, F29, F31, F23 | **OT04** khoảng 14:50, 10 s; **OT05** khoảng 15:35, 5 s; **Q06** khoảng 16:00, 5 s | Bậc 6; trả vòng mở; trả #3, #4; kết thúc giả #3; **CTA 1** khoảng 16:50 |
| 7 **Neun Monate** (chín tháng) | 17:05-19:30 | 320 | F32, F33, F34, F42, F45, F35, F36 | **Q05** khoảng 18:20, 12-15 s (nếu có băng PD; không có thì trích bằng chữ); **OT06** khoảng 19:00, 5 s | Gỡ huyền thoại (trả #2), DACH 1 |
| 8 **Wer hat versagt?** (ai đã thất bại?) | 19:30-22:10 | 290 | F38, F39, F16a, F11 | **OT06b (Q07)** khoảng 19:45, 12 s; Q08 chữ trên hình | Bậc 7 = **đỉnh / lật**; trả #1, #5 |
| 9 **Nach heutigem Stand** (theo tình hình hôm nay) | 22:10-24:30 | 270 | F37, F40, F43, F44, F41, F41a, F41b | — | DACH 2; **CTA 2**; quay về hình mở; **CTA 3** 8-10 s cuối |
| **Tổng** | khoảng 24:30 | **2.890** | | **8-9 đoạn**, khoảng 1:35-1:45 | |

Đủ tiếng gốc trong 6 phút đầu: **OT02 (0:40) và OT01 (5:20)**, vượt mức tối thiểu 1 đoạn. Mật độ khoảng 2,5-3 phút một đoạn. Có quãng không tiếng gốc 0:45-5:20 (Ch1 là bối cảnh hợp đồng), nên Ch1 phải giữ nhịp bằng cú rẽ và hình tư liệu OFT-1, OFT-2. Không kể biên niên khô.

### Mở: Zweihundert Meter (0:00-1:45, khoảng 190 chữ)
- Câu đầu ở giữa cảnh, thì hiện tại: 06/06/2024, Starliner tiếp cận ISS. Động cơ RCS của Module Dịch vụ lần lượt bị phần mềm ngắt, **5 trong 28** (F15). **Không nêu hướng đặt động cơ.**
- Wilmore chuyển sang lái tay, giữ tàu ở **điểm chờ khoảng 200 m** trước trạm (F16). Houston xin miễn trừ luật bay, đốt thử xung ngắn, cứu lại 4 trong 5.
- Diễn biến kể theo **PIT 02/2026** (khóa M4). Q02 (Wilmore, "single fault tolerance") chỉ được hiện bằng **chữ trên hình kèm nguồn Ars Technica 2025**, và chỉ khi đã đối chiếu bài gốc (⚠). Không đối chiếu được thì kể bằng lời, không ngoặc kép.
- Ghép nối 17:34 UTC, „mehr als eine Stunde später als geplant“ (trễ hơn kế hoạch hơn một giờ) (F17). **Chỉ được nói "hơn một giờ"**, không nói 73 hay 80 phút.
- **OT02 / Q01**: „Schön, an der großen Stadt am Himmel angedockt zu sein.“
- Hai con số, bắt buộc trước 0:60: kế hoạch **rund acht Tage** (khóa M1, không viết "eine Woche" hay "8 bis 14 Tage"), thực tế **286 Tage**, neun Monate (F36, khóa M2).
- Cài #1 (câu "gần hai năm sau mới ghi chính thức"), cài #2 (tít „gestrandet“), vòng mở tiếng loa.
- 3 câu hỏi đảo khung (bậc 1 + hé bậc 2 + bậc 6). **Không** mời đăng ký.
- **Sa bàn chiều sâu 8-10 s trước 2:00** (khoảng 1:05-1:15): mô hình 3D Technical Studio Model Starliner (Khoang lái + Module Dịch vụ, 4 „doghouses“) ở điểm chờ trước ISS. PNG nền trong qua 9router, có `refs`, ghi bảng màu vật liệu thật. **Không SVG** (luật cứng 19). Chủ thể cách đáy ≥ 180 px.

### Ch1: Der Festpreis (1:45-4:15, khoảng 300 chữ)
- 16/09/2014: Boeing 4,2 tỷ, SpaceX 2,6 tỷ, giá cố định, tối đa 6 chuyến (F01). Cú rẽ: Boeing nhận nhiều tiền hơn mà về sau.
- OFT-1 12/2019: đồng hồ lệch 11 giờ, không tới được trạm, 80 khuyến nghị (F02). OFT-2: 13 van kẹt vì axit nitric (F03); bay lại 05/2022 có trục trặc (F04). 06/2023: dây dù, băng keo dễ cháy (F05).
- Crew Dragon bay vận hành từ 2020. Boeing lỗ **mehr als zwei Milliarden Dollar** (F06). Giải thích giá cố định bằng một so sánh đời thường.
- Móc cuối chương: vẫn chưa ai bay trên Starliner, cho tới tháng 6/2024.

### Ch2: Ein akzeptiertes Leck (4:15-7:00, khoảng 310 chữ)
- Con người: Wilmore 61 tuổi, Williams 58 tuổi, phi công thử nghiệm Hải quân, chuyến thứ 3 (F08). **Mỗi người một chi tiết đời thường**. Williams đặt tên **Calypso** (F07, cài #3).
- Atlas V chở người lần đầu sau Mercury-Atlas 9 của Gordon Cooper, 61 năm (F09). Hai lần hủy: van rung kêu vo ve, máy tính dừng ở T−3:50 (F10).
- **1** chỗ rò heli. Không thay gioăng. Câu nguyên văn "100 times worse" chỉ dùng ý, dịch sát (F11 ⚠, cài #5). Không nêu mm.
- **OT01** phóng 05/06/2024 14:52 UTC (F12). Chỉ dùng câu nghe rõ trên băng.
- Đêm đầu thêm 2 chỗ rò, thành **3** (F14). Sau ghép nối là chỗ thứ **4**, tuần sau chỗ thứ **5** (F14a, F14b). Bộ đếm trên hình theo khóa M3, **không viết "fünf Lecks beim Start"**.
- Kết thúc giả #1: ghép nối xong (Q01 đã dùng ở mở đầu, không phát lại; chỉ nhắc bằng lời).

### Ch3: Beweise, die verglühen (7:00-9:35, khoảng 290 chữ)
- Module Dịch vụ không có lá chắn nhiệt và cháy trong khí quyển, nên phần hỏng không bao giờ về đất. Vì vậy Starliner phải ở lại trạm suốt mùa hè (F18).
- 07/2024 White Sands: bắn một động cơ cùng loại theo đúng chuỗi xung lúc bay lên. Lời chỉ nói **„Hunderte Zündimpulse“** (hàng trăm xung) hoặc không nêu số (F19 ⚠).
- Cấu tạo ngắn: 28 RCS + 20 OMAC trong 4 doghouse; OMAC mạnh hơn khoảng 17 lần (F13). Hệ mét: khoảng 378 N và 6.670 N. Không lbf.
- Móc: động cơ trong sa mạc tụt lực đúng như trên quỹ đạo.

### Ch4: Die Thermoskanne (9:35-12:05, khoảng 320 chữ)
- Cơ chế: gioăng poppet Teflon mềm ra, phồng, trồi, bóp dòng N₂O₄; dòng oxy hóa hai pha (F20). **Không nêu số độ.** Câu PIT dịch sát, có thể hiện bằng chữ trên hình.
- **Nghịch lý doghouse** (F20a): lớp cách nhiệt làm ra để giữ ấm thì lại giữ nhiệt khi xung dồn dập. So sánh đời thường: bình giữ nhiệt. Sa bàn 3D doghouse cắt lớp, chuyển động camera; khối trừu tượng dùng `sabaan_abstract`.
- Trước CFT chưa từng thử cả cụm doghouse đủ chu trình nhiệt (F20b).
- 27/07: 27 động cơ chạy gần bình thường. Boeing coi là đủ; kỹ sư NASA phản bác: không đoán được lúc đốt rời quỹ đạo (F21). Kết thúc giả #2, trả bậc 1.

### Ch5: Der 24. August (12:05-14:35, khoảng 290 chữ)
- Họp Agency Flight Readiness Review ở Houston; quyết định đồng thuận (F24).
- **OT03**: Nelson (Q03, câu 2 + câu 3, ≤ 20 s) và Stich (Q04, khoảng 7 s). Nhắc Challenger / Columbia đúng một câu, theo lời Nelson.
- Boeing không có người phát biểu ở họp báo: **„Boeing beugt sich der Entscheidung“** (Boeing chấp nhận quyết định). **Không dùng câu Nappi** (F25 ⚠).
- Phương án sơ tán trên Crew-8 Endeavour: **„provisorische Plätze am Kabinenboden“** (chỗ nằm tạm trên sàn khoang); không nêu C5 / C7 (F22 ⚠). Bộ đồ không cắm chéo được (F23, cài #4).
- Vì sao không phóng Dragon rỗng: trạm không khẩn cấp, nên đưa hai người vào biên chế đoàn trạm và chuyến luân phiên Crew-9 (F30). **Không nêu chi phí.**

### Ch6: Calypso fliegt allein (14:35-17:05, khoảng 310 chữ)
- **OT04** tiếng "sonar" 31/08 (bản thu NASA gốc, không lấy bản đài lồng nhạc). Tin lan khắp thế giới. NASA giải thích là hồi tiếp âm thanh (F26). Đây là huyền thoại nhỏ.
- 06/09 22:04 UTC tách trạm không người, chuỗi xung ngắn; không nêu "12" (F27 ⚠). Trên đường về có **lỗi mới, thứ ba, lần này ở chính khoang lái** (F28). Kết thúc giả #3.
- **OT05** „Touchdown, Calypso“ (⚠ đối chiếu băng). 04:01 UTC 07/09 ở White Sands (F29). **Không nói "đầu tiên đáp đất bằng túi khí"**. Trả #3.
- **Q06** Williams 13/09: „Das ist mein Glücksort …“ Đổi sắc thái sang ấm.
- Crew-9: Cardman và Wilson bị rút. 28/09 phóng với Hague và Gorbunow, 2 ghế trống, 2 bộ đồ. 29/09 ghép nối (F31, F23, trả #4). **Điểm giải tỏa, ngay sau đó là CTA 1.**

### Ch7: Neun Monate (17:05-19:30, khoảng 320 chữ)
- Tiếp tế đều; khoảng 900 giờ nghiên cứu (F32). Williams làm chỉ huy ISS lần thứ hai từ 22/09/2024 (F33). Đi bộ ngoài trạm 30/01/2025; kỷ lục nữ 62 giờ 6 phút, vượt Peggy Whitson (F34).
- **Gỡ huyền thoại**: Q05 Wilmore „Wir fühlen uns nicht im Stich gelassen, nicht festgesteckt, nicht gestrandet …“ (⚠ tra đúng bản ghi 02/2025). Trả #2.
- DACH 1 (khoảng 40 s): Columbus, điều hành từ Oberpfaffenhofen (F42, nói chung, không bịa thí nghiệm). Suất ghế ESA đi theo phía Mỹ (F45, có rào; xem mục 7).
- Crew-10 tới; 18/03/2025 21:57 UTC đáp biển gần Tallahassee, Golf von Mexiko, cá heo (F35). **OT06** (⚠ nguyên văn theo băng).
- **286 Tage, 4.576 Erdumrundungen, rund 195 Millionen Kilometer, rund 36-mal so lang wie geplant** (F36). Không phải kỷ lục Mỹ (Rubio 371 ngày).
- Móc: „Und dann sagt der Kommandant einen Satz, mit dem niemand gerechnet hat.“ (rồi người chỉ huy nói một câu không ai ngờ)

### Ch8: Wer hat versagt? (19:30-22:10, khoảng 290 chữ). ĐỈNH
- **OT06b / Q07**: „Hat Boeing versagt? Ja. Hat die NASA versagt? Ja. Habe ich versagt? Ja …“ (⚠ nghe đối chiếu từng chữ, tìm mốc giây; không khớp thì bỏ ngoặc kép). Khoảng lặng 1-1,5 s. Hợp chỗ dùng „ihr“.
- 02/2026 báo cáo PIT: **„die höchste Stufe der NASA-Unfallklassifizierung“** (Type-A). Không nêu số trang, không nêu ngưỡng thiệt hại (F38 ⚠). Trả #1: „Erst knapp zwei Jahre später steht es in einem offiziellen Bericht.“ (F16a)
- Q08 Isaacman, 1-2 câu bằng chữ trên hình: mục tiêu "hai nhà cung cấp" đã chi phối quyết định (F39). Trả #5, có rào như ở mục 3.

### Ch9: Nach heutigem Stand (22:10-24:30, khoảng 270 chữ)
- 24/11/2025: số chuyến cam kết của Boeing từ 6 xuống 4; Starliner-1 thành chuyến chở hàng không người (F37). **„Nach heutigem Stand: frühestens Anfang 2027, ohne Besatzung“** (khóa M5). Chuyến chở người sớm nhất 2028, chỉ là kế hoạch. ISS ngừng khoảng 2030 (F40). **Không nêu tên tổ bay Starliner cũ**, không dùng lịch 2025/2026.
- DACH 2 (khoảng 40 s): Orion bay nhờ Module Dịch vụ châu Âu, lắp ở Bremen, 24 động cơ điều khiển tư thế từ Lampoldshausen; Artemis I bay theo kế hoạch (F43, F44). Chỉ đặt đối chiếu; xem mục 7.
- Cái giá con người: đó là chuyến bay cuối của cả hai. Wilmore nghỉ 08/2025 sau 25 năm; Williams nghỉ 27/12/2025, tổng 608 ngày trên vũ trụ (F41, F41a, F41b). Kể ngắn, ấm.
- **CTA 2**, rồi quay về hình mở (điểm chờ 200 m), rồi **CTA 3**.

## 5. Ba CTA (luật v5.8, A.12 mục 3-5; từ E010 là điều kiện Đạt/Trượt)
1. **Mời đăng ký, đúng 1 câu, 3-5 s**, ở **khoảng 16:50 (khoảng 69%)**, ngay sau điểm giải tỏa "Crew-9 ghép nối, 2 ghế trống, 2 bộ đồ: đã có đường về" (trả #4).
   - Không trong 2 phút đầu. Không giữa cao trào: đỉnh nằm ở Ch8, từ 19:30.
   - Mẫu (người viết được đổi chữ, giữ độ dài): „Wenn ihr solche Geschichten bis zum letzten Dokument verfolgen wollt: abonniert Raumzeugen.“ (nếu các bạn muốn theo những chuyện thế này tới tài liệu cuối cùng, hãy đăng ký Raumzeugen)
   - Cả tập chỉ 1 câu; máy coi hơn 1 câu là LỖI.
2. **Câu hỏi gợi tranh luận ở chương cuối**, Ch9 khoảng 23:20, sau đoạn Starliner-1.
   - Chính: „Hättet ihr Butch und Suni mit Starliner heimfliegen lassen, mit 27 funktionierenden Triebwerken und einer Vorhersage, der niemand ganz traute?“ (các bạn có để Butch và Suni bay về bằng Starliner không, với 27 động cơ còn chạy và một dự đoán không ai tin hẳn?)
   - Dự phòng: „Würdet ihr 2028 in einen Starliner steigen?“ (năm 2028 các bạn có bước vào một chiếc Starliner không?)
   - Cùng câu này (hoặc bản gọn) vào bình luận ghim (C.5).
3. **8-10 s cuối là cầu nối**, **tuyệt đối không lời chào** (không tschüss, không bis zum nächsten Mal, không danke fürs Zuschauen).
   - Mẫu nối sang **E004 Skylab 4** (cùng mạch "huyền thoại về phi hành gia trên trạm"): „Gestrandet waren die beiden nie. Über drei andere Astronauten erzählt man sich seit 1974 etwas viel Hartnäckigeres: einen Streik im All.“ (hai người chưa bao giờ mắc kẹt. Về ba phi hành gia khác, người ta kể từ 1974 một chuyện còn dai dẳng hơn nhiều: một cuộc đình công trên vũ trụ)
   - E004 phải đã đăng hoặc có trong kho. Không thì dùng E003 Hubble. Chốt ở gói end screen (C.5).
   - Mốc năm 1974 phải soát với `facts.md` của E004 trước khi dùng.

## 6. Điều mới so với video tiếng Đức cùng đề
Theo vidIQ 2026-12-16 (`research/vidiq_outliers_e012.md` mục 2): chỉ có bản tin ngắn 6-9 phút từ 2024 (WELT 70K, Niklas Kolorz 79K, tagesschau 52K), tất cả bám góc „Gefangen im Weltall“ (bị giam trên vũ trụ). **Chưa có phim tài liệu tiếng Đức dài nào kể trọn từ 06/2024 tới 2026.** Điều mới của E012:
1. **Báo cáo PIT 02/2026 và Type-A** (F38, Q08): sau mọi video tiếng Đức hiện có. Đối chiếu cách nói 06/2024 với kết luận 2026 (khóa M4).
2. **Cơ chế Teflon và nghịch lý doghouse** (F20, F20a, F20b), dựng sa bàn 3D: các bản tin chỉ nói "lỗi động cơ".
3. **Bằng chứng tự cháy** (F18), nên tàu phải ở trạm, và thử ở White Sands (F19).
4. **Lời Wilmore "Habe ich versagt? Ja"** (Q07) và Q05: chính nhân vật gỡ huyền thoại.
5. **Chi tiết hậu cần ít ai kể**: bộ đồ không cắm chéo, chỗ nằm tạm trên sàn Crew-8, 2 ghế trống của Crew-9 (F22, F23, F31).
6. **Thời sự đến cuối 2026**: hợp đồng 6 xuống 4, Starliner-1 không người, sớm nhất đầu 2027, nghỉ hưu của cả hai (F37, F40, F41a, F41b).
7. Không trùng đề Sternenakte (không thuộc danh sách cấm làm lại).

## 7. Góc DACH (chuẩn theo facts.md, khoảng 1:20 tổng, chia 2 chỗ)
- **Ch7 (khoảng 40 s)**:
  - Wilmore và Williams làm việc cả trong Columbus, phòng thí nghiệm ESA, do Col-CC của DLR ở **Oberpfaffenhofen gần München** điều hành 24/7 (F42). **Nói chung**, không nêu thí nghiệm cụ thể.
  - Phi hành gia ESA lên ISS qua suất phía Mỹ; khi Boeing chưa chở người, mọi suất phía Mỹ đi bằng Crew Dragon (F45). Tên DACH: Gerst, Maurer (Đức), Sieber (Thụy Sĩ); **Possnig (Áo) là đội dự bị**, phải nói đúng vậy.
  - **"Nút thắt ghế" là suy luận**: chỉ dùng dạng có rào („jeder Platz zählt“, mỗi chỗ đều quý) hoặc câu hỏi. **Không khẳng định ai mất suất, không trình như sự thật đã chứng minh.**
- **Ch9 (khoảng 40 s)**:
  - Orion bay nhờ **Module Dịch vụ châu Âu (ESM)**: ESA cung cấp, Airbus làm nhà thầu chính, lắp ở **Bremen**, 24 động cơ 220 N của ArianeGroup ở **Lampoldshausen** (F43, F44). Artemis I khoảng 25,5 ngày, hoạt động theo kế hoạch.
  - **CẤM**: nói ESM "không một lỗi nhỏ"; kết luận "Đức làm tốt hơn" (thiết kế và môi trường nhiệt khác hẳn); nêu Beyond Gravity / Magna Steyr (không nguồn).
  - Chỉ đặt đối chiếu: cùng loại bộ phận, NASA giao cho châu Âu.
- **KHÔNG dẫn Ulrich Walter** dưới bất kỳ dạng nào (F46: không có câu gốc, ngày, kênh).
- Tư liệu ESA (CC BY-SA IGO) chỉ dùng nếu giấy phép không đòi ghi công trên hình (luật cứng 14). Ghi công ở mô tả.

## 8. 30 giây đầu so với E001 (A.12 mục 1)
**Chưa có số giữ chân 30 giây (Analytics) của E001**, nên mới so được về cách làm, chưa có số để chứng minh.

| Điểm | E001 (Apollo 8) | E012 | Vì sao giữ chân không kém |
|---|---|---|---|
| Hình mở | Phòng điều khiển Houston, không tín hiệu (tàu sau Mặt Trăng: cảnh chờ, không có hình chính sự kiện) | Cảnh tiếp cận ISS thật 06/06/2024 (NASA PD), chính khoảnh khắc nguy hiểm; GPT xếp hạng ở `hook.yaml` | Hình đúng sự kiện, có chuyển động thật |
| Mối nguy | "Một động cơ phải đánh lửa, không có đường thứ hai" (giả định, chưa xảy ra) | Động cơ đang tắt từng cái, 5 trong 28, cách trạm 200 m (đang xảy ra) | Nguy hiểm hiện tại, đếm được |
| Câu hỏi lớn | Khoảng 0:25: „Warum schickt die NASA drei Menschen ausgerechnet so zum Mond?“ | Khoảng 0:25: bậc 1 (vì sao mất động cơ), cộng con số 8 → 286 trước 0:60 | Câu hỏi đến cùng mốc, kèm cú tương phản số |
| Tiếng gốc | Không có trong 30 giây đầu | OT02 khoảng 0:40 (Q01) | Có nhân chứng ngay từ phút đầu (A.8) |
| Nhịp cắt | Theo luật cũ (5-8 s) | Lần chuyển cảnh đầu 5,0-6,5 s, thẻ hook Cấp 1 ≤ 7,0 s, cảnh mở sạch (v5.9) | Nhịp nhanh hơn, đúng chuẩn mới |

Khi có số E001: điền vào `qa/` và cập nhật mục này trước cổng kịch bản.

## 9. Tiêu đề và Hook text thumbnail (tạm, chờ Sếp duyệt)
- **Tiêu đề và Hook text thumbnail do Opus soạn 3 phương án ở bước `dong-goi` (skill `dat-tieu-de` / `tao-thumbnail`, nhánh A vidIQ) ngay sau brief này**, rồi **trình Sếp duyệt cùng lúc với kịch bản final**. Đây là cách làm của tập này theo yêu cầu điều phối, khác thứ tự mặc định của cổng 2 bước.
- **Tạm lấy PA1 để khóa `promise.md`**. Brief và kịch bản bám lời hứa này; Sếp đổi phương án thì soát lại các chỗ trả lời hứa.
  - PA1 tạm (K5, không trùng E011 K4): „Starliner: Warum die NASA die Crew nicht mit Boeing zurückholte“ (Starliner: vì sao NASA không đưa tổ bay về bằng tàu Boeing), 63 ký tự.
  - Hook text tạm: dòng 1 trắng „5 TRIEBWERKE AUS“ (5 động cơ tắt), dòng 2 vàng „200 M VOR DER ISS“ (cách ISS 200 m). Không lặp chữ của tiêu đề.
  - **Lời hứa được trả ở**: Ch5, khoảng 13:20-14:00 (Q04 „zu viel Unsicherheit“, quá nhiều bất định). Trước mốc 75% (18:20). Con số trên hook (5, 200 m) xuất hiện trong 60 giây đầu.
- Cấm (đã ghi trong bảng vidIQ): cặp „Geplant für 8 Tage“ / "dự tính → thực tế"; Katastrophe, Desaster, Tragödie, Drama; „jetzt“, „neu“, „verrät“. Không dùng khuôn K4. Mọi con số trên tiêu đề soát với F12 / F36.

## 10. Hình và sàn tư liệu (định hướng cho `ke-hoach-chuong`)
- Ước tư liệu thật **khoảng 78-82%**, đạt sàn 75%, không cần `floor_override`. Nguồn NASA PD dồi dào: phóng, tiếp cận / ghép nối, họp báo, đời sống ISS, đi bộ ngoài trạm, hạ cánh White Sands, đáp biển, Crew-9.
- Chỗ cần minh họa: cơ chế doghouse / Teflon (Ch4), cấu tạo 28 + 20 động cơ (Ch3), sa bàn điểm chờ 200 m (mở đầu). Chỉ PNG nền trong: ưu tiên 3D Technical Studio Model, sau đó ảnh thật NASA xóa nền. **Không SVG.** Khối minh họa liền ≤ 30 s.
- Báo cáo PIT, hợp đồng, Q08: trang tài liệu gốc có chuyển động camera, được tính vào tư liệu thật.
- Năm hình phải khớp: OFT-1 2019, OFT-2 2022, CFT 2024, không lẫn. Không dùng ảnh Crew Dragon khác chuyến làm hình Crew-9 khi lời khẳng định đúng chuyến (`stand_in`).
- Thẻ: thẻ nhân vật Wilmore và Williams (tuổi lúc phóng, F08), thẻ mốc (05/06/2024 · Cape Canaveral; 24/08/2024 · Houston; 18/03/2025 · Golf von Mexiko), thẻ tàu (Starliner · 28 RCS). Trần 4 lớp chữ mỗi phút. Không chữ nguồn trên hình.

## 11. Chốt chặn cho người viết (soát trước khi chạy TTS)
- Khóa M1-M5 của `facts.md`: chỉ dùng cách viết ở cột "Khóa".
- Mọi dòng ⚠ (Q02, Q03, Q04, Q05, Q07, OT01, OT04-OT06, F11, F17, F19, F22, F25, F27, F38, F44, F45) phải đối chiếu băng hoặc bài gốc trước cổng kịch bản. Không khớp thì bỏ ngoặc kép, chỉ diễn giải.
- **F46 Walter: không dùng. F25 Nappi: không trích. F29: không "đầu tiên". F44: không "không lỗi nhỏ". F45: không khẳng định nút thắt ghế. F17: chỉ "hơn một giờ".**
- A.1 mục 7 (K3 dễ trượt): không „Damit hätte die Geschichte enden können“, không „Die eigentliche Frage war also nicht mehr …, sondern …“, không „[X] ist nicht hier, weil …“. A.1 mục 8: không câu sáo giật tít.
- Xưng „ihr“ 2-3 lần (CTA 1, Ch8, CTA 2). Không „Sie“. Hệ mét. Không câu nào báo AI.
- Câu hỏi thật 8-10. Kết thúc giả 3 lần (chuyện không có người chết, nên được tối đa 4). Gỡ huyền thoại: 1 chính („gestrandet“), 1 phụ (tiếng sonar).
- Không lặp chương: Q01 chỉ phát ở mở đầu; Ch2 nhắc ghép nối bằng lời, không phát lại băng.


## Luật tiêu đề/thumbnail (2.1 + 2.3 + 3.8 E008)
### 2.1 Luật cứng
1. **Độ dài**: 45-70 ký tự. Tên sứ mệnh, tàu hoặc người phải nằm trong 40 ký tự đầu, vì điện thoại cắt khoảng 55-60 ký tự.
   - Với K7 và tên ít người biết, danh xưng neo (điểm 2) nằm trong 40 ký tự đầu là đủ.
   - Với K9 và dạng `[câu móc] | [Tên]`: phần trước dấu "|" dài tối đa 38 ký tự, để tên bắt đầu trước ký tự 42 và hiển thị trọn trong 55 ký tự đầu.
   - Ngoại lệ: thêm hậu tố "– Originalaufnahmen" (tư liệu gốc) thì được dài tới 75 ký tự, miễn phần lõi nằm trong 55 ký tự đầu.
   - Điều kiện dùng hậu tố:
     - Thumbnail là khung hình thật.
     - Video có từ 75% tư liệu thật (từ E003; trước đó 80%).
     - Tối đa 1 trên 3 tập.
   - Không dùng cụm "echte Aufnahmen", vì đó là chữ ký của Tiefe & Ferne.
2. **Tên còn ít người biết** (Jähn, Merbold, Spacelab, Venera) có hai cách:
   - Neo bằng danh xưng trước, ví dụ "Der erste Deutsche im All" (người Đức đầu tiên lên vũ trụ).
   - Dùng dạng `[câu móc] | [Tên] ([năm])`: câu móc đứng trước, tên đứng sau dấu "|".

   Tên riêng vẫn phải có trong tiêu đề.
3. **Mọi lời hứa trong tiêu đề phải đúng với video.** Con số phải có trong `facts.md` và xuất hiện trong 60 giây đầu video.
4. **Cấm các từ sau**:
   - Giật tít: NASA bestätigt, SENSATION, EILMELDUNG, IRRE, schockiert(e) alle, ENDLICH, verrät, "Die Antwort schockierte".
   - Gợi cảnh rùng rợn: Leichen (xác chết), Horror.
   - Thời sự: "jetzt" (bây giờ), "neu" (mới), khi video chủ yếu là lịch sử.
   - Emoji.
5. **Không in hoa cả một từ.** Chỉ viết tắt mới in hoa: NASA, ISS, ESA, DLR, DDR, N1.
6. **Chính tả**, áp cho tiêu đề và thumbnail:
   - Số liệu, năm, khoảng cách, thời lượng viết bằng chữ số (87 Stunden, 13 Jahre).
   - Trong tiêu đề: số người và số lần từ 1 đến 12 viết bằng chữ (drei Männer, zweimal).
   - Trên thumbnail và nhãn: luôn dùng chữ số.
   - Gạch ngang (Gedankenstrich) có cách hai bên " – ". Gạch nối trong từ ghép không có cách ("Mars-Rover").
   - Ngoặc kép kiểu Đức „…“.
   - Umlaut viết đúng, không thay bằng ae/oe/ue.
   - Chữ ß khi in hoa thống nhất viết "SS".
   - Mạo từ phải chia đúng giống của danh từ: der Funkspruch (bức điện vô tuyến), das Signal (tín hiệu), die Kapsel (khoang tàu).
6b. **Mã kỹ thuật kèm chữ giải thích** (Sếp chốt 2026-12-07): mã hoặc số kỹ thuật khó hiểu (mã báo động, tên mã tàu, số hiệu) không đứng trơ một mình mà có từ giải thích đi kèm: „Alarm 1202“, không phải „1202“. Năm và số có đơn vị („400 km“) không thuộc luật này. Áp cho tiêu đề và chữ thumbnail; lời đọc không thuộc luật này. Máy (`sigs.bare_codes`: `meta_check.py`, `status.py thumb-offer`, `check_title.py`) chặn từ E006 khi số >= 3 chữ số hoặc mã chữ + số không có từ thật hay đơn vị đứng sát trong cùng vế; từ đi kèm có thật sự giải thích được hay không thì người chấm lời hứa/gói xét.
7. **Đề có người chết**: dùng Unglück (tai nạn), Tragödie (bi kịch), "die letzten Minuten" (những phút cuối). Không dùng chữ gợi cảnh thi thể.
8. **Đề dính Quốc xã**: tiêu đề phải có góc phê phán, ví dụ "der Preis" (cái giá), "Zwangsarbeit" (lao động cưỡng bức): `V2: Der Preis der Rakete – Zwangsarbeit in Mittelbau-Dora` (57). Tránh "die dunkle Seite", vì đó là nguyên văn tiêu đề của arte. Các chi tiết nặng như "KZ-Häftlinge" (tù nhân trại tập trung) để trong lời đọc, không đưa lên tiêu đề, vì dễ bị hạn chế quảng cáo. Không tôn vinh kiểu "Genie" (thiên tài).
9. **Không làm lại đề Sternenakte đã làm**, không dùng khuôn câu của họ:
   - Không dùng các câu: "ergab keinen Sinn", "Hier ist der Haken", "Hier ist der Grund", "Die gespenstischen letzten Bilder".
   - Không dùng công thức "Die NASA schickte [con vật/vật] ins All. [Câu lật]" (NASA gửi … lên vũ trụ. [câu lật]).
   - Không dùng khuôn của Tiefe & Ferne, ở cả tiêu đề lẫn thumbnail:
     - "Gebaut/Geplant für X Jahre".
     - Tương phản dạng "dự tính → thực tế".
     - "– echte Aufnahmen".
14. **Xung đột bằng chi tiết, không bằng nhãn thảm họa** (R8, v5.8, Sếp duyệt 2026-12-08, áp từ E008): tiêu đề nói xung đột bằng một chi tiết cụ thể ("in 1,5 Litern Wasser", "blind", "2 Mikrometer"), không dựa vào nhãn chung Katastrophe (thảm họa), Desaster, Tragödie (bi kịch), Unglück (tai nạn), tödlich (chết người), Drama. Nhãn vẫn được dùng khi nó là tên gọi đã thành lệ của sự kiện hoặc điểm 7 cần, nhưng phải đi kèm chi tiết. Máy: `check_title.py` **cảnh báo** khi gặp nhãn (danh sách `core/config.yaml pack_v58.title_label_warn`). Độ tin thấp (cùng hướng với R2a).
15. **Đề chết chóc bão hòa cần góc mới** (R9, v5.8, áp từ đợt quét đề sau 2026-12-08): đề thảm họa/có người chết đã có nhiều video tiếng Đức chỉ cần góc mới hẳn (nhân chứng, chi tiết kỹ thuật lạ, điều lạ có thật), không kể lại theo góc quen. `quet-song` ghi cho mỗi đề cột **"số video < 10.000 view cùng đề trong 6 tháng"**; nhiều video thua cùng đề thì phiếu đề phải nêu góc mới. Giữ R6 (45-70 ký tự, điểm 1, không ép ≤ 55) và R7 (tên riêng trong 40 ký tự đầu, vì tìm kiếm).

### 2.3 Ghép tiêu đề với thumbnail
- **Từ E011+ (v6.1, Sếp chốt 2026-12-13)**: bộ đôi **Tiêu đề** và **Hook text trên thumbnail** (2 dòng IN HOA chuẩn E008: dòng 1 trắng, dòng 2 vàng rực, 2–6 từ, kèm nghĩa VI) được thiết kế và trình Sếp duyệt **đồng thời ngay sau khi Sếp chốt chủ đề**, trước khi viết kịch bản; lưu cố định vào phiếu lời hứa (`promise.md`) để kịch bản trả trọn lời hứa của cả hai.
- Thumbnail phải cho biết **chủ đề** ngay (phép thử 1 giây, mục 3.1 điểm 0), rồi ưu tiên **một điều lạ có thật** mời người xem nhìn (R2b, v5.8), sau đó mới tới cảm xúc, con số hoặc hệ quả; không tông sốc/chết chóc (R2a, mục 3.7). Tiêu đề mang **ngữ cảnh**: tên sứ mệnh và lời hứa.
- **Từ khóa chủ đề được trùng tiêu đề** (v5.2, Sếp chốt 2026-12-06): chữ thumbnail được dùng từ khóa chủ đề dù tiêu đề đã có, hoặc từ đồng nghĩa phổ thông hơn (ví dụ tiêu đề „Atomwaffe“ (vũ khí hạt nhân), thumbnail „ATOMBOMBE“ (bom nguyên tử)). Ngoài từ khóa chủ đề, chữ thumbnail không chép lại chữ của tiêu đề. Máy kiểm: `check_title.py "<tiêu đề>" --anchor … --thumb "<chữ>" --topic "<từ khóa 1>,<từ khóa 2>"`.
- Ba bộ mẫu, mỗi bộ ứng với một biến thể ở mục 3.4:

  | Biến thể | Tiêu đề | Chữ thumbnail (nghĩa) | Từ khóa chủ đề |
  |---|---|---|---|
  | A. Vật thể | Apollo 12: Zweimal vom Blitz getroffen – gerettet durch einen Schalter | BLITZ IN DIE RAKETE (sét đánh vào tên lửa) | Blitz, Rakete |
  | B. Con người | Sergei Krikaljow: Der Kosmonaut, dessen Land verschwand | KOSMONAUT · 311 TAGE (phi hành gia · 311 ngày) | Kosmonaut |
  | C. Dữ liệu | Cassini: Das letzte Signal aus der Saturn-Atmosphäre | STURZ IN DEN SATURN (lao vào Sao Thổ) | Saturn |

  (Bảng ví dụ viết lại theo v5.2: chữ có từ khóa chủ đề, không còn cột nhãn thời điểm.)
- Con số trên thumbnail và trong tiêu đề phải khớp nhau và khớp `facts.md`.
- **Thử A/B bằng "Test & Compare" (thử nghiệm A/B) của YouTube** (từ v5.0 chỉ khi **Sếp chọn "cả 2"** lúc đăng, mục 3.5; kho có sẵn cả 2 từ v5.4):
  - Các phương án phải khác nhau rõ về ảnh hoặc chữ nhấn, chọn từ các biến thể A/B/C hợp với đề. Đề thuần kỹ thuật không cần ép có chân dung.
  - Dùng đúng 2 phương án của mục 3.5 (v5.0 bỏ mốc "sau 10 tập dùng 3").
  - Trong lúc thử giữ nguyên tiêu đề. Nếu cần đổi tiêu đề theo luật bên dưới, dừng thử trước rồi mới đổi.
  - YouTube chọn bản thắng theo tỷ lệ thời gian xem (watch time share), không theo CTR.
  - Luật xoay vòng ở mục 3.4 tính theo phương án thắng.
  - **Chỉ bật khi đủ lượt hiển thị** (R13, v5.8): lượt hiển thị 48 giờ đầu **dưới khoảng 3.000** thì không bật (đợt thử 7-14 ngày khó đạt khoảng 7.500 lượt cần để thấy chênh 1 điểm % CTR; YouTube chấm theo tỷ lệ thời gian xem nên thực tế cần nhiều hơn). Sếp chọn "cả 2" mà chưa đủ thì đăng PA1, giữ PA2 trong kho cho lần sửa theo nguồn (R12). Skill `dang-tai` kiểm số 48 giờ trước khi bật.
- **Khi nào đổi thumbnail** (R12, v5.8, Sếp duyệt 2026-12-08; thay vế "CTR tổng" của luật cũ 10 tập đầu): đọc CTR **theo từng nguồn lưu lượng** (YouTube Studio → Nguồn lưu lượng) sau ít nhất 48 giờ; đổi khi **Trang chủ (Browse) ≥ 1.000 lượt hiển thị và CTR < 4%**, hoặc **Gợi ý (Suggested) ≥ 3.000 lượt hiển thị và CTR < 1%**. Ngưỡng tạm, hiệu chỉnh sau 10 tập của kênh (theo trung vị từng nguồn). Lý do: CTR tổng trộn nguồn có CTR rất khác nhau (đợt đầu: tổng 2,40%, Trang chủ 5,02%, Gợi ý 1,19%). Ngưỡng ở `core/config.yaml pack_v58.ctr_switch`. Nhịp sửa giữ mục 2.4 điểm 7.
- **Khi nào đổi tiêu đề**:
  - 10 tập đầu: theo cùng ngưỡng CTR từng nguồn như thumbnail (R12), mỗi lần đổi một thứ (đổi thumbnail trước).
  - Từ tập 11: đổi khi CTR thấp hơn trung vị của 10 tập gần nhất từ 30% trở lên, tính tương đối (ví dụ 5% xuống 3,5%).

### 3.8 Chuẩn bố cục E008 (v6.0, Sếp chốt 2026-12-11; áp từ E009, dùng ngay để làm lại thumbnail E009)
Căn cứ: 4 thumbnail triệu view Sếp gửi (kênh kể chuyện bản đồ) và 2 thumbnail E008 Sếp chốt (`E008_roman-teleskop/goi-dang/thumb/PA1-warum-spione…`, `PA2-spiegel-roman…`). Học bố cục và cách dẫn mắt, không chép hình, chữ hay bản đồ của họ. Quy trình ở skill `tao-thumbnail` mục 3C; máy `thumb_layers.py` (`core/config.yaml thumb_e008`).
1. **Hai vùng bất đối xứng, đọc ra trong 1 giây**:
   - **Bên phải (khoảng 35-40% chiều ngang)**: 1 chủ thể chính cỡ lớn, **ảnh thật NASA/ESA tách nền** sắc nét, ánh sáng nổi hẳn khỏi nền, **tràn sát mép trên và dưới**. Không mặt người AI, không vẽ cảnh chưa xảy ra. Giấy phép theo mục 3.3 (ESA chỉ CC BY-SA 3.0 IGO). Dự phòng chủ thể AI khi không có ảnh thật vẫn theo đủ điều kiện mục 3.6 điểm 5.1.
   - **Bên trái-trên (khoảng 60% chiều ngang)**: đồ họa cho thấy sự chuyển đổi, hướng đi hoặc quy mô bằng hình khối tương phản mạnh, **mũi tên trắng dày** (cong hoặc thẳng), kèm mốc năm hoặc nhãn cực ngắn đọc được ở 168 px.
   - Cặp **(đồ họa + mũi tên bên trái-trên) và (chủ thể thật bên phải)** là một đường dẫn mắt có chủ đích: **không** tính là "2 điểm nhìn" (R3) hay "mũi tên chỉ vào khoảng trống" (mục 3.3) khi mũi tên đi tới vùng đích của sự chuyển đổi (bầu trời, nền sao, khung so sánh).
2. **Hook text ở góc DƯỚI-TRÁI** (không bao giờ đặt chữ ở góc dưới phải, nơi nhãn thời lượng che):
   - **2 dòng**, câu hỏi tò mò cực ngắn (hoặc mệnh đề ngắn gợi tò mò rất mạnh), **IN HOA**, chữ dày không chân (Barlow Condensed ExtraBold), **viền đen và đổ bóng chắc** trên lớp tối mềm.
   - **Dòng 1 nhỏ hơn, màu trắng `#FFFFFF`**. **Dòng 2 to hơn, màu vàng rực `#FFD400` / `#FFC800`** (được phối vàng + trắng).
   - **Chữ vàng/cam được phép** trên thumbnail (gỡ lệnh cấm ở mục 3.1 điểm 4 và `bo-ao.md`); đây không bị coi là chép bảng màu của đối thủ. Nhãn đồ họa và khối hình được dùng màu tương phản mạnh. Chữ, nhãn và đồ họa **trong video** giữ nguyên màu bộ áo.
   - Lớp tối: không bắt buộc đạt mức 60% khi nền dưới chữ đã tối; máy đo tương phản (≥ 4,5), độ êm và độ tối vùng chữ. Chiều cao chữ ≥ 100 px ở dòng 1, dòng 2 to hơn.
3. **Điểm cũ được thay**:
   - **Góc dưới phải**: không đặt chữ hay chi tiết quan trọng; thân chủ thể lớn chạm góc đó thì **hợp lệ**.
   - **Hình mờ** (mục 3.6 điểm 1-2): không bắt buộc (tối đa 1). Gradient và lớp tối chỉ cần đủ cho chữ.
   - **Chủ thể 45-55% khung** (mục 3.1 điểm 6): thay bằng mức ở điểm 1.
   - **Từ khóa chủ đề trong chữ** (mục 3.1 điểm 0, 3): phép thử 1 giây xét **cả ảnh + đồ họa + chữ**; chữ không bắt buộc chứa từ khóa khi chủ thể và đồ họa đã cho biết chuyện gì. Cộng hưởng tiêu đề, không lặp nguyên văn cụm dài của tiêu đề (`check_title.py --e008`: lỗi khi lặp ≥ 3 từ liền).
   - **Xoay vòng biến thể A/B/C** (mục 3.4): bỏ từ E009. `thumb-offer` vẫn ghi `--bien1/--bien2` để theo dõi.
   - Luật chữ đáy 40 px, chủ thể cách đáy 180 px (`card-rules.md` mục 8) là luật **khung video**, không áp cho thumbnail.
4. **Giữ nguyên** (v5.8 và trước đó): hook khuyên 2-4 từ, trần 6 từ; không tông sốc/chết chóc; ưu tiên điều lạ có thật; không mã kỹ thuật trơ; một chủ thể; mặt người theo R4; không logo; không chữ nguồn, không nhãn AI; đúng vật, đúng thời đại, đúng giấy phép; kiểm đa thiết bị; plan từ video mẫu vidIQ; QC tối đa 2 lượt mỗi phương án.
   - **Con số** (kể cả mốc năm, số trên đồ họa) phải đúng sự thật, có trong `facts.md` và **xuất hiện trong 60 giây đầu video**; không đạt thì dùng nhãn sự vật hay tên sứ mệnh (E008 PA2 đổi `100×` thành `ROMAN`). Chữ hook tối đa 1 con số (R5).
5. **Vẫn đúng 2 phương án khác hướng rõ, cả 2 theo chuẩn này** (PA1 khuyên, PA2 đối chiếu): khác ít nhất một trong đồ họa chuyển đổi, chủ thể, câu hỏi/cảm xúc. **Từ E011+ (v6.1, Sếp chốt 2026-12-13)**: **PA1 (bản khuyên) bắt buộc dùng đúng Hook text Sếp đã chốt ở Bước 2** (không tự ý đổi chữ khác nếu chưa báo Sếp); nếu Sếp chốt cả hook text cho PA2 thì bám đúng, còn nếu Sếp chỉ chốt 1 hook text cho tập thì PA2 tạo hướng bổ trợ khác rõ đúng chuẩn E008 — vẫn giữ nguyên luật **giao kho đủ cả 2 phương án không chờ Sếp duyệt lại ảnh thumbnail** (Sếp tự chọn khi đăng). Dùng chung bố cục, nền hay chủ thể là được. Ngưỡng vidIQ và tên file giữ nguyên (mục 3.5 điểm 6, 3.6 điểm 8): tên mang nghĩa tiếng Việt và `vidiq<điểm>`; hết credit thì làm theo v5.3 (cờ "chưa chấm vidIQ", chấm bù trước khi đăng).
