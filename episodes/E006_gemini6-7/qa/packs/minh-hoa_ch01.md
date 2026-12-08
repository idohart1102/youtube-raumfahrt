# Gói phiên Opus: minh-hoa ch01 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **11,918 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Đoạn minh họa ch01 + dữ kiện | 1,388 |  |
| Ảnh/asset đã khai (images.yaml) | 411 |  |
| Luật sa bàn (sổ tay B.5) | 9,318 |  |
| Kịch bản ch01 + mốc giọng | 801 |  |

## Đoạn minh họa ch01 + dữ kiện
| ch01_2 | Gemini 6 soll im Orbit an ein unbemanntes Ziel heranfliegen und andock… | I24; I23 | đúng | Lượt 2: có ảnh thật đúng ngày, thôi minh họa cả đoạn. I24 = S65-57967: Atlas-Agena trên bệ 14 sáng 25/10/1965 (câu „die Agena … von einer anderen Rampe, auf einer Atlas-Rakete“); I23 = S65-56161: Atlas-Agena rời bệ 14 lúc 10:00 EST 25/10/1965. Phần Agena tách, mất tín hiệu ~6 phút, radar thấy ~5 mảnh chỉ là lớp chồng nhỏ cách a (đường bay, đồng hồ T+375 s, chấm 5 mảnh) trên I23 (F05, F06), không tách cảnh minh họa riêng |
| ch01_3 | Knapp eine Stunde später kommt die Meldung einer Bodenstation in Austr… | a: bản đồ Carnarvon (Tây Úc) → Cape Kennedy, dòng chữ „No joy“, đồng hồ đếm ngược Gemini 6 dừng ở bệ 19 | minh họa | F07. Cách a (Remotion): bản đồ, đường vô tuyến Carnarvon → Cape, đồng hồ đếm ngược dừng; nền 9router (lớp bg). illus_reason: không có ảnh/phim trạm Carnarvon, lần hủy đếm ngược và tổ bay rời khoang ngày 25/10 trong kho hợp pháp (lượt 2: bỏ I06, I05 đợt 15/12 và F01 9:50-10:05 cảnh Polaris của Gemini 7). Đoạn ~12 s, giữa hai đoạn ảnh thật (ch01_2, ch01_4) |
| ch01_5 | Drei Tage später, am 28. Oktober, gibt das Weiße Haus in Texas den Pla… | a: dòng thời gian 25/10 → 28/10/1965, Gemini 6 → Gemini 6A, 7 + 6 = „Spirit of ’76“ | minh họa | F08, F09, F10. Cách a (Remotion), chữ ≤ 8 từ; không dựng cảnh họp báo Nhà Trắng. illus_reason: không có phim/ảnh họp báo 28/10 |

Dữ kiện dẫn:
| F01 | Tên: sứ mệnh ban đầu là Gemini VI; sau khi mất Agena đổi thành Gemini VI-A (Gemini 6A). Radio vẫn gọi „Gemini VI“ (bản gỡ băng: „Gemini VII, this is Gemini VI“) | [MR-6A] tr. 1-1; [SP4203] ch. 12; [GT06] tr. 116; [WP-6A] | Lời Đức: „Gemini 6“ trong 30 s đầu; „6A“ chỉ khi giải thích đổi tên |
| F05 | 10 giờ sáng 25/10/1965 (10:00:04 EST, 15:00:04 UTC), Atlas-Agena cất cánh từ bệ 14 | [SP4203] tr. 267; [SP4002] 25/10; [MR-6A] tr. 4-1 (15:00:04,490 GMT) | Lời: „um 10 Uhr“. Báo cáo sứ mệnh tr. 1-1 in „9:00:04 a.m.e.s.t.“, lệch với GMT của chính nó → theo 15:00 GMT = 10:00 EST |
| F06 | Agena tách khỏi Atlas bình thường; động cơ chính khởi động rồi tắt sau chưa đầy 1 giây; khoảng 375 giây sau phóng (hơn 6 phút) mất mọi tín hiệu. Radar Không quân theo dõi được thứ dường như là khoảng năm mảnh | [MR-6A] tr. 1-1, 5-1, 9-1; [SP4002] 25/10; [SP4203] tr. 268-269 (năm mảnh; đại tá Allen „nghĩ là Agena có lẽ đã nổ“) | **Hai cách mô tả**: trang NASA hiện hành, [NASA-S76], [NASM-JB] gọi là „nổ“; báo cáo sứ mệnh [MR-6A]: „không có dấu hiệu nổ lớn của động cơ“, dữ liệu cho thấy vỡ đường ống/đứt dây, tàu „vỡ“. Lời theo báo cáo: „zerbrochen“, „auf dem Radar rund fünf Teile“; không nói „explodiert“ như chắc chắn |
| F07 | NASA hủy đếm ngược Gemini VI lúc 10:54 EST, khoảng 54 phút sau phóng Agena, khi trạm Carnarvon (Úc) không bắt được mục tiêu; người phát ngôn Paul Haney thuật lại báo cáo của Carnarvon: „No joy – No joy“ | [SP4002] 25/10 (10:54); [MR-6A] tr. 1-1, 9-1 (khoảng 54 phút); [SP4203] tr. 268 („after 50 minutes“, lời Haney) | Nguồn lệch 50/54 phút → lời: „knapp eine Stunde später“. „No joy“ chỉ có ở SP-4203 (gắn Haney/Carnarvon) |
| F08 | Ý tưởng dùng Gemini 7 làm mục tiêu đến từ hai lãnh đạo McDonnell Walter Burke và John Yardley, ngay ngày 25/10 | [SP4203] tr. 269-272; [SP4002] 28/10 („spurred by suggestions from Walter F. Burke and John F. Yardley of McDonnell“); [NASA-DUAL] | |
| F09 | Thứ Năm 28/10/1965, Nhà Trắng công bố kế hoạch Gemini VII/VI-A; thư ký báo chí Bill Moyers (William D. Moyers) trả lời báo chí. Nơi họp báo: „Texas White House“ ([SP4203]); biên bản „News Conference #176-A at the White House (Austin, Texas)“ ([SP4002]) | [SP4203] tr. 273-274; [SP4002] 28/10 | Người công bố là **Moyers**, không phải Johnson. Lời: „Am 28. Oktober gibt das Weiße Haus in Texas den Plan bekannt“; không nói „auf Johnsons Ranch“ |
| F10 | Biệt danh nhiệm vụ kép: „Spirit of '76“ (7 và 6) | [SP4203] tên chương 12; [NASA-S76]; [WP-6A] | |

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

