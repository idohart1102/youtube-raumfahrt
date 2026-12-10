# Gói phiên gemini-4-neon-medium: ke-hoach-chuong ch03 · E008
Model gemini-4-neon-medium, mức **medium** (roles_v5.neon_sessions). Ước **18,534 token** / trần 60,000.
Không mở edl.json cả tập, qa/gates.jsonl, log.md, phiếu chấm nguyên file (4.3, 4.5); cần thêm thì xin người chạy máy trích.

| Phần | Ước token | Ghi chú |
|---|---|---|
| Kịch bản ch03 + mốc giọng | 894 |  |
| Ý đồ hình ch03 | 441 |  |
| Sổ tay đạo diễn (craft-playbook H) | 2,269 |  |
| Tờ ứng viên ch03 (chỉ mục) | 2,600 |  |
| Lỗi lint mang nghĩa ch03 | 0 | chưa có |
| Cảnh hiện có ch03 (edl theo chương) | 0 | chưa có |
| Trang tờ ứng viên ch03 | 12,330 |  |

## Kịch bản ch03 + mốc giọng
### ch03 Hubbles Zwilling?
[ch03_1] {ch03_1.s1 @0.0s ~6.4s `ch03_1`} Auf den ersten Blick sieht es so aus. Der Hauptspiegel ist 2,4 Meter groß. Genau wie bei Hubble.
[ch03_2] {ch03_2.s1 @0.0s ~10.5s `ch03_2`} In manchen Videos heißt es deshalb, Roman sei hundertmal stärker als Hubble. Das stimmt so nicht. Roman sieht nicht schärfer. Nicht weiter. Und nicht stärker.
[ch03_3] {ch03_3.s1 @0.0s ~6.9s `ch03_3`} Roman beobachtet vor allem im nahen Infrarot. Das ist Licht knapp jenseits von Rot, das unser Auge nicht mehr sieht. {ch03_3.s2 @7.2s ~7.5s `ch03_3:In#2`} In diesem Bereich ist die Auflösung sehr ähnlich wie bei Hubble. Einzelne Sterne erscheinen also nicht feiner. Der Unterschied liegt woanders. {ch03_3.s3 @15.4s ~6.7s `ch03_3:Julie`} Julie McEnery ist leitende Wissenschaftlerin des Projekts. Am Tag vor dem Start erklärt sie, worum es eigentlich geht.
[O-TON o05]
[ch03_4] {ch03_4.s1 @0.0s ~8.1s `ch03_4`} Das ist der Kern. Nicht mehr Schärfe, sondern mehr Fläche. Die Kamera von Roman erfasst ein Feld von 0,8 mal 0,4 Grad. {ch03_4.s2 @8.1s ~5.0s `ch03_4:Das#2`} Das ist etwas mehr als die Fläche des Vollmonds. In einer einzigen Aufnahme.
[ch03_5] {ch03_5.s1 @0.0s ~6.3s `ch03_5`} Warum ist das so wichtig? Viele Fragen der Astronomie lassen sich nicht an einem einzelnen Objekt beantworten. {ch03_5.s2 @6.5s ~6.0s `ch03_5:Man`} Man braucht Millionen Galaxien, Millionen Sterne, verteilt über große Teile des Himmels. {ch03_5.s3 @12.8s ~4.0s `ch03_5:Mit`} Mit einem kleinen Bildfeld dauert so eine Durchmusterung Jahrzehnte.
[ch03_6] {ch03_6.s1 @0.0s ~9.2s `ch03_6`} Ein Bild hilft. Hubble schaut durch ein Schlüsselloch. Roman schaut durch ein Fenster. Die Schärfe ist dieselbe. Aber Roman sieht das ganze Zimmer.
[ch03_7] {ch03_7.s1 @0.0s ~4.1s `ch03_7`} Dafür sorgt vor allem die Kamera, die die NASA hinter den Spiegel setzt. {ch03_7.s2 @4.4s ~4.9s `ch03_7:18`} 18 Detektoren der Firma Teledyne. Zusammen rund 300 Megapixel.
[ch03_8] {ch03_8.s1 @0.0s ~7.5s `ch03_8`} Und noch etwas unterscheidet die beiden Zwillinge. Der Hauptspiegel von Hubble wiegt 828 Kilogramm. {ch03_8.s2 @7.6s ~5.0s `ch03_8:Der#2`} Der von Roman nur 186. Mehr als viermal leichter.
[ch03_9] {ch03_9.s1 @0.0s ~8.9s `ch03_9`} Ein Teleskop, das in einem Zug riesige Flächen des Himmels abfotografiert, ist genau das, was die Astronomie sich für WFIRST wünscht. {ch03_9.s2 @9.0s ~7.8s `ch03_9:Nur`} Nur der Name WFIRST bleibt nicht. Das Teleskop bekommt den Namen einer Frau, die man die Mutter von Hubble nennt.

