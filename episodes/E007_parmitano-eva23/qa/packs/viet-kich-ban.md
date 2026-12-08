# Gói phiên Opus: viet-kich-ban · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **33,153 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 188 |  |
| Lời hứa | 5,064 |  |
| Brief | 6,134 |  |
| facts.md | 11,648 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Sổ tay A (kịch bản) | 6,103 |  |
| Tư liệu tóm tắt | 978 |  |
| Tiếng gốc | 769 |  |

## Đề đã duyệt
- topic: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS
- angle: Echtzeit-Notfall im Weltall: 1,5 Liter Kühlwasser im Helm bei Schwerelosigkeit, Blindflug im Schatten der Erde und die übersehene Warnung von EVA-22 (NASA MIB 2014)
- length_group: 22-26
- skin: raumzeugen
- title_approved: An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser
- title_approved_by: Sếp, 2026-12-08, qua MrBeast (ngoại lệ ngoài bảng K1-K10, tiền lệ E003/E006)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Lời hứa
# Phiếu lời hứa: E007 · parmitano-eva23
Giai đoạn 1 của `dong-goi`. Ngày: 2026-12-08. Trạng thái: **tiêu đề đã duyệt** (Sếp, 2026-12-08, qua MrBeast); ý thumbnail gđ 1 chờ gđ 2 dựng thật.
Người viết: Opus 5.5 Medium (đạo diễn), phân vai v5, bộ áo `raumzeugen`.

## 1. Góc kể (mục 0 của nguyên tắc)
- Đề: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS (nước trong bộ đồ vũ trụ ở trạm ISS).
- Đạt điều kiện nào: **cả 2 điều kiện 1 và 2**.
  - **(1) Tên neo lớn**: „ISS“ (Trạm vũ trụ quốc tế) là tên khán giả Đức biết; „ISS“ nằm ngay trong 7 ký tự đầu tiêu đề. Câu chuyện là sự cố sinh tử có thật, kể theo thời gian thực (kiểu „Suýt hỏng“, mục 1 điểm 2).
  - **(2) Móc DACH gắn biến cố**: Parmitano học cơ bản ở EAC Köln-Porz (khuôn viên DLR) cùng lớp „Shenanigans“ với Alexander Gerst, tập EVA ở bể NBF Köln; Columbus do Col-CC Oberpfaffenhofen điều khiển; hệ quả của vụ này nằm thẳng trong chuyến ra ngoài đầu tiên của Gerst (EVA-27, 07.10.2014, bộ đồ đã có HAP + ống thở) và sự cố nước của Matthias Maurer (EVA-80, 23.03.2022, NASA dừng EVA bằng bộ đồ Mỹ khoảng 7 tháng). Móc Đức nằm trong chuỗi nhân quả, không chỉ có chữ „Deutschland“.
- Trùng đề Sternenakte đã làm (Voyager, Opportunity, Psyche, Mars 3, nhện trên Skylab, SpaceX 2008): **không**.
- Góc kể trong một câu: Ở độ cao 400 km, khoảng 1,5 lít nước làm mát tràn vào mũ của Luca Parmitano, anh bay mù trong bóng Trái Đất để tìm đường về chốt gió, và ủy ban điều tra NASA (MIB 2014) phát hiện bộ đồ đã báo trước đúng lỗi đó một tuần trước, ở EVA-22, nhưng bị giải thích là „túi nước uống rò“; lỗi gốc đến từ một bộ lọc xử lý dưới mặt đất.

## 2. Tiêu đề (skill `dat-tieu-de`)
Tiêu đề đã chốt ở bước chọn đề (Sếp duyệt qua MrBeast 2026-12-08); phiên này không đặt lại tiêu đề.

**Tiêu đề được duyệt (nguyên văn):**

> An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser

Nghĩa: „Ở trạm ISS, một phi hành gia suýt chết đuối – trong 1,5 lít nước.“
- Duyệt: Sếp, 2026-12-08, qua MrBeast. Đã ghi vào `research/so-dong-goi.md` (dòng E007, khuôn „ngoài bảng (Sếp duyệt)“, ngày chốt 2026-12-08).
- Độ dài: 63 ký tự (trong 45-70). Tên neo „ISS“ ở ký tự 8-10 (trong 40 ký tự đầu). **Không có dấu „|“** → không đụng luật „không dùng | ở 2 tập liền nhau“.
- **Ngoại lệ Sếp duyệt 2026-12-08** (tiền lệ E003, E006): tiêu đề nằm **ngoài bảng khuôn K1-K10** và **không đặt tên riêng „Luca Parmitano“** (tên còn ít người Đức biết; neo bằng „ISS“ + danh xưng „ein Astronaut“, đúng tinh thần mục 2.1 điểm 2).
- **Bắt buộc bù lại vì tiêu đề thiếu tên người** (kịch bản, metadata, thumbnail đều phải trả):
  1. **Câu đầu mô tả video** có „Luca Parmitano“ và sự kiện đi bộ ngoài ISS, ví dụ: „Am 16. Juli 2013 drang bei Luca Parmitanos Außenbordeinsatz an der ISS Wasser in seinen Helm …“ (từ khóa chính nằm trong 150 ký tự đầu; `meta_check.py`).
  2. **Tag**: `Luca Parmitano`, `EVA 23`, `Weltraumspaziergang`, `Außenbordeinsatz ISS`, `Raumanzug Wasser`, `ISS`, `NASA`, `ESA`, `Alexander Gerst`, `Matthias Maurer`.
  3. **30 giây đầu kịch bản**: đọc tên „Luca Parmitano“ và cụm „Außenbordeinsatz“ (hoặc „Weltraumspaziergang“); cụm này lặp ít nhất 3 lần nữa trong bài.
  4. **Thumbnail**: đưa từ khóa sự kiện (Raumanzug / Helm) vào chữ nếu hợp phép thử 1 giây; tên „Parmitano“ chỉ đưa lên thumbnail nếu không làm trượt phép thử 1 giây (tên ít người biết không được là từ khóa duy nhất). Xem mục 3.
- Độ chính xác của tiêu đề: „1,5 Litern“ khớp `facts.md` F36 („khoảng 1,5 Liter“, MIB 2014 + ICES 2015); „beinahe“ đúng sự thật (anh sống, không có người chết). Trong lời đọc vẫn nói „rund anderthalb Liter“ / „bis zu 1,5 Liter“, không nói „genau“; „ertrinken“ chỉ dùng dạng „beinahe ertrunken“.
- Từ khóa chính có trong tiêu đề: **một phần** („ISS“, „Astronaut“, „Wasser“; thiếu „Luca Parmitano“, „Außenbordeinsatz“) → đưa vào câu đầu mô tả, tag, 30 giây đầu, thumbnail như trên.

## 3. Ý thumbnail (skill `tao-thumbnail`, gđ 1 chỉ phác ý, luật v5.7)
Gđ 1 chỉ phác. Gđ 2: người chạy máy kéo ≥ 3 thumbnail mẫu qua vidIQ (cùng ngách, tiếng Đức, video dài, ≥ 100.000 view), dùng chung danh sách video mẫu của `dat-tieu-de`; Opus lập `goi-dang/thumb-plan.yaml`, ghép layer bằng `thumb_layers.py`, QC tối đa 2 lượt mỗi phương án; **PA1 vidIQ ≥ 80, PA2 ≥ 70** (khác hướng rõ, `thumb-offer --khac2`).

**Xoay vòng bố cục (mục 3.4)**: tập ngay trước cùng kênh theo sổ đóng gói là **E005 = A (vật thể)** → cả 2 phương án E007 **không dùng A**. Vì vậy PA1 = **B (con người)**, PA2 = **C (dữ liệu)**. (Nếu E006 đã ghi sổ ở nhánh khác với bố cục B hoặc C, người chạy máy báo lại để đổi.)

| Phương án | Bố cục | Chữ thumbnail ≤ 6 từ (nghĩa tiếng Việt) | Từ khóa chủ đề + chủ thể (phép thử 1 giây) | Ảnh / layer dự kiến (nguồn, giấy phép) | Đối chiếu nguyên tắc kênh |
|---|---|---|---|---|---|
| **1 (khuyên)** | **B · Con người.** Theo 3.6: chữ ở khối tối bên trái, chủ thể lệch phải chiếm 45-55% khung; hình mờ nhoè sau chữ là khung ISS/tấm pin; gradient mượt, không mép cứng | **„WASSER IM HELM. BLIND.“** (4 từ · *Nước trong mũ. Mù.*) | Từ khóa „Wasser im Helm“ = chính chủ đề (được trùng chữ „Wasser“ của tiêu đề vì là từ khóa chủ đề, mục 3.1 điểm 3); „BLIND“ là chữ mới, không có trong tiêu đề. Chủ thể: phi hành gia trong bộ EMU trắng ngoài ISS, nhận ra ngay ở 168×94 | **Chủ thể ảnh thật tách nền**: ưu tiên I01 ISS036-E-020862 (EVA-23, 16.07.2013) hoặc khung I02-I04 (camera EVA-23), PD NASA; kính mũ hạ/khó thấy mặt là tốt. **Nền 9router**: bóng Trái Đất, viền hoàng hôn trên quỹ đạo (đúng 13:09 UTC đi vào bóng tối). **Không khí**: ánh sáng lạnh xanh băng `#8fd3ff`, hạt mờ. **Nước**: chỉ được thể hiện bằng chữ + ánh phản quang lạnh trên kính mũ phía ngoài **không phủ lên mặt người**; nếu ảnh thật nào có mặt Parmitano lộ ra thì **không vẽ giọt nước AI lên mặt** (cấm sửa mặt người thật bằng AI, mục 3.3, 3.6 điểm 5.2) | Phép thử 1 giây: đạt (bộ đồ vũ trụ + „Helm“). ≤ 6 từ: đạt. Không ô ngày giờ: đạt. Không mã EVA-23 trơ: đạt. Không lặp chữ tiêu đề ngoài từ khóa: đạt. Màu bộ áo, Barlow Condensed ExtraBold, không logo, góc dưới phải trống: dựng gđ 2. Cảnh có thật (đúng người, đúng EVA, đúng lúc vào bóng tối): đạt nếu dùng I01-I04. **Không dùng I05/I07 (EVA-22, 09.07) làm chủ thể** trừ khi MrBeast chấp nhận rằng chữ không khẳng định ngày (F56) |
| **2 (khác hướng: chủ thể + bố cục + cảm xúc)** | **C · Dữ liệu.** Mặt cắt bộ đồ EMU / mũ dạng sa bàn (code, cùng họ với sa bàn S1/S3 trong video): luồng nước từ cụm Fan/Pump/Separator lên ống thông gió sau gáy rồi bò lên kính; đầu người mô hình trung tính, **không mặt người**. Chữ trái, sơ đồ phải | **„RAUMANZUG: 8 LÖCHER VERSTOPFT“** (4 từ · *Bộ đồ vũ trụ: 8 lỗ bị bít*) | Từ khóa chủ đề „Raumanzug“ đứng đầu; số „8“ có chữ giải thích „Löcher verstopft“ (không trơ, luật 3b). Chủ thể: hình bộ đồ vũ trụ / mũ kính nhận ra được; cảm xúc điều tra lạnh, „lỗi kỹ thuật“, khác hẳn nỗi ngột ngạt của PA1 | Layer code (Remotion/SVG) dựng từ sơ đồ EMU (footage-scout F08, ảnh tham chiếu) + sơ đồ FPS trong PDF MIB 2014 (PD NASA) làm tham chiếu; nền 9router Trái Đất đêm mờ; số „8“ có trong `facts.md` F39 („All 8 water separator drum holes…“) | Phép thử 1 giây: **cần thử thật ở gđ 2** (rủi ro: sơ đồ mặt cắt khó nhận ở cỡ nhỏ → bắt buộc giữ silhouette mũ + ba lô EMU rõ). ≤ 6 từ, không lặp chữ tiêu đề, không ô ngày giờ: đạt. Rõ là sa bàn, không giả ảnh thật: đạt. Không vẽ cảnh chưa từng xảy ra: đạt (sơ đồ cơ chế đã được MIB/ICES mô tả) |

Phương án dự phòng cho PA2 nếu phép thử 1 giây trượt: vẫn bố cục C, con số lớn „1,5 LITER IM RAUMHELM“ (5 từ · *1,5 lít trong mũ vũ trụ*) trên mặt cắt mũ; nhược điểm: lặp con số của tiêu đề, cần MrBeast chấp nhận con số là một phần từ khóa chủ đề. Ý PA2 theo hướng người chạy máy gợi (góc rộng ISS trên nền Trái Đất tối) **bị chặn ở E007** vì đó là bố cục A, trùng E005.

Mâu thuẫn mẫu ngoài ↔ nguyên tắc kênh (cho MrBeast):
- Mẫu viral hay có **giọt nước / mặt hoảng sợ trong mũ** dựng bằng AI → **chặn** (mục 3.3 cấm mặt người thật do AI vẽ/sửa; 3.6 điểm 5.2). Thay bằng: chữ mang ý „nước“, kính mũ phản quang lạnh, hoặc sa bàn đầu trung tính (PA2).
- Không có ảnh NASA công khai cho thấy nước trong mũ lúc sự cố (chưa thấy trong footage.yaml) → không giả „ảnh thật“ khoảnh khắc đó.
- Bố cục B gốc (chân dung trái, chữ phải) ↔ luật 3.6 (bên trái tối đặt chữ): theo luật mới hơn 3.6, chủ thể sang phải; vẫn tính là biến thể B (con người).

- Chữ thumbnail: có từ khóa chủ đề, ngoài từ khóa không lặp chữ tiêu đề: **chưa chạy máy** (phiên này không được phép chạy `check_title.py`); người chạy máy chạy `check_title.py --thumb "WASSER IM HELM. BLIND." --topic "Wasser im Helm"` và `--thumb "RAUMANZUG: 8 LÖCHER VERSTOPFT" --topic "Raumanzug"` trước gđ 2.
- Bố cục khác tập trước (sổ `research/so-dong-goi.md`), cả 2 phương án: B và C, khác A của E005.
- Thumbnail giao kho cả 2 sau `thumb-offer`, Sếp chọn khi đăng (luật v5.4).

## 4. Đánh giá tư liệu (bảng `footage.yaml`)
- **Video**: 10 nguồn NASA, Public Domain, tổng khoảng 131 phút (F01-F06, F09-F12): băng NASA TV EVA-23 (F01), EVA-22 (F03), họp báo 16.07 và 25.07.2013 (F02, F12), phỏng vấn Parmitano sau EVA-22 (F06), hồ sơ tổ bay và Parmitano (F05, F09), tập NBL (F10), Sojus TMA-09M ra bệ (F11), bản tin NASA (F04).
- **Ảnh gốc**: 17 ảnh ISS036-E / JSC2012-2013, Public Domain NASA (I01-I17): EVA-23 thật (I01-I04), EVA-22 (I05-I07), chốt gió Quest + EMU 3011 sau sự cố (I08-I10), Parmitano trong Quest và Cupola (I11, I13), chân dung chính thức (I14-I17). Ảnh có chuyển động camera được tính tư liệu thật (hiến pháp 5.5).
- **Kết luận: đủ sàn ≥ 75% tư liệu thật** cho nhóm 22-26 phút, cả tập và 6 phút đầu, không cần `floor_override`:
  - 131 phút video gốc cho khoảng 24 phút hình, tỉ lệ khoảng 5:1; minh họa dự kiến chỉ 3 sa bàn (S1 10-14 s, S2 8-12 s, S3 10-15 s) + nền, xa dưới trần 25% và khối liền ≤ 30 s.
  - **6 phút đầu** (hook, Ch1, Ch2, đầu Ch3): băng F01 (đường kính camera mũ, ISS vào bóng tối), F03/F06 (EVA-22), F05/F09/F10/F11 (con người, huấn luyện, phóng), ảnh I01-I07, I13-I14 có chuyển động camera. Sa bàn S1 (~10-14 s) trước 2:00 là phần minh họa duy nhất trong đoạn này.
  - **Hình chuyển động nhân vật chính**: Luca Parmitano (F01, F03, F06, F09, F10, F11, F12) và Chris Cassidy (F01, F03, F05, F12) đều có video, không chỉ ảnh đứng.
  - **O-Ton sớm trong 6 phút đầu**: o01 (Parmitano báo nước sau đầu, băng F01, đặt ~0:25-0:32) và o02 (kiểm túi nước, Ch3 ~5:40-6:00) → đạt yêu cầu tiếng gốc trong 6 phút đầu, với điều kiện người chạy máy nghe xác nhận người nói + nguyên văn (`speaker_checked`), không tin Whisper.
