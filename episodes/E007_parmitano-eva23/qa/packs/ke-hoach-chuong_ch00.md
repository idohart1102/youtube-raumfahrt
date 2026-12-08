# Gói phiên Opus: ke-hoach-chuong ch00 · E007
Model claude-opus-5-5, mức **high** (roles_v5.opus_sessions). Ước **10,581 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch00 + mốc giọng | 358 |  |
| Ý đồ hình ch00 | 391 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch00 (chỉ mục) | 1,163 |  |
| Lỗi lint mang nghĩa ch00 | 0 | chưa có |
| Cảnh hiện có ch00 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch00 | 6,400 |  |

## Kịch bản ch00 + mốc giọng
### ch00 
[ch00_1] {ch00_1.s1 @0.0s ~14.3s `ch00_1`} Kaltes Wasser kriecht über den Hinterkopf von Luca Parmitano. Er hängt außen an der Internationalen Raumstation ISS, mitten in einem Außenbordeinsatz. Es ist der 16. Juli 2013. Das Wasser läuft nicht ab. {ch00_1.s2 @14.6s ~4.4s `ch00_1:Es#2`} Es klebt an seiner Haut, wandert über die Ohren und legt sich auf die Augen.
[ch00_2] {ch00_2.s1 @0.0s ~6.7s `ch00_2`} Rund anderthalb Liter dringen an diesem Tag in seinen Anzug. So viel, wie in eine große Wasserflasche passt. {ch00_2.s2 @7.3s ~4.7s `ch00_2:Dann`} Dann geht über der Station die Sonne unter, und um ihn herum wird es schwarz. {ch00_2.s3 @12.6s ~7.4s `ch00_2:Das`} Das Wasser schiebt sich über seine Nase. Eine knappe halbe Stunde vorher klingt sein erster Funkspruch noch ruhig.
[O-TON o01]
[ch00_3] {ch00_3.s1 @0.0s ~5.8s `ch00_3`} Ein Astronaut, beinahe ertrunken, an der ISS. Und Parmitano hat recht. {ch00_3.s2 @6.1s ~2.5s `ch00_3:Das`} Das Wasser kommt nicht aus seinem Trinkbeutel.

