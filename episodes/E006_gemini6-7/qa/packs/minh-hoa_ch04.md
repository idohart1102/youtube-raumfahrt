# Gói phiên Opus: minh-hoa ch04 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **13,375 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đoạn minh họa ch04 + dữ kiện | 2,297 |  |
| Ảnh/asset đã khai (images.yaml) | 411 |  |
| Luật sa bàn (sổ tay B.5) | 9,318 |  |
| Kịch bản ch04 + mốc giọng | 1,349 |  |

## Đoạn minh họa ch04 + dữ kiện
| ch04_2 | Ab sieben Uhr abends nehmen Ingenieure der Triebwerksfirma Aerojet das… | c: cụm động cơ LR87 tách từng món dưới đèn đêm | minh họa | Asset 9router có bản vẽ/ảnh động cơ Titan II tham chiếu, qua soi „đúng chi tiết“; Remotion tách lớp chậm. F35. illus_reason: không có ảnh Aerojet tháo máy đêm 12/12 |
| ch04_3 | Am nächsten Morgen, gegen neun Uhr, kommt ein Ingenieur hereingerannt.… | c: nắp chống bụi bằng nhựa hiện dưới đèn bàn làm việc, máy đẩy chậm | minh họa | F35, F36. Cách c: asset 9router có ảnh tham chiếu nắp chống bụi đúng loại, không mặt người; Remotion đẩy chậm và chiếu sáng dần. illus_reason: không có ảnh nắp nhựa và kỹ sư Aerojet sáng 13/12 (F01 8:18-8:22 lượt 1 SAI). Khối liền ch04_2 + ch04_3 ≈ 15 s; ch04_4 mở bằng 2-3 s F02 33:39-33:44 (cụm động cơ thật) để khối minh họa liền dưới 30 s |
| ch04_4 | Sie steckt im Gasgenerator des Triebwerks. Dieses Bauteil treibt die P… | c: sa bàn chiều sâu máy sinh khí, nắp nhựa ở cổng chất oxy hóa, dòng chảy bị chặn | minh họa | F36, F38. Hình cắt máy sinh khí (asset 9router có bản vẽ tham chiếu), Remotion chạy dòng chảy và ví „ngón tay trên vòi nước“ bằng mũi tên, không vẽ tay người. Chèn 2-3 s F02 33:39-33:44 (cụm động cơ thật) giữa đoạn để khối minh họa liền dưới 30 s |
| ch04_5 | Wie kommt eine Plastikkappe in eine Rakete? Die Spur führt nach Baltim… | a: bản đồ Baltimore (nhà máy Martin) → Cape Kennedy, mốc „Monate zuvor“ | minh họa | F37. Cách a (Remotion) bản đồ + c (van một chiều, nắp nhựa 9router có tham chiếu). illus_reason: không có ảnh nhà máy Martin Baltimore hợp pháp trong kho. Dựng xen F01 11:02-11:12 (tầng Titan II do Martin làm) ≤ 4 s để cắt khối. Lượt 2: F01 11:02-11:12 đã dùng ở ch02_5, đổi chỗ xen thành F02 33:26-33:32 (Titan II trong giàn, ≤ 4 s) ở câu đầu „Wie kommt eine Plastikkappe in eine Rakete?“ |
| ch04_6 | Das Ventil sitzt oben auf dem Triebwerk, direkt unter dem Treibstoffta… | c: van trên đỉnh động cơ dưới thùng nhiên liệu, gương soi | minh họa | F37. Asset 9router có tham chiếu bản vẽ Titan II; gương và tay đèn pin, không mặt người |
| ch04_7 | Zwei Fehler also, die nichts miteinander zu tun haben. Ein lockerer St… | a: ghép đôi hai asset sa bàn đã dựng (phích cắm đuôi ch00_2, nắp nhựa ch04_4), nhãn „Rampe 19“ / „Baltimore“ | minh họa | F37, F38. Cách a (Remotion) dùng lại asset của tập, không asset mới. illus_reason: không có ảnh chính chiếc nắp hay xưởng Martin ở Baltimore (I01, F02 33:39-33:44 lượt 1 SAI). Khối ch04_6 + ch04_7 ≈ 15 s; ch04_5 có xen F01 ≤ 4 s, ch04_8 là ảnh thật. Mở bằng 2-3 s I01 cận đuôi tên lửa (ảnh thật, câu „lockerer Stecker am Heck“) để khối minh họa ch04_5 → ch04_7 dưới 30 s |
| ch04_9 | Wenn ihr also lest, ein Stecker habe den beiden das Leben gerettet: Ga… | a: dòng thời gian so sánh: phích cắm tắt máy ~1,2 s / nắp nhựa tắt máy ~1 s sau / mốc rời bệ | minh họa | F39, F20. Gỡ huyền thoại: hai vạch thời gian song song, chữ ≤ 8 từ. Xen I01 ở câu „Konferenz 1966“ để khối minh họa liền < 30 s |