## Ý đồ hình ch03
## ch03
- Thanh chương: left „Hubble · 1990“, right „Roman · 2026“.
- ch03_1: đối cảnh Hubble F74 / Roman F16 0:30.6; thẻ tàu Cấp 2 „Roman · Hauptspiegel 2,4 m“ (F18).
- ch03_2: gỡ huyền thoại "100x". Dấu FALSCH (tối đa 1 mỗi tập) nếu dùng thì chỉ ở đây, đặt trên khoảng tối của ảnh F69, không đè Hubble.
- ch03_3: McEnery F06a; thẻ nhân vật „Julie McEnery · Chefwissenschaftlerin Roman“ trước o05.
- **ch03_4 minh họa a (16 s, cảnh minh họa chính của chương)**: trên ảnh thật F103 đặt khung trường nhìn Roman 0,8 × 0,4° và ô Hubble nhỏ cùng tỉ lệ (0,056 × 0,056°), rồi đĩa Trăng tròn cùng tỉ lệ cạnh đó. Nhãn bằng `callouts` „ROMAN · 0,8 × 0,4°“, „HUBBLE“, „VOLLMOND“. Tỉ lệ phải đúng số F21; khung cách đáy ≥ 180 px.
- ch03_5: F101, F105, F01 29:43 (bay qua cụm thiên hà) — ý "nhiều đối tượng một lần chụp".
- ch03_6: không dựng mặt nạ lỗ khóa (đã có minh họa ở ch03_4); F110 Carina toàn cảnh rồi F01 9:32.8 lùi ra: hình tự nói "cửa sổ".
- ch03_7: ô máy dò xanh tím F01 0:45.8, F24 0:51.4; thẻ tàu „Wide Field Instrument · 18 Detektoren“ (F23).
- ch03_8: gương Hubble lịch sử F64 / gương Roman F25 1:33.2; thẻ Cấp 2 „Hauptspiegel · 828 kg vs. 186 kg“ (F22).
- ch03_9: hình WFIRST F29 0:17.9, F30 (Goddard 2019), dẫn vào tên chương 4.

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

## Tờ ứng viên ch03 (chỉ mục)
# Tờ ứng viên E008 ch03

9 trang cho 17 mốc (1 mốc lời × ≤ 3 ứng viên × 3 khung, khung 470 px), ước 12,330 token ảnh. Khung: file 44.
Chọn: ghi cho mỗi mốc mã cảnh (hoặc A/B/C), điểm vào/ra trong cảnh nếu cần, lý do một dòng. Cần thêm: `candidates.py <mã> --more <mốc>`; đọc chữ nhỏ: `--zoom <mốc>/<A|B|C>/<1-3>`.

## page_01.jpg · ch03_1.s1 · `ch03_1` · lời 6.4 s (đúng)
> Auf den ersten Blick sieht es so aus. Der Hauptspiegel ist 2,4 Meter groß. Genau wie bei Hubble.
- A `F16@30.6` F16 30.6-38.0 s · Cụm thiết bị cao phủ đen giữa các sàn nâng đỏ · nơi Phòng sạch, nhìn từ trên cao
- B `F74` F74 ảnh · STS-31 Hubble Space Telescope (HST) pre-deployment procedures aboard OV-103 (1990-04-24; s31-76-023)

## page_02.jpg · ch03_2.s1 · `ch03_2` · lời 10.5 s (đúng)
> In manchen Videos heißt es deshalb, Roman sei hundertmal stärker als Hubble. Das stimmt so nicht. Roman sieht nicht schärfer. Nicht weiter. Und nicht stärker.
- A `F29@86.8` F29 86.8-94.4 s · Mô hình kính thiên văn với các tấm pin tím và thân hình trụ · nơi Không gian mô phỏng · hỏng: Hình tinh vân còn chồng lên mô hình ở đầu cảnh
- B `F69` F69 ảnh · History of Hubble Space Telescope (HST) (1990-04-25; 9015550)

