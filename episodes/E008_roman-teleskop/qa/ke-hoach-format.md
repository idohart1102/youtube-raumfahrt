# Cách viết phần edl của một chương (E008, v5.9)

Ghi đúng MỘT file `episodes/E008_roman-teleskop/qa/edl_parts/chNN.json` (JSON hợp lệ, UTF-8). Không sửa file nào khác, không chạy lệnh dựng.

## Khuôn
```json
{
 "chapter": "ch01",
 "chapter_bar": {"left": "Jan. 2011", "right": "Aug. 2011"},
 "notes": ["..."],
 "scenes": [ ... ],
 "assets_can_tao": [{"id": "bg_reinraum", "role": "bg|subject", "kind": "9router|real_cutout|nasa3d", "from": "F25 @96.7 (nếu cắt từ ảnh thật)", "prompt": "mô tả ảnh cần tạo (tiếng Anh, nền)", "scenes": ["ch01_s01"]}]
}
```
ch00 không có `chapter_bar` (để null).

## Cảnh
`{"id": "ch01_s01", "ch": "ch01", "at": "<mốc>", "kind": "...", "year": 2011, "why": "một dòng lý do", ...}`
Cảnh kéo dài tới mốc `at` của cảnh sau. Mốc `at`: `"ch01_2"` (đầu đoạn), `"ch01_2:Wort"` (đầu từ), `"…:Wort#2"`, `"o01"` (đầu tiếng gốc), `"o01$"` (cuối), `"ch01"` (đầu chương), thêm `+0.4`/`-0.3` (bắt buộc có phần thập phân). Thứ tự cảnh theo thời gian. Cảnh đầu chương có `at` = `"chNN"` hoặc đoạn đầu của chương. ch00 cảnh đầu `at: "ch00_1"`.
`year` = năm của sự việc lời đang kể.

- `kind: "clip"`: `"src": "F24", "in": 69.9` (giây trong file nguồn, lấy từ tờ ứng viên; đoạn dùng phải nằm gọn trong cảnh danh mục đã xem). Không dùng lại cùng một đoạn giây hai lần.
- `kind: "still"` (ảnh) hoặc `"doc"` (trang tài liệu/bản vẽ): `"src": "F103", "motion": "auto", "anchor": {"x":0.5,"y":0.5}`. Mỗi ảnh dùng 1 lần cả tập. Ảnh tĩnh ≤ 10 s.
- Tiếng gốc (o01…): cảnh có `"at": "o01", "kind": "clip", "src": "<file trong oton.yaml>", "in": <in của oton>, "speaker_shot": true` (xem bảng o-ton bên dưới).
- `kind: "illus"` (minh họa / sa bàn; chỉ đặt ở chỗ ý đồ y_do yêu cầu): `"illus_method": "a|b|c|d"`, `"illus_reason": "..."`, `"illus": {"method": "c", "layers": [{"img":"bg_x","role":"bg","x":0.5,"y":0.5,"w":1.0,"depth":0.3,"pan":18}], "items": [], "callouts": [], "brackets": [], "camera": {"from":{"s":1.0},"to":{"s":1.08}}}`. Ảnh lớp khai bằng id trong `assets_can_tao`. Mỗi cảnh illus ≤ 20 s, khối illus liền nhau ≤ 30 s. Chủ thể cách đáy ≥ 180 px (khung 1920x1080).
- Thẻ: `"infocard": {"type":"person|time|craft","text":"…","at":0.3}` (≤ 10 chữ, tên/ngày/số có trong facts). Chú thích hình: `"caption": "…"` (≤ 10 chữ, ≤ 3 mỗi phút, không trong 8 s đầu). Cảnh có infocard thì không caption.
- Thẻ hook Cấp 1 (ch00, cảnh thứ hai): `"hero": {"kicker":"07.12.2026 · SAN FRANCISCO","head":"300 MILLIONEN STERNE","sub":"Ein Bild · zehn Milliarden Pixel","at":0.3,"pos":"bl"}`.
- Chú thích kỹ thuật (thay mọi chữ đặt tay; cấm tag "text", cấm vòng nét đứt): `"callouts": [{"ax":820,"ay":430,"ex":920,"ey":330,"lx":1060,"text":"HAUPTSPIEGEL","sub":"2,4 m"}]` (đoạn ax→ex chéo đúng 45°, nên |ex-ax| = |ey-ay|; |lx-ex| 40-180; text ≤ 22 ký tự), `"brackets": [{"x":600,"y":200,"w":500,"h":400}]`. Trên cảnh clip/ảnh đặt ở khóa `callouts`/`brackets` của cảnh; trên illus đặt trong `illus`.
- `"stand_in": "<vật/năm thật>"` khi hình đúng loại nhưng khác vật hoặc năm; ≤ 15% thời lượng chương; KHÔNG dùng ở câu có tên riêng hoặc mốc giờ.

## Nhịp (máy chặn)
- ch00: lần chuyển cảnh đầu trong 5,0-6,5 s; cảnh mở = F01 in 2101.4 (hook hạng 1), sạch chữ.
- Không cảnh dưới 1 s; không quá 3 cảnh dưới 2 s liền (trừ `"montage_ok": "lý do"`). Clip 3-10 s là tốt nhất, trên 12 s bị cảnh báo.
- Cảnh đầu mỗi chương (ch01+) ≥ 3,5 s (tên chương).
- Tư liệu thật (clip, ảnh chụp thật đúng sự việc, doc) ≥ 80% thời lượng chương; illus là phần nhỏ.
- Không chữ nguồn/credit trên hình. Không thiết bị hiện đại trong cảnh nói về năm cũ.