Dữ kiện dẫn:
| F01 | Tên: sứ mệnh ban đầu là Gemini VI; sau khi mất Agena đổi thành Gemini VI-A (Gemini 6A). Radio vẫn gọi „Gemini VI“ (bản gỡ băng: „Gemini VII, this is Gemini VI“) | [MR-6A] tr. 1-1; [SP4203] ch. 12; [GT06] tr. 116; [WP-6A] | Lời Đức: „Gemini 6“ trong 30 s đầu; „6A“ chỉ khi giải thích đổi tên |
| F02 | Mục tiêu ban đầu của Gemini VI: hội ngộ và ghép nối với tầng mục tiêu Agena (GATV 5002) | [SP4203] tr. 266-267; [SP4002] 25/10/1965; [WP-6A] | |
| F20 | Hệ thống tự động tắt động cơ ngay sau đó: [SP4002] „Master Operations Control Set“ tắt tên lửa „khoảng một giây sau đánh lửa“; [SP4203]: hệ thống phát hiện hỏng hóc (malfunction detection system) nhận ra sai và dừng động cơ | [SP4002] 12/12; [NASA-6] („one second after engine ignition“); [SP4203] tr. 283; [NASA-DUAL] và [WP-6A] („1.5 seconds“) | **Nguồn lệch về số giây** (khoảng 1 s / 1,2 s / 1,5 s; không rõ đo lệnh tắt hay lúc lực đẩy mất hẳn). Lời: „nach rund einer Sekunde“ hoặc „Sekundenbruchteile später verstummen die Triebwerke“. Không dùng „1,5“, không viết „nach 1,2 Sekunden schalten die Triebwerke ab“ |
| F35 | Từ 7 giờ tối 12/12, kỹ sư Aerojet ở Cape tháo động cơ từng món suốt đêm, không thấy gì | [SP4203] tr. 284; [WP-6A] | |
| F36 | Khoảng 9 giờ sáng 13/12, khi Charles Mathews ghé, một kỹ sư chạy vào báo đã tìm ra: một **nắp chắn bụi bằng nhựa** bỏ quên ở cổng nạp chất oxy hóa của máy sinh khí (gas generator) thuộc cụm động cơ bị sụt lực đẩy | [SP4203] tr. 284-285 (mốc 9 giờ, Mathews); [SP4002] 12/12 („protective dust cap… in the gas generator oxidizer injector inlet port“); [WP-6A] (động cơ số 2) | Vị trí nắp theo [SP4002]/[SP4203]; Stafford 1997 nhớ là "đường nhiên liệu" → không theo. Không nói "rạng sáng" (nguồn: 9 giờ sáng). Không nói giá "2 xu" (không nguồn) |
| F37 | Nhiều tháng trước, ở nhà máy Martin tại **Baltimore**, máy sinh khí được tháo ra làm sạch; khi tháo van một chiều ở cổng oxy hóa, thợ đậy nắp nhựa để chắn bụi, rồi quên khi lắp lại. Van nằm trên đỉnh động cơ, ngay dưới thùng nhiên liệu, không nhìn thấy được; mọi việc phải làm bằng gương soi và bằng tay | [SP4203] tr. 285; [NASA-S76] (Titan II lắp ráp ở Baltimore) | Chi tiết gương soi chỉ ở SP-4203. Chi tiết hình mạnh cho minh họa |
| F38 | Một cụm động cơ tầng 1 tăng lực đẩy bình thường; cụm kia (động cơ số 2, nơi có nắp nhựa) bị sụt lực đẩy và không lên được mức bay | [SP4002] 12/12; [SP4203] tr. 284; [OH-STAF] tr. 12-7; [WP-6A] (dẫn báo cáo Martin) | **Hạ câu chữ**: „gần 100% lực đẩy“ là diễn giải của Wikipedia, không có số đo trong nguồn đọc được → không nói phần trăm. Lời: „Ein Triebwerk baut normal Schub auf, das andere nicht“ |
| F39 | Nắp nhựa sẽ khiến hệ thống tắt máy chậm hơn chừng 1 giây so với lần tắt thực tế do phích cắm ([SP4002]: „would have caused shutdown about 1 second later“), tức khoảng giây 2,2 ([WP-6A] dẫn báo cáo Martin: T+2,2 s). Theo [WP-6A], tên lửa chỉ được nhả bệ ở T+3,2 s → kể cả không có phích cắm, tên lửa vẫn chưa rời bệ. Hội nghị NASA 1966: khả năng tắt tự động „đã ngăn cất cánh“ ở Gemini VI-A | [SP4002] 12/12; [SP121] („the automatic-shutdown capability was used successfully to prevent lift-off“); [WP-6A] (2,2 s; 3,2 s) | Mốc nhả bệ **3,2 s chỉ có ở Wikipedia** (báo cáo Martin gốc chỉ có bản sao Scribd, không mở được) → lời không đọc „3,2 Sekunden“ như số chắc; dùng „noch bevor die Rakete freigegeben worden wäre – so die spätere Auswertung“. raw.md 3,3-3,4 s: không dùng. **Không nói** nắp nhựa sẽ làm tên lửa rơi sập (trái nguồn) |

## Ảnh/asset đã khai (images.yaml)
# Ảnh AI của tập (chỉ khi không có tư liệu thật; nằm trong phần tối đa khoảng 25% không phải tư liệu thật; ưu tiên minh họa 4 cách trước ảnh AI trông như thật).
# kind: photoreal (trông như ảnh thật; từ E002 không nhãn trên hình, ghi ở mô tả và bật ô nhãn YouTube) | illustration (minh họa) | sabaan (vật thể đất sét, nền trong suốt)
# refs: ảnh thật hoặc tài liệu để bám (bắt buộc với photoreal, Sếp chốt 2026-12-04); facts: dòng trong facts.md làm căn cứ.
# Luật dựng sa bàn (Sếp chốt 2026-12-06, sổ tay B.5): nền/background sa bàn luôn do 9router tạo (trời sao, địa hình, bề mặt,
# Trái Đất, ánh sáng). Chủ thể: ảnh thật cắt nền > mô hình 3D NASA (khai ở footage.yaml) > 9router (Sếp chốt 2026-12-07: kể cả tàu/thiết bị
# thật có tên khi không có ảnh thật/3D dùng được; BẮT BUỘC refs ảnh/bản vẽ gốc trong prompt + soi "đúng chi tiết" ĐẠT, sai thì làm lại). Mọi PNG nền trong qua check_cutout.py.
# year: năm của cảnh. Không dựng gương mặt nhận diện được của người thật; không dùng cho khoảnh khắc có người chết.
# ai01:
#   kind: photoreal
#   prompt: "..."
#   refs: [media/ref/as13-62-8929.jpg]
#   facts: [F12]
#   year: 1970
#   size: 1536x1024


## Luật sa bàn (sổ tay B.5)
## B. Hình và âm thanh
Mặc định là **phong cách B**, Sếp duyệt ngày 2026-12-04 sau bản test Apollo 13. Gemini so 3 bản cạnh nhau: B 8,5, bản chỉ có tư liệu và nhạc 7,0, bản không nhạc 5,5. Chi tiết ở `research/apollo13-test/ket-qua.md`; bộ mẫu dựng dùng chung ở `core/remotion/` (bộ áo theo kênh: `docs/bo-ao.md`). Phong cách B gồm:
- Tư liệu gốc là nền.
- Sa bàn giải thích chỗ cơ chế khó (B.3).
- Tiếng gốc làm điểm ngắt nhịp.
- Nhạc tự hạ khi có giọng và tắt đúng lúc.
- SFX gắn với cảnh.

