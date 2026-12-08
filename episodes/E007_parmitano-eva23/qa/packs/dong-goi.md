# Gói phiên Opus: dong-goi · E007
Model claude-opus-5-5, mức **medium** (roles_v5.opus_sessions). Ước **12,600 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đề đã duyệt | 188 |  |
| Trạng thái | 500 |  |
| Brief | 5,925 |  |
| Tư liệu (footage.yaml tóm tắt) | 978 |  |
| Luật tiêu đề/thumbnail | 5,009 |  |

## Đề đã duyệt
- topic: Luca Parmitano – EVA-23 am 16. Juli 2013: Wasser im Raumanzug an der ISS
- angle: Echtzeit-Notfall im Weltall: 1,5 Liter Kühlwasser im Helm bei Schwerelosigkeit, Blindflug im Schatten der Erde und die übersehene Warnung von EVA-22 (NASA MIB 2014)
- length_group: 22-26
- skin: raumzeugen
- title_approved: An der ISS ertrank ein Astronaut beinahe – in 1,5 Litern Wasser
- title_approved_by: Sếp, 2026-12-08, qua MrBeast (ngoại lệ ngoài bảng K1-K10, tiền lệ E003/E006)
- phan_vai: v5
- dieu_phoi: gemini-4-neon-medium

## Trạng thái
E007_parmitano-eva23: bước 2-tu-lieu, bộ áo raumzeugen, can_sep=False 
| Cổng | Kết quả | Vòng/trần | Điểm | Người chấm | Ghi chú |
|---|---|---|---|---|---|
| promise | CHƯA: chưa chấm | /- |  |  |  |
| facts | CHƯA: chưa chấm | /- |  |  |  |
| script-machine | CHƯA: chưa chấm | /- |  |  |  |
| script | CHƯA: chưa chấm | /3 |  |  |  |
| voice-machine | CHƯA: chưa chấm | /- |  |  |  |
| voice | CHƯA: chưa chấm | /2 |  |  |  |
| plan-lint | CHƯA: chưa chấm | /- |  |  |  |
| sheet | CHƯA: 1 cảnh chưa duyệt ở bản hiện tại | /2 |  |  |  |
| audio-master | CHƯA: chưa chấm | /- |  |  |  |
| render-check | CHƯA: chưa chấm | /- |  |  |  |
| final | CHƯA: chưa chấm | /3 |  |  |  |
| meta | CHƯA: chưa chấm | /- |  |  |  |
| package | CHƯA: chưa chấm | /- |  |  |  |
| thumbnail | CHƯA: chưa chấm | /3 |  |  |  |
| thumbnail-gpt | CHƯA: chưa ĐẠT: (chưa có thumbnail) | /- |  |  |  |
| thumbnail-vidiq | CHƯA: chưa chấm | /- |  |  |  |