## page_03.jpg · ch03_3.s1 · `ch03_3` · lời 6.9 s (đúng)
> Roman beobachtet vor allem im nahen Infrarot. Das ist Licht knapp jenseits von Rot, das unser Auge nicht mehr sieht.
- A `F06@360.0*` F06 360.0-365.1 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@377.7*` F06 377.7-383.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F102` F102 ảnh · Roman First Image: Fornax A galaxy (2026-12-07)

## page_03.jpg · ch03_3.s2 · `ch03_3:In#2` · lời 7.5 s (đúng)
> In diesem Bereich ist die Auflösung sehr ähnlich wie bei Hubble. Einzelne Sterne erscheinen also nicht feiner. Der Unterschied liegt woanders.
- A `F06@360.0*` F06 360.0-365.1 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@377.7*` F06 377.7-383.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F102` F102 ảnh · Roman First Image: Fornax A galaxy (2026-12-07)

## page_03.jpg · ch03_3.s3 · `ch03_3:Julie` · lời 6.7 s (đúng)
> Julie McEnery ist leitende Wissenschaftlerin des Projekts. Am Tag vor dem Start erklärt sie, worum es eigentlich geht.
- A `F06@360.0*` F06 360.0-365.1 s · (chưa có danh mục cảnh) · chưa có danh mục
- B `F06@377.7*` F06 377.7-383.0 s · (chưa có danh mục cảnh) · chưa có danh mục
- C `F102` F102 ảnh · Roman First Image: Fornax A galaxy (2026-12-07)

## page_04.jpg · ch03_4.s1 · `ch03_4` · lời 8.1 s (đúng)
> Das ist der Kern. Nicht mehr Schärfe, sondern mehr Fläche. Die Kamera von Roman erfasst ein Feld von 0,8 mal 0,4 Grad.
- A `F106` F106 ảnh · Roman First Image: dark matter search in Abell 3128 (2026-12-07)

## page_04.jpg · ch03_4.s2 · `ch03_4:Das#2` · lời 5.0 s (đúng)
> Das ist etwas mehr als die Fläche des Vollmonds. In einer einzigen Aufnahme.
- A `F106` F106 ảnh · Roman First Image: dark matter search in Abell 3128 (2026-12-07)

## page_05.jpg · ch03_5.s1 · `ch03_5` · lời 6.3 s (đúng)
> Warum ist das so wichtig? Viele Fragen der Astronomie lassen sich nicht an einem einzelnen Objekt beantworten.
- A `F01@1783.2` F01 1783.2-1791.0 s · Khung ảnh lướt qua quầng sáng của một thiên hà lớn rồi tiến vào vùng nhiều thiên hà nhỏ · nơi Trường ảnh cụm thiên hà Abell 3128
- B `F101` F101 ảnh · Roman First Image: Abell 3128 galaxy cluster (2026-12-07)
- C `F105` F105 ảnh · Roman First Image: galaxy in flux (2026-12-07)

## page_05.jpg · ch03_5.s2 · `ch03_5:Man` · lời 6.0 s (đúng)
> Man braucht Millionen Galaxien, Millionen Sterne, verteilt über große Teile des Himmels.
- A `F01@1783.2` F01 1783.2-1791.0 s · Khung ảnh lướt qua quầng sáng của một thiên hà lớn rồi tiến vào vùng nhiều thiên hà nhỏ · nơi Trường ảnh cụm thiên hà Abell 3128
- B `F101` F101 ảnh · Roman First Image: Abell 3128 galaxy cluster (2026-12-07)
- C `F105` F105 ảnh · Roman First Image: galaxy in flux (2026-12-07)

## page_05.jpg · ch03_5.s3 · `ch03_5:Mit` · lời 4.0 s (đúng)
> Mit einem kleinen Bildfeld dauert so eine Durchmusterung Jahrzehnte.
- A `F01@1783.2` F01 1783.2-1791.0 s · Khung ảnh lướt qua quầng sáng của một thiên hà lớn rồi tiến vào vùng nhiều thiên hà nhỏ · nơi Trường ảnh cụm thiên hà Abell 3128
- B `F101` F101 ảnh · Roman First Image: Abell 3128 galaxy cluster (2026-12-07)
- C `F105` F105 ảnh · Roman First Image: galaxy in flux (2026-12-07)

## page_06.jpg · ch03_6.s1 · `ch03_6` · lời 9.2 s (đúng)
> Ein Bild hilft. Hubble schaut durch ein Schlüsselloch. Roman schaut durch ein Fenster. Die Schärfe ist dieselbe. Aber Roman sieht das ganze Zimmer.
- A `F01@572.8` F01 572.8-580.3 s · Tinh vân xanh sáng ở giữa, bao quanh là mây bụi nhiều màu và sao · nơi Không gian
- B `F110` F110 ảnh · Roman First Image: Carina Nebula (2026-12-07)