### B.1 Hình
- Tư liệu thật từ khoảng 75% thời lượng, cả tập và 6 phút đầu; mỗi đoạn 6 phút sau từ khoảng 70% (hiến pháp 5.0, từ E003; E001-E002 luật 80% cũ). Từ 2026-12-06 (Sếp chốt, mọi tập đang làm): tư liệu thật = video tư liệu **cộng** ảnh chụp thật và trang tài liệu thật đúng vật, đúng năm/đúng sự kiện (ảnh gốc, bản ghi, tài liệu gốc) **có chuyển động camera**; **không cộng**: sa bàn (kể cả dựng từ ảnh thật cắt nền), đồ họa, minh họa, ảnh 9router/AI, thẻ chữ, ảnh đứng yên (`motion: "none"`), ảnh/tài liệu đứng thay; máy xét ở `rz.archive_still_problem`, `edl.json` `archival: false` để loại ảnh gốc không chắc (ảnh vẽ khái niệm). Video thuần vẫn được in riêng; đầu tập vẫn ưu tiên phim. Phần còn lại là minh họa (B.3). Một nguồn cắt thành nhiều cảnh, mỗi đoạn dùng một lần.
- **Logo góc (bug)** (Sếp chốt 2026-12-06, hiến pháp Điều 7; phương án gốc `research/brand/logo-r/on-video.md`):
  - Mọi tập từ E002: logo R **3 màu** `raumzeugen-r-bug-color-256.png` (bóng mềm xanh đêm), góc phải trên, cạnh ảnh 88 px ở 1080p, lề phải 52 px, lề trên 44 px, đậm 0,80 (Sếp đổi từ 0,85 ngày 2026-12-06), đứng yên, không mờ vào/ra. Không bay, không xoay, không ident.
  - Cảnh có vùng quanh logo sáng (độ sáng trung bình từ 130/255, máy đo trên tư liệu) thì logo tự thêm quầng tối xanh đêm để đủ tương phản (GPT soi E002: logo trơn thiếu tương phản trên trời sáng). Không đổi cỡ, màu, độ đậm.
  - **Hiện liên tục từ khung đầu tới khung cuối** (Sếp sửa 2026-12-06): cả hook, tên chương, lời trích, sa bàn, màn nguồn, end screen. Không ẩn ở đâu, không mờ vào/ra. Phần tử đồ họa nào (thẻ, tên chương, màn nguồn, nhãn sa bàn) đụng góc phải trên thì dời phần tử đó, không dời hay ẩn logo. Tư liệu có chữ thật nằm dưới logo: chọn cảnh/khung khác. (Luật cũ chỉ áp cho E002 bản trong kho.)
  - Máy làm sẵn, **bật mặc định**: thông số ở bộ áo (`core/remotion/src/skins.ts`, ô `logo`), cảnh cần quầng tối ở `core/scripts/logo.py` (timeline.py ghi vào `episode.json`), bộ vẽ `components/LogoBug.tsx`. Tắt một tập: `status.yaml` `logo: false`; tắt cả hệ: `config.yaml` `brand.logo: false`. E001 tắt cố định (cờ legacy).
  - Thumbnail không có logo (`title-thumbnail-rules.md` 3.3). Watermark kênh của YouTube Studio (góc phải dưới) do Sếp bật khi đăng, file `raumzeugen-r-watermark-150.png`.
  - Kiểm: GPT 6.2 sol soi ảnh ghép khung có logo (cảnh sáng, cảnh tối, cảnh có chữ góc phải, giây đầu, thẻ chương, màn nguồn, end screen): logo rõ, có mặt ở mọi khung, không đè chữ.
- **Ảnh AI khi không tìm được tư liệu** (Sếp chốt 2026-12-04):
  - **Không nhãn báo AI trên hình** (Sếp chốt 2026-12-05, từ E002; E001 giữ nguyên): bỏ nhãn "KI-Illustration" (E001 dùng góc trên phải, mờ 70%). Phân loại `photoreal` / `illustration` trong `images.yaml` vẫn giữ để soi hình và để quyết ô nhãn YouTube.
  - Thumbnail không ghi nhãn (`title-thumbnail-rules.md`). Mọi trường hợp đều ghi việc dùng ảnh AI trong mô tả video (C.1); ảnh AI trông như thật về người hoặc sự kiện có thật thì bật ô nhãn nội dung tổng hợp của YouTube (C.2).
  - Sa bàn bằng vật thể AI (B.3) là trường hợp được phép theo hiến pháp Điều 3 mục 3, vì đó là phần minh họa cơ chế, không có tư liệu thay thế.
  - **Bám tham chiếu thật** (Sếp chốt 2026-12-05, hiến pháp Điều 3 mục 3):
    - Mỗi ảnh AI khai trong `images.yaml` kèm ảnh tham chiếu thật (`refs`) và dòng dữ kiện (`facts`). Ảnh trông như thật bắt buộc có tham chiếu.
    - Ảnh tham chiếu là vật hoặc nơi liên quan. Nếu đã có ảnh thật của đúng cảnh thì dùng ảnh thật, vì ảnh AI sẽ chỉ chép lại nó.
  - Mặc định:
    - Khi đủ ý thì dùng phong cách minh họa (ví dụ vật thể đất sét trắng trên sa bàn). Cần cảnh cụ thể trông như thật thì dùng ảnh trông như thật, kèm nhãn.
    - Không dựng gương mặt người thật nhận diện được. Nếu cần người thì dùng dáng, bóng, góc sau lưng.
    - Thiết bị và trang phục đúng thời đại.
    - Không dùng cho khoảnh khắc có người chết.
  - **[S]** Lý do: lời chê nặng nhất với đối thủ là ảnh AI sai, ví dụ phi hành gia mất mũ trên Mặt Trăng, von Braun sai mặt.
  - **GPT 6.2 sol** soát từng ảnh AI và toàn bộ ảnh ghép (sai thời đại so với câu lời, nhãn, ảnh có trông như thật không), theo bộ máy bản 4.
  - Có sơ đồ hoặc ảnh gốc của NASA cho cùng ý (ví dụ sơ đồ huấn luyện, hình trong Mission Report) thì ưu tiên dùng hình gốc.
- Không dùng AI để làm nét, tô màu hay "phục chế" tư liệu gốc. Lý do: giữ đúng lời hứa "Originalaufnahmen", và tránh diện nội dung bị chỉnh sửa.
- Đồ họa dữ liệu (quỹ đạo, dòng thời gian, so sánh) chỉ ở chỗ lời khó hình dung. Cơ chế kỹ thuật thì dùng sa bàn (B.3).
- **Thẻ** theo `card-rules.md`.
  - Ánh xạ 5 hồi của card-rules (mở đầu, chuẩn bị, cao trào, cú lật, kết) sang các mốc ở A.4: mở giữa cảnh và đảo khung → con người và bối cảnh → đơn vị 1 và 2 → lật lớn → hệ quả, ý nghĩa và kết.
  - Ngân sách theo nhóm độ dài ở `card-rules.md` (15-20 phút khoảng 13 thẻ; từ 20 phút khoảng 18 thẻ), mỗi chương tối đa 2 thẻ, cách nhau ít nhất 30 giây.
  - Không đặt thẻ khi đang chạy phụ đề tiếng gốc.
- **Phụ đề tiếng gốc**: chữ trắng, nền đen mờ, giữa phía dưới. Lần đầu xuất hiện ghi tên người nói và năm.
  - Kiểu phụ đề TV Đức (rà "khuôn mẫu" 2026-12-06, Fable 5.2 SỬA; bộ dựng tự làm): không ngoặc kép bao ngoài; mỗi khối tối đa 2 dòng, ≤ 84 ký tự, câu dài tự chia theo câu/dấu phẩy; tên người nói + ngày ("Tên · ngày", ≤ 36 ký tự, không tên phim) chỉ ở **khối phụ đề đầu tiên** của lời trích, và chỉ ở lời trích **quan trọng**: (1) lần đầu người đó nói; (2) lời trích then chốt của tập (đỉnh, cú lật) do Opus đánh dấu `edl.json` → `otons: {"<id>": {"speaker": true}}`, tối đa 3 mỗi tập; (3) người đó nói lại sau khi đã có người khác nói (tiếng gốc khác xen giữa) hoặc cách lần trước trên ~60 giây. Người đọc lời phim vô danh không ghi tên. Máy tự quyết (`timeline.who_plan`), `plan_lint` kiểm trần và id (Sếp chốt 2026-12-06, hiệu lực ngay); `oton.yaml` `who` của người đọc vô danh để trống.
  - **Từ E003** (Sếp chốt 2026-12-06; `card-rules.md` mục 6.6): người nói không rõ tên (thuyết minh phim, phóng viên…) ghi `Vai trò, nguồn · năm` trong `oton.yaml` `who`, ví dụ „Sprecher, US-Militärfilm · 1962“; hiện ở khối đầu lần đầu nói, không lặp trừ khi người khác xen giữa hoặc cách > 60 s. Dòng tên/vai trò IBM Plex Mono 34 px chữ trắng (E002: 24 px xanh băng, khó đọc trên điện thoại).
  - Khối tiếng gốc của người có tên mở bằng **hình người đó** trong 3 giây đầu (cảnh khai `speaker_shot: true`; khác `otons.<id>.speaker` là cờ lời trích then chốt); không có hình thì khai `speaker_absent: "<lý do>"` trong `oton.yaml` (từ E003, `plan_lint`).