## Kịch bản ch01 + mốc giọng
### ch01 Ein Ziel verschwindet
[ch01_1] {ch01_1.s1 @0.0s ~8.8s `ch01_1`} Montag, 25. Oktober 1965. Auch damals sitzen Schirra und Stafford auf Rampe 19 in ihrer Kapsel. {ch01_1.s2 @9.5s ~5.0s `ch01_1:Hineingeholfen`} Hineingeholfen hat ihnen ein Team, das jede Mercury- und jede Gemini-Kapsel auf der Rampe verschließt. {ch01_1.s3 @14.5s ~9.1s `ch01_1:Sein`} Sein Chef kommt aus Berlin. Guenter Wendt, 42 Jahre alt, seit 1949 in den USA. Er ist der Pad Leader.
[ch01_2] {ch01_2.s1 @0.0s ~5.3s `ch01_2`} Gemini 6 soll im Orbit an ein unbemanntes Ziel heranfliegen und andocken: die Agena. {ch01_2.s2 @5.5s ~4.4s `ch01_2:Sie`} Sie startet zuerst, um zehn Uhr, von einer anderen Rampe, auf einer Atlas-Rakete. {ch01_2.s3 @9.9s ~6.3s `ch01_2:Die#2`} Die Agena trennt sich sauber. Dann, gut sechs Minuten nach dem Start, bricht jeder Kontakt ab. {ch01_2.s4 @16.3s ~6.5s `ch01_2:Ein#4`} Ein Radar der Air Force verfolgt danach etwas, das wie rund fünf Teile aussieht. Die Agena ist zerbrochen.
[ch01_3] {ch01_3.s1 @0.0s ~7.9s `ch01_3`} Knapp eine Stunde später kommt die Meldung einer Bodenstation in Australien, in Fliegersprache: „No joy.“ Kein Kontakt. {ch01_3.s2 @8.4s ~6.6s `ch01_3:Der`} Der Countdown für Gemini 6 wird abgebrochen. Schirra und Stafford steigen aus, ohne geflogen zu sein.
[ch01_4] {ch01_4.s1 @0.0s ~4.9s `ch01_4`} Noch am selben Tag haben zwei Manager des Kapselherstellers McDonnell eine Idee. {ch01_4.s2 @5.2s ~8.3s `ch01_4:Wenn`} Wenn das Ziel fehlt, nehmt doch ein anderes. Gemini 7 soll ohnehin bald starten, für einen Rekordflug von fast zwei Wochen. {ch01_4.s3 @13.9s ~4.2s `ch01_4:Warum`} Warum nicht Gemini 6 hinterherschicken, während Gemini 7 oben kreist? {ch01_4.s4 @18.1s ~3.3s `ch01_4:Ein#4`} Ein bemanntes Raumschiff als Ziel für ein zweites.
[ch01_5] {ch01_5.s1 @0.0s ~5.9s `ch01_5`} Drei Tage später, am 28. Oktober, gibt das Weiße Haus in Texas den Plan bekannt. {ch01_5.s2 @6.2s ~9.9s `ch01_5:Aus`} Aus Gemini 6 wird Gemini 6A. Die beiden Flüge bekommen einen Spitznamen: „Spirit of ’76“. Eine Sieben und eine Sechs.
[ch01_6] {ch01_6.s1 @0.0s ~5.7s `ch01_6`} Der Haken: Beide Kapseln müssen von derselben Rampe starten. Erst Gemini 7. {ch01_6.s2 @6.1s ~3.2s `ch01_6:Dann`} Dann, nur Tage später, Gemini 6A.