## Tiếng gốc (oton.yaml)
```yaml
# Tiếng gốc dùng trong tập (sổ tay A.8, B.2). Khai ở đây rồi đặt [O-TON o01] trong kịch bản.
# src: id nguồn trong footage.yaml. in/dur: giây trong file nguồn. sub: phụ đề tiếng Đức (ngoặc „…“).
# who: người nói · ngày (đã kiểm người nói bằng bản ghi lời gốc, không tin Whisper). mute_music: tắt nhạc khi phát (mặc định true).
# o01:
#   src: F05
#   in: 743.8
#   dur: 1.9
#   sub: „Houston, wir hatten hier ein Problem.“
#   who: Jack Swigert · 13. April 1970
#   speaker_checked: AFJ transcript 55:55:20

o01:
  src: F01a
  in: 5.7
  dur: 12.65
  sub: '„Roman begann als eine Chance: ein 2,4-Meter-Spiegel, den uns unsere Freunde beim National Reconnaissance Office zur Verfügung stellten, in den Händen eines unglaublich talentierten NASA-Teams.“'
  who: Jared Isaacman, NASA-Chef · 7. Dezember 2026
  speaker_checked: 'Bauchbinde NASA-Übertragung AGU 07.12.2026; Originalton „Now, Roman itself began as an opportunity. It was a 2.4-meter mirror made available by our friends at the National Reconnaissance Office and was placed in the hands of an incredibly talented NASA team.“'
  mute_music: true
o02:
  src: F12a
  in: 5.35
  dur: 11.5
  sub: '„Wir mussten die Struktur verändern, damit das Teleskop bei tieferen Temperaturen arbeiten kann. Einfach anstecken und loslegen, das ging nicht.“'
  who: Julie McEnery, Roman-Chefwissenschaftlerin · 29. Juli 2026
  speaker_checked: 'NASA L-30-Briefing GSFC 29.07.2026 (Vorstellung der Runde im Briefing); Originalton „We needed to change some of the structure so that it could operate at lower temperatures. It certainly wasn''t just plug and play.“'
  mute_music: true
o03:
  src: F12a
  in: 18.4
  dur: 12.35
  sub: '„Unser Ingenieurteam sieht es so: Wir haben einen Satz gut getesteter Teile bekommen, mit hoch kalibrierten optischen Systemen.“'
  who: Jackie Townsend, Roman-Projektleiterin · 29. Juli 2026
  speaker_checked: 'NASA L-30-Briefing GSFC 29.07.2026 (Vorstellung der Runde im Briefing); Originalton „I think our engineering team thinks of it as we received a set of well-tested parts that included highly calibrated optical systems.“'
  mute_music: true
o04:
  src: F12b
  in: 4.85
  dur: 5.15
  sub: '„Kurz gesagt: Meines Wissens hat die NASA derzeit keine Pläne dafür.“'
  who: Shawn Domagal-Goldman, NASA-Astrophysik · 29. Juli 2026
  speaker_checked: 'NASA L-30-Briefing GSFC 29.07.2026, Antwort auf die Frage nach dem zweiten Spiegel; Originalton „The short answer is there''s no current plans that NASA has that I''m aware of.“'
  mute_music: true
o05:
  src: F06a
  in: 5.15
  dur: 12.55
  sub: '„Es beginnt mit unserem Sichtfeld: Auf einen Blick sieht Roman mehr als hundertmal so viel Himmel wie Hubble. Aber das ist nicht alles.“'
  who: Julie McEnery, Roman-Chefwissenschaftlerin · 29. August 2026
  speaker_checked: 'NASA Science Briefing KSC 29.08.2026; Originalton „It starts with our field of view. At any instance, Roman will see more than 100 times the amount of sky that Hubble can see. But it''s more than that.“'
  mute_music: true
o06:
  src: F01b
  in: 6.6
  dur: 15.5
  sub: '„Die Sterne blenden unsere Detektoren, wenn wir ihr Licht nicht extrem genau auslöschen: zehn Milliarden Lichtteilchen des Sterns für jedes einzelne, das wir von einer bewohnbaren Welt nebenan einfangen wollen.“'
  who: Shawn Domagal-Goldman, NASA-Astrophysik · 7. Dezember 2026
  speaker_checked: 'Bauchbinde NASA-Übertragung AGU 07.12.2026; Originalton „And the host stars will blind our detectors, unless we cancel that light with extraordinary precision, ultimately blocking out 10 billion photons of light from the star for every single precious photon we want to capture from a potentially habitable world right next door.“'
  mute_music: true
o07:
  src: F01c
  in: 6.15
  dur: 14.4
  sub: '„Und dieses Bild ist ein Monster: nicht eines, nicht vier, sondern 28 Sichtfelder von Roman. Ein Mosaik aus mehr als zehn Milliarden Pixeln.“'
  who: NASA-Präsentation der ersten Bilder · 7. Dezember 2026
  speaker_checked: 'NASA-Übertragung AGU 07.12.2026 (Bild Galaktisches Zentrum); Originalton „And as images go, this one is a monster. It''s not one, not four, but 28 of Roman''s fields of view. A mosaic containing over 10 billion pixels.“'
  speaker_absent: Im Bild ist das Mosaik selbst, die Stimme kommt aus dem Saal.
  mute_music: true
o08:
  src: F04
  in: 98.6
  dur: 12.4
  sub: '„Zehn, neun, acht, sieben, sechs, fünf, vier, drei, zwei, eins, Zündung und Abheben.“'
  who: NASA-Startkommentar · 30. August 2026
  speaker_checked: 'NASA KSC Startaufnahmen 30.08.2026; Originalton „T-minus 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, ignition and liftoff.“'
  speaker_absent: Im Bild ist die startende Rakete, die Stimme ist der Startkommentar.
  mute_music: true
```