- **Tư liệu chạy thẳng** (rà "khuôn mẫu" 2026-12-06, Fable 5.2 SỬA, bộ dựng từ core mới): clip đứng yên ở 1,03 (đủ cắt mép), không zoom chậm mặc định; đẩy chậm 1,03 → 1,06 chỉ khi cảnh khai `push: true`, cảnh từ 6 s, tối đa 1/5 số clip. Viền tối nhẹ (0,25). Hình hiện đại (nguồn từ 1990) và mô phỏng (`simulation: true`): không lọc màu, không viền tối, không hạt phim. Viền đen phim cũ dò ở từng cảnh, cắt thêm 1% mép (`prep_assets`).
- **Tài liệu gốc** (`doc`): phải đẩy vào dòng được kể (`focus.scale` ≥ 2,2, bắt đầu trong 1,5 s đầu), tối đa 2 cảnh tài liệu mỗi chương, không sepia giả (từ E003, `plan_lint`).
- **Hình đứng thay**: một nguồn đứng thay ≤ 8% thời lượng tư liệu, ≤ 3 cảnh liền nhau cùng nguồn; trần đứng thay 20% là **lỗi** (MrBeast quyết theo phiếu Fable, từ E003; E002 lặp một hoạt hình khoảng 30 cảnh).
- **Nhãn góc khi mở chương**: bộ dựng không vẽ nhãn góc khi tên chương đang hiện; nhãn cần thiết thì đặt ở cảnh sau.
- **Góc dưới trái** có thể có cùng lúc nhãn thời điểm và thẻ hạng B (từ E002 không còn nhãn "Symbolbild"). Khung dựng xếp chồng: nhãn sát mép, thẻ đặt phía trên nhãn. Đang có phụ đề tiếng gốc thì nhãn chuyển lên góc trên trái.
- **Nhãn trên ảnh tư liệu**: chữ nhỏ IBM Plex Mono ở góc dưới trái khi ảnh chụp ở thời điểm khác lời đang kể (ví dụ "17. April 1970"; từ E003 không tiền tố "Foto:" và không chữ nguồn, credit, giấy phép nào trên hình trên ảnh khoang dịch vụ hỏng, khi lời đang kể vụ nổ ngày 13).
- **Nhãn kiểu phim tài liệu** (Sếp chốt 2026-12-06, hiệu lực ngay; `card-rules.md` mục 6, `plan_lint` bắt): nhãn Mono chỉ ghi **người, nơi, thời điểm**, chỉ ở **lần đầu** người/nơi đó xuất hiện (E001 lặp "Mondoberfläche, Apollo 8, Dezember 1968" hơn 20 lần là kiểu kênh khuôn mẫu); không chữ giải thích loại hình ("Fernsehbild", "Testbild", "Aufnahme", "Animation", "Visualisierung"); hình đứng thay không mang nhãn nào; dấu FALSCH / X đỏ tối đa 1 mỗi tập, để cho cú lật lớn nhất.
- **Chú thích hình khó hiểu** (Sếp chốt 2026-12-06, áp từ E003; `card-rules.md` mục 6.7, `plan_lint.caption_checks`): chỉ khi người xem khó tự hiểu hình (vật lạ, sơ đồ kỹ thuật, nơi không rõ, người không quen mặt, ảnh kỹ thuật như quang kế, radome); hình tự rõ thì không. Một dòng ≤ 10 chữ, ≤ 70 ký tự (không tính năm/số; Sếp sửa 2026-12-06, thay 6), Mono nhỏ góc dưới trái, không hộp to, không gạch đầu dòng, không tiêu đề, không icon, mờ vào/ra ~3,5 s đầu cảnh. Nội dung là sự thật của hình („Radarstation Andover, Maine“, „Photometer, Neuseeland 1962“), không nhãn loại hình, không credit. Hình đứng thay: chỉ mô tả đúng cái trong hình. Tối đa 3 trong mỗi phút, không 2 trong 10 s, không trong 8 s đầu. Khai `caption` trên cảnh `edl.json`.
- **Thẻ thông tin + thanh dòng thời gian chương** (Sếp chốt 2026-12-07, áp từ E006; `card-rules.md` mục 7, `plan_lint.infocard_checks`): thẻ nhân vật, mốc, tàu/thiết bị một dòng ≤ 10 chữ góc dưới trái 3-4 s; cảnh quan trọng được có thẻ khi mang thông tin mới; trần 4 lớp chữ mỗi phút chung với chú thích; được có thẻ trong 8 s đầu nhưng không trên cảnh mở; mỗi chương từ chương 1 có thanh dòng thời gian mảnh ở mép dưới. Khai `infocard` trên cảnh và `chapter_bars` trong `edl.json`.
- **Không có chữ báo giọng tổng hợp trên hình** (Sếp chốt 2026-12-04). Từ E002 lời đọc cũng không nhắc (Sếp chốt 2026-12-05); chỉ ghi trong mô tả và nhãn YouTube.
- **Màu và font theo bộ áo của kênh** (`docs/bo-ao.md`). Nghĩa của màu thì giữ chung cho mọi bộ áo: một màu thông tin, một màu nguy hiểm/sai/cái chết, chữ sáng trên nền tối. Hai mục dưới là của **bộ áo raumzeugen**.
- **Màu** (bộ áo raumzeugen): nền `#05080f`; xanh băng `#8fd3ff` cho thông tin; đỏ `#ff5a4f` cho nguy hiểm hoặc sai; trắng `#e9eef5`.
- **Font trong video** (bộ áo raumzeugen; Google Fonts, giấy phép OFL, dùng thương mại được, đủ chữ Đức ä ö ü ß và ngoặc kép „…“; Sếp chốt 2026-12-04):
  - **Tên chương**: Barlow Condensed SemiBold, cùng họ font với thumbnail để nhận diện thống nhất. Trên hình **chỉ ghi tên chương**, không dòng "KAPITEL n" hay số chương (Sếp chốt 2026-12-06, hiệu lực ngay; kiểu phim tài liệu); vạch xanh băng ngắn trên tên chương giữ làm dấu mở chương. Danh sách chương trong mô tả (C.1) giữ nguyên.
  - **Chữ chính trên thẻ, phụ đề tiếng gốc**: IBM Plex Sans (Medium cho dòng chính, Regular cho dòng phụ).
  - **Nhãn** (thời điểm, nơi chốn, tên vật trên sa bàn, số liệu): IBM Plex Mono. Từ E002 không có nhãn "KI-Illustration" hay "Symbolbild"; hình đứng thay khai `stand_in` trong kế hoạch cảnh.
  - **Lời trích**: IBM Plex Serif Italic, ngoặc kép „…“.
  - Lý do: họ IBM Plex mang chất kỹ thuật, hồ sơ và điện văn của ngành vũ trụ, hợp với giọng "điều tra quanh nhân chứng". Bản Mono gợi bản ghi điện văn NASA. Cả họ đồng bộ nét, đọc rõ trên điện thoại.
  - Thay cho Avenir Next, Menlo, Georgia (font hệ điều hành, giấy phép thương mại chưa rõ).