tư liệu thật None (video thuần None, ảnh/tài liệu gốc None), None cảnh, thẻ None, ảnh AI {'ki': 0, 'illustration': 0}, điểm cuối None, chi phí {'tts_chars': 0, 'images': 0, 'vidiq_calls': 0, 'gpt_calls': 0, 'gemini_calls': 2}
Còn thiếu để chốt: promise, facts, script-machine, script, voice-machine, voice, plan-lint, sheet, audio-master, render-check, final, meta, package, thumbnail, thumbnail-gpt, thumbnail-vidiq
Thumbnail (v5.4, 2 phương án): chưa thumb-offer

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
| 4 | Er ist in der Schleuse – warum ist es nicht vorbei? · Đã vào chốt gió, sao chưa xong? | cuối Ch5 (kết thúc giả 1) | Ch6 (tăng áp theo quy trình thường, 13:29 → 13:35 → 13:38) |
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
| 3 | Minute 44 · Phút 44 | 5:00-8:00 | ~370 | 11:57 bắt đầu; 12:35 „CO2 Sensor Bad“ bị bỏ qua (cảm biến vốn nhạy ẩm); 12:41 báo nước (**O-Ton o02** nếu tách được đoạn hội thoại kiểm túi/vị nước); hút cạn túi; nước lạnh, vị lạ; 13:00 hỏi đồ lót làm mát LCVG; 13:02 nước tăng. Bậc 1 | „Um 13:05 Uhr fällt in Houston eine Entscheidung. Aber es ist nicht das Wort, das man erwartet.“ |
| 4 | Terminate · Kết thúc có trật tự | 8:00-10:30 | ~310 | **O-Ton o03** Kimbrough „terminate the EVA“. Giải thích Terminate khác Abort (sổ tay: so sánh đời thường). Parmitano về trước, Cassidy dọn ở Z1. 13:06 quay về; 13:08 liên lạc chập chờn. Bậc 2 | „Um 13:09 Uhr geht die Sonne unter.“ |
| 5 | Blindflug · Bay mù | 10:30-13:30 | ~380 | Bóng Trái Đất; trích blog (đọc dịch, không O-Ton vì là văn bản): nước phủ mũi, không chắc hơi thở sau là khí hay nước; ý định mở van an toàn cạnh tai trái, giữ làm phương án cuối; dây an toàn tự cuộn kéo về Quest; trí nhớ tay vịn từ bể tập. Sa bàn đường về (mục 6). Bậc 3. **Kết thúc giả 1** | „Er ist in der Schleuse. Es ist vorbei. – Es ist nicht vorbei.“ |
| 6 | Sechs Minuten · Sáu phút | 13:30-16:00 | ~300 | 13:26 đóng cửa ngoài; 13:29 tăng áp **theo quy trình thường** (có bước dừng kiểm rò); không nói, không nghe; bóp găng Cassidy, giơ ngón cái (**trả #2**); 13:35 cửa trong mở; 13:38 tháo mũ, khối nước bay ra; **O-Ton o04** Cassidy „He looks miserable, but he's OK“. Bậc 4. **Kết thúc giả 2** | „Ein glückliches Ende. Bis die Ermittler eine Woche zurückblättern.“ |
| 7 | Eine Woche vorher · Một tuần trước | 16:00-18:45 | ~330 | NASA xếp „High Visibility Close Call“, lập MIB do Chris Hansen làm chủ tịch. EVA-22: 0,5-1 lít trong mũ, chẩn đoán „túi nước rò“, không điều tra bất thường chính thức, cùng EMU 3011 cấp phép lại sau 7 ngày (**trả #1**). **Lật lớn (~16:45, ~70%)**. Bậc 5. „Normalisierung von Abweichungen“ (normalization of deviance) | „Die Spur führte zurück auf die Erde.“ (không dùng hình ảnh kích thước lỗ: 0,7 mm đang CHỜ KIỂM, F39) |
| 8 | Acht verstopfte Löcher · Tám lỗ bị bít | 18:45-21:00 | ~290 | Cụm Fan/Pump/Separator (FPS), một trục ~19.000 vòng/phút làm 3 việc; 8 lỗ trống tách nước bít bởi silica/silicat; nguồn là bộ lọc trao đổi ion ALCLR xử lý dưới mặt đất; nước tràn sang mạch thông gió, thổi vào mũ sau gáy. Sa bàn 2 (cơ chế FPS). Báo cáo ký 20.12.2013, công bố 26.02.2014, 49 khuyến nghị; MIB: „could have been prevented“. Bậc 6 | „Also baute die NASA zwei Dinge in jeden Helm, die es vorher nie gebraucht hatte.“ |
| 9 | Was bleibt · Điều còn lại | 21:00-23:30 | ~300 | HAP (đệm thấm sau gáy) + ống thở „Schnorchel“; EVA-24/25 tháng 12/2013. Góc DACH: Gerst EVA-27 07.10.2014 mặc bộ có HAP + ống thở; Maurer EVA-80 23.03.2022: nước phủ khoảng 50% kính mũ, HAP ướt, NASA dừng EVA bằng bộ đồ Mỹ 7 tháng. Parmitano 2019: chỉ huy ISS người Ý đầu tiên, 4 lần ra ngoài sửa AMS-02. Bậc 7 | – |
| Kết | – | 23:30-24:00 + màn kết | ~50 | Chậm lại, quay về hình mở (bóng tối, sợi dây). Trích ý blog „explorers, not colonisers… better not forget“ (nguyên văn chờ kiểm, facts F48) | – |

Tổng lời đọc ≈ 2.850 từ. Thiếu chất liệu thì cắt Ch9 (Kopra) trước, không kéo dài.
Mốc nhịp A.5: cú rẽ nhỏ 30-60 s; đổi sắc thái mỗi 1-2 phút (căng → kỹ thuật bình tĩnh → con người → căng); khoảng lặng 1-1,5 s sau lật lớn Ch7 và trước câu kết.

## 5. Điều mới so với các video tiếng Đức cùng đề
Các video phổ thông thường dừng ở „nước tràn mũ, may mà sống“. Raumzeugen dựng tập trên **báo cáo NASA MIB 2014** và bài ICES 2015 (NTRS 20150003027):
1. **Cảnh báo một tuần trước bị „bình thường hóa“**: sau EVA-22 (09.07.2013) có 0,5-1 lít nước trong mũ, cùng bộ đồ EMU 3011; nhóm chấp nhận lời giải thích dễ nhất (túi nước uống rò), không mở điều tra bất thường chính thức, không phân tích mẫu nước. MIB gọi đúng tên hiện tượng: *normalization of deviance* (thuật ngữ quen từ Challenger/Columbia, nói rõ cầu nối này một câu, không kể lại Challenger).
2. **Cơ chế kỹ thuật cụ thể**: cụm Fan/Pump/Separator (FPS, Item 123, S/N 006), một trục quay khoảng 19.000 vòng/phút vừa quạt khí, vừa bơm nước làm mát, vừa quay trống tách nước; **cả 8 lỗ trống tách nước bị bít** bởi silica/silicat; nguồn cặn là bộ lọc trao đổi ion ALCLR do quy trình xử lý **dưới mặt đất**. Lỗi gây nguy hiểm trên quỹ đạo đến từ Trái Đất.
3. **Quyết định tăng áp tiêu chuẩn** thay vì khẩn: trong chốt gió, khi Parmitano đã không nói và không nghe được, quy trình tăng áp vẫn chạy theo nhịp thường (có bước dừng kiểm rò), vì mặt đất không biết nước đã lên tới mũi. Kể như một sự thật của dòng thời gian, **không** gán MIB lời phê phán mà facts chưa có nguyên văn (F32).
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
| o01 | Hook ~0:25-0:32 | Parmitano báo nước sau đầu (đoạn quanh 12:41 UTC, băng F01 ~00:35-01:45 theo raw) | **Bắt buộc trong 6 phút đầu.** Nguyên văn phụ đề lấy từ băng, đối chiếu F19 |
| o02 | Ch3 ~5:40-6:00 | Cassidy/Parmitano kiểm túi nước, vị nước | Thứ 2 trong 6 phút đầu; nếu không tách sạch thì thay bằng Kimbrough hỏi trạng thái |
| o03 | Ch4 ~8:10 | Shane Kimbrough: „…terminate the EVA…“ | Nguyên văn phải nghe từ băng (F23 đang chờ kiểm) |
| o04 | Ch6 ~15:20 | Chris Cassidy: „He looks miserable, but he's OK.“ (hoặc nguyên văn nghe được) | Đỉnh cảm xúc, tắt nhạc |
| o05 (tùy) | Ch7 ~16:30 | Quản lý NASA trong họp báo 16.07.2013 (F02) | Chỉ dùng nếu có câu ngắn nói về EVA-22 / nguyên nhân chưa rõ |
Không dùng: băng không có, không lồng giọng giả người thật. Blog Parmitano là **văn bản**: đọc dịch bằng giọng Konrad, ghi „schrieb er später“ (anh viết sau đó), không giả làm tiếng gốc.

**Tư liệu cần chú ý** (dựng): ảnh ISS036-E-016552 (phản chiếu kính mũ) là **EVA-22 09.07**, chỉ đặt ở Ch2 hoặc lời không khẳng định là 16.07 (F56). Hình camera mũ / camera ngoài trạm lúc tối 13:09 là chất liệu mở tốt; GPT 6.2 sol xếp hạng cảnh mở ở `hook.yaml`.

## 7. Góc DACH (ghép vào chương, không tách chương riêng)
- **Ch2**: EAC (Europäisches Astronautenzentrum) ở Köln-Porz, trong khuôn viên DLR: nơi lớp phi hành gia ESA 2009 („Shenanigans“, có Parmitano và Alexander Gerst) huấn luyện cơ bản; bể NBF ở Köln, huấn luyện viên EVA Hervé Stevenin, trước khi sang bể NBL Houston. Columbus-Modul, nơi Parmitano làm thí nghiệm, được điều khiển từ Col-CC của DLR ở Oberpfaffenhofen gần München.
  - **Không** nói Col-CC/EUROCOM theo dõi sinh hiệu Parmitano trong sự cố: raw có hai bản mâu thuẫn, chưa có nguồn chắc (F52).
- **Ch9**: Alexander Gerst (lớp cùng khóa) đi bộ ngoài trạm lần đầu 07.10.2014 (EVA-27, 6 giờ 13, cùng Reid Wiseman), phi hành gia ESA đầu tiên ra ngoài sau EVA-23, bộ đồ đã có HAP + ống thở. Matthias Maurer (Đức, ESA) 23.03.2022, EVA-80: nước phủ khoảng 50% kính mũ, HAP ướt; NASA dừng EVA bằng bộ đồ Mỹ khoảng 7 tháng.
- Tùy chọn một câu: AMS-02 mà Parmitano sửa năm 2019 có đóng góp của RWTH Aachen và KIT (F55, dùng nếu còn chỗ).

## 8. Thẻ thông tin dự kiến (card-rules mục 7; số/tên phải có trong facts, mục „Chuỗi cho thẻ“)
- Thẻ nhân vật: „Luca Parmitano · ESA · 36 Jahre“ (Ch2, sau 2:00); „Chris Cassidy · NASA · 43 Jahre“ (CHỜ KIỂM tuổi, F05); „Shane Kimbrough · CAPCOM Houston“ (Ch4); „Chris Hansen · Leiter der Untersuchung“ (Ch7); „Alexander Gerst · ESA“ / „Matthias Maurer · ESA“ (Ch9).
- Thẻ mốc: „16. Juli 2013 · 13:09 UTC · ISS“; „9. Juli 2013 · EVA-22“; „26. Februar 2014 · NASA-Bericht“.
- Thẻ thiết bị: „Fan/Pump/Separator · 19.000 U/min“; „Trinkbeutel · 0,95 Liter“. Không ghép „EMU 3011 · 1,5 Liter“ (dễ hiểu là dung tích bộ đồ).
- Thanh dòng thời gian từ Ch1: trục giờ UTC 11:57 → 13:38 cho Ch3-Ch6; trục ngày 09.07.2013 → 2022 cho Ch7-Ch9.
- Không thẻ trong 8 s đầu trừ giây 5-8, cảnh mở sạch.

## 9. Lưu ý khác
- Không chép khuôn câu đối thủ (A.1). Không câu nói về giọng tổng hợp hay ảnh AI.
- Không gọi chuyến đi là „Spaziergang“ suông kiểu đùa; dùng „Außenbordeinsatz“.
- Tên Nga viết kiểu Đức: Fjodor Jurtschichin, Pawel Winogradow (lexicon cần thử).
- Mọi chỗ facts.md đánh **CHỜ KIỂM**: kịch bản chỉ dùng khi người chạy máy xác nhận nguồn (hoặc dùng cách nói không cần con số đó). Danh sách ở cuối facts.md.


## Tư liệu (footage.yaml tóm tắt)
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

## Luật tiêu đề/thumbnail
# Nguyên tắc tiêu đề và thumbnail cho Raumzeugen
Bản v5.7. Sếp duyệt ngày 2026-12-05 (v5.7, 2026-12-08, **Sếp duyệt**, MrBeast ghi: **thumbnail ghép layer AI** từ E006: nền / chủ thể / không khí-ánh sáng / hình mờ, layer AI qua 9router, bên trái tối + hình mờ nhoè phía sau chữ, gradient mượt, plan từ video viral vidIQ, QC tối đa 2 lượt; chủ thể ưu tiên ảnh thật NASA tách nền, không mặt người AI, không vẽ cảnh chưa từng xảy ra, máy kiểm tương phản vùng chữ; **phương án 1 vidIQ ≥ 80, phương án 2 ≥ 70 khi khác hướng rõ** (thay luật cả 2 phương án ≥ 80 từ E006); E001-E005 giữ nguyên trừ tập CTR thấp làm lại (mục 3.6); v5.6, 2026-12-08, **Sếp chốt 2026-12-07**, MrBeast ghi: mã/số kỹ thuật khó hiểu trong tiêu đề và chữ thumbnail phải kèm chữ giải thích, „Alarm 1202“ chứ không để „1202“ trơ một mình (mục 2.1 điểm 6b, 3.1 điểm 3b; máy chặn từ E006); xoay vòng xếp theo cột ngày chốt tiêu đề của sổ đóng gói; v5.5, 2026-12-07, MrBeast chốt (tổng kết E001-E005, A8): sửa thumbnail sau đăng chỉ sau ít nhất 48 giờ, tối đa 2 vòng làm lại mỗi lần sửa, ghi CTR ngày 7/28 của cả 2 phương án (mục 2.4 điểm 7); v5.4, 2026-12-06, **Sếp chốt trực tiếp**: vẫn đúng 2 phương án, nhưng **không chờ Sếp chọn**: trình đủ 2 phương án đạt cổng là **giao kho cả 2** (tên v5.3), **Sếp tự chọn khi đăng**; nháp bị loại dọn ngay khi đã trình; Sếp có ghi lựa chọn thì vẫn tôn trọng (mục 3.5, thay điểm 2-4 của v5.0); v5.3, 2026-12-06, **Sếp chốt trực tiếp**: **tên file thumbnail mang điểm vidIQ và nghĩa tiếng Việt của chữ trên ảnh** cả ở máy và trên kho, thumbnail chưa có điểm vidIQ không vào kho (mục 3.5 điểm 6, mục 5 điểm 6); v5.2, 2026-12-06, **Sếp chốt trực tiếp**, hiệu lực ngay, mọi tập: **phép thử 1 giây** (mục 3.1 điểm 0), chữ chính **tối đa 6 từ** và **được dùng từ khóa chủ đề dù tiêu đề đã có** (mục 2.3, 3.1 điểm 3), **bỏ ô nhãn thời điểm chữ Mono** trên thumbnail (mục 3.1 điểm 5); căn cứ `research/thumbnail-ctr-proposal.md`, các điểm khác của nghiên cứu vẫn chỉ là đề xuất; v5.1, 2026-12-06: thumbnail không mép cứng, lớp tối sau chữ chuyển mượt 25-35% chiều ngang, mục 3.1, Sếp nhận xét, MrBeast chốt; v5.0, 2026-12-06, **Sếp chốt trực tiếp**: mỗi tập đúng 2 phương án thumbnail, phương án 1 là bản MrBeast khuyên, phương án 2 khác hướng rõ, cả 2 qua đủ bước đối chiếu nguyên tắc kênh; **Sếp chọn** trên item của tập, phần thumbnail chưa giao kho tới khi Sếp chọn, bản không được chọn dọn theo luật cứng 13 (mục 3.5); thumbnail không còn do MrBeast quyết; v4.9, 2026-12-06: thứ tự nền thumbnail ảnh thật → asset 9router/minh họa tách nền → ảnh AI khác, cấm mặt người thật do AI vẽ hoặc sửa, ảnh `vidiq_refine_thumbnail` tính là ảnh AI, thiếu credit vidIQ được vào kho với cờ "chưa chấm vidIQ" và chấm bù trước khi đăng, dọn nháp thumbnail bằng `prune.py`; MrBeast quyết thay Sếp; quy trình ở skill `tao-thumbnail`; v4.8, 2026-12-06: mục 1 điểm 6 cho dùng lại cụm mở đầu phổ thông của tiếng Đức, phần ngoặt, con số, chi tiết phải là của mình, ví dụ E003, MrBeast duyệt; v4.7, 2026-12-06: thumbnail không có logo kênh, logo R chỉ ở trong video góc phải trên theo hiến pháp 4.10, MrBeast duyệt thay Sếp; v4.6 bỏ nhãn "Symbolbild" ở góc thumbnail từ E002, MrBeast chốt thay Sếp; v4.3 thêm khuôn K10; v4.4 bỏ chữ "KI-Illustration" trên thumbnail và bỏ ảnh DLR khỏi danh sách nguồn vì DLR dùng CC BY-NC-ND; v4.5 đếm xoay vòng theo từng kênh, màu và font thumbnail theo bộ áo, hết credit vidIQ thì nhắn Sếp nâng gói).

**Đếm theo kênh** (v4.5, Sếp duyệt 2026-12-05): mọi luật xoay vòng ("2 tập trước", "tập ngay trước", "2 tập liền nhau", "mỗi 5 tập") và mọi mốc "10 tập đầu", "30 tập đầu" tính **riêng cho từng kênh (bộ áo, `docs/bo-ao.md`)**, theo **thứ tự chốt tiêu đề** (giai đoạn 1 của `dong-goi`; sổ `research/so-dong-goi.md` ghi ngay lúc đó). Riêng mốc "10 tập đầu" của việc sửa sau đăng (mục 2.3) tính theo **thứ tự đăng** của kênh đó. Đổi file này phải hỏi MrBeast (quyết thay Sếp từ 2026-12-05). **Tiêu đề từng video chờ Sếp duyệt qua MrBeast** trước khi chốt; **thumbnail Sếp chọn** 1 trong 2 phương án lúc đăng (v5.4, mục 3.5: kho có cả 2, không chờ). Lịch sử QC ở `research/packaging-2026-12-04/qc-log.md`.

Dữ liệu:
- Đợt 1 ở `research/packaging-2026-12-04/dataset.md`: 45 video tiếng Đức cùng ngách trên 100k view, 1 video 82k để đối chứng, 30 thumbnail đã đếm.
- Đợt 2 ở `dataset-2.md`: so sánh video thắng và thua trong cùng kênh ở 6 kênh, 6 lần đổi tiêu đề hoặc thumbnail làm view tăng gấp đôi, kiểm độ tin của điểm vidIQ.
- Thử làm và chấm ở `thumb-test.md`.

## 0. Thứ tự quyết định: chọn góc trước, đóng gói sau
Trong cùng một kênh, cùng phong cách thumbnail và giọng tiêu đề, view vẫn chênh hàng trăm lần giữa các đề. Ví dụ ở Akte Ernstfall: video Schweinfurt 335k, video diễn tập 397 view. Gói đẹp không cứu được một góc yếu. (Đây là tương quan từ mẫu nhỏ ở 6 kênh, xem `dataset-2.md` mục A.)

**Bộ lọc cho 30 tập đầu.** Đề phải đạt ít nhất 1 trong 3 điều kiện sau:
1. **Tên neo đủ lớn**: sứ mệnh, tàu hoặc người mà khán giả Đức đã biết (Apollo, Challenger, Gagarin, Sojus, ISS, Mondlandung tức cuộc đổ bộ Mặt Trăng). Voyager cũng là tên lớn, nhưng nằm trong danh sách đề Sternenakte đã làm nên không dùng.
2. **Móc DACH gắn với một biến cố cụ thể**: địa danh, công ty, người Đức, Áo, Thụy Sĩ nằm ngay trong xung đột của câu chuyện. Chỉ có chữ "Deutschland" thì không tính.
   - Video có địa danh Đức thắng lớn nhất ở Akte Ernstfall: Schweinfurt 335k, Hessen 86k.
   - NOTLANDUNG: các video về Lufthansa, Hapag-Lloyd, XL Airways Germany đều đạt 2,3-3,8x.
   - Kosmos Archiv: video lớn nhất "…und warum Deutschland mitflog" (và vì sao nước Đức cũng bay theo) đạt 72k, 241x. Nhưng tiêu đề này có cả "Apollo", nên không quy công riêng cho móc Đức được.
3. **Thiên thể quen thuộc cộng tư liệu hiếm hoặc câu móc mạnh.**
   - Thiên thể quen thuộc: Mond, Mars, Venus, Jupiter, Saturn, Pluto (Mặt Trăng, Sao Hỏa, Sao Kim, Sao Mộc, Sao Thổ, Sao Diêm Vương).
   - Ví dụ: Venera 13 đạt 152k ở Tiefe & Ferne; Pluto 173k ở Mission Unendlichkeit; Mission Lucy (Sao Mộc) 437k ở arte.

Phản ví dụ, để thấy giới hạn của bộ lọc:

| Video | View | Vì sao |
|---|---|---|
| Was von Amerika in Deutschland bleibt (những gì của Mỹ còn lại ở Đức) | 798 | Có chữ Đức nhưng không có biến cố |
| Die Nedelin-Katastrophe (thảm họa Nedelin) | 757 | Tên Liên Xô ít người biết |
| Tereschkowa verbarg dies… (Tereshkova đã giấu điều này…) | 282 | Tên lớn nhưng tiêu đề giật và mơ hồ |

**Thử bộ lọc trên 100 đề của `docs/topic-backlog.md`** (ngày 2026-12-04):
- Khoảng 8 đề không đạt điều kiện nào: Voskhod 2 (#10), Nedelin (#24), Intelsat 708 (#25), Genesis (#29), Pioneer (#37), Gaia (#49), Koroljow nếu kể riêng (#60), Buran (#86).
- Khoảng 8 đề khác bị chặn vì trùng đề Sternenakte đã làm: Voyager (#33-36, #96), Opportunity (#42), nhện (#67), SpaceX.
- Hơn 80 đề còn lại đi qua bộ lọc.

Nếu đề không đạt điều kiện nào thì đổi góc. Ví dụ kể Nedelin qua chuyện của Gagarin, kể con tàu ít tên qua phần đóng góp của Đức. Nếu không đổi được thì để đề đó cho sau tập 30, khi kênh đã có người theo dõi.

## 1. Rút ra từ dữ liệu
1. **Tên riêng là điểm neo, không phải thể loại.**
   - Đếm trên 44 tiêu đề: bỏ #8 vì trùng, bỏ #18 vì dưới 100k.
   - 34/44 có tên sứ mệnh, tàu hoặc người (Apollo, Voyager, Challenger…). 24/44 đặt tên đó trong 40 ký tự đầu.
   - Nếu tính cả NASA, Mond, Mars: 39/44 có, 31/44 nằm trong 40 ký tự đầu.
   - Độ dài trung vị khoảng 60 ký tự khi bỏ hậu tố tên kênh hoặc tên loạt phim sau dấu "|", và khoảng 66 nếu tính nguyên văn. Ngắn nhất 22, dài nhất 96.
   - Cụm "raumfahrt doku" chỉ có khoảng 6,9k lượt tìm/tháng ở Đức. Tên cụ thể được tìm nhiều hơn: "apollo 11" 12k, "apollo 13" 9,8k.
   - Số tổng "apollo" (176k) và "mars" (245k) bị nhiễu, vì Apollo còn là tên chuỗi kính mắt và Mars là tên kẹo, nên không dùng làm bằng chứng.
2. **Bốn kiểu chuyện thắng lặp lại:**
   - **Suýt hỏng** (fast gescheitert, beinahe, Rettung): Apollo 13 749k, Terra X 434k, NZZ 224k.
   - **Cái cuối cùng** (letzte Bilder, letzte Mondlandung): Apollo 17 231k, Venera 152k, Opportunity 112k.
   - **Đếm ngược tới thảm họa** (Sekunden vor dem Unglück): Challenger 506k, Columbia 466k.
   - **Gỡ huyền thoại** (Fake?, Mythos): Mondlandung 1,53M, Lesch 978k, Quarks 160k.

   Hai kiểu nhỏ hơn:
   - Con người sau sự kiện: Armstrong "Sie kamen niemals zurück" (họ chưa bao giờ trở về) 715k.
   - Nhập vai theo thời gian thực: "Du landest auf dem Mars: Sieben Minuten…" (bạn đáp xuống Sao Hỏa: bảy phút…) 129k, breakout 2,1x.
3. **Kênh nhỏ thắng nhờ một lời hứa rõ.**
   - Tiefe & Ferne (1,5k sub) có 2 video vượt 100k (2-3x). Cả hai đều nhấn vào tư liệu thật: tiêu đề ghi "echte Aufnahmen" (cảnh quay thật), thumbnail có huy hiệu "ECHTES FOTO" hoặc "ECHTE AUFNAHME".
   - Sternenakte (1k sub) đạt 678k nhờ một chi tiết lạ có thật.

   Đây là tương quan, chưa chứng minh nhân quả. Raumzeugen dùng từ 75% tư liệu thật trở lên, nên lời hứa này là lợi thế có sẵn.
4. **Giật tít có view nhưng không giữ được kênh.**
   - "NASA bestätigt…" (NASA xác nhận) đạt 121k và 203k ở hai kênh rất nhỏ (488 và 2,5k sub). Kênh Beweis có nhãn AI.
   - "…ist IRRE!" (thật điên rồ) đạt 277k ở Kosmos Aktuell (15k sub).
   - Cả 3 kênh đều nhỏ, view không đi kèm sub.
   - Kosmos Archiv: video Apollo tít vừa phải đạt 72k. Các bản "…verrät ENDLICH, was er WIRKLICH gesehen hat" (cuối cùng tiết lộ điều ông THẬT SỰ thấy) có vòng tròn đỏ và câu trích bịa chỉ đạt 2-23k.
   - Giả thuyết (chưa đo trong bộ này): khán giả lớn tuổi, theo bình luận Sternenakte "tôi đã xem lần phóng 1977", quen thẩm mỹ của truyền hình công.
5. **Thumbnail (đếm 30 cái, dataset mục F):**
   - 26/30 có tối đa 4 chữ. 4 cái chữ dài đều là kiểu "câu ngắn trên ảnh thật" (Tiefe & Ferne ×3, arte).
   - 19/30 chỉ có một chủ thể. 11 cái có 2 chủ thể trở lên thường là ghép mặt người với ảnh.
   - Ba nhóm phong cách:
     - **Vật thể dựng hình + 1-2 chữ cực to** (Sternenakte, vince, Mars Chroniken).
     - **Ảnh lưu trữ thật + chữ trắng ở mép dưới** (tagesschau, arte, SWR, NZZ, Tiefe & Ferne).
     - **Mặt người dẫn + mũi tên** (Niklas, Lesch). Raumzeugen không có người dẫn nên loại nhóm này.
6. **Chép công thức câu chữ của tiêu đề thắng ở kênh khác thì không thắng, ít nhất ở các kênh nhỏ trong mẫu** (đợt 2; có thể một phần do kênh còn yếu): "Die NASA schickte Bienen/Spinnen…" (NASA gửi ong/nhện…) của Mission Unendlichkeit được 672 và 1.027 view. "…2.000 Quallen…" (2.000 con sứa) của Kosmos Archiv được 632.
   - "Khuôn" ở đây nghĩa là công thức câu chữ. Cấu trúc chung (ví dụ "câu trích | tên") thì được dùng, nếu câu chữ là của mình.
   - **Cụm mở đầu phổ thông** (v4.8, 2026-12-06, MrBeast duyệt): được dùng lại cụm mở đầu phổ thông của tiếng Đức, không đặc trưng riêng của một kênh nào, ví dụ "Das wichtigste Teleskop der Welt …" (kính thiên văn quan trọng nhất thế giới…), "Das mächtigste …" (… mạnh nhất). Điều kiện:
     - Phần ngoặt, con số và chi tiết phải là của mình, lấy từ nghiên cứu của tập (`facts.md`).
     - Không chép nguyên cả tiêu đề hay vế ngoặt của video mẫu.
     - Khuôn câu đặc trưng của một kênh (ví dụ của Sternenakte, `docs/craft-playbook.md` A.1) và công thức đã cấm ở mục 2.1 vẫn không được dùng.
     - Ví dụ hợp lệ (E003): mẫu „Das wichtigste Teleskop der Welt lief genau zwei Wochen“ (Mars Chroniken) → tiêu đề „Das wichtigste Teleskop der Welt war blind – wegen 2 Mikrometern“ (kính thiên văn quan trọng nhất thế giới bị mù, chỉ vì 2 micromet). Dùng lại cụm mở đầu; vế ngoặt "war blind – wegen 2 Mikrometern" và con số lỗi gương khoảng 2,2 µm là của tập; không lấy "lief genau zwei Wochen". Quy trình ở skill `dat-tieu-de`.
7. **Lặp lại chính khuôn hoặc đề của mình thì view giảm dần**:
   - Apophis: 227k → 104k → 38k.
   - Pluto: 173k → 10k → 6k.
   - Unmögliches Universum: một khuôn đạt 282k, năm biến thể sau chỉ được 1-20k.
8. **Có dấu hiệu câu nói thật trên thumbnail là móc mạnh trong ngách kể thảm họa hàng không** (2 video của NOTLANDUNG, mẫu nhỏ):
   - „Gute Nacht… Wir sterben“ (chúc ngủ ngon… chúng ta chết đây): 244k, 26x.
   - „Das Bauchgefühl sagte: Kehr um…“ (linh cảm bảo: quay lại đi): 187k, 28x.
   - Raumzeugen chỉ học cơ chế này cho tình huống sống sót hoặc suýt hỏng. Câu "Gute Nacht… Wir sterben" là lời của người tử nạn, thuộc loại kênh mình cấm (K9).
9. **Kiểu sửa tiêu đề sau khi đăng mà view/giờ tăng gấp đôi trở lên** (tương quan sau khi đổi, chưa chứng minh nhân quả; nguồn chỉ liệt kê các lần đổi thắng, không biết bao nhiêu lần đổi làm view giảm): đưa tên lên đầu và rút ngắn; bỏ câu hỏi chung chung "was geschah wirklich?" (chuyện gì thật sự đã xảy ra), thay bằng một chi tiết cụ thể; thêm một mốc thời gian cụ thể; treo tình huống thay vì nói luôn cái kết. Xem mục 2.4.

## 2. Tiêu đề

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
   - Thời sự: "jetzt" (bây giờ), "neu" (mớ
… (cắt, còn 36449 ký tự)