- **Lưu ý dựng**: ảnh I05/I07 và ISS036-E-016552 thuộc EVA-22 (09.07), chỉ đặt ở đoạn EVA-22; không có băng tử nạn (không có người chết).
- **Rủi ro**: Ch8 (cơ chế FPS) và Ch9 (Gerst 2014, Maurer 2022, Kopra 2016) chưa thấy nguồn video riêng trong bảng → cần bổ sung tư liệu NASA/ESA (ESA dùng bản CC BY-SA 3.0 IGO) cho Ch9 và trang PDF MIB có chuyển động camera cho Ch8, nếu không mỗi đoạn 6 phút cuối có thể sát mức 70%. Báo người chạy máy `tu-lieu` bổ sung trước kế hoạch cảnh.

## 5. Lời hứa kịch bản phải trả
| Lời hứa | Ở đâu trong video | Trạng thái dữ kiện |
|---|---|---|
| Con số trên tiêu đề: **„1,5 Liter“** (đọc „rund anderthalb Liter“ / „bis zu 1,5 Liter“, không „genau“) | **Trong 60 giây đầu** (hook hoặc ngay đầu Ch1) | Đã có trong `facts.md` F36 (MIB 2014, ICES 2015) |
| Tên „Luca Parmitano“ + „Außenbordeinsatz“ / „Weltraumspaziergang“ | Trong 30 giây đầu; cụm sự kiện lặp ≥ 3 lần sau | F01, brief mục 1 |
| „An der ISS“, „beinahe ertrunken“: tình huống sinh tử có thật, anh sống | Hook + Ch3-Ch6 | Có trong facts (dòng thời gian MIB) |
| **Câu hỏi trung tâm 1**: vì sao khoảng 1,5 lít nước tràn vào mũ (FPS, 8 lỗ trống tách nước bít bởi silica/silicat, nguồn từ bộ lọc ALCLR xử lý dưới mặt đất) | Trả một nửa ở Ch3 (~5-8 phút), **trả hết ở Ch8 (~18:45-21:00, khoảng 78-88%)**. Lưu ý: phần lõi „nước từ mạch làm mát, không phải túi uống“ phải rõ **trước 75%** (Ch3 + lật lớn Ch7 ~16:45, ~70%); Ch8 chỉ đào sâu cơ chế | F36, F38, F39 (F39 phần „0,7 mm“ và đường về Trái Đất CHỜ KIỂM, không dùng) |
| **Câu hỏi trung tâm 2**: vì sao không ai chặn lại từ EVA-22 một tuần trước (chẩn đoán „túi nước rò“, không điều tra bất thường chính thức, cùng EMU 3011 cấp phép lại sau 7 ngày, „Normalisierung von Abweichungen“) | **Ch7, lật lớn ~16:45 (~70%), trước mốc 75%** | F11, F15 và các dòng EVA-22/MIB trong facts |
| Không dùng câu trích tử nạn; không có người chết; không phô nỗi sợ. Câu trích thật duy nhất trên đỉnh cảm xúc là Cassidy „He looks miserable, but he's OK.“ (sống sót) | Ch6 | F35 **CHỜ KIỂM nguyên văn trên băng** |
| Blog Parmitano là văn bản, đọc dịch bằng giọng Konrad („schrieb er später“), không giả làm tiếng gốc | Ch5, Kết | F29, F48 phần nguyên văn CHỜ KIỂM |

## 6. Dữ kiện phải kiểm trước khi viết / thu giọng (cờ CHỜ KIỂM trong `facts.md`)
Kịch bản không dùng con số / nguyên văn có cờ cho tới khi người chạy máy gỡ cờ, hoặc dùng cách nói không cần chi tiết đó.
- **F05**: tuổi các nhân vật trừ Parmitano (Cassidy 43 cho thẻ nhân vật) · hồ sơ NASA/Roscosmos.
- **F06**: người IV thứ hai (chỉ nêu Nyberg) · MIB 2014.
- **F10 / F46 / F53**: URL thay thế cần thống nhất.
- **F13**: „CO2 Sensor Bad“ cuối EVA-22 (chỉ lượt 2) · MIB 2014.
- **F23**: nguyên văn CAPCOM Kimbrough „terminate the EVA“ · nghe băng NASA TV 2013 (o03).
- **F29**: phần sau câu „open the safety valve by my left ear“ · blog ESA 2013.
- **F30**: dây an toàn dài „85 feet ≈ 26 m“ · không dùng con số tới khi kiểm.
- **F31**: giờ Parmitano tới chốt gió (~13:15-13:18 UTC).
- **F32**: bước dừng kiểm rò ở 5 psi khi tăng áp.
- **F35**: nguyên văn Cassidy „He looks miserable, but he's OK“ · băng NASA TV (o04).
- **F37**: MIB có 6 thành viên.
- **F39**: đường đưa FPS về Trái Đất (Sojus / Dragon), đường kính lỗ 0,7 mm.
- **F44**: MIB có quy lỗi cho lịch Nauka hay không (chỉ nói hai mốc sự thật).
- **F46**: cả dòng Kopra 2016 (EVA-35, 4 giờ 43 phút, có phải EMU 3011).
- **F48**: nguyên văn câu kết blog („explorers, not colonisers“, „Better not (to) forget“).
- **F50**: số đo bể NBF Köln (không dùng).
- **F53 / F54**: ngày sinh Gerst, Maurer (tuổi trên thẻ).
- **F56**: mã ảnh ISS036-E-016552 (EVA-22) khi tải.

Không cần kiểm thêm cho lời hứa tiêu đề: F36 (1,5 Liter) đã có nguồn MIB 2014 + ICES 2015.


## Brief
# Brief E007 · Luca Parmitano, EVA-23 (16.07.2013)
Opus 5.5 High · phiên brief (bước 3b) · 2026-12-08 · phân vai v5 · core `ac5ecd3f69c8`

## 1. Thông tin tập
| Mục | Nội dung |
|---|---|
| Mã | E007 · `parmitano-eva23` · bộ áo `raumzeugen` |
| Đề | Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS |
| Góc kể | Echtzeit-Notfall im Weltall (sự cố thời gian thực): rund 1,5 Liter Kühlwasser im Helm, Blindflug im Erdschatten (bay mù trong bóng Trái Đất), và lời cảnh báo bị bỏ qua từ EVA-22 (NASA MIB 2014) |
| Tiêu đề Sếp chốt | **An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser** („Ở trạm ISS, một phi hành gia suýt chết đuối – trong 1,5 lít nước“). Sếp duyệt 2026-12-08 qua MrBeast, ngoại lệ ngoài bảng K1-K10 (tiền lệ E003/E006) |
| Nhóm độ dài | 22-26 phút (chuẩn). Mục tiêu **2.650-3.000 từ tiếng Đức ≈ 22-25 phút** lời đọc ở 130 từ/phút, cộng khoảng 1,5-2 phút tiếng gốc + màn hình kết. Bản nháp nhắm **khoảng 2.850 từ (~24 phút)** |
| Sàn tư liệu thật | 75% chuẩn (footage-scout_v1: đủ tư liệu, không xin `floor_override`) |
| Người chết | Không. Không có băng tử nạn (`death_audio: false`). Vẫn kể tôn trọng, không phô nỗi sợ |

**Bắt buộc vì tiêu đề không có tên người** (tiêu đề ngoại lệ):
- Câu đầu mô tả video có **„Luca Parmitano“** và **sự kiện đi bộ ngoài ISS** (vd. „…Luca Parmitano bei seinem Außenbordeinsatz an der ISS am 16. Juli 2013…“).
- Tag có: `Luca Parmitano`, `EVA 23`, `Weltraumspaziergang`, `Außenbordeinsatz ISS`, `Raumanzug Wasser`, `NASA`, `ESA`.
- Kịch bản: tên „Luca Parmitano“ đọc trong **30 giây đầu**; cụm „Außenbordeinsatz“ (đi bộ ngoài trạm) hoặc „Weltraumspaziergang“ (đi bộ không gian) xuất hiện trong hook và ít nhất 3 lần nữa.
- Từ ngữ: „rund anderthalb Liter“ / „bis zu 1,5 Liter“ cho EVA-23 (xem facts F36); **không** nói „genau 1,5 Liter“. Động từ „ertrinken“ chỉ dùng như tiêu đề, kiểu „beinahe ertrunken“ (suýt chết đuối); không nói anh „ertrank“.

## 2. Kiểu cấu trúc: **K2 Giải cứu lai K1** (A.6)
Lệnh phiên ghi „K1 Echtzeit-Störfall / K2 Rätsel“; trong thực đơn A.6 hai kiểu đó ứng với **K2 Giải cứu** (sự cố suýt hỏng, mỗi vấn đề một bậc) và phần lõi của **K1 Đếm ngược** (lần theo cảnh báo bị bỏ qua). Em chọn:
- **Xương sống K2**: sự cố → 4 vấn đề nối tiếp, mỗi vấn đề một bậc câu hỏi: (1) nước từ đâu, (2) sao Houston không gọi về ngay mà anh lại đi một mình, (3) mù và điếc trong bóng Trái Đất thì tìm đường về cửa thế nào, (4) đã vào chốt gió sao vẫn phải chờ mới được tháo mũ.
- **Mảnh K1 nằm sau giải cứu** (đơn vị 2): hồi tưởng ngắn EVA-22 (09.07.2013) ngay ở chương bối cảnh như một chi tiết đời thường („tóc ướt, lời giải thích dễ chịu: túi nước uống“) → khi giải cứu xong mới lật: ủy ban điều tra NASA (MIB) tìm ra **cùng bộ đồ, cùng lỗi, 7 ngày trước**, và nút thắt kỹ thuật (bộ FPS 19.000 vòng/phút tắc cặn từ bộ lọc dưới mặt đất).
- **Lật lớn ở ~66-72%**: „Der Fehler kam nicht aus dem All. Er kam aus einem Filter auf der Erde – und er hatte sich eine Woche vorher schon gemeldet.“ (Lỗi không đến từ vũ trụ, nó đến từ một bộ lọc dưới đất, và nó đã báo trước một tuần.)
- Biến cố đến sớm (phút 5) như K1; đỉnh cảm xúc ở lời giải cuối (cửa trong mở, mũ tháo 13:38) như K2.
- Kết thúc giả: **2 lần** (về tới chốt gió; mũ được tháo). Hài: không.
- Cài trước, trả sau (2 cặp):
  - **Cài #1 „Trinkbeutel“** (túi nước uống): hook có câu Parmitano „không nghĩ là từ túi nước“ → chương 3 anh hút cạn túi để chứng minh → **trả ở chương 7**: một tuần trước chính cái túi này đã bị đổ lỗi.
  - **Cài #2 „die Hand von Chris Cassidy“** (bàn tay Cassidy): chương 2, hai người tập cùng nhau dưới bể nước, Cassidy là người đỡ anh ở EVA-22 → **trả ở chương 6**: trong chốt gió, câm và điếc, Parmitano chỉ còn bóp găng tay Cassidy.

## 3. Thang câu hỏi (Fragestufen), 7 bậc trên 9 chương
Câu hỏi lớn: **Wie kann ein Mensch 400 Kilometer über der Erde in anderthalb Litern Wasser beinahe ertrinken – und warum hatte sein Anzug es eine Woche vorher schon angekündigt?** (Sao một người có thể suýt chết đuối trong 1,5 lít nước, ở độ cao 400 km, và vì sao bộ đồ đã báo trước một tuần?)

| Bậc | Câu hỏi (Đức · nghĩa Việt) | Mở ở | Trả ở |
|---|---|---|---|
| 1 | Woher kommt das Wasser, wenn nicht aus dem Trinkbeutel? · Nước từ đâu nếu không từ túi uống? | Ch0-Ch3 | Ch3 trả một nửa (nước lạnh, vị lạ → mạch làm mát), Ch8 trả hết (FPS) |
| 2 | Warum ruft Houston „Terminate“ und nicht „Abort“ – und warum ist Luca plötzlich allein? · Sao lệnh là kết thúc có trật tự chứ không hủy khẩn, sao anh lại một mình? | cuối Ch3 | Ch4 |
| 3 | Wie findet ein Mann zurück, der nichts sieht und nichts hört? · Không thấy, không nghe thì về bằng cách nào? | cuối Ch4 (13:09, mặt trời lặn) | Ch5 (dây an toàn tự cuộn, trí nhớ tay vịn) |
| 4 | Er ist in der Schleuse – warum ist es nicht vorbei? · Đã vào chốt gió, sao chưa xong? | cuối Ch5 (kết thúc giả 1) | Ch6 (tăng áp theo quy trình tiêu chuẩn, 13:29 → 13:35 → 13:38) |
| 5 | Ist das zum ersten Mal passiert? · Đây có phải lần đầu? | cuối Ch6 (kết thúc giả 2) | Ch7 (EVA-22, 0,5-1 lít, chẩn đoán sai, không điều tra) |
| 6 | Was steckte wirklich im Anzug? · Thực sự cái gì nằm trong bộ đồ? | cuối Ch7 | Ch8 (8 lỗ trống tách nước tắc silicat từ bộ lọc ALCLR) |
| 7 | Was hat sich geändert – und reicht es? · Điều gì đã thay đổi, và đã đủ chưa? | cuối Ch8 | Ch9 (HAP + ống thở; Gerst 2014; Kopra 2016; Maurer 2022, NASA dừng EVA 7 tháng) |

Câu hỏi thật có dấu „?“ trong lời đọc: 7-9 câu, mỗi câu là một bậc ở trên. Vòng mở ưu tiên câu khẳng định.