- Không dùng màu cam hoặc vàng hổ phách, thẻ "?" của Sternenakte, hay khuôn của Tiefe & Ferne.
- Tư liệu cũ giữ màu gốc, phủ một lớp hạt nhẹ.
- Độ dài cảnh: 3-6 giây ở đoạn kịch tính; 6-10 giây ở cảnh tư liệu dài, đoạn giải thích hoặc có tiếng gốc. **Nhịp cảnh** (Sếp chốt 2026-12-06, từ E002 bản dựng lại; thay luật cấm cảnh dưới 3 giây): cấm cảnh dưới 1 giây; không quá 3 cảnh dưới 2 giây liền nhau, trừ đoạn dựng nhanh có chủ ý mà mọi cảnh trong chuỗi khai `montage_ok: "<lý do>"` (bỏ `short_ok`). **Mở đầu** (Sếp chốt 2026-12-06): cảnh mở là hình ấn tượng nhất, có tính hook nhất của tập (ứng viên ở `hook.yaml`, GPT 6.2 sol xếp hạng, cảnh mở là hạng 1); lần chuyển cảnh đầu nằm trong giây 5-8, sang cú máy khác; lời đọc trên cảnh mở không khẳng định hình là nơi/sự việc khác (khai `stand_in` nếu cần); hình mở được dùng lại ở cao trào 1 lần (`hook_reuse`, khác mốc hoặc khác khung). Một tập 27 phút cần khoảng 200-400 cảnh video không lặp, nên kiểm kê kho tư liệu ngay khi chọn đề.
- **Bài học E001** (sổ lỗi 41): kiểm ngay từ bước tư liệu có hình chuyển động của **nhân vật chính** với giấy phép rõ; độ dài đoạn kể về một người hoặc vật vừa với lượng hình hợp lệ của họ. Mỗi ảnh tĩnh hoặc sa bàn dùng 1 lần cả tập. 6 phút đầu không dồn ảnh tĩnh: tỉ lệ tư liệu thật tính cho từng đoạn 6 phút (75% đoạn đầu, 70% đoạn sau, từ E003; ảnh/tài liệu gốc có chuyển động được cộng từ 2026-12-06 nhưng ảnh đứng yên, đứng thay thì không), không chỉ cả tập; đầu tập ưu tiên phim (huấn luyện, phóng, họp báo).
- **Cuối video**: màn hình kết (từ E003 không còn màn hình ghi nguồn; nguồn ở mô tả) 15-20 giây dẫn tới một tập liên quan. Chưa có tập liên quan thì dẫn tới tập mới nhất kèm nút đăng ký. Các phần tử màn hình kết gắn lúc đăng theo kênh được chọn; video trong kho chỉ để trống vùng 15-20 giây cuối (hiến pháp Điều 7a).
- **Soát clip**: lập ảnh ghép khung mỗi 1-3 giây quanh mỗi mốc cắt. Phim 1970 hay có khung nhiễu băng VHS, bảng đo phim, chữ của đài truyền hình. Ảnh ghép mỗi 40 giây không bắt được các lỗi này.
- Phim 4:3 nằm trong khung 16:9: dò viền đen một lần cho mỗi nguồn ở một cảnh sáng (cảnh tối làm cropdetect sai), cắt viền rồi phóng kín khung.

### B.2 Âm thanh
- Giọng Konrad theo `docs/voice-konrad.md` (`eleven_multilingual_v2`, khoảng 130 chữ/phút). Mốc từng từ bằng mlx-whisper; mọi mốc cắt hình, thẻ, SFX và nhạc neo vào chữ trong lời (`edl.json` → `timeline.py`).
- **Năm lớp**:

  | Lớp | Mức so với giọng | Ghi chú |
  |---|---|---|
  | Giọng | 0 dB | |
  | Tiếng gốc | Ngang giọng | Lọc nhẹ (thông dải khoảng 250-3.800 Hz), phụ đề tiếng Đức |
  | Nhạc | Dưới giọng **16-18 dB** khi có giọng, lên khoảng 6 dB khi giọng nghỉ quá 1 giây | Tự hạ theo mốc từng từ. **[D]** Kênh cùng kiểu (Sternenakte) để nhạc dưới giọng 15-17 dB; các phim có người đọc thật để 8-10 dB |
  | Tiếng nền | Khoảng -28 dB | Tiếng ù khoang tàu, nhiễu radio, chạy dưới đoạn lặng để lặng không thành "chết tiếng" |
  | SFX | Theo cảnh | Xem dưới |

- **Nhạc**:
  - Nguồn: YouTube Audio Library, loại "Attribution not required" (Sếp chốt 2026-12-04). Kiểm Content ID ở chế độ riêng tư.
  - Không bỏ nhạc: bản test không nhạc bị chấm thấp nhất vì giọng tổng hợp lộ nhịp máy, SFX nghe trơ.
  - Đổi bài ở cú rẽ lớn, khoảng 2,5-3 phút một bài.
  - **Tắt nhạc** khoảng 1 giây trước câu lật lớn, và trong lúc phát tiếng gốc quan trọng. Theo Gemini, đây là điểm đắt nhất của bản B.
  - Không dùng violin bi lụy kéo dài. **[S]** Nhạc to và nhạc violin từng bị chê.
- **SFX**: khoảng 1,5-3 điểm/phút, phần lớn là âm "thật" gắn với cảnh:
  - Tiếng bíp Quindar (2525 Hz mở kênh, 2475 Hz đóng kênh, 250 ms) quanh câu của CAPCOM.
  - Nhiễu radio lấy từ chính băng NASA.
  - Tiếng gầm lấy từ phim phóng tàu.
  - Tiếng trầm đục khi nói tới va chạm hoặc nổ. Tiếng nổ trong chân không không dùng tiếng vang như phim.
  - Whoosh và tiếng va ở sa bàn để nhỏ. Gemini chê to là "màu trailer"; đã hạ 4 dB.
  - SFX tự tổng hợp bằng ffmpeg thì không vướng giấy phép.
