# Gói phiên Opus: ke-hoach-chuong ch07 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **9,640 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch07 + mốc giọng | 481 |  |
| Ý đồ hình ch07 | 334 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch07 (chỉ mục) | 1,196 |  |
| Lỗi lint mang nghĩa ch07 | 0 | chưa có |
| Cảnh hiện có ch07 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch07 | 5,360 |  |

## Kịch bản ch07 + mốc giọng
### ch07 Drei Jahre später
[ch07_1] {ch07_1.s1 @0.0s ~10.9s `ch07_1`} Drei Jahre später, im Dezember 1968, sitzen Frank Borman und Jim Lovell wieder zusammen in einer Kapsel. Diesmal fliegen sie um den Mond. Apollo 8.
[ch07_2] {ch07_2.s1 @0.0s ~6.2s `ch07_2`} Wally Schirra führt im Oktober 1968 Apollo 7, den ersten bemannten Apollo-Flug. {ch07_2.s2 @6.2s ~5.9s `ch07_2:Er#2`} Er bleibt der einzige Astronaut, der mit Mercury, Gemini und Apollo geflogen ist. {ch07_2.s3 @12.1s ~6.7s `ch07_2:Und#2`} Und er setzt durch, dass auf der Rampe wieder ein bestimmter Mann die Luke schließt. Guenter Wendt aus Berlin.
[ch07_3] {ch07_3.s1 @0.0s ~6.3s `ch07_3`} Tom Stafford führt 1969 Apollo 10, die Generalprobe für die Mondlandung.
[ch07_4] {ch07_4.s1 @0.0s ~5.0s `ch07_4`} Am Anfang des ersten Treffens im All steht also ein Moment, in dem nichts passiert. {ch07_4.s2 @5.4s ~6.1s `ch07_4:Ein#2`} Ein Sonntagmorgen auf Rampe 19. Eine Uhr, die läuft. Eine Rakete, die steht. {ch07_4.s3 @11.7s ~3.7s `ch07_4:Und`} Und ein Kommandant, der seinem Gefühl mehr traut als der Uhr.
[PAUSE 1.2s]
[ch07_5] {ch07_5.s1 @0.0s ~4.9s `ch07_5`} Drei Tage später schweben zwei Raumschiffe dreißig Zentimeter voneinander entfernt. {ch07_5.s2 @5.0s ~6.5s `ch07_5:Jedes`} Jedes Andocken im All beginnt mit genau diesem Schritt. Zwei Fahrzeuge finden sich. Und stehen still.

## Ý đồ hình ch07
## ch07
- „Drei Jahre später“ 17:43-18:50: kết, chậm, ít cắt.
- Thanh dòng thời gian nhảy tới 1968-1969 (mốc chương), rồi tắt ở đoạn kết.
- ch07_1: I20 Borman đẩy chậm (F62); không dùng hình Apollo 8 giả hay ảnh tập E001, không I09 (mô hình Gemini dễ nhầm Apollo 8), không I21 (đồ Apollo 13).
- ch07_2: I22 (Wendt đón Schirra, 1965: hồi tưởng cho câu Schirra đòi Wendt, lời không gán ảnh cho Apollo 7), I16 Wendt (F63); không thẻ nhân vật lặp (đã đặt ở ch00/ch01).
- ch07_3: I18 Stafford, Apollo 10 (F64).
- ch07_4: hồi I01 rồi I07 (bệ 19 sáng 12/12), đẩy chậm, không chữ: „Eine Uhr, die läuft. Eine Rakete, die steht.“
- [PAUSE 1.2s]: màn giữ I01 tĩnh hoặc đen ngắn, không nhạc.
- ch07_5: I03 sát mũi rồi F02 37:17-37:24 Gemini 7 trôi; cảnh cuối giữ tĩnh tới hết „Und stehen still.“
- Không thẻ thông tin trong chương này ngoài thanh thời gian; logo R vẫn hiện tới giây cuối.
- Nhạc: trở lại chủ đề hook, hạ dần, kết không âm sắc mạnh.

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