## 4. Khung chương (bản ~24 phút, khoảng 2.850 từ)
| # | Tên chương (Đức · Việt) | Thời gian | Từ | Việc chính | Câu móc cuối |
|---|---|---|---|---|---|
| 0 | Hook (không thẻ chương) | 0:00-0:50 | ~100 | Präsens. 13:09 UTC, ISS lao vào bóng Trái Đất, nước phủ mũi; tên Luca Parmitano + „Außenbordeinsatz“; **O-Ton o01** câu báo nước đầu tiên. Cài #1 | „Und das Wasser kommt nicht aus seinem Trinkbeutel.“ |
| 1 | Wasser hat kein Unten · Nước không có phía dưới | 0:50-2:00 | ~140 | Đảo khung + câu hỏi lớn. **Sa bàn 3D bắt buộc** (mục 6). So sánh đời thường: trên Trái Đất giọt nước rơi; ở đây nó bò lên mặt | Câu hỏi lớn |
| 2 | Volare · Volare (bay) | 2:00-5:00 | ~380 | Parmitano 36 tuổi, phi công thử nghiệm, chọn 2009, lớp „Shenanigans“ ở EAC Köln cùng Alexander Gerst; bể NBF Köln, huấn luyện viên Hervé Stevenin; Sojus TMA-09M 28.05.2013; làm việc trong Columbus (điều khiển từ Oberpfaffenhofen). Cassidy 43, cựu Navy SEAL, EV1 sọc đỏ. EVA-22 09.07.2013: người Ý đầu tiên đi bộ ngoài trạm, 6 giờ 07; hồi tưởng ngắn: cuối chuyến tóc ướt, lời giải thích nhanh: túi nước. Cài #2 | „Sieben Tage später steigt er wieder in denselben Anzug.“ |
| 3 | Minute 44 · Phút 44 | 5:00-8:00 | ~370 | 11:57 bắt đầu; 12:35 „CO2 Sensor Bad“ bị bỏ qua (cảm biến vốn nhạy ẩm); 12:41 báo nước; **O-Ton o03** („như lần trước lúc tháo mũ“, cài sớm cho Ch7), **o02** (mồ hôi?), **o04** (vẫn nghe rõ, nước tăng), **o05** (nước vào mắt), chọn 2-3 đoạn theo nhịp; hút cạn túi; nước lạnh, vị lạ; 13:00 hỏi đồ lót làm mát LCVG; 13:02 nước tăng. Bậc 1 | „Um 13:05 Uhr fällt in Houston eine Entscheidung. Aber es ist nicht das Wort, das man erwartet.“ |
| 4 | Terminate · Kết thúc có trật tự | 8:00-10:30 | ~310 | **O-Ton o06** Kimbrough „EVA terminate for EV2. So Luca, we'll have you head back to the airlock…“ (F23). Giải thích Terminate khác Abort (sổ tay: so sánh đời thường). Parmitano về trước, Cassidy dọn ở Z1. 13:06 quay về; 13:08 liên lạc chập chờn. Bậc 2 | „Um 13:09 Uhr geht die Sonne unter.“ |
| 5 | Blindflug · Bay mù | 10:30-13:30 | ~380 | Bóng Trái Đất; trích blog (đọc dịch, không O-Ton vì là văn bản): nước phủ mũi, không chắc hơi thở sau là khí hay nước; ý định mở van an toàn cạnh tai trái, giữ làm phương án cuối; dây an toàn tự cuộn kéo về Quest; trí nhớ tay vịn từ bể tập. Sa bàn đường về (mục 6). Bậc 3. **Kết thúc giả 1** | „Er ist in der Schleuse. Es ist vorbei. – Es ist nicht vorbei.“ |
| 6 | Sechs Minuten · Sáu phút | 13:30-16:00 | ~300 | 13:26 đóng cửa ngoài; 13:29 bắt đầu **quy trình tăng áp tiêu chuẩn** (*nominal repressurization*), không phải tăng áp khẩn; không nói, không nghe; bóp găng Cassidy, giơ ngón cái (**trả #2**); Cassidy nhìn qua kính mũ rồi báo Houston „He looks miserable, but he's OK.“ (**lúc còn đội mũ trong chốt gió**, Konrad đọc dịch, không O-Ton vì câu không có trên băng F01, F35); 13:35 cửa trong mở; 13:38 tháo mũ, khối nước bay ra. Bậc 4. **Kết thúc giả 2** | „Ein glückliches Ende. Bis die Ermittler eine Woche zurückblättern.“ |
| 7 | Eine Woche vorher · Một tuần trước | 16:00-18:45 | ~330 | NASA xếp „High Visibility Close Call“, lập MIB do Chris Hansen làm chủ tịch. EVA-22: 0,5-1 lít trong mũ, chẩn đoán „túi nước rò“, không điều tra bất thường chính thức, cùng EMU 3011 cấp phép lại sau 7 ngày (**trả #1**). **Lật lớn (~16:45, ~70%)**. Bậc 5. „Normalisierung von Abweichungen“ (normalization of deviance) | „Die Spur führte zurück auf die Erde.“ (được dùng kích thước lỗ 0,7 mm ở Ch8, F39 đã xác minh) |
| 8 | Acht verstopfte Löcher · Tám lỗ bị bít | 18:45-21:00 | ~290 | Cụm Fan/Pump/Separator (FPS), một trục ~19.000 vòng/phút làm 3 việc; 8 lỗ trống tách nước bít bởi silica/silicat; nguồn là bộ lọc trao đổi ion ALCLR xử lý dưới mặt đất; nước tràn sang mạch thông gió, thổi vào mũ sau gáy. Sa bàn 2 (cơ chế FPS). Báo cáo ký 20.12.2013, công bố 26.02.2014, 49 khuyến nghị; MIB: „could have been prevented“. Bậc 6 | „Also baute die NASA zwei Dinge in jeden Helm, die es vorher nie gebraucht hatte.“ |
| 9 | Was bleibt · Điều còn lại | 21:00-23:30 | ~300 | HAP (đệm thấm sau gáy) + ống thở „Schnorchel“; EVA-24/25 tháng 12/2013. Góc DACH: Gerst EVA-27 07.10.2014 mặc bộ có HAP + ống thở; Maurer EVA-80 23.03.2022: nước phủ khoảng 50% kính mũ, HAP ướt, NASA dừng EVA bằng bộ đồ Mỹ 7 tháng. Parmitano 2019: chỉ huy ISS người Ý đầu tiên, 4 lần ra ngoài sửa AMS-02. Bậc 7 | – |
| Kết | – | 23:30-24:00 + màn kết | ~50 | Chậm lại, quay về hình mở (bóng tối, sợi dây). Trích blog „…we are explorers, not colonisers… Better not to forget.“ (nguyên văn đã xác minh, facts F48; đọc dịch) | – |

Tổng lời đọc ≈ 2.850 từ. Thiếu chất liệu thì cắt Ch9 (Kopra) trước, không kéo dài.
Mốc nhịp A.5: cú rẽ nhỏ 30-60 s; đổi sắc thái mỗi 1-2 phút (căng → kỹ thuật bình tĩnh → con người → căng); khoảng lặng 1-1,5 s sau lật lớn Ch7 và trước câu kết.

## 5. Điều mới so với các video tiếng Đức cùng đề
Các video phổ thông thường dừng ở „nước tràn mũ, may mà sống“. Raumzeugen dựng tập trên **báo cáo NASA MIB 2014** và bài ICES 2015 (NTRS 20150003027):
1. **Cảnh báo một tuần trước bị „bình thường hóa“**: sau EVA-22 (09.07.2013) có 0,5-1 lít nước trong mũ, cùng bộ đồ EMU 3011; nhóm chấp nhận lời giải thích dễ nhất (túi nước uống rò), không mở điều tra bất thường chính thức, không phân tích mẫu nước. MIB gọi đúng tên hiện tượng: *normalization of deviance* (thuật ngữ quen từ Challenger/Columbia, nói rõ cầu nối này một câu, không kể lại Challenger).
2. **Cơ chế kỹ thuật cụ thể**: cụm Fan/Pump/Separator (FPS, Item 123, S/N 006), một trục quay khoảng 19.000 vòng/phút vừa quạt khí, vừa bơm nước làm mát, vừa quay trống tách nước; **cả 8 lỗ trống tách nước bị bít** bởi silica/silicat; nguồn cặn là bộ lọc trao đổi ion ALCLR do quy trình xử lý **dưới mặt đất**. Lỗi gây nguy hiểm trên quỹ đạo đến từ Trái Đất.
3. **Quyết định tăng áp tiêu chuẩn** thay vì khẩn: trong chốt gió, khi Parmitano đã không nói và không nghe được, quy trình tăng áp vẫn là quy trình tiêu chuẩn (*nominal repressurization*, bắt đầu 13:29 UTC), vì mặt đất không biết nước đã lên tới mũi. Kể như một sự thật của dòng thời gian, **không** gán MIB lời phê phán mà facts chưa có nguyên văn (F32).
4. **Terminate khác Abort**: giải thích đúng nghĩa thủ tục, vì sao Parmitano phải tự về một mình. Không nói MIB „chỉ trích“ quyết định này (chưa có trích, F24).
5. **Hệ quả kéo tới 2022**: HAP + ống thở ra đời từ vụ này; vẫn có Kopra 2016 và Maurer 2022 (người Đức), khiến NASA dừng EVA bằng bộ đồ Mỹ 7 tháng. Câu hỏi bậc 7 mở: bộ đồ thiết kế từ thời tàu con thoi.

## 6. Kế hoạch sa bàn / minh họa và tiếng gốc
**Sa bàn bắt buộc trước 2:00** (luật cứng 1; `plan_lint` kiểm):
- **S1 „Wasser hat kein Unten“, khoảng 1:05-1:20 (10-14 s)**: mặt cắt mũ EMU (mũ cứng trong suốt + Snoopy cap), đầu người dạng mô hình trung tính (không mặt người AI giống Parmitano). Ống thông gió chữ T sau gáy đẩy nước vào; nước không rơi xuống mà tạo màng bám da, bò qua tai, lên kính, phủ mũi nhờ sức căng bề mặt (Oberflächenspannung). Đối chiếu nửa màn hình: cùng lượng nước trên Trái Đất rơi xuống cổ. Cách (d) 3D hoặc (c) asset 9router mũ EMU nền trong **có ảnh tham chiếu** (sơ đồ EMU Commons, footage-scout F08) + Remotion lo dòng nước, mũi tên, nhãn ngắn („Lüftung“, „Oberflächenspannung“). Ghi `illus_method`, `illus_reason` = „không có hình quay trong mũ lúc sự cố“. Không vẽ cảnh như thật, rõ là sa bàn.
- **S2 „Der Weg zurück“, Ch5 (~11:30, 8-12 s)**: mô hình ISS 3D NASA (footage-scout F09), đường từ Z1 về Quest, vạch ngày/đêm lướt qua lúc 13:09, sợi dây an toàn kéo về chốt gió. Nền trời sao/Trái Đất đêm do 9router.
- **S3 „Fan/Pump/Separator“, Ch8 (~19:15, 10-15 s)**: mặt cắt FPS: một trục, quạt / bơm / trống; 8 lỗ trống bị bít, nước tràn sang luồng khí lên mũ. Ưu tiên sơ đồ gốc trong PDF MIB (trang tài liệu có chuyển động camera = tư liệu thật) rồi mới dựng sa bàn; số „19.000“ và „8“ trên hình có trong facts.
- Khối minh họa liền ≤ 30 s; tổng minh họa ≤ 25%.

**Tiếng gốc (O-Ton)** từ băng NASA TV F01 (archive.org, Public Domain) và họp báo F02; người chạy máy nghe xác nhận người nói + nguyên văn rồi ghi `oton.yaml` (`speaker_checked`). Không tin Whisper.
| Id | Vị trí | Người nói · nội dung | Ghi chú |
|---|---|---|---|
| o01 | Hook ~0:25-0:32 | Parmitano báo nước sau đầu, không nghĩ là từ túi nước (F01 3:12-3:20, mốc 12:41 UTC) | **Bắt buộc trong 6 phút đầu** |
| o03 | Ch3 | Parmitano với Cassidy: khoảng như lần trước lúc tháo mũ (F01 2:15-2:26) | Cài sớm cho Ch7 (EVA-22) |
| o02 | Ch3 | Parmitano: trừ mồ hôi thì không còn chỗ nào, „How much can I sweat, though?“ (F01 4:31-4:41) | Tùy nhịp |
| o04 | Ch3 | Parmitano: vẫn nghe rõ, đầu rất ướt, nước đang tăng (F01 4:53-5:03) | Tùy nhịp |
| o05 | Ch3 | Parmitano: „But where is it coming from then? It's too much.“, nước vào mắt (F01 5:24-5:30) | Tùy nhịp |
| o06 | Ch4 ~8:10 | CAPCOM Shane Kimbrough: „EVA terminate for EV2. So Luca, we'll have you head back to the airlock…“ (F01 6:03-6:14, mốc 13:05 UTC) | Bắt buộc, F23 |
Câu Cassidy „He looks miserable, but he's OK.“ (Ch6) **không có** trên băng F01: Konrad đọc dịch, đặt lúc Cassidy nhìn qua kính mũ trong chốt gió (F35). Họp báo F02 chưa có đoạn khai.
Không dùng: băng không có, không lồng giọng giả người thật. Blog Parmitano là **văn bản**: đọc dịch bằng giọng Konrad, ghi „schrieb er später“ (anh viết sau đó), không giả làm tiếng gốc.

**Tư liệu cần chú ý** (dựng): ảnh ISS036-E-016552 (phản chiếu kính mũ) là **EVA-22 09.07**, chỉ đặt ở Ch2 hoặc lời không khẳng định là 16.07 (F56). Hình camera mũ / camera ngoài trạm lúc tối 13:09 là chất liệu mở tốt; GPT 6.2 sol xếp hạng cảnh mở ở `hook.yaml`.

## 7. Góc DACH (ghép vào chương, không tách chương riêng)
- **Ch2**: EAC (Europäisches Astronautenzentrum) ở Köln-Porz, trong khuôn viên DLR: nơi lớp phi hành gia ESA 2009 („Shenanigans“, có Parmitano và Alexander Gerst) huấn luyện cơ bản; bể NBF ở Köln, huấn luyện viên EVA Hervé Stevenin, trước khi sang bể NBL Houston. Columbus-Modul, nơi Parmitano làm thí nghiệm, được điều khiển từ Col-CC của DLR ở Oberpfaffenhofen gần München.
  - **Không** nói Col-CC/EUROCOM theo dõi sinh hiệu Parmitano trong sự cố: raw có hai bản mâu thuẫn, chưa có nguồn chắc (F52).
- **Ch9**: Alexander Gerst (lớp cùng khóa) đi bộ ngoài trạm lần đầu 07.10.2014 (EVA-27, 6 giờ 13, cùng Reid Wiseman), phi hành gia ESA đầu tiên ra ngoài sau EVA-23, bộ đồ đã có HAP + ống thở. Matthias Maurer (Đức, ESA) 23.03.2022, EVA-80: nước phủ khoảng 50% kính mũ, HAP ướt; NASA dừng EVA bằng bộ đồ Mỹ khoảng 7 tháng.
- Tùy chọn một câu: AMS-02 mà Parmitano sửa năm 2019 có đóng góp của RWTH Aachen và KIT (F55, dùng nếu còn chỗ).

## 8. Thẻ thông tin dự kiến (card-rules mục 7; số/tên phải có trong facts, mục „Chuỗi cho thẻ“)
- Thẻ nhân vật: „Luca Parmitano · ESA · 36 Jahre“ (Ch2, sau 2:00); „Chris Cassidy · NASA · 43 Jahre“ (F05); „Shane Kimbrough · CAPCOM Houston“ (Ch4); „Chris Hansen · Leiter der Untersuchung“ (Ch7); „Alexander Gerst · ESA“ / „Matthias Maurer · ESA“ (Ch9).
- Thẻ mốc: „16. Juli 2013 · 13:09 UTC · ISS“; „9. Juli 2013 · EVA-22“; „26. Februar 2014 · NASA-Bericht“.
- Thẻ thiết bị: „Fan/Pump/Separator · 19.000 U/min“; „Trinkbeutel · 0,95 Liter“. Không ghép „EMU 3011 · 1,5 Liter“ (dễ hiểu là dung tích bộ đồ).
- Thanh dòng thời gian từ Ch1: trục giờ UTC 11:57 → 13:38 cho Ch3-Ch6; trục ngày 09.07.2013 → 2022 cho Ch7-Ch9.
- Không thẻ trong 8 s đầu trừ giây 5-8, cảnh mở sạch.

## 9. Lưu ý khác
- Không chép khuôn câu đối thủ (A.1). Không câu nói về giọng tổng hợp hay ảnh AI.
- Không gọi chuyến đi là „Spaziergang“ suông kiểu đùa; dùng „Außenbordeinsatz“.
- Tên Nga viết kiểu Đức: Fjodor Jurtschichin, Pawel Winogradow (lexicon cần thử).
- Mọi chỗ facts.md đánh **CHỜ KIỂM**: kịch bản chỉ dùng khi người chạy máy xác nhận nguồn (hoặc dùng cách nói không cần con số đó). Danh sách ở cuối facts.md.


## facts.md
# facts.md · E007 · Luca Parmitano, EVA-23 (16.07.2013)
Opus 5.5 High · phiên brief (bước 3b) · 2026-12-08. Lọc từ `raw.md` (hai lượt nghiên cứu gộp, đánh mã lại ở đây; mã F trong file này **không** trùng mã nguồn trong `footage.yaml`).

Quy ước:
- Mỗi dòng: mã · dữ kiện · nguồn (tên, năm/bản) · URL. Lời trích tiếng Anh giữ nguyên văn như raw.md ghi.
- **CHỜ KIỂM**: raw.md chỉ có ở một lượt, hai lượt mâu thuẫn, hoặc em bổ sung ngoài raw.md. Phiên này không mở được web (WebFetch bị chặn) nên chưa đối chiếu được. Kịch bản **không** dùng con số/nguyên văn đó tới khi người chạy máy xác nhận và gỡ cờ.
- **KHÔNG DÙNG**: raw.md suy diễn quá nguồn hoặc sai; ghi lại để không ai đưa vào.
- Nguồn gốc viết tắt:
  - **MIB 2014** = NASA, *International Space Station (ISS) EVA Suit Water Intrusion High Visibility Close Call – Mishap Investigation Report*, chủ tịch Chris Hansen, công bố 26.02.2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
  - **ICES 2015** = Steele, Metselaar et al., *Failure Analysis Results and Corrective Actions Implemented for the Extravehicular Mobility Unit 3011 Water in the Helmet Mishap*, ICES-2015 (NTRS 20150003027) · https://ntrs.nasa.gov/citations/20150003027
  - **Blog 2013** = Luca Parmitano, „EVA 23: exploring the frontier“, blog ESA, 20.08.2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
  - **NASA TV 2013** = NASA Television, „Space Station Spacewalk Ended Early for Malfunction“, 16.07.2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction (bản YouTube NASA: https://www.youtube.com/watch?v=QJfTjoR_22g)

## A. Nhân sự và sứ mệnh
- **F01** · Luca (Salvo) Parmitano sinh 27.09.1976 tại Paternò (Sicilia, Ý); phi công thử nghiệm Không quân Ý (thiếu tá năm 2013); được chọn làm phi hành gia ESA tháng 5/2009 (raw ghi 20.05.2009). **Ngày 16.07.2013 anh 36 tuổi.** Trích: *"Born in Paternò, Italy, on 27 September 1976... selected as an ESA astronaut in May 2009."* · ESA, hồ sơ phi hành gia · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Astronauts/Luca_Parmitano
- **F02** · Parmitano phóng lên ISS ngày 28.05.2013 (20:31 UTC) trên Sojus TMA-09M từ Baikonur, cùng chỉ huy Sojus Fjodor Jurtschichin (Roscosmos) và Karen Nyberg (NASA). Sứ mệnh dài ngày **Volare** (tiếng Ý: „bay“; theo thỏa thuận ASI–NASA), Expedition 36/37; hạ cánh 11.11.2013. Trích: *"Soyuz TMA-09M launched on 28 May 2013..."* · ESA, trang sứ mệnh Volare · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare
- **F03** · Tổ Expedition 36 trên ISS tháng 7/2013 gồm 6 người: chỉ huy Pawel Winogradow, Alexander Missurkin, Fjodor Jurtschichin (Roscosmos), Chris Cassidy, Karen Nyberg (NASA), Luca Parmitano (ESA). · NASA, Expedition 36 · https://www.nasa.gov/mission/expedition-36/
- **F04** · Bạn đi bộ ngoài trạm của Parmitano ở cả EVA-22 và EVA-23 là Christopher „Chris“ Cassidy (NASA), cựu Navy SEAL, từng bay STS-127 (2009) và đã có kinh nghiệm EVA. Cassidy là **EV1** (bộ đồ sọc đỏ), Parmitano là **EV2** (bộ đồ trắng không sọc). Trích: *"EV1 (Chris Cassidy) and EV2 (Luca Parmitano)..."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F05** · (bổ sung ngoài raw.md, để làm thẻ nhân vật; fact-check v1 xác minh ĐÚNG cả 6 người) · Ngày sinh và tuổi ngày 16.07.2013: Chris Cassidy 04.01.1970 → 43; Karen Nyberg 07.10.1969 → 43; Shane Kimbrough 04.06.1967 → 46; Fjodor Jurtschichin 03.01.1959 → 54; Pawel Winogradow 31.08.1953 → 59; Alexander Missurkin 23.09.1977 → 35. · Hồ sơ phi hành gia NASA / Roscosmos; URL tạm để đối chiếu: https://en.wikipedia.org/wiki/Christopher_Cassidy · https://en.wikipedia.org/wiki/Karen_Nyberg · https://en.wikipedia.org/wiki/Shane_Kimbrough · https://en.wikipedia.org/wiki/Fyodor_Yurchikhin · https://en.wikipedia.org/wiki/Pavel_Vinogradov · https://en.wikipedia.org/wiki/Aleksandr_Misurkin (nên thay bằng trang hồ sơ NASA/Roscosmos khi có dịp; số liệu đã đối chiếu, xem `qa/fact-check_v1.md`).
- **F06** · Tổ mặt đất ở Trung tâm điều khiển Houston (MCC-H) ngày 16.07.2013: giám đốc bay EVA chính David Korth, sĩ quan EVA chính Karina Eversley, CAPCOM là phi hành gia NASA Shane Kimbrough. Hỗ trợ trong trạm (IV): Karen Nyberg, cùng Fjodor Jurtschichin (lượt 1) hoặc Pawel Winogradow/Jurtschichin (lượt 2). **Người IV thứ hai CHỜ KIỂM**; kịch bản chỉ nêu Nyberg ở vai IV. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## B. Bộ đồ và thiết bị
- **F07** · Parmitano mặc cùng một bộ đồ ở EVA-22 và EVA-23: **Extravehicular Mobility Unit số 3011 (EMU 3011)**, có ba lô sinh tồn PLSS (*Portable Life Support System*), nhà sản xuất Hamilton Sundstrand / UTC Aerospace Systems. Trích tên bài: *"Extravehicular Mobility Unit 3011 Water in the Helmet Mishap"* · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F08** · Trong thân áo cứng (HUT) có túi nước uống dùng một lần **DIDB** (*Disposable In-suit Drink Bag*), dung tích danh định **32 ounce Mỹ ≈ 946 ml (~0,95 Liter)**. Trên đầu đội mũ vải liên lạc **CCA** (*Communications Carrier Assembly*, gọi là „Snoopy cap“) có tai nghe và micro. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F09** · **LCVG** (*Liquid Cooling and Ventilation Garment*): đồ lót làm mát có mạng ống nhựa nhỏ chạy nước sát da. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## C. EVA-22, ngày 09.07.2013: lời cảnh báo bị bỏ qua
- **F10** · 09.07.2013, Cassidy (EV1) và Parmitano (EV2, EMU 3011) làm **US EVA-22**, từ **12:02 UTC** tới **18:09 UTC**, dài **6 Stunden 7 Minuten** (6 giờ 07 phút). Parmitano trở thành **người Ý đầu tiên đi bộ ngoài không gian**. · ESA News 09.07.2013 · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Volare/First_spacewalk_for_Luca_Parmitano (raw lượt 1 ghi URL khác: …/Volare/Luca_completes_first_spacewalk; một trong hai sẽ chết, kiểm khi dùng)
- **F11** · Sau khi tăng áp chốt gió Quest cuối EVA-22, tổ thấy khoảng **0,5 bis 1 Liter** (500–1.000 ml) nước trong mũ của EV2, mũ vải CCA ướt sũng. Trích: *"Following EVA 22 repressurization, approximately 0.5 to 1.0 liter of water was found in EV2's helmet."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F12** · Nước ở EVA-22 lộ ra rõ **ở cuối chuyến / trong chốt gió và lúc tháo mũ**, không phải giữa chuyến. **KHÔNG DÙNG** dị bản „Parmitano thấy nước trong lúc đi bộ ở EVA-22 rồi phớt lờ“ (raw mục 5.3 ghi là cách kể sai của video phổ thông). · MIB 2014 (theo raw mục 5.3) · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F13** · **CHỜ KIỂM (chỉ lượt 2)** · Cuối EVA-22 telemetry của EMU 3011 cũng báo „CO2 Sensor Bad“. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F14** · Sự cố nước EVA-22 bị **chẩn đoán sai** (*misdiagnosed*): tổ và kỹ sư mặt đất cho rằng túi nước uống DIDB rò, vì Parmitano cúi người trong chốt gió, cằm hoặc thân tì vào van cắn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F15** · Vì tin là túi nước rò, mặt đất **không mở điều tra bất thường chính thức**, không phân tích mẫu nước, chỉ thay túi DIDB mới và cho **cùng bộ EMU 3011** ra ngoài lần nữa **7 ngày sau**. Trích: *"The MIB determined this mishap could have been prevented if the water intrusion at the end of EVA 22 had been properly investigated."* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## D. EVA-23, ngày 16.07.2013: dòng thời gian (UTC = GMT; PET = thời gian từ lúc bắt đầu EVA)
- **F16** · US EVA-23 dự kiến **6 giờ 15 phút** (báo chí làm tròn 6,5 giờ; kịch bản nói „gut sechs Stunden geplant“). Việc: đi cáp điện/dữ liệu dự phòng (MBSU) ở giàn Z1, kéo cáp Ethernet chuẩn bị cho mô-đun Nga MLM Nauka, việc chuẩn bị ở giàn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F17** · **11:57 UTC** (06:57 CDT Houston), sớm 13 phút so với lịch, hai người chuyển bộ đồ sang pin trong: EVA-23 chính thức bắt đầu (**PET 00:00**). Hai người tách ra làm việc ở hai hướng. Trích: *"11:57:00 GMT: EVA 23 started (PET=0:00)."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F18** · Khoảng **38 phút** sau khi bắt đầu (~**12:35 UTC**) telemetry EMU 3011 báo **„CO2 Sensor Bad“**. Mặt đất ghi nhận, cho làm tiếp vì cảm biến CO2 quang học vốn nhạy ẩm và hộp lọc CO2 (Metox) vẫn chạy. Về sau được hiểu là dấu hiệu đầu tiên nước lỏng đã vào mạch thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F19** · **12:41 UTC** (**PET 00:44**), Parmitano báo lần đầu: sau đầu có nhiều nước, anh không nghĩ là từ túi nước. Trích (bảng mốc MIB theo raw): *"12:41:00 GMT: EV2 reported, 'I feel a lot of water on the back of my head, but I don't think it is from my bag.'"* · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. **Nguyên văn phụ đề O-Ton phải lấy từ băng NASA TV 2013**, không lấy dòng này nếu băng nói khác.
- **F20** · Khoảng **12:42–12:54 UTC** (PET 00:45–00:57): Cassidy tới nhìn qua kính mũ, thấy nước; Parmitano **hút cạn túi nước uống** để loại trừ giả thuyết túi rò; nước vẫn tiếp tục đến từ phía sau gáy. · MIB 2014; Blog 2013 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F21** · Nước có **vị khác nước uống** (raw lượt 2: Cassidy/Parmitano nói *"funny taste"*; nước uống phía Mỹ ISS khử trùng bằng i-ốt) và Parmitano thấy nước **lạnh** hơn: dấu hiệu nước đến từ hệ làm mát. Mô tả cụ thể „vị nhựa/hóa chất“ là diễn giải của raw: **KHÔNG DÙNG**; kịch bản chỉ nói „schmeckte anders / seltsam“ (vị lạ). · MIB 2014; NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction
- **F22** · **13:00 UTC** (PET 01:03) Parmitano hỏi có phải đồ lót làm mát LCVG rò không. Trích: *"13:00:00 GMT: EV2 questioned LCVG as a possible leak source."* **13:02 UTC** (PET 01:05) anh báo nước tiếp tục tăng ở sau đầu dù túi uống đã cạn. · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F23** · **13:05 UTC** (**PET 01:08**, 24 phút sau báo cáo đầu tiên) Houston (giám đốc bay David Korth, qua CAPCOM Shane Kimbrough) ra lệnh **„Terminate“** EVA, không phải **„Abort“**. Trích bảng mốc: *"13:05:00 GMT: Ground IV called to Terminate the EVA."* (MIB 2014). Lời CAPCOM Shane Kimbrough nghe từ băng NASA TV 2013 (F01 6:03-6:14, `oton.yaml` o06): *"EVA terminate for EV2. So Luca, we'll have you head back to the airlock. Chris, we'll get a plan for you to clean things up here and then join him here in a minute."* Bản raw lượt 1 (*"Chris, after discussion, we want to terminate the EVA…"*) **KHÔNG DÙNG**: không khớp băng. Phụ đề Đức lấy theo o06. · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction
- **F24** · Khác biệt thủ tục: **Abort** = bỏ việc, cả hai về chốt gió ngay; **Terminate** = kết thúc có trật tự, ở đây **Parmitano về chốt gió trước, Cassidy ở lại thu dọn ở Z1** rồi về sau, nên hai người tách nhau. · MIB 2014 (theo raw lượt 2, Operational Findings) · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. **KHÔNG DÙNG** câu „MIB phê bình Houston vì chỉ gọi Terminate“ (raw mục 4.2): chưa có nguyên văn.
- **F25** · **13:06 UTC** (PET 01:09) Parmitano bắt đầu về chốt gió. **13:08 UTC** (PET 01:11) liên lạc với anh bắt đầu chập chờn (nước làm ướt tai nghe/micro trong mũ vải). Trích: *"13:06:00 GMT: EV2 headed towards the airlock. 13:08:00 GMT: Intermittent comm with EV2 began."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F26** · **13:09 UTC** (**PET 01:12**) ISS vào bóng Trái Đất (đêm quỹ đạo). Trích: *"13:09:00 GMT: Start of night-pass (sunset)."* ISS bay một vòng khoảng 90 phút, mỗi vòng có khoảng 35–45 phút đêm; vận tốc khoảng 28.000 km/h. · MIB 2014, bảng mốc; số quỹ đạo theo raw · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F27** · Trong vi trọng lực (Schwerelosigkeit), nước không rơi xuống mà nhờ sức căng bề mặt (Oberflächenspannung) bám thành màng quanh đầu, tràn từ gáy qua tai lên mắt, phủ mũi; mũ vải không giữ thêm được. · MIB 2014; Blog 2013 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F28** · Parmitano viết về lúc mặt trời lặn: *"As I turn 'upside-down', two things happen: the sun sets, and my ability to see – already compromised by the water – completely vanishes, making my eyes useless; and worse than that, the water covers my nose – a really awful sensation that I make worse by my vain attempts to move the water by shaking my head."* và *"By now, the upper part of the helmet is full of water and I can't even be sure that the next time I breathe I will fill my lungs with air and not liquid."* · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Ghi chú: „upside-down“ là tư thế của anh trên đường về; **KHÔNG DÙNG** cách hiểu của raw (F22/F23 lượt 2, mục 4.4) rằng đó là „mẹo lộn ngược để tìm túi khí“: nguyên văn không nói vậy.
- **F29** · Parmitano nghĩ tới việc mở **van an toàn cạnh tai trái** để xả bớt nước bằng giảm áp có kiểm soát, coi là phương án cuối cùng. Trích (raw chỉ có đoạn đầu): *"The only idea I can think of is to open the safety valve by my left ear: if I create controlled depressurisation, I…"* — **phần sau CHỜ KIỂM** trên blog. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. **KHÔNG DÙNG** chi tiết raw tự thêm („có thể đóng băng van“, „0,3 atm / 4,3 psi“).
- **F30** · Không thấy, gần như không nghe, Parmitano lần về theo **lực kéo của dây an toàn tự cuộn** (*retractable safety tether*, neo ở chốt gió Quest) và trí nhớ vị trí tay vịn từ huấn luyện. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/. Dây dài **85 feet ≈ 26 m** (fact-check v1 xác minh ĐÚNG, nguồn NASA). **KHÔNG DÙNG** chữ „SAFER“ cho sợi dây (raw lượt 2 nhầm: SAFER là ba lô phản lực cứu hộ, không phải dây).
- **F31** · Parmitano về chốt gió trước, vào khoang Crew Lock, chờ Cassidy. Raw lượt 2 ghi tới nơi khoảng 13:15–13:18 UTC: **CHỜ KIỂM**. **13:26 UTC** (PET 01:29) Cassidy vào, đóng và khóa cửa ngoài. Trích: *"13:26:00 GMT: Airlock hatch closed and locked."* · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F32** · **13:29 UTC** (**PET 01:32**) bắt đầu **tăng áp theo quy trình tiêu chuẩn** (*nominal repressurization*), không phải tăng áp khẩn; mốc này là **kết thúc chính thức của EVA-23: 1 Stunde 32 Minuten** (1 giờ 32 phút). Trích: *"13:29:00 GMT: EVA 23 ended (nominal repress started)."* Lý do theo raw: mặt đất không biết nước đã ngập tới đâu vì mất liên lạc thoại. · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. Chi tiết từng bước bên trong quy trình tăng áp: **KHÔNG DÙNG** (chưa xác minh). „Tăng áp khẩn chỉ dưới 1 phút“ và „quạt bơm thêm nước suốt 6 phút“: **KHÔNG DÙNG** (raw không dẫn nguyên văn).
- **F33** · Trong chốt gió, Parmitano không nói và không nghe được (nước ngập tai, micro), giữ bình tĩnh, thở nông bằng miệng, **bóp găng tay Cassidy** và giơ ngón cái (thumbs-up) khi được hỏi. · Blog 2013; MIB 2014 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F34** · **13:35 UTC** (PET 01:38) cửa trong mở; Pawel Winogradow, Fjodor Jurtschichin, Karen Nyberg tháo găng, khóa cổ mũ. **13:38 UTC** mũ được tháo; khối nước tròn bay lơ lửng, được thu bằng khăn. Trích: *"13:35:00 GMT: Crew lock hatch opened. 13:38:00 GMT: Helmet removed."* Từ báo cáo đầu tiên (12:41) tới lúc tháo mũ (13:38) là **57 Minuten**; từ lệnh Terminate (13:05) là **33 Minuten**; từ mốc kết thúc EVA (13:29) là **9 Minuten** (tính từ bảng mốc). · MIB 2014, bảng mốc · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F35** · Trong chốt gió, **trước khi tháo mũ**, Cassidy nhìn qua kính mũ của Parmitano rồi báo về Houston: *"He looks miserable, but he's OK."* **Không** gán câu này vào lúc sau khi tháo mũ (13:38). Câu không có trên băng tóm tắt F01 (đã nghe), nên kịch bản đọc dịch bằng giọng Konrad, không làm O-Ton. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## E. Lượng nước, nguyên nhân, điều tra MIB
- **F36** · Tổng nước làm mát tràn vào mạch thông gió EMU 3011 ở EVA-23: **khoảng 1,5 Liter** theo MIB 2014 và ICES 2015 (raw). Ước tính ban đầu của NASA ngày 16–18.07.2013: *"1 to 1.5 liters"*; phần thấm trực tiếp từ mũ/mặt/Snoopy cap khoảng 1,0–1,4 lít (raw lượt 2). Kịch bản nói **„rund anderthalb Liter“** hoặc **„bis zu 1,5 Liter“**, không nói „genau“. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf · https://ntrs.nasa.gov/citations/20150003027
- **F37** · NASA xếp sự cố là **„High Visibility Close Call“** (theo NPR 8621.1B), dừng các EVA thường kỳ phía Mỹ, lập **Mishap Investigation Board (MIB)** do kỹ sư trưởng chương trình ISS **Christopher P. „Chris“ Hansen** làm chủ tịch (Ủy ban Điều tra Tai nạn độc lập). Số thành viên: **KHÔNG DÙNG**. · MIB 2014; NASA thông cáo 26.02.2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F38** · Cụm hỏng trong PLSS: **Fan/Pump/Separator (FPS), Item 123, S/N 006**. Một trục động cơ quay khoảng **19.000 U/min** (vòng/phút; raw lượt 2: ~18.500–19.000) làm cùng lúc 3 việc: quạt khí thở, bơm nước làm mát, quay trống tách nước ly tâm (tách hơi ẩm ngưng tụ khỏi dòng khí). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F39** · FPS S/N 006 được đưa về Trái Đất để mổ xẻ (raw lượt 1: trên Sojus tháng 11/2013; lượt 2: Sojus và Dragon: **CHỜ KIỂM**, kịch bản chỉ nói „zurück zur Erde“). Kết quả: **cả 8 lỗ trên trống tách nước bị bít** bởi hỗn hợp silica và silicat. Trích: *"All 8 water separator drum holes were found completely blocked by a mixture of silica and silicates."* Đường kính mỗi lỗ **0,7 mm (0,028 inch)** (fact-check v1 xác minh ĐÚNG trong NTRS 20150003027). · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F40** · Lỗ trống bị bít nên nước không về được mạch nước mà tràn sang mạch thông gió, bị luồng khí thổi qua ống dẫn sau gáy vào mũ. Trước khi gửi linh kiện về, tổ ISS đã chạy thử bộ đồ trên trạm và quay video nước ra từ ống thông gió. · MIB 2014; ICES 2015 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf. Tốc độ „25–30 ml mỗi phút“: **KHÔNG DÙNG** (raw không có nguồn trực tiếp).
- **F41** · Nguyên nhân gốc phần cứng: cặn silicat bắt nguồn từ **bộ lọc trao đổi ion ALCLR** (*Airlock Cooling Loop Recovery Ion Filter Bed*; raw nêu lô S/N 1003) do sai sót **quy trình xử lý dưới mặt đất**, khiến silic hòa tan vào nước cấp cho bộ đồ rồi kết tủa ở trống quay. Phỏng đoán ban đầu 2013 (vi khuẩn, chất chống mờ, sợi vải) bị loại. · ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F42** · Báo cáo MIB **222 Seiten**, ký nội bộ **20.12.2013**, công bố **26. Februar 2014**, gồm **49 Empfehlungen** (khuyến nghị) về phần cứng và văn hóa an toàn. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F43** · Nguyên nhân tổ chức: MIB chỉ ra **„normalization of deviance“** (bình thường hóa sai lệch): sau EVA-22, nhóm chấp nhận lời giải thích dễ nhất (túi nước rò) mà không kiểm chứng phản biện, dù lịch sử EMU chưa từng có túi DIDB nào rò gần 1 lít khi kết thúc EVA. Lời Chris Hansen tại họp báo 26.02.2014: raw chỉ có **ý** „could have been prevented“, **không có nguyên văn câu nói của Hansen** → kịch bản dẫn câu của báo cáo (F15), không đặt lời vào miệng Hansen. · MIB 2014 · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf
- **F44** · EVA-22 và EVA-23 cách nhau **7 ngày**; một việc của EVA-23 là đi cáp chờ mô-đun Nauka, mô-đun này mãi tới **21.07.2021** mới phóng. Raw (lượt 2) gán cho MIB nhận định nhóm „vội giữ lịch Nauka“: **CHỜ KIỂM**; kịch bản chỉ được nói sự thật hai mốc (cáp cho Nauka năm 2013, Nauka phóng 2021), không nói MIB quy lỗi cho lịch Nauka. · MIB 2014 (theo raw); NASA · https://www.nasa.gov/wp-content/uploads/2023/07/suit_water_intrusion_mishap_investigation_report.pdf

## F. Hệ quả
- **F45** · NASA thêm 2 thiết bị vào mũ EMU: **HAP** (*Helmet Absorption Pad*, đệm thấm sau gáy; dùng kiểm tra định kỳ „HAP check“) và **ống thở khẩn** (*Helmet Breathing Snorkel*, ống dẫn khí từ thân áo lên gần miệng để thở khí trong thân áo khi mũ ngập). Lắp trước **US EVA-24 và EVA-25 tháng 12/2013** (Rick Mastracchio, Michael Hopkins sửa bơm amoniac làm mát ngoài trạm), ngoại lệ trong thời gian dừng EVA. Sức thấm của HAP (raw: „vài trăm ml“ / „800–900 ml“, mâu thuẫn): **KHÔNG DÙNG số**. · MIB 2014; ICES 2015 · https://ntrs.nasa.gov/citations/20150003027
- **F46** · (fact-check v1 xác minh ĐÚNG cả dòng) · 15.01.2016, **US EVA-35**: Tim Kopra (NASA, đi cùng Tim Peake của ESA) thấy bong bóng nước lạnh trong mũ (khoảng 3 inch ≈ 8 cm), HAP ẩm; Houston cho kết thúc sớm ở **4 Stunden 43 Minuten**. Bộ đồ của Kopra là **EMU 3011** (cùng bộ đồ của Parmitano năm 2013, sau khi thay FPS). Con số „~15 ml“: **KHÔNG DÙNG** (chưa rõ nguồn). · NASA Space Station Blog 15.01.2016 · https://www.nasa.gov/blogs/spacestation/2016/01/15/spacewalk-ends-early-after-water-bubble-forms-in-helmet/ (lượt 2 ghi URL khác: https://www.nasa.gov/missions/station/spacewalk-ends-early-after-water-bubble-forms-in-helmet/)
- **F47** · Parmitano không bỏ EVA: sứ mệnh thứ hai **Beyond** (Expedition 60/61, 2019–2020), **người Ý đầu tiên làm chỉ huy ISS** (người châu Âu thứ ba sau Frank De Winne và Alexander Gerst), thực hiện **4 Außenbordeinsätze** (4 lần đi bộ ngoài trạm) cuối 2019–đầu 2020 để sửa máy dò **AMS-02**. Số hiệu EVA (59, 60, 61, 64) không dùng. · ESA, trang sứ mệnh Beyond · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Beyond
- **F48** · Câu kết blog, nguyên văn (fact-check v1 xác minh ĐÚNG): *"Space is a harsh, inhospitable frontier and we are explorers, not colonisers. The skills of our engineers and the technology surrounding us make things appear simple when they are not, and perhaps we forget this sometimes. Better not to forget."* (có chữ „to“; không viết „Better not forget“). Kịch bản đọc dịch bằng giọng Konrad, ghi „schrieb er“. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/
- **F49** · Bài blog „EVA 23: exploring the frontier“ đăng ngày **20.08.2013**, Parmitano viết khi còn ở trên ISS. · Blog 2013 · https://blogs.esa.int/luca-parmitano/2013/08/20/eva-23-exploring-the-frontier/

## G. Góc DACH
- **F50** · **EAC (Europäisches Astronautenzentrum)** ở Köln-Porz, trong khuôn viên **DLR**, là cơ sở huấn luyện của Parmitano (raw lượt 2: từ 09/2009). Bể **NBF** (*Neutral Buoyancy Facility*) ở Köln; huấn luyện EVA nền tảng dưới trưởng huấn luyện EVA của ESA **Hervé Stevenin**, trước khi sang bể NBL ở Houston. Bể NBF sâu **10 m**, chứa **3,7 triệu lít** nước (fact-check v1 xác minh ĐÚNG). · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F51** · Lớp phi hành gia ESA 2009 (6 người, tự gọi „The Shenanigans“) huấn luyện cơ bản tại EAC Köln, gồm Luca Parmitano và phi hành gia Đức **Alexander Gerst**. · ESA, trang EAC · https://www.esa.int/About_Us/EAC
- **F52** · **Columbus-Kontrollzentrum (Col-CC)** của DLR ở **Oberpfaffenhofen** gần München (Bayern) điều khiển mô-đun châu Âu **Columbus** trên ISS, trực trong suốt sứ mệnh Volare. · DLR · https://www.dlr.de/de/rb/standorte-und-einrichtungen/columbus-kontrollzentrum. **KHÔNG DÙNG** „EUROCOM/Col-CC/đội y sinh Köln theo dõi sinh hiệu Parmitano ngày 16.07“: hai lượt raw ghi khác nhau về chỗ đặt EUROCOM, không có nguồn trực tiếp.
- **F53** · **07.10.2014**, Alexander Gerst đi bộ ngoài trạm lần đầu (**US EVA-27**, **6 Stunden 13 Minuten**, cùng Reid Wiseman, sứ mệnh Blue Dot): phi hành gia ESA đầu tiên ra ngoài ISS sau EVA-23, bộ đồ đã có HAP, ống thở và kiểm tra ẩm sau gáy. Gerst sinh 03.05.1976 → 38 tuổi ngày đó (ngoài raw; fact-check v1 xác minh ĐÚNG). · ESA Blue Dot · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Blue_dot/First_spacewalk_for_Alexander_Gerst (lượt 1: …/Blue_dot/Alexander_Gerst_completes_first_spacewalk)
- **F54** · **23.03.2022**, Matthias Maurer (ESA, Đức, sứ mệnh Cosmic Kiss) làm **US EVA-80** (**6 Stunden 54 Minuten**, cùng Raja Chari). Cuối chuyến, màng nước phủ khoảng **50 Prozent** mặt trong kính mũ, HAP ướt; Maurer về an toàn. NASA dừng EVA bằng bộ đồ Mỹ khoảng **7 Monate** để rà soát (NASA thông báo nối lại 18.10.2022; raw lượt 1: chuyến EVA tiếp theo tháng 11/2022). Bộ EMU thiết kế từ thời tàu con thoi, hơn 40 năm. Số bộ đồ của Maurer (3015 hay 3026): mâu thuẫn, **KHÔNG DÙNG**. Maurer sinh 18.03.1970 → 52 tuổi (ngoài raw; fact-check v1 xác minh ĐÚNG). · NASA Space Station Blog 18.10.2022 · https://blogs.nasa.gov/spacestation/2022/10/18/nasa-resumes-spacewalks-following-spacesuit-review/ · ESA Cosmic Kiss · https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Cosmic_Kiss
- **F55** · **AMS-02** (Alpha Magnetic Spectrometer) tích hợp tại CERN (Genève), có đóng góp của RWTH Aachen, KIT Karlsruhe và Đại học Genève (raw). Tùy chọn, một câu. · CERN · https://home.cern/science/experiments/ams

## H. Tư liệu hình (ràng buộc đúng sự kiện)
- **F56** · Ảnh NASA **ISS036-E-016552** (kính mũ Parmitano phản chiếu Cassidy và tấm pin) chụp ở **EVA-22, 09.07.2013**, không phải EVA-23 (raw mục 5.6; mã ảnh fact-check v1 xác minh ĐÚNG). Chỉ đặt ở đoạn kể EVA-22 hoặc lời không khẳng định là 16.07. · NASA, chuỗi ảnh ISS036-E · https://images.nasa.gov/
- **F57** · Băng NASA TV 2013 (archive.org, Public Domain NASA) có bình luận viên NASA TV Rob Navias xen sóng không-đất (Kimbrough, Cassidy, Parmitano), camera mũ và camera ngoài trạm. Mốc raw cũ (~00:35–01:45 …) **KHÔNG DÙNG**. 6 đoạn tiếng gốc đã nghe và kiểm người nói trên băng F01, khai ở `oton.yaml`:
  - **o01** 3:12–3:20 · Parmitano báo nước sau đầu, không nghĩ là từ túi nước (ứng mốc 12:41 UTC, F19)
  - **o02** 4:31–4:41 · Parmitano: không còn chỗ nào nước có thể tới, trừ mồ hôi; „How much can I sweat, though?“
  - **o03** 2:15–2:26 · Parmitano nói với Cassidy: lượng nước khoảng như lần trước lúc tháo mũ (EVA-22), cảm thấy ở sau đầu
  - **o04** 4:53–5:03 · Parmitano trả lời Houston: vẫn nghe rõ, nhưng đầu rất ướt và cảm giác nước đang tăng
  - **o05** 5:24–5:30 · Parmitano: „But where is it coming from then? It's too much.“, nước đã vào mắt
  - **o06** 6:03–6:14 · CAPCOM Shane Kimbrough ra lệnh terminate cho EV2 (ứng mốc 13:05 UTC, F23)
  - Băng là bản tóm tắt đã biên tập: thứ tự mốc trong băng không trùng thứ tự thời gian thực (o03 đứng trước o01). Câu Cassidy „He looks miserable…“ (F35) **không có** trên băng này. · NASA TV 2013 · https://archive.org/details/nasa_tv-Space_Station_Spacewalk_Ended_Early_for_Malfunction

## Chuỗi cho thẻ và chữ trên hình (dạng Đức; mỗi chuỗi dựa trên dòng F ghi kèm)
- „Luca Parmitano · ESA · 36 Jahre“ (F01) · „Chris Cassidy · NASA · 43 Jahre“ (F05) · „Shane Kimbrough · CAPCOM, Houston“ (F06) · „Chris Hansen · Leiter der Untersuchung“ (F37) · „Alexander Gerst · ESA“ (F51) · „Matthias Maurer · ESA“ (F54)
- „9. Juli 2013 · EVA-22“ (F10) · „16. Juli 2013 · ISS“ (F17) · „11:57 UTC“ (F17) · „12:35 UTC“ (F18) · „12:41 UTC“ (F19) · „13:05 UTC“ (F23) · „13:08 UTC“ (F25) · „13:09 UTC“ (F26) · „13:26 UTC“ (F31) · „13:29 UTC“ (F32) · „13:35 UTC“ (F34) · „13:38 UTC“ (F34) · „26. Februar 2014“ (F42) · „7. Oktober 2014 · EVA-27“ (F53) · „23. März 2022 · EVA-80“ (F54)
- „EMU 3011“ (F07) · „Trinkbeutel · 0,95 Liter“ (F08) · „Fan/Pump/Separator · 19.000 U/min“ (F38) · „8 Löcher“ (F39) · „rund 1,5 Liter“ (F36) · „0,5 bis 1 Liter“ (F11) · „1 Stunde 32 Minuten“ (F32) · „57 Minuten“ (F34) · „49 Empfehlungen“ (F42) · „7 Tage“ (F15) · „6 Stunden 7 Minuten“ (F10)

## Danh sách CHỜ KIỂM (người chạy máy đối chiếu nguồn, gỡ cờ rồi mới cho kịch bản dùng)
F06 (người IV thứ hai) · F10/F53 (URL thay thế) · F13 · F29 (phần sau câu van an toàn) · F31 (giờ tới chốt gió) · F39 (tàu đưa FPS về Trái Đất) · F44 (MIB và lịch Nauka)

Đã gỡ cờ ở lượt sửa 2 (fact-check v1 xác minh ĐÚNG): F05, F30, F39 (0,7 mm), F46, F48, F50, F53, F54, F56. Đã chốt theo băng F01: F23, F57. Đã sửa cho khớp: F17 (06:57 CDT), F32 (bỏ bước dừng kiểm rò), F35 (thời điểm câu Cassidy), F37 (bỏ số thành viên).

## Thực thể
Tên đúng như sẽ viết trong kịch bản Đức. Bảng cho người đọc; danh sách gạch đầu dòng bên dưới là bản máy đọc (`coverage.py`, `names.py` chỉ đọc dạng `- Tên | loại`).

| Tên trong kịch bản Đức | Loại |
|---|---|
| Luca Parmitano | người |
| Chris Cassidy | người |
| Karen Nyberg | người |
| Fjodor Jurtschichin | người |
| Pawel Winogradow | người |
| Alexander Missurkin | người |
| Shane Kimbrough | người |
| David Korth | người |
| Karina Eversley | người |
| Chris Hansen | người |
| Hervé Stevenin | người |
| Alexander Gerst | người |
| Matthias Maurer | người |
| Reid Wiseman | người |
| Raja Chari | người |
| Tim Kopra | người |
| Tim Peake | người |
| Rick Mastracchio | người |
| Michael Hopkins | người |
| Frank De Winne | người |
| Paternò | nơi |
| Sizilien | nơi |
| Baikonur | nơi |
| Houston | nơi |
| Köln | nơi |
| Köln-Porz | nơi |
| Oberpfaffenhofen | nơi |
| München | nơi |
| Genf | nơi |
| ISS | tàu |
| Quest | tàu |
| Columbus | tàu |
| Nauka | tàu |
| Z1 | tàu |
| Sojus TMA-09M | tàu |
| EMU 3011 | tàu |
| PLSS | tàu |
| Fan/Pump/Separator | tàu |
| Trinkbeutel | tàu |
| Snoopy Cap | tàu |
| LCVG | tàu |
| ALCLR | tàu |
| HAP | tàu |
| Schnorchel | tàu |
| AMS-02 | tàu |
| NBF | tàu |
| NASA | tổ-chức |
| ESA | tổ-chức |
| DLR | tổ-chức |
| EAC | tổ-chức |
| Roscosmos | tổ-chức |
| Col-CC | tổ-chức |
| MIB | tổ-chức |
| CERN | tổ-chức |
| RWTH Aachen | tổ-chức |
| KIT | tổ-chức |
| Volare | sứ-mệnh |
| Beyond | sứ-mệnh |
| Blue Dot | sứ-mệnh |
| Cosmic Kiss | sứ-mệnh |
| Expedition 36 | sứ-mệnh |
| EVA-22 | sứ-mệnh |
| EVA-23 | sứ-mệnh |
| EVA-27 | sứ-mệnh |
| EVA-35 | sứ-mệnh |
| EVA-80 | sứ-mệnh |

- Luca Parmitano | người
- Chris Cassidy | người
- Karen Nyberg | người
- Fjodor Jurtschichin | người
- Pawel Winogradow | người
- Alexander Missurkin | người
- Shane Kimbrough | người
- David Korth | người
- Karina Eversley | người
- Chris Hansen | người
- Hervé Stevenin | người
- Alexander Gerst | người
- Matthias Maurer | người
- Reid Wiseman | người
- Raja Chari | người
- Tim Kopra | người
- Tim Peake | người
- Rick Mastracchio | người
- Michael Hopkins | người
- Frank De Winne | người
- Paternò | nơi
- Sizilien | nơi
- Baikonur | nơi
- Houston | nơi
- Köln | nơi
- Köln-Porz | nơi
- Oberpfaffenhofen | nơi
- München | nơi
- Genf | nơi
- ISS | tàu
- Quest | tàu
- Columbus | tàu
- Nauka | tàu
- Z1 | tàu
- Sojus TMA-09M | tàu
- EMU 3011 | tàu
- PLSS | tàu
- Fan/Pump/Separator | tàu
- Trinkbeutel | tàu
- Snoopy Cap | tàu
- LCVG | tàu
- ALCLR | tàu
- HAP | tàu
- Schnorchel | tàu
- AMS-02 | tàu
- NBF | tàu
- NASA | tổ-chức
- ESA | tổ-chức
- DLR | tổ-chức
- EAC | tổ-chức
- Roscosmos | tổ-chức
- Col-CC | tổ-chức
- MIB | tổ-chức
- CERN | tổ-chức
- RWTH Aachen | tổ-chức
- KIT | tổ-chức
- Volare | sứ-mệnh
- Beyond | sứ-mệnh
- Blue Dot | sứ-mệnh
- Cosmic Kiss | sứ-mệnh
- Expedition 36 | sứ-mệnh
- EVA-22 | sứ-mệnh
- EVA-23 | sứ-mệnh
- EVA-27 | sứ-mệnh
- EVA-35 | sứ-mệnh
- EVA-80 | sứ-mệnh


## Sổ tay đạo diễn (craft-playbook H)
## H. Sổ tay đạo diễn (phụ lục, luồng v5 từ E006)
Tầng sổ tay: không thêm luật, không nới hay siết luật nào. Mỗi dòng trỏ tới luật/mục đã có; gặp chỗ lệch thì luật thắng. Opus 5.5 (High) viết 2026-12-07 từ phiếu chấm chương lượt 1 của E002-E005; Neon Medium đối chiếu luật kênh (ĐẠT 95); MrBeast duyệt 2026-12-07. Cập nhật mỗi 5 tập. `pack.py` đưa mục này vào phiên viết kịch bản và kế hoạch cảnh (`research/model-roles-v5.md` 4.3).

### H.1 Đọc gì trước khi chọn
- Một phiên một chương: kịch bản chương kèm mốc giọng, ý đồ hình của chương (`y_do.md`), tờ ứng viên (`qa/candidates/<chương>/`), dòng lint mang nghĩa. Không mở `edl.json` cả tập, `gates.jsonl`, `log.md`, phiếu nguyên file (`research/model-roles-v5.md` 4.3, 4.5).
- Luật để chọn: `docs/visual-policy.md` (ba loại hình, sàn, mức lỗi), AGENTS.md luật cứng 1, 3, 4, 14, sổ tay B.1, B.4, B.5, `card-rules.md` mục 6.

### H.2 Cách đọc một trang tờ ứng viên
- Một trang = một mốc lời; A, B, C là cảnh danh mục trong đoạn nguồn bảng phủ đã gán; 3 khung là đầu, giữa, cuối cảnh. Xem đủ 3 khung: cảnh đổi giữa chừng, thẻ chữ phim gốc, chữ tiếng Anh, khung tối thường nằm ở khung 1 hoặc 3.
- Chữ nhỏ trên bảng điều khiển, phù hiệu, tên tàu: phóng khung (`candidates.py --zoom <mốc>/<A|B|C>/<1-3>`) trước khi chọn (sổ lỗi 81; E005 ch03 "CM RCS").
- Không ứng viên nào đúng điều câu khẳng định: không chọn "gần đúng". Xin thêm (`--more`, kể cả `--src/--range` ngoài bảng phủ) hoặc chuyển câu sang minh họa (luật cứng 1, câu kể nơi/người/sự việc cụ thể; B.4).
- Ghi lựa chọn một lần cho cả chương: mã cảnh, điểm vào/ra nếu cần, lý do một dòng. Người chạy máy ghép `edl.json` và chạy lint; lỗi mang nghĩa quay về Opus (`research/model-roles-v5.md` 4.4).

### H.3 Hỏi trước mỗi cảnh (trỏ luật, không thêm luật)
1. Hình có đúng người/vật/nơi lời đang nói không? (luật cứng 1, 3; visual-policy "Mức lỗi")
2. Đúng năm và đúng trạng thái sự kiện (trước/sau hạ cánh, trước/sau sửa) không? (luật cứng 3)
3. Từ then chốt trong lời rơi vào cảnh nào? Cú cắt có đúng từ đó không? (B.2: mốc cắt neo vào chữ trong lời, `at` theo `timeline.py`)
4. Có chữ phim gốc, đồ thị tiếng Anh, chữ bị cắt mép không? (B.1; visual-policy "Ba loại hình" (Sai) và "Dấu hiệu khuôn mẫu")
5. Chương có đang dựa quá nhiều vào một nguồn hay một góc máy không? (B.1 dùng lại; cảnh báo nguồn tập trung `coverage.py`)
6. Nếu là đứng thay: lời đoạn đó có khẳng định hoặc chỉ thẳng vào hình như chính sự kiện không? Hình không mang nhãn. (luật cứng 3; card-rules mục 6 điểm 2; `stand_in`)

### H.4 Cặp đúng / sai (từ phiếu chương lượt 1, E002-E005)
1. **Người được nói tới.** Sai (E005 ch01): lời giới thiệu vai Guidance Officer, hình là cận cảnh Gene Kranz. Đúng: hình đúng người đó (nhãn tên/vai ở lần đầu khi đạt card-rules mục 3 điểm 4); không có thì hình bối cảnh cùng sứ mệnh, cùng giai đoạn, không gắn nhãn tên người không có trong khung, hoặc minh họa khi câu khẳng định người cụ thể. Xem luật cứng 1; visual-policy "Ba loại hình"; card-rules mục 3 điểm 4, mục 6 điểm 2 và 4.
2. **Nhân vật chính lúc được giới thiệu.** Sai (E003 ch05): 27 giây giới thiệu Claude Nicollier mà không lần nào thấy ông. Đúng: hình người đó trong đoạn giới thiệu. Xem B.1 (bài học E001, sổ lỗi 39: hình chuyển động của nhân vật chính).
3. **Trạng thái sự kiện.** Sai (E005 ch06): sau "Contact light", hình vẫn là phim 16 mm tàu đang bay trên miệng hố. Đúng: hình sau hạ cánh (bề mặt đứng yên qua cửa sổ, phòng điều khiển). Xem luật cứng 3.
4. **Đúng từ then chốt.** Sai (E002 ch03): quả cầu lửa hiện 5-6 giây trước câu đếm giờ nổ. Đúng: cắt vào vụ nổ ở đúng từ trong lời (`at` đặt vào từ đó). Xem B.2.
5. **Đọc chữ trên khung.** Sai (E005 ch03): bảng có `CM RCS`, `SM RCS` (khoang chỉ huy) cho đoạn kể mô-đun Mặt Trăng. Đúng: phóng khung đọc nhãn trước khi chọn; sai tàu thì đổi hoặc minh họa. Xem luật cứng 3; sổ lỗi 81.
6. **Đúng thời đại.** Sai (E002 ch07, E004, E005 ch02): mô phỏng rác quỹ đạo hiện đại cho Hiệp ước 1967; ảnh Truly năm 1981 cho đêm 25/12/1973; ảnh LRO hiện đại cho phút trước hạ cánh. Đúng: hình đúng năm; không có thì minh họa, không lấy hình năm khác cho câu có ngày. Xem luật cứng 3.
7. **Rác tư liệu.** Sai (E002 ch03): thẻ tiêu đề phim gốc `STAR FISH / MAUNA LOA` lọt vào câu cao trào. Đúng: điểm vào sau thẻ chữ; xem khung 1 của ứng viên. Xem B.1; visual-policy "Ba loại hình" (Sai).
8. **Đúng bên.** Sai (E002 ch06): đồ thị tiếng Anh của quân đội Mỹ cho vụ thử Liên Xô trên Kazakhstan. Đúng: phía không có tư liệu thì minh họa cách a (bản đồ động, sơ đồ dẫn dòng facts, B.4) hoặc sa bàn dựng bằng asset PNG nền trong (B.5). Xem luật cứng 1; B.4; B.5; visual-policy "Mức lỗi".
9. **Không để khung trống.** Sai (E005 ch10): 5 giây nền lưới chỉ có logo, đúng lúc kể Nixon trao huân chương. Đúng: đoạn kể sự việc cụ thể có tư liệu đúng, không có thì minh họa có nội dung rõ (không để nền lưới trống kéo dài). Xem luật cứng 1; B.4; khung trống do kế hoạch là lỗi nội dung (`research/model-roles-v5.md` 4.4, sổ lỗi 83).
10. **Không bám một góc máy.** Sai (E005 ch05): một góc cửa sổ 16 mm chiếm khoảng 60% chương, kể cả khi lời đã chuyển sang Aldrin đọc số và phòng điều khiển. Đúng: theo nghĩa lời mà xen cửa sổ, buồng lái, phòng điều khiển. Xem B.1; cảnh báo nguồn tập trung.
11. **Minh họa đúng dữ kiện.** Sai (E003 ch01): sơ đồ quang học vẽ tia mép gương hội tụ sai phía so với "zu flach geschliffen". Đúng: dựng minh họa theo dòng facts đã dẫn và tự kiểm hướng, tỉ lệ trước khi gửi soi. Xem B.4; `coverage.md` dẫn dòng F.
12. **Chú thích nói đúng cái trong hình.** Sai (E003 ch04): chú thích `Spiegelarme von COSTAR` trên cảnh không có tay gương. Đúng: chú thích chỉ mô tả cái thấy được trong khung. Xem card-rules mục 6 điểm 7.
13. **Cảnh chen quá ngắn, lạc nghĩa.** Sai (E002 ch01): cảnh 1 giây phòng thí nghiệm động vật chen giữa câu về thiết bị đo. Đúng: không cảnh dưới 1 giây, không quá 3 cảnh dưới 2 giây liền (trừ đoạn dựng nhanh khai `montage_ok`), mỗi cảnh ngắn vẫn khớp lời. Xem B.1 nhịp cảnh; config `pace`.

### H.5 Khi viết kịch bản (cùng gốc lỗi)
- Câu khẳng định nơi/người cụ thể mà bảng phủ chỉ có đứng thay: viết lại câu hoặc lên minh họa ngay ở bảng phủ, đừng để tới chọn cảnh (luật cứng 1; `coverage.py`).
- Đoạn có tiếng gốc: kiểm ở `oton.yaml` rằng câu trích nghe được rõ; mốc vào/ra lệch là việc máy (`research/model-roles-v5.md` 4.4), câu trích không nghe được là việc nội dung (E005 ch07 `o05`, `o07`).

## Sổ tay A (kịch bản)
## A. Kịch bản

### A.1 Điều cần đạt trước khi chạy TTS
1. Không xin đăng ký, like, bấm chuông trong lời đọc ở 2 phút đầu. **[S]** Bản chép thua 3k xin đăng ký ở 1:21.
2. Xưng hô:
   - Mặc định kể ngôi thứ ba.
   - Gọi thẳng người xem bằng "ihr" (các bạn) 1-3 lần mỗi tập.
   - Không xưng "Sie" (ngài). **[D]** 10/10 video thắng không xưng "Sie".
3. Không lặp chương, không kể cùng một chuyện hai lần. **[S]**
4. Bản địa hóa: hệ mét, °C, km/h, tên riêng đọc đúng (thử TTS trước).
5. Tiêu đề hứa gì thì trả bằng một điều cụ thể trước mốc 75%. Con số trên tiêu đề phải xuất hiện trong 60 giây đầu.
6. Câu đầu tiên đặt người xem vào giữa một cảnh. Không chào, không "Willkommen".
7. **Khuôn câu của đối thủ cấm chép** (thuộc hiến pháp Điều 3 mục 8), kể cả khi thay vài chữ:
   - "Damit hätte die Geschichte enden können." (Câu chuyện đáng lẽ đã có thể kết thúc ở đây.)
   - "Und damit sind wir wieder bei der Szene vom Anfang." (Và thế là ta quay lại cảnh lúc đầu.)
   - "Und ganz ehrlich…" (Và thật lòng mà nói…)
   - "[X] ist nicht hier, weil … [X] ist hier, weil …" ([X] ở đây không phải vì…, mà vì…)
   - "ein Name, den in Deutschland kaum jemand kennt" (một cái tên ở Đức hầu như không ai biết)
   - "Die eigentliche Frage war also nicht mehr …, sondern …" (câu hỏi thật không còn là…, mà là…)
   - Các khuôn tiêu đề trong `title-thumbnail-rules.md` 2.1 mục 9.
8. Câu sáo bị cấm (giọng kênh giật tít):
   - "Doch dann geschah etwas Unglaubliches" (rồi chuyện khó tin xảy ra).
   - "Was dann passierte, ist unfassbar" (điều xảy ra sau đó không thể tin nổi).
   - "Die Antwort wird euch schockieren" (câu trả lời sẽ khiến các bạn sốc).
   - "Bleibt bis zum Ende dran" (hãy xem đến cuối).

### A.2 Bản sắc giọng: khác Sternenakte ở đâu
Giọng mặc định là giọng **người dẫn một cuộc điều tra điềm tĩnh**, đưa người xem tới gần các nhân chứng (tiếng gốc, tài liệu gốc, người trong cuộc).

| | Sternenakte (tham chiếu tay nghề) | Raumzeugen |
|---|---|---|
| Nhân vật trung tâm | Con vật, đồ vật dễ thương | Con người ra quyết định dưới áp lực |
| Chứng cứ | Lời kể lại, ảnh | Tiếng gốc, tài liệu gốc, trích có nguồn |
| Sắc thái | Ấm, tinh nghịch | Ấm, chính xác, tiết chế. Hài rất ít |
| Điểm nhấn kết | Hình ảnh thơ | Một câu nói thật, hoặc một hệ quả còn thấy hôm nay |

### A.3 Giọng văn: tay nghề từng câu
Lấy từ video nhiều view nhất của Sternenakte: "Spinne ins All" (con nhện lên vũ trụ), 679k view. Số đo ở `style-reference-spinne.md`.

| # | Mặc định | Khoảng tham chiếu |
|---|---|---|
| 1 | Thì hiện tại kể chuyện (Präsens) cho diễn biến. Quá khứ cho đánh giá, phân tích, hậu chuyện | Video Nhện kể diễn biến ở Präsens suốt, kể cả đoạn năm 2011 |
| 2 | Câu ngắn | Trung bình 8-10 chữ. Khoảng 1/4 số câu dài ≤5 chữ. Câu ≥20 chữ hiếm (Nhện: 8,6 chữ; 28% câu ≤5 chữ) |
| 3 | Câu thông tin, rồi câu cụt chốt lại | "Sie tut es nicht." (Nó không làm.) |
| 4 | Bộ ba: liệt kê ba vế để tạo nhịp | "Kein Muster, keine Speichen, keine Spirale." (Không hoa văn, không nan, không xoắn ốc.) |
| 5 | Điệp khúc: một vế ngắn lặp ở 2 chỗ, gắn với nhân vật. Tối đa 1 điệp khúc mỗi đơn vị câu chuyện | "…Judith schon." (…Judith thì có.) |
| 6 | Nhân vật có tên, có vai. Gọi tên thay đại từ. Người đã mất thì gọi tên thật, không đặt biệt danh | Tên nhân vật chính xuất hiện đều suốt tập |
| 7 | So sánh đời thường: ít nhất 1 lần cho mỗi khái niệm kỹ thuật | Video thắng 10/10 có. Challenger dùng 4 lần: quả bóng, mỏ hàn, nút bít, máy bay chở khách |
| 8 | Con số ít mà đắt, mỗi số kèm nghĩa của nó. Không chồng quá 2 con số trong một câu | "3.400 đề xuất, chỉ 25 được chọn" |
| 9 | Hài khô, rất ít. Đề thảm họa: tối đa 1-2 chỗ và chỉ trước biến cố. Không bao giờ hài ở đoạn có nạn nhân | Nhện có 4-5 chỗ trong 12 phút. Raumzeugen ít hơn |
| 10 | Giọng nói, không phải giọng văn viết. Câu hay mở bằng "Und", "Doch", "Dann", "Also" (và, nhưng, rồi, vậy). Lời bình của người kể 2-3 lần mỗi tập | |

### A.4 Khung tập theo độ dài
**Chọn nhóm độ dài** (hiến pháp Điều 7). Đề quyết định độ dài, ghi trong phiếu đề xuất:
| Nhóm | Hợp với | Thang câu hỏi | Chương | Số chữ (130 chữ/phút, trừ phần không lời) |
|---|---|---|---|---|
| **15-20 phút** | Một thí nghiệm, một chi tiết lạ, một quyết định, sóng nóng cần làm nhanh | 4-5 bậc, 1-2 đơn vị câu chuyện | 6-8 chương | 15 phút: khoảng 1.650 chữ; 18 phút: khoảng 2.050; 20 phút: khoảng 2.300 (trừ khoảng 2 phút) |
| **22-26 phút (chuẩn)** | Một sự cố có nhân vật, có điều tra, có hệ quả | 6-7 bậc, 2-3 đơn vị | 8-10 chương | 22 phút: khoảng 2.550; 24 phút: khoảng 2.850; 26 phút: khoảng 3.100 (trừ 2-2,5 phút) |
| **27-30 phút** | Chuyện lớn, kho tư liệu rất dày, nhiều tầng | 8-9 bậc, 3 đơn vị | 10-11 chương | 27 phút: khoảng 3.200; 30 phút: khoảng 3.600 (trừ 2-2,5 phút) |

**[S]** Căn cứ chọn mức chuẩn:
- Trong mẫu khoảng 400 video của 13 kênh, nhóm 24-31 phút có view gấp 1,27-1,36 lần trung vị của kênh, cao nhất các nhóm.
- Trong cùng kênh lớn, video 20-35 phút hơn video 12-20 phút khoảng 1,4 lần.
- Hit lớn nhất của ngách (Nhện, Leonov, Venera) dài 9-13 phút, đến từ kênh lớn hoặc ăn đúng sóng. Vì vậy chuyện nhỏ, lạ vẫn có chỗ ở nhóm 15-20 phút.
- Mẫu nhỏ và lẫn yếu tố đề tài. Sau khoảng 8-10 tập, so tổng giờ xem và view/ngày theo nhóm (mục E) rồi chỉnh lại mức chuẩn.

**Khung nhóm 15-20 phút**: dựa trên khung video Nhện (một đơn vị câu chuyện 12 phút), kéo rộng thêm một đơn vị ngắn hoặc nhiều chương bối cảnh hơn.
- Mốc theo % giữ như bảng dưới, gộp "Đơn vị 3: ý nghĩa" vào phần hậu chuyện.
- Kết thúc giả 1-2 lần. Câu hỏi thật 4-6 câu. Hook ngắn (30-60 giây).

Phần còn lại của A.4 tả **khung dài**, dùng cho nhóm chuẩn và nhóm dài. Bảng mốc tính cho bản 27 phút; với bản 22-26 phút thì giữ nguyên % và đổi ra phút.
Ghép hai nguồn:
- **Tay nghề từng câu và nhịp nhỏ** lấy từ video Nhện.
- **Khung lớn** lấy từ các video dài thắng. Gần với kênh mình nhất là **Challenger của Akte Ernstfall** (31:42, tư liệu NASA/NARA, 14 chương có tên, 51k view). Thêm Apollo 40 phút của Kosmos Archiv (71,5k và 49,8k).

**Thang câu hỏi.** Mỗi tập có một câu hỏi lớn, chia thành nhiều bậc: **4-5 bậc** ở nhóm 15-20 phút, **6-7** ở nhóm chuẩn, **8-9** ở nhóm dài (**[T]**).
- Mỗi bậc được trả lời thì mở ra bậc sau, lớn hơn bậc trước.
- Video Nhện có 4 bậc trong 12 phút.
- Video Challenger đi từ "cô ấy là ai" → "vì sao không ai thấy" → "các kỹ sư tìm thấy gì" → "họ có biết mình ngồi trên cái gì không".

Viết thang câu hỏi trước khi viết lời, ghi ở đầu kịch bản.

**Chương.** Số chương theo bảng nhóm độ dài ở trên, **trung bình 2,5-3 phút mỗi chương**, có tên ngắn và cụ thể ("Eis in Florida", tức băng ở Florida).
- **[S]** Challenger có 14 chương, trung bình khoảng 2:15 mỗi chương.
- Mỗi chương thường là một bậc câu hỏi hoặc một bước diễn biến, kết bằng **một câu móc cụ thể**. **[D]** 9/10 video thắng có câu móc cuối chương khoảng 2-3,5 phút một lần; Challenger có khoảng 10 lần trong 31 phút.

**Các mốc của một tập 27 phút.** Đây là khung mặc định, các mốc nối tiếp nhau đủ 100%. Dời mốc theo kiểu cấu trúc ở A.6. Phần cơ chế và chương DACH **nằm bên trong** các đơn vị, không cộng thêm.
| Mốc | % (phút ở bản 27) | Việc phải có | Căn cứ |
|---|---|---|---|
| Mở giữa cảnh | 0-3% (0:00-0:50) | Präsens. Một con số hoặc khoảnh khắc gây sốc. Nơi chốn, người hoặc vật trung tâm. **Cài chi tiết #1** | Challenger: "73 giây", cài ngày của bản ghi nhớ (2%). Nhện: 47 giây |
| Đảo khung, câu hỏi lớn | 3-8% (0:50-2:10) | Chuyển sang người và lý do đứng sau. Nêu câu hỏi lớn, hoặc 3 câu hỏi tập sẽ trả lời. **Không** có câu nói rõ giọng tổng hợp (từ E002, Sếp chốt 2026-12-05) | Nhện ở khoảng 13%. Apollo đưa ra 5 câu hỏi trong 2 phút đầu |
| Con người và bối cảnh | 8-22% (2:10-6:00) | 1-3 nhân vật, mỗi người một chi tiết đời thường. **Cài chi tiết #2** | Challenger: tổ bay, mỗi người một chi tiết, cài "ô cửa sổ" (14%) |
| Đơn vị 1: biến cố hoặc diễn biến chính | 22-37% (6:00-10:00) | Kể theo từng giây, từng bước. Cơ chế (so sánh đời thường) chen vào nơi cần. Kết bằng **kết thúc giả** hoặc một câu hỏi mới | Challenger: vụ nổ ở 31%; vòng chữ O "phồng như quả bóng" |
| Đơn vị 2: điều tra, hồi tưởng | 37-63% (10:00-17:00) | Lần theo những cảnh báo và quyết định. Chương DACH (nếu có thật, khoảng 2 phút) chen đúng chỗ. **Trả cài #1**. Kết bằng một kết thúc giả mở sang đỉnh | Challenger trả ngày của bản ghi nhớ ở 54%; Spacelab D1, Oberpfaffenhofen |
| Đỉnh hoặc lật lớn | 63-75% (17:00-20:15) | Khoảnh khắc quyết định, có chứng cứ (ưu tiên tiếng gốc). Mở ra điều người xem từng tin. Hợp chỗ để dùng "ihr" | **[D]** 7/10 video thắng lật trong khoảng 50-80%. Challenger 71%, Apollo 75% |
| Hệ quả, cái giá con người | 75-85% (20:15-23:00) | Kể ngắn, tôn trọng. Gỡ huyền thoại #2. **Trả cài #2** | Challenger: gỡ "nổ như bom", trả "ô cửa sổ" |
| Đơn vị 3: ý nghĩa | 85-94% (23:00-25:20) | Điều tra, phát hiện sau đó, người còn sống hôm nay | Thí nghiệm cốc nước đá của Feynman ở 86% |
| Hậu chuyện | 94-96% (25:20-25:55) | Đến hôm nay | Challenger: Barbara Morgan bay năm 2007 |
| Kết | 96-100% (25:55-27:00) | Lời kết dưới 30 giây, chậm lại, quay về hình ảnh mở đầu. Tiếp theo là màn hình kết (từ E003 bỏ màn hình ghi nguồn) (khoảng 20-30 giây), đã tính trong phần 2-2,5 phút không lời khi tính số chữ | Challenger kết bằng tờ ghi nhớ "đã viết, đã đọc, rồi cất vào hồ sơ" |

**Hook: hai cách mặc định.**
- **Ngắn** (30-60 giây): mở giữa cảnh, kết bằng một nhận định hoặc lời hứa. Hợp với đề một sự kiện. Challenger 37 giây, Nhện 47 giây.
- **Dài** (95-140 giây): liệt kê nhiều điều lạ rồi đưa 3-5 câu hỏi. Hợp với đề lớn nhiều tầng như Apollo. **[S]** Video Apollo thắng của Kosmos Archiv có hook 95-135 giây. Khi dùng hook dài, mốc "đảo khung" dời tới khoảng 2:20-3:00.

**Móc hiện tại.** **[D]** 8/10 video thắng có một trong các móc sau:
- Mốc kỷ niệm.
- Chương trình đang chạy (Artemis).
- "Đồng hồ người còn sống" ("chỉ còn 4 người, đều ngoài 90").

**Số chữ.** Tính ở khoảng 130 chữ/phút, đã gồm khoảng nghỉ (Konrad đo ngày 2026-12-04, `docs/voice-konrad.md`). Trừ khoảng 2-2,5 phút cho tiếng gốc, màn hình kết. Tập dùng nhiều tiếng gốc hơn thì giảm số chữ tương ứng.
- **[S]** Nhện đọc 126 chữ/phút, Challenger khoảng 145. Kênh AI đọc 160-170 chữ/phút bị chê "lải nhải".
- 25 phút: khoảng 2.950 chữ. 27 phút: khoảng 3.200. 30 phút: khoảng 3.600. `script_check.py` ước độ dài theo tốc độ này.

**Đề thiếu chất liệu**: số bậc câu hỏi hoặc tư liệu không đủ cho nhóm đã chọn thì Opus tự chuyển xuống nhóm ngắn hơn (hiến pháp Điều 7). Nhóm 15-20 phút vẫn không đủ khoảng 75% tư liệu thật thì trả đề về Sếp. Không kể chậm để kéo dài.

### A.5 Nhịp giữ chân
| Thiết bị | Mặc định cho khung dài (nhóm 15-20 phút: giảm theo tỉ lệ) | Căn cứ |
|---|---|---|
| **Cú rẽ nhỏ** (Doch / Aber / allerdings, tức nhưng / tuy nhiên; đổi hướng; hé lộ) | Khoảng 30-60 giây một cú | Nhện khoảng 20 cú trong 11:47 |
| **Câu móc cuối chương** | Mỗi chương một câu, cụ thể | Challenger khoảng 10 câu trong 31 phút |
| **Câu hỏi thật** (có dấu "?") | 6-10 câu, mỗi câu là một bậc trong thang câu hỏi **[T]** | Nhện 4-5 câu trong 12 phút |
| **Vòng mở bằng câu khẳng định** | Ưu tiên hơn câu hỏi | Nhện |
| **Kết thúc giả** | 2-4 lần, đề thảm họa tối đa 2 lần **[T]** | Nhện 1 lần nói thẳng, 2 chỗ ngắt tương tự |
| **Cài trước, trả sau** | 1-2 cặp | Challenger 2 cặp, video NASA không quay lại 2 cặp |
| **Gỡ huyền thoại** | 1-2 lần khi đề có huyền thoại thật. Không tự dựng huyền thoại để gỡ | **[D]** 7/10 video thắng |
| **Đổi sắc thái cảm xúc** | Khoảng 1-2 phút một lần | Nhện |
| **Khoảng lặng** | 1-1,5 giây sau cú lật và trước câu kết | |

### A.6 Kiểu cấu trúc: thực đơn, không phải khuôn
Mặc định: hai tập liền nhau dùng hai kiểu khác nhau. Được tạo kiểu mới (K5, K6…); ghi vào đây khi đã dùng.

| Kiểu | Hợp với | Xương sống | Mốc dời so với A.4 |
|---|---|---|---|
| **K1 Đếm ngược** | Thảm họa | Phút trước biến cố → biến cố → điều tra những cảnh báo bị bỏ qua → điều đã thay đổi | Biến cố sớm (25-35%), lật ở phần điều tra. Hài tối đa 1-2 chỗ, chỉ trước biến cố |
| **K2 Giải cứu** | Suýt hỏng (Apollo 13, Gemini 8, cứu Skylab) | Sự cố → 3-4 vấn đề nối tiếp, mỗi vấn đề một lời giải → lời giải cuối → người trong cuộc hôm nay | Mỗi vấn đề là một bậc câu hỏi. Đỉnh ở lời giải cuối |
| **K3 Câu hỏi lớn** | Chuyện vì sao, thí nghiệm lạ | Câu hỏi → các bậc câu hỏi lớn dần → câu trả lời thật → điều nó nói về thế giới của người xem | Giống video Nhện nhất, nên soát kỹ A.1 mục 7 |
| **K4 Chân dung** | Con người, góc DACH | Một khoảnh khắc của nhân vật → đời trước sứ mệnh → sứ mệnh → biến cố → người đó sau này | Thang câu hỏi xoay quanh lựa chọn của nhân vật |

### A.7 Đoạn mẫu giọng Raumzeugen
Kiểu K2, đề Apollo 13, khoảng 50 giây. Đoạn này viết để minh họa giọng; **phải kiểm dữ kiện trong `facts.md` trước khi dùng thật**.

> Montagabend in Houston, der 13. April 1970. Apollo 13 ist seit fast 56 Stunden unterwegs. Die Erde liegt mehr als 300.000 Kilometer hinter ihr. Die Crew hat gerade eine Fernsehübertragung beendet. Kaum ein Sender hat sie gezeigt. Der Flug zum Mond ist Routine geworden. Dann kommt aus Houston eine kleine Bitte. Jack Swigert soll die Tanks umrühren. Er legt die Schalter um. Eineinhalb Minuten lang passiert nichts. Dann ein Knall. Das Raumschiff ruckt. Auf den Anzeigen fällt ein Wert nach dem anderen. Swigert funkt nach unten.
> `[O-TON: Apollo 13 Air-to-Ground, Swigert | DE: „Okay, Houston, wir hatten hier ein Problem."]`
> Drei Männer. Ein Raumschiff, das seinen Sauerstoff verliert. Und fast vier Tage bis nach Hause.

Dịch ý: Tối thứ Hai theo giờ Houston, 13/4/1970. Apollo 13 đã bay gần 56 giờ, Trái Đất đã ở xa phía sau hơn 300.000 km. Tổ bay vừa xong một buổi truyền hình mà hầu như không đài nào phát, vì bay lên Mặt Trăng đã thành chuyện thường. Rồi Houston nhờ một việc nhỏ: Jack Swigert khuấy các bình chứa. Anh gạt công tắc. Một phút rưỡi không có gì. Rồi một tiếng nổ. Con tàu giật mạnh. Trên màn hình, chỉ số này đến chỉ số khác tụt xuống. Swigert gọi về mặt đất. *(tiếng gốc: "Okay, Houston, chúng tôi vừa gặp sự cố ở đây.")* Ba người. Một con tàu đang mất oxy. Và gần bốn ngày nữa mới về tới nhà.

### A.8 Viết quanh tiếng gốc
- Đánh dấu trong kịch bản: `[O-TON: nguồn, mốc giờ | phụ đề DE: "…"]`.
- Trước đoạn tiếng gốc: nói ai đang nói, trong hoàn cảnh nào.
- Sau đoạn tiếng gốc: nói ý nghĩa của câu đó, không dịch lại từng câu.
- Tiếng gốc là "nhân chứng" của kênh. Dùng ở chỗ trả lời một bậc câu hỏi hoặc ở cú lật.
- **Tiếng gốc sớm** (bài học E001, sổ lỗi 43): trong 6 phút đầu có ít nhất 1-2 đoạn tiếng gốc hoặc lời nhân chứng có nguồn (băng, phỏng vấn, biên bản). Không để đoạn mở toàn lời kể biên niên.
- **Mật độ tiếng gốc** (một chuẩn duy nhất, dùng chung với B.2): khoảng 2,5-3 phút một đoạn, mỗi đoạn 5-20 giây, có phụ đề tiếng Đức dịch sát nghĩa (`title-thumbnail-rules.md` K9). Theo nhóm độ dài: 15-20 phút có 4-6 đoạn; 22-26 phút có 6-9 đoạn; 27-30 phút có 8-11 đoạn. Tập thiếu băng gốc thì ít hơn.
- Không phát âm thanh lúc tổ bay tử nạn (hiến pháp Điều 3 mục 5). Được nói rằng băng đó tồn tại, và trích 1 câu ngắn bằng phụ đề nếu thật cần, kèm nguồn.

### A.9 Kiểm tự động trước khi chạy TTS
Chạy script đo trên kịch bản tiếng Đức, ghi kết quả vào nhật ký tập. Các số này để soát, không phải để chấm điểm:
- Độ dài câu trung bình, % câu ≤5 chữ, số câu ≥20 chữ.
- Số dấu "?", số câu có chứa "doch / aber / allerdings / jedoch / sondern" trên mỗi phút. Người viết tự đánh dấu thêm `[RẼ]` cho cú rẽ không có từ khóa.
- Có xưng "Sie" không. Có câu sáo hay khuôn cấm (A.1 mục 7-8) không.
- Có đơn vị Mỹ không: "Meilen", "Fuß", "Zoll", "Fahrenheit", "Pfund" (dặm, feet, inch, độ F, pound). Có thì đổi sang hệ mét.
- Không có câu nào báo AI trong lời đọc: giọng tổng hợp, ảnh AI (từ E002, hiến pháp Điều 3 mục 9).
- Lặp chương, và lời hứa của tiêu đề đã được trả trước 75% chưa. Hai mục này kiểm trên toàn kịch bản.

### A.10 Viết về cái chết và đề dính Quốc xã
Phần chi tiết của hiến pháp Điều 3 mục 5 và 6:
- **Từ ngữ**: dùng "Unglück", "Tragödie" (tai nạn, bi kịch), "die letzten Minuten" (những phút cuối). Không tả thi thể. Không dùng cảnh nổ cận làm điểm nhấn.
- **Độ dài**: đoạn kể sự mất mát 30-60 giây, toàn dữ kiện có nguồn, không nhạc bi. Kết đoạn bằng một hình ảnh dịu. Đây là cách video Nhện và video Challenger làm.
- **60 giây đầu** không mô tả chi tiết cái chết (lý do quảng cáo, mục F).
- **Đề dính Quốc xã**:
  - Nói rõ lao động cưỡng bức ở Mittelbau-Dora, việc von Braun là đảng viên NSDAP và SS.
  - Không gọi von Braun là "Genie" (thiên tài).
  - Tiêu đề theo `title-thumbnail-rules.md` 2.1 mục 8.
  - Mẫu tham khảo: video Apollo 40 phút của Kosmos Archiv kể von Braun kèm phê phán rõ ràng.

### A.11 Bản giao cho dựng
- Mỗi kịch bản có bản lược tiếng Việt (`script.vi.md`) cho Sếp đọc, không chặn tiến độ (`docs/pipeline.md` mục 0).
- Đầu kịch bản ghi:
  - Kiểu cấu trúc.
  - Thang câu hỏi.
  - Các cặp cài trước và trả sau.
  - "Điều mới" của tập.
  - Thí nghiệm (nếu có).
- File kịch bản chia theo chương, mỗi câu một dòng, đoạn văn cách nhau một dòng trống (mỗi đoạn là một lượt TTS). Có các dòng `[O-TON …]`, `[PAUSE 1.5s]`, `[KAPITEL: Tên]`, `[RẼ]`.
- Từ điển phát âm cho viết tắt: ESA đọc "E-S-A", NSDAP đọc từng chữ. Cắt lượt TTS theo đoạn văn (dòng trống).

---

## Tư liệu tóm tắt
| Mã | Tên | Năm | Loại | Giấy phép |
|---|---|---|---|---|
| F01 | Space Station Spacewalk Ended Early for Malfunction (EVA-23) | 2013 | video | Public Domain (NASA) |
| F03 | Grab Bag of Tasks Performed During ISS Spacewalk (EVA-22) | 2013 | video | Public Domain (NASA) |
| F04 | A Leaky Spacewalk on This Week @NASA | 2013 | video | Public Domain (NASA) |
| F05 | Expedition 36 Crew Profile | 2013 | video | Public Domain (NASA) |
| F09 | Expedition 36 Flight Engineer Luca Parmitano | 2013 | video | Public Domain (NASA) |
| F10 | Spacewalk and Suit Testing in the Neutral Buoyancy Lab | 2013 | video | Public Domain (NASA) |
| F02 | NASA Managers Brief Media on Spacewalk Leak (July 16, 2013) | 2013 | video | Public Domain (NASA) |
| F06 | Luca Parmitano Discusses First Spacewalk EVA-22 (July 12, 20 | 2013 | video | Public Domain (NASA) |
| F11 | Expedition 36/37 Soyuz TMA-09M Moves to Launch Pad (May 2013 | 2013 | video | Public Domain (NASA) |
| F12 | ISS Astronauts Discuss EVA-23 with Media (July 25, 2013) | 2013 | video | Public Domain (NASA) |
| I01 | ISS036-E-020862: EVA-23 Spacewalk July 16 2013 | 2013 | image | Public Domain (NASA) |
| I02 | ISS036-E-019558: EVA-23 Camera 1 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I03 | ISS036-E-019555: EVA-23 Camera 1 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I04 | ISS036-E-019660: EVA-23 Camera 2 July 16 2013 | 2013 | image | Public Domain (NASA) |
| I05 | ISS036-E-016625: EVA-22 Parmitano July 9 2013 | 2013 | image | Public Domain (NASA) |
| I06 | ISS036-E-016781: EVA-22 Cassidy July 9 2013 | 2013 | image | Public Domain (NASA) |
| I07 | ISS036-E-016704: Luca Parmitano EVA-22 Spacewalk Selfie July | 2013 | image | Public Domain (NASA) |
| I08 | ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011 | 2013 | image | Public Domain (NASA) |
| I09 | ISS036-E-038556: Quest Airlock EMU 3011 Inspection | 2013 | image | Public Domain (NASA) |
| I10 | ISS036-E-027931: Chris Cassidy Working EMU Loop Scrub | 2013 | image | Public Domain (NASA) |
| I11 | ISS036-E-014852: Luca Parmitano at Work in Quest Airlock | 2013 | image | Public Domain (NASA) |
| I12 | ISS036-E-017843: Karen Nyberg in Quest Airlock | 2013 | image | Public Domain (NASA) |
| I13 | ISS036-E-005771: Luca Parmitano in ISS Cupola | 2013 | image | Public Domain (NASA) |
| I14 | JSC2013-E-007948: Luca Parmitano Official Portrait in EMU | 2013 | image | Public Domain (NASA) |
| I15 | JSC2013-E-013362: Chris Cassidy Official Portrait | 2013 | image | Public Domain (NASA) |
| I16 | JSC2012-E-238484: Karen Nyberg Official Portrait | 2012 | image | Public Domain (NASA) |
| I17 | JSC2013-E-013363: Pavel Vinogradov Official Portrait | 2013 | image | Public Domain (NASA) |

## Tiếng gốc
# Tiếng gốc dùng trong tập E007 (sổ tay A.8, B.2). Khai ở đây rồi đặt [O-TON o01] trong kịch bản.
# Phụ đề tiếng Đức không ngoặc kép, tối đa 2 dòng/khối (luật 2026-12-06).
# Tất cả các đoạn trích từ F01 (NASA TV chính thức, 16/07/2013, Public Domain, death_audio: false).

o01:
  src: F01
  in: 192.5
  dur: 8.1
  sub: "Chris und Shane, zur Info: Ich spüre viel Wasser am Hinterkopf,\naber ich glaube nicht, dass es aus dem Trinkbeutel kommt."
  who: "Luca Parmitano · 16. Juli 2013"
  speaker_checked: "NASA MIB Report 2014 Timeline 12:41 UTC & NASA TV EVA-23 (F01 3:12-3:20)"
  mute_music: true

o02:
  src: F01
  in: 271.6
  dur: 10.1
  sub: "Es gibt keinen anderen Ort, woher es kommen könnte – außer Schweiß.\nWie viel kann ich denn überhaupt schwitzen?"
  who: "Luca Parmitano · 16. Juli 2013"
  speaker_checked: "NASA TV EVA-23 audio (F01 4:31-4:41), EV2 Luca Parmitano"
  mute_music: true

o03:
  src: F01
  in: 135.6
  dur: 10.9
  sub: "Es ist ungefähr so viel Wasser wie beim letzten Mal,\nals ich den Helm abgenommen habe, Chris. Ich spüre es am Hinterkopf."
  who: "Luca Parmitano · 16. Juli 2013"
  speaker_checked: "NASA TV EVA-23 audio (F01 2:15-2:26), EV2 Luca Parmitano & EV1 Chris Cassidy"
  mute_music: true

o04:
  src: F01
  in: 293.3
  dur: 10.2
  sub: "Nein, ich kann perfekt hören. Aber mein Kopf ist richtig nass,\nund ich habe das Gefühl, dass es immer mehr wird."
  who: "Luca Parmitano · 16. Juli 2013"
  speaker_checked: "NASA TV EVA-23 audio (F01 4:53-5:03), EV2 Luca Parmitano"
  mute_music: true

o05:
  src: F01
  in: 324.4
  dur: 6.2
  sub: "Aber woher kommt es dann? Es ist zu viel.\nIch weiß nicht, es ist eine Menge – es ist in meinen Augen."
  who: "Luca Parmitano · 16. Juli 2013"
  speaker_checked: "NASA TV EVA-23 audio (F01 5:24-5:30), EV2 Luca Parmitano"
  mute_music: true

o06:
  src: F01
  in: 363.6
  dur: 10.5
  sub: "Wir brechen die EVA für EV2 ab. Luca, geh zurück zur Luftschleuse.\nChris, wir geben dir gleich einen Plan zum Aufräumen."
  who: "Shane Kimbrough (CAPCOM) · 16. Juli 2013"
  speaker_checked: "NASA MIB Report 2014 Timeline 13:05 UTC & NASA TV EVA-23 (F01 6:03-6:14)"
  mute_music: true