- **Tiếng gốc**: làm điểm ngắt nhịp khoảng 2-3 phút một lần.
  - **Kiểm người nói** bằng cách chép lời riêng từng clip, rồi đối chiếu bản ghi lời AFJ. Whisper cắt theo câu đã gán nhầm câu của Swigert thành của Lovell.
- **Âm lượng thành phẩm**: -14 LUFS, đỉnh dưới -1,5 dBTP (ffmpeg `loudnorm` sau khi render).
- **Chuẩn file xuất** theo khuyến nghị tải lên của YouTube cho 1080p SDR (`support.google.com/youtube/answer/1722171`, Sếp chốt 2026-12-05):
  - MP4, moov ở đầu file, không edit list.
  - H.264 High, progressive, 30 fps, 2 B-frame, GOP đóng 15 khung, CABAC, VBR 8 Mbps, 4:2:0, BT.709.
  - AAC-LC 48 kHz stereo, đặt 384 kbps.
  - `render.py --final` tự kiểm từng mục.

### B.3 Sa bàn giải thích (từ E003 là một dạng của minh họa B.4)
- **Khi nào dùng**: chỗ cơ chế kỹ thuật khó hình dung (ví dụ hộp lọc vuông không lắp vừa lỗ tròn).
  - Mỗi tập 1-3 khối, mỗi khối 8-15 giây.
  - Tính vào phần khoảng 25% không phải tư liệu thật.
- **Phong cách**:
  - Nền `#05080f`, lưới xanh băng mờ, máy quay đẩy chậm.
  - Vật thể đất sét trắng (ảnh AI qua 9router, nền trong suốt) hoặc hình vẽ bằng code. **Từ luật dựng sa bàn (Sếp chốt 2026-12-06, B.5)**: chủ thể là asset PNG nền trong theo thứ tự ảnh thật cắt nền → mô hình 3D NASA → 9router (nền luôn 9router; chủ thể không có ảnh thật/3D NASA cũng 9router, kể cả vật có tên khi có ref + soi đúng chi tiết; 2026-12-07); code chỉ vẽ camera, mũi tên, quỹ đạo, nhãn.
  - Khung nét đứt xanh băng để chỉ hình dạng. Dấu X đỏ cho chỗ "không được", tối đa 1 dấu X/FALSCH mỗi tập (Sếp chốt 2026-12-06).
  - Nhãn tên vật ngắn, font IBM Plex Mono, ví dụ KOMMANDOKAPSEL, MONDFÄHRE.
- **Chuyển động** theo mốc từng từ:
  - Vật hiện ra đúng lúc lời nhắc tới.
  - Khung nét đứt hiện ở chữ chỉ hình dạng.
  - Va và X đỏ ngay sau chữ chốt.
- **Hướng nâng cấp** (Gemini góp ý, chờ thử):
  - Đổi sang nét bản vẽ kỹ thuật cho hợp chất phim 1970.
  - Thêm 3-4 giây sơ đồ luồng khí hoặc cơ chế giải pháp. Ví dụ dùng sơ đồ gốc NASA-S-70-5826.

---

### B.4 Minh họa (luồng v3, Sếp chốt 2026-12-06, từ E003)
- **Khi nào**: thứ tự cho một câu: (1) tư liệu đúng; (2) **minh họa** khi câu kể nơi, người, sự việc cụ thể mà không có tư liệu đúng, hoặc khi câu giải thích cơ chế, khoảng cách, quỹ đạo, số liệu; (3) tư liệu đứng thay chỉ dưới câu **không** khẳng định cụ thể; (4) ảnh AI trông như thật là cách cuối. Gán ở bảng phủ tư liệu theo câu (`coverage.py`), trước cổng kịch bản.
- **Luật "câu khẳng định cụ thể không dùng hình đứng thay"** (MrBeast chốt 2026-12-06). Trần hình đứng thay 20% thời lượng tư liệu: **cảnh báo** cho tới khi thử trên kịch bản E002 đạt (không báo giả ở câu đã ĐẠT), sau đó là lỗi.
- **4 cách**, ghi `illus_method` (a/b/c/d) và `illus_reason` trong `edl.json`:
  - a. Dựng bằng code/Remotion: bản đồ động, quỹ đạo, sơ đồ cắt lớp, dòng thời gian, so sánh số liệu. Dữ liệu có dòng `facts.md`.
  - b. Ảnh thật tách nền + chuyển động (parallax, xoay, ghép lên sa bàn). Chỉ ảnh phạm vi công cộng hoặc CC BY (không CC BY-SA); người chỉ đứng yên, không ghép hành động. Ghi link gốc + giấy phép trong `images.yaml` và `log.md`.
  - c. Vật thể PNG qua 9router + chuyển động; ghi prompt + model; không trông như ảnh chụp.
  - d. 3D: sa bàn, mô hình tên lửa, vệ tinh, bệ phóng, Trái Đất.
- **Phong cách**: rõ là minh họa (nền đồ họa hoặc lưới, màu và font bộ áo), không hạt phim, không viền phim, không giả ảnh/phim thật. Không nhãn, không câu báo AI.
- **Bắt buộc**: ≥ 1 cảnh sa bàn hoặc minh họa có chiều sâu (máy quay 3D, ≥ 2 lớp parallax, hoặc bản đồ nghiêng) dài 6-15 giây, bắt đầu trước 2:00 (khuyên 0:20-1:45, sau cảnh mở bằng tư liệu thật), gắn với một câu trong lời. Khai trong `edl.json` bằng `depth: true` cho cảnh `sabaan` hoặc `illus`.
- **Mật độ**: tư liệu thật (video + ảnh/tài liệu gốc có chuyển động camera, B.1) ≥ 75% cả tập và 6 phút đầu, ≥ 70% mỗi đoạn 6 phút sau; sa bàn không cộng; một khối minh họa liền ≤ 30 giây; 8-15 khối mỗi tập 17-20 phút là mức thường.
- **Chữ trong minh họa**: tiếng Đức, ngắn, không chép lời; tối đa 4 nhãn và 8 chữ mỗi khối; không tính vào ngân sách thẻ (MrBeast chốt 2026-12-06).
- **Không giống tập cũ**: mỗi tập khác góc máy, chuyển động, màu/ánh sáng, bố cục; máy kiểm trùng giữa các tập (sổ minh họa dùng chung, đợt 0B).
- **Ai làm, ai chấm**: Opus viết code minh họa mỗi tập trong khâu kế hoạch cảnh; khối dựng dùng chung do worker code làm. Cảnh minh họa qua `plan_lint`, ảnh ghép GPT 6.2 sol (đúng vật, đúng địa lý, tỉ lệ, số liệu, không giống ảnh thật; từ luật B.5 thêm "đúng chi tiết" và "đồng bộ"), Neon High ở chương và bản cuối.
- **Sa bàn** (cảnh `sabaan`, hoặc `illus` có chiều sâu) theo luật dựng sa bàn B.5; luật B.5 đứng trên các dòng B.3, B.4 nói về cách vẽ chủ thể và hạt.