## Ý đồ hình ch00
## ch00 · Mở đầu
- Cảnh mở = hạng 1 của qa/hook_rank.json (10 ứng viên đều F01, băng thật EVA-23 ngày 16.07.2013), sạch chữ, giữ 5-8 s rồi mới cắt lần đầu.
- Nhịp: cảnh 1 dài, sau đó cắt 3-4 s theo nhịp câu ngắn; tối dần theo lời (I01, I02 sáng → F01 0:07 ánh đỏ tối khi "Sonne geht unter").
- Màu cảm xúc: lạnh, ngột ngạt; hạ bão hòa nhẹ, tăng hạt; âm thanh thở trong mũ rất nhỏ dưới lời (không phải tiếng gốc).
- Câu "über die Ohren … auf die Augen": cận găng tay / kính mũ, máy đẩy chậm vào.
- o01 (~0:40) nghe trên hình F01, phụ đề tiếng gốc; không đặt thẻ nào đè phụ đề.
- Thẻ: chỉ 1 thẻ mốc „16. Juli 2013 · ISS“ (F17), hiện ngay sau lần cắt đầu và trước giây 8, không đè cảnh mở; không thẻ nhân vật ở ch00 (để ch02).
- Thẻ tàu „rund 1,5 Liter“ (F36) không đặt ở ch00 (con số đã ở lời, giữ trần chữ); để chữ dành cho phụ đề o01.
- Câu "Das Wasser kommt nicht aus seinem Trinkbeutel": cắt sang I14 rồi D03, máy lia nhẹ vào vị trí túi uống trên sơ đồ (cài #1).
- Không nhạc dồn; một nhịp lặng ngắn trước khi vào thẻ chương 1.
- Không dùng F03 (EVA-22) hay F05 trong ch00: lời có ngày 16.07.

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
# Tờ ứng viên E007 ch00

4 trang cho 7 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 6,400 token ảnh. Khung: cache 21.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch00_1.s1 · `ch00_1` · lời 14.3 s (đúng)
> Kaltes Wasser kriecht über den Hinterkopf von Luca Parmitano. Er hängt außen an der Internationalen Raumstation ISS, mitten in einem Außenbordeinsatz. Es ist der 16. Juli 2013. Das Wasser läuft nicht ab.
- A `F01@25.9` F01 27.0-27.7 s · Phi hành gia mặc đồ bảo hộ trắng làm việc bên ngoài thân tàu vũ trụ · nơi Bên ngoài trạm vũ trụ · NGẮN
- B `F01@27.7` F01 27.7-33.0 s · Phi hành gia mặc đồ bảo hộ trắng di chuyển bên ngoài thân tàu vũ trụ · nơi Bên ngoài trạm vũ trụ
- C `F01@263.8` F01 264.0-270.0 s · bàn tay phi hành gia di chuyển thao tác trên bề mặt thân tàu vũ trụ · nơi ngoài không gian

## page_02.jpg · ch00_1.s2 · `ch00_1:Es#2` · lời 4.4 s (đúng)
> Es klebt an seiner Haut, wandert über die Ohren und legt sich auf die Augen.
- A `F01@27.7` F01 27.7-33.0 s · Phi hành gia mặc đồ bảo hộ trắng di chuyển bên ngoài thân tàu vũ trụ · nơi Bên ngoài trạm vũ trụ
- B `I01` I01 ảnh · ISS036-E-020862: EVA-23 Spacewalk July 16 2013
- C `I02` I02 ảnh · ISS036-E-019558: EVA-23 Camera 1 July 16 2013

## page_03.jpg · ch00_2.s1 · `ch00_2` · lời 6.7 s (đúng)
> Rund anderthalb Liter dringen an diesem Tag in seinen Anzug. So viel, wie in eine große Wasserflasche passt.
- A `F01@7.1` F01 7.1-14.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I03` I03 ảnh · ISS036-E-019555: EVA-23 Camera 1 July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_03.jpg · ch00_2.s2 · `ch00_2:Dann` · lời 4.7 s (đúng)
> Dann geht über der Station die Sonne unter, und um ihn herum wird es schwarz.
- A `F01@7.1` F01 7.1-14.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I03` I03 ảnh · ISS036-E-019555: EVA-23 Camera 1 July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_03.jpg · ch00_2.s3 · `ch00_2:Das` · lời 7.4 s (đúng)
> Das Wasser schiebt sich über seine Nase. Eine knappe halbe Stunde vorher klingt sein erster Funkspruch noch ruhig.
- A `F01@7.1` F01 7.1-14.0 s · Cụm khoang tàu vũ trụ/trạm không gian ánh đỏ hồng · nơi Ngoài không gian · hỏng: đứng hình, tối, ám đỏ
- B `I03` I03 ảnh · ISS036-E-019555: EVA-23 Camera 1 July 16 2013
- C `I04` I04 ảnh · ISS036-E-019660: EVA-23 Camera 2 July 16 2013

## page_04.jpg · ch00_3.s1 · `ch00_3` · lời 5.8 s (đúng)
> Ein Astronaut, beinahe ertrunken, an der ISS. Und Parmitano hat recht.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `I14` I14 ảnh · JSC2013-E-007948: Luca Parmitano Official Portrait in EMU

## page_04.jpg · ch00_3.s2 · `ch00_3:Das` · lời 2.5 s (đúng)
> Das Wasser kommt nicht aus seinem Trinkbeutel.
- A `D03` D03 ảnh · NASA MIB 2014 Figure 3-1: NASA EMU Pressure Garment and Life Support Diagram
- B `I14` I14 ảnh · JSC2013-E-007948: Luca Parmitano Official Portrait in EMU


## Trang tờ ứng viên ch00 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch00/page_01.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch00/page_02.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch00/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/e007-raumzeugen/episodes/E007_parmitano-eva23/qa/candidates/ch00/page_04.jpg` (~1,300 token)
