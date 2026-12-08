# Gói phiên Opus: ke-hoach-chuong ch00 · E006
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **11,922 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch00 + mốc giọng | 478 |  |
| Ý đồ hình ch00 | 651 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch00 (chỉ mục) | 1,394 |  |
| Lỗi lint mang nghĩa ch00 | 0 | chưa có |
| Cảnh hiện có ch00 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch00 | 7,130 |  |

## Kịch bản ch00 + mốc giọng
### ch00 
[ch00_1] {ch00_1.s1 @0.0s ~6.0s `ch00_1`} Sonntag, 12. Dezember 1965. Cape Kennedy, Startrampe 19. {ch00_1.s2 @6.5s ~8.9s `ch00_1:Eine`} Eine Titan II mit hundertsechsunddreißig Tonnen Treibstoff. Ganz oben, in Gemini 6: Wally Schirra und Tom Stafford. {ch00_1.s3 @15.8s ~2.5s `ch00_1:Neun`} Neun Uhr vierundfünfzig: Zündung.
[ch00_2] {ch00_2.s1 @0.0s ~7.0s `ch00_2`} Am Heck verbindet ein Stecker Rakete und Rampe. Löst er sich beim Abheben, läuft im Cockpit eine Uhr an.
[ch00_3] {ch00_3.s1 @0.0s ~6.2s `ch00_3`} Doch an diesem Morgen fällt er zu früh heraus. Eins Komma zwei Sekunden nach der Zündung. {ch00_3.s2 @6.2s ~4.5s `ch00_3:Die#2`} Die Rakete steht, die Uhr läuft. Fast zugleich verstummen die Triebwerke.
[ch00_4] {ch00_4.s1 @0.0s ~6.1s `ch00_4`} Im Cockpit: ein Ring in Form eines D. Ein Zug, und beide Schleudersitze feuern. {ch00_4.s2 @6.3s ~7.4s `ch00_4:Nach`} Nach den Regeln muss Schirra jetzt ziehen. Die Uhr sagt: Start. Sein Körper sagt: Wir stehen. Zieht er?
[PAUSE 1.2s]
[ch00_5] {ch00_5.s1 @0.0s ~9.8s `ch00_5`} Über ihnen kreist seit fast acht Tagen ihr Ziel: Gemini 7. Warum hätte ein einziger Zug an diesem Ring die NASA das erste Treffen im All kosten können? {ch00_5.s2 @10.0s ~6.5s `ch00_5:Um`} Um das zu verstehen, gehen wir knapp sieben Wochen zurück. Zu einem Ziel, das vom Himmel verschwindet.

## Ý đồ hình ch00
## ch00
- Hook 0:00-1:40, nhịp nhanh dần tới „Zieht er?“, rồi lặng 1,2 s (màn đen hoặc giữ khung đứng yên, không nhạc).
- Cảnh mở: hình hạng 1 của `qa/hook_rank.json` (dự kiến H01 = I01, Titan II tắt máy trên bệ 19, khói cam). Cảnh mở sạch: không thẻ, không chú thích; đẩy chậm vào chân tên lửa. Chuyển cảnh đầu ở giây 5-8.
- Giây 5-8 trở đi được có thẻ: thẻ mốc „12. Dezember 1965 · Rampe 19“ (F18) đặt ngay sau lần cắt đầu.
- „Wally Schirra, der Kommandant“: I22 (S65-61912, 12/12/1965, Wendt đón Schirra ở phòng trắng đỉnh bệ 19) cắt cận Schirra + thẻ nhân vật „Wally Schirra · Kommandant, 42“ (F66). „Tom Stafford, sein Pilot“: I07 (12/12/1965, Stafford đi sau Schirra ra bệ) cắt cận Stafford + thẻ „Tom Stafford · Pilot, 35“ (F66). Hai thẻ cách nhau ≥ 3 s.
- 0:20-0:37 **sa bàn có chiều sâu** (cách c, 12-15 s, trước 2:00): Titan II cắt từ ảnh thật trên nền 9router, camera hạ dọc thân xuống đuôi, phích cắm đuôi nối bệ (asset 9router có ảnh/bản vẽ tham chiếu, soi „đúng chi tiết“), mũi tên „rời ra = đồng hồ chạy“, đồng hồ buồng lái nhỏ ở góc. Không thẻ thông tin chồng lên sa bàn.
- 0:37-0:53: quay lại I01 (tư liệu thật) với lớp chồng dòng thời gian 0 → 1,2 s (F19) và đồng hồ chạy trong khi tên lửa đứng yên; tối đa 5-6 s lớp chồng.
- 0:53-1:10: tài liệu NASA gốc I15 (chuỗi phóng ghế khỏi bệ) và I14 (hình cắt ghế), camera đẩy vào vòng D; vòng D khoanh bằng Remotion. Câu „Zieht er?“ trên I22 cận mặt Schirra (12/12).
- 1:10-1:40: Gemini 7 trên quỹ đạo (F01 13:16-13:30, F02 36:16-36:33), I09 Borman và Lovell (chưa đặt thẻ, thẻ để ch02). Câu tiêu đề „Warum hätte ein einziger Zug…“ trên I04, giữ dài, không chữ.
- Thẻ tàu „Titan II · 136 Tonnen Treibstoff“ (F17): đặt một lần ở câu „Dort steht eine Titan II“ nếu còn trần lớp chữ, nếu không thì dời sang ch02_5.
- Nhạc: dồn căng từ 0:37, cắt hẳn ở [PAUSE 1.2s].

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