### B.5 Luật dựng sa bàn / minh họa (Sếp chốt 2026-12-06, hiệu lực ngay)
**Áp dụng**: E003 (đang dựng bản cuối) chỉ cảnh phải sửa mới; E004 các cảnh còn soi/sửa; E005 trở đi từ đầu. E001, E002 giữ nguyên. Máy (`config.yaml` khối `sabaan_assets`, `from: 5`) chặn từ E005; E003-E004 chỉ cảnh báo, Opus chạy kiểm tay cho cảnh sửa. Tập nhận phần máy qua `status.py upgrade-core` (luật cứng 16).
1. **Asset PNG + Remotion lo chuyển động.** Sa bàn minh họa dựng bằng asset PNG nền trong; Remotion chỉ lo camera đẩy/lia, mũi tên, quỹ đạo, nhãn. Không để Remotion tự vẽ khối, đường, mặt phẳng làm **chủ thể** (lộ đồ họa máy). `plan_lint` (`sabaan_asset_checks`): cảnh minh họa có chiều sâu mà không có lớp PNG nào là lỗi từ E005.
   - **Thứ tự lớp**: mỗi lớp PNG trong `edl.json` `illus.layers[]` khai `role`: `"bg"` = nền (địa hình, bầu trời, Trái Đất) vẽ **dưới** SVG nên nhãn, mũi tên, đường bay luôn nổi trên; `"subject"` (mặc định khi không khai, như cũ) = vẽ trên SVG. Máy ghi lớp nền vào `illus.under` của `episode.json`.
2. **Thứ tự lấy asset**: (a) ảnh thật (NASA/phạm vi công cộng hoặc CC hợp lệ) cắt chủ thể, nền trong; (b) mô hình 3D chính thức của NASA (miễn phí, công cộng, `footage-sources.md`) chụp ra PNG, nếu có; (c) PNG nền trong tạo bằng 9router.
3. **9router (Sếp chốt 2026-12-07, thay luật 2026-12-06; từ E006 từ đầu, E005 chỉ cảnh còn đang làm/sửa, không dựng lại cảnh đã đạt)**:
   - **Nền/background** của sa bàn và minh họa do 9router tạo (trời sao, địa hình, bề mặt Mặt Trăng/hành tinh, Trái Đất nhìn từ quỹ đạo, phòng/không gian chung, ánh sáng, khí quyển).
   - **Chủ thể** giữ thứ tự: ảnh thật cắt nền → mô hình 3D NASA → 9router. Thứ không tìm được ảnh thật và không có 3D NASA dùng được thì 9router tạo, **kể cả tàu/thiết bị thật có tên** (Saturn V, LM Eagle, Vostok...). Với vật có tên bắt buộc: đưa ảnh/bản vẽ/sơ đồ kỹ thuật tham chiếu vào prompt (`refs` trong `images.yaml`), rồi qua soi "đúng chi tiết" (`review-brief.md` Soi hình mục 11: hình dáng, tỉ lệ, số bộ phận, màu, logo/cờ); sai thì làm lại, không dùng.
   - Giữ nguyên: Remotion chỉ lo chuyển động/mũi tên/quỹ đạo/nhãn; kiểm mép cắt; lớp phủ + soi "đồng bộ"; nhìn rõ là sa bàn/minh họa, không giả ảnh/cảnh quay thật, không nhãn minh họa trên hình; ảnh 9router không tính vào sàn 75%; không lặp cảnh giữa các tập; không dùng AI tạo người thật có tên để giả làm họ.
   - Ghi nguồn gốc asset AI trong hồ sơ tập (`images.yaml`: prompt, model, refs, kết quả soi; `log.md`).
4. **Kiểm mép cắt tự động** mọi PNG cắt nền: `check_cutout.py` (viền trắng/tối, răng cưa, chủ thể chạm biên khung). `prep_assets.py` tự chạy cho mọi lớp/vật sa bàn, minh họa của tập (`qa/cutout.json`, chặn từ E005). Mép xấu: `check_cutout.py ep <mã> --soften` (khử viền, mềm alpha, ghi `log.md`), vẫn trượt thì đổi ảnh.
5. **Đồng bộ**: một lớp phủ chung (màu + hạt nhẹ đều) cho cả sa bàn, đồ thị và thẻ chữ, nhãn nằm trên chúng: `config.yaml sabaan_assets.unify` (bật mặc định từ E005; ghi đè theo tập ở `edl.json`/`status.yaml` `unify`, theo cảnh bằng `unify` của cảnh, `false` = tắt). Đây là lớp hòa asset khác nguồn, không phải giả phim cũ: không viền phim, không rung, không xước (thay dòng "không hạt phim" của B.4 cho sa bàn). Ảnh ghép soi thêm mục "đồng bộ" (hướng sáng, tỉ lệ, độ hạt).
6. **Kho asset chung của niche**: asset PNG đạt đưa vào `config.yaml paths.asset_library` (ngoài Git, luật cứng 9) bằng `check_cutout.py lib-add` (đòi nguồn + giấy phép từng file, chặn asset chưa đạt kiểm mép, 9router cho vật có tên phải khai `--named --refs ... --review-ok` (có ref + soi đúng chi tiết ĐẠT)); `index.yaml` trong kho ghi nguồn, giấy phép, cách làm, chỉnh sửa. Tập sau tìm trong kho trước khi cắt hay tạo mới.
7. **Ảnh CC đã cắt/chỉnh**: ghi công trong mô tả như luật hiện hành (C.1 mục 11: tác giả, nguồn, tên đầy đủ giấy phép, không link), kèm "bearbeitet".
   - **Trường nguồn `origin` trong `images.yaml`** (sổ lỗi 80, hiệu lực ngay, mọi tập đang làm): mỗi mục khai `origin: real_cutout` (ảnh thật PD/CC cắt nền, kèm `src`/`source`/`url` + `license`), `nasa3d` (mô hình 3D NASA chụp ra PNG) hoặc `ai` (ảnh 9router, kèm `tool: 9router/<model>`). Chỉ mục `ai` là ảnh AI: `meta_check` chỉ đòi câu báo ảnh KI ở Transparenz khi có mục `ai`; **thiếu `origin` thì máy cảnh báo và coi như ảnh AI** (không lỡ giấu ảnh AI); khai thật mà có `prompt`, `kind: photoreal` hay chữ 9router vẫn bị coi là AI. Ảnh CC cắt nền: `meta_check` đòi mô tả có "Creative Commons …" và "bearbeitet" (và trường `credit`/`author` nếu khai). Khai cho tập có sẵn: `images_origin.py <mã>` (xem đề xuất) rồi `--apply` (chèn chữ, giữ chú thích; mã băm cổng plan-lint/prep-assets bỏ qua `origin`/`tool` nên không mất ĐẠT, không đổi băm render). `check_cutout.py lib-add` ghi cùng trường vào `index.yaml` của kho asset chung; chép asset từ kho vào tập thì chép cả `origin`/`tool`.