## Tờ ứng viên ch07 (chỉ mục)
# Tờ ứng viên E006 ch07

5 trang cho 11 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 5,360 token ảnh. Khung: file 10.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch07_1.s1 · `ch07_1` · lời 10.9 s (đúng)
> Drei Jahre später, im Dezember 1968, sitzen Frank Borman und Jim Lovell wieder zusammen in einer Kapsel. Diesmal fliegen sie um den Mond. Apollo 8.
- A `I20` I20 ảnh · Astronaut Frank Borman portrait

## page_02.jpg · ch07_2.s1 · `ch07_2` · lời 6.3 s (đúng)
> Wally Schirra führt im Oktober 1968 Apollo 7, den ersten bemannten Apollo-Flug.
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)
- B `I32` I32 ảnh · Apollo 7 Prime Crew with Commander Wally Schirra (1968)

## page_02.jpg · ch07_2.s2 · `ch07_2:Er#2` · lời 5.5 s (đúng)
> Er bleibt der einzige Astronaut, der mit Mercury, Gemini und Apollo geflogen ist.
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)
- B `I32` I32 ảnh · Apollo 7 Prime Crew with Commander Wally Schirra (1968)

## page_02.jpg · ch07_2.s3 · `ch07_2:Und#2` · lời 4.8 s (đúng)
> Und er setzt durch, dass auf der Rampe wieder ein bestimmter Mann die Luke schließt.
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)
- B `I32` I32 ảnh · Apollo 7 Prime Crew with Commander Wally Schirra (1968)

## page_02.jpg · ch07_2.s4 · `ch07_2:Guenter` · lời 2.1 s (đúng)
> Guenter Wendt aus Berlin.
- A `I16` I16 ảnh · Pad Leader Guenter Wendt portrait (NASA)
- B `I32` I32 ảnh · Apollo 7 Prime Crew with Commander Wally Schirra (1968)

## page_03.jpg · ch07_3.s1 · `ch07_3` · lời 6.3 s (đúng)
> Tom Stafford führt 1969 Apollo 10, die Generalprobe für die Mondlandung.
- A `I18` I18 ảnh · Astronaut Thomas P. Stafford portrait

## page_04.jpg · ch07_4.s1 · `ch07_4` · lời 5.0 s (đúng)
> Am Anfang des ersten Treffens im All steht also ein Moment, in dem nichts passiert.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)

## page_04.jpg · ch07_4.s2 · `ch07_4:Ein#2` · lời 6.1 s (đúng)
> Ein Sonntagmorgen auf Rampe 19. Eine Uhr, die läuft. Eine Rakete, die steht.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)

## page_04.jpg · ch07_4.s3 · `ch07_4:Und` · lời 3.7 s (đúng)
> Und ein Kommandant, der seinem Gefühl mehr traut als der Uhr.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)

## page_05.jpg · ch07_5.s1 · `ch07_5` · lời 4.9 s (đúng)
> Drei Tage später schweben zwei Raumschiffe dreißig Zentimeter voneinander entfernt.
- A `F02@2237.3` F02 2237.3-2244.0 s · Khoang tàu và đoạn thân sáng màu có hai lỗ tròn · nơi Không gian
- B `I03` I03 ảnh · Gemini 7 close-up from Gemini 6A over Earth

## page_05.jpg · ch07_5.s2 · `ch07_5:Jedes` · lời 6.5 s (đúng)
> Jedes Andocken im All beginnt mit genau diesem Schritt. Zwei Fahrzeuge finden sich. Und stehen still.
- A `F02@2237.3` F02 2237.3-2244.0 s · Khoang tàu và đoạn thân sáng màu có hai lỗ tròn · nơi Không gian
- B `I03` I03 ảnh · Gemini 7 close-up from Gemini 6A over Earth


## Trang tờ ứng viên ch07 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch07/page_01.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch07/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch07/page_03.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch07/page_04.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch07/page_05.jpg` (~1,300 token)