## page_07.jpg · ch03_7.s1 · `ch03_7` · lời 4.1 s (đúng)
> Dafür sorgt vor allem die Kamera, die die NASA hinter den Spiegel setzt.
- A `F01@45.8` F01 45.8-47.8 s · Bàn tay đeo găng thao tác trên cụm ô vuông xanh tím dưới đèn chiếu. · nơi Phòng sạch. · NGẮN
- B `F24@51.4` F24 51.4-55.6 s · Cụm ô phản chiếu xanh lam và người mặc đồ phòng sạch chỉnh thiết bị đeo đầu · nơi Phòng sạch

## page_07.jpg · ch03_7.s2 · `ch03_7:18` · lời 4.9 s (đúng)
> 18 Detektoren der Firma Teledyne. Zusammen rund 300 Megapixel.
- A `F01@45.8` F01 45.8-47.8 s · Bàn tay đeo găng thao tác trên cụm ô vuông xanh tím dưới đèn chiếu. · nơi Phòng sạch. · NGẮN
- B `F24@51.4` F24 51.4-55.6 s · Cụm ô phản chiếu xanh lam và người mặc đồ phòng sạch chỉnh thiết bị đeo đầu · nơi Phòng sạch

## page_08.jpg · ch03_8.s1 · `ch03_8` · lời 7.5 s (đúng)
> Und noch etwas unterscheidet die beiden Zwillinge. Der Hauptspiegel von Hubble wiegt 828 Kilogramm.
- A `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN
- B `F64` F64 ảnh · History of Hubble Space Telescope (HST) (1979-03-01; 7995584)

## page_08.jpg · ch03_8.s2 · `ch03_8:Der#2` · lời 5.0 s (đúng)
> Der von Roman nur 186. Mehr als viermal leichter.
- A `F25@93.2` F25 93.2-95.1 s · Cận cảnh ống trụ đen trước mặt gương phản chiếu · nơi Khoang lắp ráp kính thiên văn · NGẮN
- B `F64` F64 ảnh · History of Hubble Space Telescope (HST) (1979-03-01; 7995584)

## page_09.jpg · ch03_9.s1 · `ch03_9` · lời 8.9 s (đúng)
> Ein Teleskop, das in einem Zug riesige Flächen des Himmels abfotografiert, ist genau das, was die Astronomie sich für WFIRST wünscht.
- A `F29@17.9` F29 17.9-25.5 s · Mô hình kính thiên văn chuyển thành sơ đồ quang học xanh, các bộ phận tách ra · nơi Nền đồ họa đen
- B `F30@0.0` F30 0.0-6.3 s · Cụm thiết bị có tấm ốp vàng và bảng WFIRST · nơi Nhà xưởng · hỏng: Chồng hình khi chuyển cảnh
- C `F30@6.3` F30 6.3-8.0 s · Phụ nữ mặc sơ mi có logo NASA đang nói, cạnh bảng WFIRST · nơi Nhà xưởng

## page_09.jpg · ch03_9.s2 · `ch03_9:Nur` · lời 7.8 s (đúng)
> Nur der Name WFIRST bleibt nicht. Das Teleskop bekommt den Namen einer Frau, die man die Mutter von Hubble nennt.
- A `F29@17.9` F29 17.9-25.5 s · Mô hình kính thiên văn chuyển thành sơ đồ quang học xanh, các bộ phận tách ra · nơi Nền đồ họa đen
- B `F30@0.0` F30 0.0-6.3 s · Cụm thiết bị có tấm ốp vàng và bảng WFIRST · nơi Nhà xưởng · hỏng: Chồng hình khi chuyển cảnh
- C `F30@6.3` F30 6.3-8.0 s · Phụ nữ mặc sơ mi có logo NASA đang nói, cạnh bảng WFIRST · nơi Nhà xưởng


## Trang tờ ứng viên ch03 (đọc từng ảnh bằng công cụ đọc ảnh)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_01.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_02.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_03.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_04.jpg` (~730 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_05.jpg` (~1,700 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_06.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_07.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_08.jpg` (~1,300 token)
- `/Users/admin/orca/workspaces/8. niche Raumfahrt/ep-e008-roman/episodes/E008_roman-teleskop/qa/candidates/ch03/page_09.jpg` (~1,700 token)