## Tờ ứng viên ch00 (chỉ mục)
# Tờ ứng viên E006 ch00

5 trang cho 9 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 7,130 token ảnh. Khung: file 24.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch00_1.s1 · `ch00_1` · lời 6.0 s (đúng)
> Sonntag, 12. Dezember 1965. Cape Kennedy, Startrampe 19.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- C `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)

## page_01.jpg · ch00_1.s2 · `ch00_1:Eine` · lời 8.9 s (đúng)
> Eine Titan II mit hundertsechsunddreißig Tonnen Treibstoff. Ganz oben, in Gemini 6: Wally Schirra und Tom Stafford.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- C `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)

## page_01.jpg · ch00_1.s3 · `ch00_1:Neun` · lời 2.5 s (đúng)
> Neun Uhr vierundfünfzig: Zündung.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)
- B `I07` I07 ảnh · Gemini 6 prelaunch activity at Cape Kennedy (12 Dec 1965)
- C `I22` I22 ảnh · Wally Schirra prelaunch activity Gemini 6 (12 Dec 1965)

## page_02.jpg · ch00_3.s1 · `ch00_3` · lời 6.2 s (đúng)
> Doch an diesem Morgen fällt er zu früh heraus. Eins Komma zwei Sekunden nach der Zündung.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)

## page_02.jpg · ch00_3.s2 · `ch00_3:Die#2` · lời 4.5 s (đúng)
> Die Rakete steht, die Uhr läuft. Fast zugleich verstummen die Triebwerke.
- A `I01` I01 ảnh · Gemini 6 Titan II shutdown on LC-19 (12 Dec 1965)

## page_03.jpg · ch00_4.s1 · `ch00_4` · lời 6.1 s (đúng)
> Im Cockpit: ein Ring in Form eines D. Ein Zug, und beide Schleudersitze feuern.
- A `I14` I14 ảnh · NASA technical diagram: Use of Gemini ejection seats
- B `I15` I15 ảnh · NASA technical diagram: Gemini ejection sequence of events

## page_03.jpg · ch00_4.s2 · `ch00_4:Nach` · lời 7.4 s (đúng)
> Nach den Regeln muss Schirra jetzt ziehen. Die Uhr sagt: Start. Sein Körper sagt: Wir stehen. Zieht er?
- A `I14` I14 ảnh · NASA technical diagram: Use of Gemini ejection seats
- B `I15` I15 ảnh · NASA technical diagram: Gemini ejection sequence of events

## page_04.jpg · ch00_5.s1 · `ch00_5` · lời 9.8 s (đúng)
> Über ihnen kreist seit fast acht Tagen ihr Ziel: Gemini 7. Warum hätte ein einziger Zug an diesem Ring die NASA das erste Treffen im All kosten können?
- A `F01@796.3` F01 796.3-803.5 s · Tàu vũ trụ có mũi đen, cửa sổ và khoang sau màu trắng · nơi Không gian, rìa sáng của Trái Đất phía sau · hỏng: Hai hình chồng nhau ở khung giữa
- B `F01@803.5` F01 803.5-810.0 s · Tàu mũi đen, khoang trắng, đáy tròn có các nếp tỏa tia · nơi Trên nền Trái Đất và mây · hỏng: Chuyển từ cận cảnh sang toàn cảnh ở khung cuối
- C `F02@2169.4` F02 2176.0-2176.5 s · Nhóm người mặc đồ hè ngước nhìn trời, vài người giơ ống nhòm · nơi Bãi đất cát cạnh ô tô

## page_05.jpg · ch00_5.s2 · `ch00_5:Um` · lời 6.5 s (đúng)
> Um das zu verstehen, gehen wir knapp sieben Wochen zurück. Zu einem Ziel, das vom Himmel verschwindet.
- A `F02@2176.5` F02 2176.5-2182.2 s · Rìa xanh Trái Đất lướt qua, một khoang hình nón hiện dần · nơi Không gian phía trên Trái Đất
- B `F02@2182.2` F02 2182.2-2187.8 s · Khoang hình nón có phần đáy phản sáng, sau đó là mây trên nền xanh · nơi Không gian phía trên Trái Đất
- C `F02@2187.8` F02 2187.8-2193.0 s · Các dải mây trắng lướt qua nền xanh, mép kết cấu ở góc trên phải · nơi Nhìn xuống Trái Đất từ không gian

## Đoạn minh họa (không có trang; Opus viết code minh họa ở phiên riêng)
- ch00_2: c: sa bàn chiều sâu Titan II trên bệ 19, phích cắm đuôi nối bệ, rời ra thì đồng hồ buồng lái chạy (mốc ch00_2.s1)


## Trang tờ ứng viên ch00 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch00/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch00/page_02.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch00/page_03.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch00/page_04.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/razorbill/episodes/E006_gemini6-7/qa/candidates/ch00/page_05.jpg` (~1,700 token)