8. **Tính sàn tư liệu thật** (sửa 2026-12-06, Sếp chốt): sàn 75/75/70% (`plan_lint.py` mục 1) đếm video tư liệu **và** ảnh chụp / trang tài liệu gốc đúng sự kiện có chuyển động camera (B.1). Cảnh sa bàn dựng từ ảnh thật là tư liệu thật được dùng lại (nguồn hợp pháp ở `footage.yaml`, không phải ảnh AI, không tính vào phần "ảnh AI"), nhưng **không** cộng vào sàn: nó nằm trong phần tối đa khoảng 25% minh họa. Asset cắt nền khai `cutout: true` nên dù dùng làm cảnh `still` cũng không cộng. Asset 9router không bao giờ tính là tư liệu thật. Asset ảnh thật/3D NASA khai ở `footage.yaml` (có `license`, `url`, `cutout: true` hoặc `nasa3d: true`); asset 9router khai ở `images.yaml`.
9. **Dọn đồ bị loại** (luật cứng 13) vẫn áp: asset/PNG bị loại đã có bản thay đạt, không còn trong danh sách cảnh: ghi `log.md` (tên file, nguồn, lý do) rồi xóa ngay (`prune.py`).

## Kịch bản ch04 + mốc giọng
### ch04 Der Deckel aus Baltimore
[ch04_1] {ch04_1.s1 @0.0s ~4.1s `ch04_1`} Auf dem Papier sieht man, wie beide Triebwerke nach der Zündung Druck aufbauen. {ch04_1.s2 @4.2s ~5.7s `ch04_1:Doch`} Doch bei einem fällt der Schub wieder ab. Und zwar bevor das System den Befehl zum Abschalten gibt. {ch04_1.s3 @10.6s ~2.4s `ch04_1:Irgendetwas`} Irgendetwas stimmt mit Triebwerk Nummer zwei nicht.
[ch04_2] {ch04_2.s1 @0.0s ~7.9s `ch04_2`} Ab sieben Uhr abends nehmen Ingenieure der Triebwerksfirma Aerojet das Triebwerk auseinander. Die ganze Nacht. Sie finden nichts.
[ch04_3] {ch04_3.s1 @0.0s ~5.6s `ch04_3`} Am nächsten Morgen, gegen neun Uhr, kommt ein Ingenieur hereingerannt. Er hat es gefunden. {ch04_3.s2 @6.0s ~2.5s `ch04_3:Eine`} Eine Staubschutzkappe aus Kunststoff.
[ch04_4] {ch04_4.s1 @0.0s ~7.4s `ch04_4`} Sie steckt im Gasgenerator des Triebwerks. Dieses Bauteil treibt die Pumpen an, die den Treibstoff in die Brennkammer drücken. {ch04_4.s2 @7.7s ~4.6s `ch04_4:Die#5`} Die Kappe sitzt genau dort, wo der Oxidator in den Generator strömen soll. {ch04_4.s3 @12.4s ~7.0s `ch04_4:Wie`} Wie ein Daumen auf einem Gartenschlauch. Es kommt zu wenig durch. Das Triebwerk erreicht nie seinen vollen Schub.
[ch04_5] {ch04_5.s1 @0.0s ~6.1s `ch04_5`} Wie kommt eine Plastikkappe in eine Rakete? Die Spur führt nach Baltimore, ins Werk der Firma Martin. {ch04_5.s2 @6.7s ~12.0s `ch04_5:Monate`} Monate zuvor wurde dort der Gasgenerator zur Reinigung ausgebaut. Ein Arbeiter entfernt ein Rückschlagventil und setzt zum Schutz gegen Staub eine Kappe auf die Öffnung. Beim Zusammenbau vergisst er sie.
[ch04_6] {ch04_6.s1 @0.0s ~4.3s `ch04_6`} Das Ventil sitzt oben auf dem Triebwerk, direkt unter dem Treibstofftank. {ch04_6.s2 @4.9s ~4.4s `ch04_6:Gearbeitet`} Gearbeitet wird dort mit einem Spiegel. Und mit den Händen, nach Gefühl.
[PAUSE 1.0s]
[ch04_7] {ch04_7.s1 @0.0s ~5.0s `ch04_7`} Zwei Fehler also, die nichts miteinander zu tun haben. Ein lockerer Stecker am Heck. {ch04_7.s2 @5.0s ~2.5s `ch04_7:Und`} Und eine vergessene Kappe aus Baltimore.
[ch04_8] {ch04_8.s1 @0.0s ~7.2s `ch04_8`} Stafford ist sich später sicher, was das bedeutet. „Wir hatten an diesem Morgen einen doppelten Fehler“, sagt er 1997. {ch04_8.s2 @8.3s ~4.7s `ch04_8:Der`} Der Stecker sei einfach herausgefallen. „Und das hat uns wirklich das Leben gerettet.“
[ch04_9] {ch04_9.s1 @0.0s ~7.6s `ch04_9`} Wenn ihr also lest, ein Stecker habe den beiden das Leben gerettet: Ganz so einfach ist es nicht. Die NASA-Unterlagen lesen sich nüchterner. {ch04_9.s2 @7.6s ~5.7s `ch04_9:Auch`} Auch ohne den Stecker hätte die Kappe das System auslösen lassen. Nur etwa eine Sekunde später. {ch04_9.s3 @13.3s ~4.9s `ch04_9:Nach`} Nach der späteren Auswertung noch bevor die Rakete die Rampe hätte verlassen dürfen. {ch04_9.s4 @18.2s ~6.1s `ch04_9:Auf`} Auf einer Konferenz 1966 heißt es: Die automatische Abschaltung hat den Start verhindert.
[ch04_10] {ch04_10.s1 @0.0s ~4.0s `ch04_10`} Der Stecker hat die beiden also nicht allein vor einem Fehlstart bewahrt. {ch04_10.s2 @4.2s ~6.8s `ch04_10:Vor#2`} Vor allem hat er die Uhr im Cockpit anlaufen lassen. Für diese Uhr hat er aus einer stehenden Rakete eine fliegende gemacht. {ch04_10.s3 @11.0s ~4.2s `ch04_10:Und`} Und damit genau die Lage geschaffen, in der Schirra hätte ziehen müssen.
[ch04_11] {ch04_11.s1 @0.0s ~4.2s `ch04_11`} Ab jetzt bekommen die Gemini-Raketen einen festeren Stecker, gesichert mit einem Draht. {ch04_11.s2 @4.2s ~5.2s `ch04_11:Der`} Der Gasgenerator wird noch am 13. Dezember gereinigt und wieder eingebaut, unbeschädigt. {ch04_11.s3 @9.6s ~5.6s `ch04_11:Statt`} Statt 96 Stunden plant das Team bis zum nächsten Start nur noch 72.
[ch04_12] {ch04_12.s1 @0.0s ~5.0s `ch04_12`} Gemini 7 kreist noch. Der nächste Versuch: in knapp drei Tagen.
