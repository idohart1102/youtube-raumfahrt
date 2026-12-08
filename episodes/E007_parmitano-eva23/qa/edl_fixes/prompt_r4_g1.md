You are Opus 5.5 High doing the FINAL Round 4 polish for 33 remaining failed scenes in E007 (r4_g1).
We already have 172/238 scenes PASSED and 90.1% real footage!

STRATEGY TO GET 100% PASS ON THIS FINAL ROUND:
1. Return ONLY a single valid JSON object mapping scene_id -> complete updated scene dict. No markdown fences, no commentary.
2. Preserve `id`, `at`, `ch` (if present), and `oton` (if present).
3. For EVERY unfilmable moment where GPT explicitly asked for a diagram/schematic/timeline ("dùng sơ đồ minh họa / dòng thời gian / sa bàn") — such as drink bag, LCVG cooling tubes, safety valve, 26m tether, orbital sunset 13:09 UTC, lost comms 13:08 UTC, airlock repressurization, squeezing Cassidy glove, ALCLR filter flow, 8 blocked holes, normalization of deviance warning lights, Kopra 2016 / Maurer 2022 water bubble, EVA-pause timeline — CONVERT TO A CLEAN `kind: "illus"` REMOTION DIAGRAM (`illus_method: "c"` or `"a"`, `depth: true`) using our ALREADY-PASSED background & sabaan assets listed below + crisp German vector labels/arrows/timelines!
   - IMPORTANT: Never put more than 2 `illus` scenes back-to-back (keep every contiguous illus block <= 25s) and keep at least half of your scenes as real `still`/`doc` so total real footage stays >= 76%!
4. For filmable real events where we HAVE the exact verified photo/doc in your exclusive pool below (`I191`/`I192` Parmitano Columbus, `I187`–`I190` Gerst EVA-27, `I158`–`I162`/`I174`–`I181` EVA-23, `I163`–`I165` Dec 2013 EVA-24/25, `I170` Parmitano AMS-02, `D06` Chris Hansen signature, `D07` Normalization of Deviance, `D14` 8-hole drum, etc.), use `kind: "still"` (`motion: "auto"`, accurate `year`, `anchor: {"x": 0.5, "y": 0.2}` for people) or `kind: "doc"` (`focus: {"at": <scene at>, "x": 0.5, "y": 0.45, "scale": 2.5}`).
   - Each photo/doc ID used AT MOST ONCE!
   - Locked doc counts per chapter (max 2 total per chapter!): {'ch00': 1, 'ch01': 2, 'ch06': 1, 'ch07': 2, 'ch08': 2, 'ch09': 2}.
5. For `ch09_s19`: move HAP highlight circle directly onto the off-white pad at nape (`x: 740, y: 650, r: 52`) and `"Saugpolster"` label outside helmet (`x: 400, y: 650`).
   For `ch09_s20`: move `"Schnorchel"` pointer line directly to the snorkel tip in front of mouth (`x: 1130, y: 590`) and highlight tube from torso up to mouth.
6. NEVER put misleading `infocard` timestamps on generic photos; put exact timestamps (`13:08 UTC`, `13:09 UTC`, `13:26 UTC`, `Oktober 2022`, `15. Januar 2016`) on clean `kind: "illus"` timeline/diagram scenes!

ALREADY-PASSED AI ASSETS (you MAY reuse these in `kind: "illus"` scenes!):
- Backgrounds (role: "bg"): `bg01` (dark steel-blue space), `bg02` (stylized night Earth orbit), `bg03` (dark slate grid), `bg_ch08` (dark engineering blueprint grid), `e007_ch02_nbl_bg` (underwater NBL pool), `e007_ch02_nbl_hull_bg` (underwater ISS hull + handrails), `e007_ch02_bayern_bg` (stylized Bavaria/Germany night map).
- Cutout subjects (role: "bg" or "fg"): `sub01` (EMU helmet cutaway nape water), `sub02` (EMU helmet cutaway face water), `sub03` (glass + droplet), `sub05` (ISS US segment Quest-Unity-Destiny dark), `sub06` (post-2013 EMU helmet cutaway with HAP & snorkel), `sub_ch08a` (FPS vertical 3-tier cutaway), `sub_ch08b` (separator drum 8 holes), `e007_ch02_nbl_iss_mockup` (3-module ISS pool mockup), `e007_ch02_emu_glove` (EMU Phase VI glove on yellow rail).


Sample valid `illus` object:
{"method": "c", "layers": [{"img": "bg01", "role": "bg", "x": 0.5, "y": 0.5, "w": 1.0, "h": 1.0, "depth": 0.3, "pan": 30}, {"img": "sub03", "role": "bg", "x": 0.51, "y": 0.5, "w": 0.56, "h": 0.664, "depth": 1.2, "pan": 40}], "items": [{"tag": "circle", "x": 1010, "y": 540, "r": 175, "at": "ch01_2:Kraft", "dur": 1.0, "color": "ice", "width": 3, "dashed": true, "grow": true}, {"tag": "path", "d": "M1010,330 L1010,372 M992,354 L1010,372 L1028,354", "at": "ch01_2:Kraft+0.3", "dur": 0.6, "color": "ice", "width": 3}, {"tag": "path", "d": "M1010,750 L1010,708 M992,726 L1010,708 L1028,726", "at": "ch01_2:Kraft+0.4", "dur": 0.6, "color": "ice", "width": 3}, {"tag": "path", "d": "M1220,540 L1178,540 M1196,522 L1178,540 L1196,558", "at": "ch01_2:Kraft+0.5", "dur": 0.6, "color": "ice", "width": 3}, {"tag": "text", "x": 1010, "y": 850, "text": "Oberflächenspannung", "size": 46, "font": "sans", "anchor": "middle", "at": "ch01_2:Oberflächenspannung", "dur": 0.8, "color": "white"}, {"tag": "path", "d": "M760,420 C800,470 815,520 830,540", "at": "ch01_2:Fensterscheibe", "dur": 0.9, "color": "ice", "width": 3}], "camera": {"from": {"x": 0, "y": 0, "s": 1.0, "tilt": 0}, "to": {"x": -20, "y": 0, "s": 1.1, "tilt": 8}}}

## FAILED SCENES IN r4_g1 (33 scenes)
[
  {
    "id": "s117",
    "ch": "ch02",
    "current": {
      "id": "s117",
      "at": "ch02_1:ESA",
      "kind": "still",
      "src": "I76",
      "year": 2013,
      "motion": "auto",
      "why": "I76 EVA 22 preparations (ISS036E017492, NASA PD 2013); stand-in for ESA basic training at Köln."
    },
    "gpt_issue": "[major] Khung là ảnh chuẩn bị EVA 22 trên ISS năm 2013, không phải cảnh Luca bắt đầu khóa huấn luyện cơ bản của ESA tại Köln.",
    "gpt_fix": "Đổi sang tư liệu khóa huấn luyện cơ bản của Luca hoặc hình Trung tâm Phi hành gia châu Âu tại Köln đúng giai đoạn."
  },
  {
    "id": "s402",
    "ch": "ch02",
    "current": {
      "id": "s402",
      "at": "ch02_2",
      "kind": "still",
      "src": "I156",
      "year": 2013,
      "why": "F09@0.0: biographical segment; stand-in for six ESA 2009 astronauts meeting at EAC Köln-Porz.",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh năm 2013 cho thấy Luca ký tên, không phải nhóm sáu học viên tại Köln; đến câu giới thiệu Alexander, hình vẫn là Luca.",
    "gpt_fix": "Dùng ảnh khóa phi hành gia ESA tuyển năm 2009 tại Köln, rồi cắt sang đúng Alexander Gerst khi lời gọi tên anh."
  },
  {
    "id": "s329",
    "ch": "ch02",
    "current": {
      "id": "s329",
      "at": "ch02_3",
      "kind": "still",
      "src": "I116",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "I116 Parmitano at work in airlock (EVA 22, NASA PD 2013); stand-in for pool training with Hervé Stevenin."
    },
    "gpt_issue": "[major] Khung cho thấy Luca cạnh các bộ đồ EVA trong khoang, không phải buổi tập dưới nước tại Köln mà lời đang kể.",
    "gpt_fix": "Dùng tư liệu Luca tập EVA tại bể huấn luyện ở Köln; ưu tiên cảnh có Hervé Stevenin khi lời nhắc đến ông."
  },
  {
    "id": "s371",
    "ch": "ch02",
    "current": {
      "id": "s371",
      "ch": "ch02",
      "at": "ch02_4",
      "kind": "still",
      "src": "I155",
      "year": 2013,
      "motion": "auto",
      "why": "I155 Soyuz TMA-09M liftoff (jsc2013e048424, NASA PD 2013); matches 'Am 28. Mai 2013 startet er'."
    },
    "gpt_issue": "[major] Khung là Karen Nyberg ký tên. Cô thuộc đúng tổ bay, nhưng ảnh không cho thấy Luca hay vụ phóng Soyuz TMA-09M ngày 28/5/2013.",
    "gpt_fix": "Cắt sang tư liệu vụ phóng Soyuz TMA-09M ngày 28/5/2013 đúng lúc lời nêu ngày phóng."
  },
  {
    "id": "s078",
    "ch": "ch02",
    "current": {
      "id": "s078",
      "at": "ch02_4:Ein",
      "kind": "still",
      "src": "I35",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "I35 Parmitano in Node 1 (ISS036E019775, NASA PD 2013); stand-in for experiments in Columbus module."
    },
    "gpt_issue": "[minor] Ảnh cho thấy Parmitano với các gói thức ăn, không minh họa công việc thí nghiệm hay xác lập địa điểm là phòng lab Columbus.",
    "gpt_fix": "Thay bằng ảnh tư liệu Parmitano làm thí nghiệm trong Columbus, hoặc ảnh bên trong Columbus có thiết bị thí nghiệm."
  },
  {
    "id": "s298",
    "ch": "ch03",
    "current": {
      "id": "s298",
      "at": "ch03_2:Und",
      "kind": "still",
      "src": "I70",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "I70 Parmitano and Cassidy in Airlock (ISS036E007508, NASA PD 2013); both in frame for dialogue."
    },
    "gpt_issue": "[minor] Ảnh đúng Parmitano và Cassidy, nhưng họ đang ở trong ISS, không phải lúc trao đổi qua bộ đàm ngoài trạm. Thanh giờ EVA dễ khiến người xem hiểu nhầm thời điểm chụp.",
    "gpt_fix": "Thay bằng tư liệu EVA ngày 16.07.2013 có hai người, hoặc giữ ảnh và ghi ngày chụp đã xác minh từ hồ sơ NASA."
  },
  {
    "id": "s381",
    "ch": "ch03",
    "current": {
      "id": "s381",
      "at": "ch03_4",
      "kind": "still",
      "src": "I176",
      "year": 2013,
      "motion": "auto",
      "why": "I176 jsc2013e066469 (eva23_more, NASA PD 2013); stand-in for Cassidy approaching Luca to check visor."
    },
    "gpt_issue": "[major] Khung là phòng điều khiển, trong khi lời kể Cassidy tiến đến chỗ Parmitano ngoài ISS và nhìn qua kính mũ để thấy nước.",
    "gpt_fix": "Dùng tư liệu EVA ngày 16/7/2013 cho thấy Cassidy tiếp cận hoặc kiểm tra mũ Parmitano; nếu không có, dùng sơ đồ minh họa rõ hai người."
  },
  {
    "id": "s382",
    "ch": "ch03",
    "current": {
      "id": "s382",
      "at": "ch03_4:Parmitano",
      "kind": "still",
      "src": "I177",
      "year": 2013,
      "motion": "auto",
      "why": "I177 jsc2013e066473 (eva23_more, NASA PD 2013); stand-in for Parmitano emptying drink bag."
    },
    "gpt_issue": "[major] Khung cho thấy một người trong phòng điều khiển, không phải Parmitano đang ở ngoài ISS và hút cạn túi nước để loại trừ nghi vấn.",
    "gpt_fix": "Dùng khung EVA đã xác minh là Parmitano, hoặc sơ đồ minh họa rõ túi và ống uống nếu không có hình ghi lại thao tác."
  },
  {
    "id": "ch06_s14",
    "ch": "ch03",
    "current": {
      "id": "ch06_s14",
      "at": "ch03_5:Um",
      "kind": "clip",
      "src": "F01",
      "in": 490.9,
      "year": 2013,
      "why": "F01@490.9: hands with spacesuit component; stand-in for 13:00 UTC discussion about cooling garment."
    },
    "gpt_issue": "[major] Cả bốn khung cho thấy tổ bay thao tác với bộ đồ trong khoang, không phải lúc Parmitano nêu nghi vấn về áo làm mát lúc 13:00.",
    "gpt_fix": "Đổi sang hình EVA năm 2013 đúng thời điểm Parmitano gọi về Houston; chuyển clip trong khoang sang đoạn kể việc tiếp nhận sau EVA."
  },
  {
    "id": "s384",
    "ch": "ch03",
    "current": {
      "id": "s384",
      "at": "ch03_6:Durch",
      "kind": "still",
      "src": "I179",
      "year": 2013,
      "motion": "auto",
      "why": "I179 jsc2013e066476 (eva23_more, NASA PD 2013); stand-in for cooling tubes 'diese Schläuche'."
    },
    "gpt_issue": "[major] Lời chỉ vào «những ống này», nhưng khung chỉ có ba người trong phòng điều khiển, không có ống làm mát.",
    "gpt_fix": "Thay bằng ảnh cận áo làm mát đúng loại hoặc sơ đồ chỉ rõ nước lưu thông qua các ống để mang nhiệt đi."
  },
  {
    "id": "s362",
    "ch": "ch03",
    "current": {
      "id": "s362",
      "at": "ch03_6:Kalt#2",
      "kind": "still",
      "src": "I118",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "I118 Cassidy in Airlock (EVA 22, NASA PD 2013); stand-in for cooling circuit investigation lead."
    },
    "gpt_issue": "[major] Khung trong khoang ISS không cho thấy túi nước uống hay vòng làm mát, nên bỏ lỡ bước ngoặt từ giả thuyết này sang giả thuyết kia.",
    "gpt_fix": "Dùng sơ đồ phân biệt túi nước uống với vòng làm mát của bộ đồ EVA, thể hiện vòng làm mát là nghi vấn lúc đó, chưa phải kết luận."
  },
  {
    "id": "s403",
    "ch": "ch03",
    "current": {
      "id": "s403",
      "at": "ch03_6:Houston",
      "kind": "still",
      "src": "I171",
      "year": 2022,
      "why": "F09@23.8: interview setting; stand-in for Houston asking about radio status during EVA-23.",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung EVA năm 2022 có cờ Đức bị chen vào diễn biến liên lạc của sự cố Parmitano năm 2013; thanh thời gian nối liền khiến ảnh dễ bị hiểu là cùng sự kiện.",
    "gpt_fix": "Đổi sang tư liệu EVA hoặc phòng điều khiển đúng sự cố năm 2013, đồng thời sửa năm sự kiện trong metadata."
  },
  {
    "id": "s386",
    "ch": "ch03",
    "current": {
      "id": "s386",
      "at": "ch03_7:Und",
      "kind": "still",
      "src": "I185",
      "year": 2013,
      "motion": "auto",
      "why": "I185 EVA 22 (eva22_more, NASA PD 2013); stand-in for water spreading forward inside helmet."
    },
    "gpt_issue": "[major] Khung cho thấy bộ đồ mang cờ Mỹ và không xác nhận đó là Parmitano; hình dễ bị hiểu là chính anh khi lời kể nước đang bò về phía trước trong mũ.",
    "gpt_fix": "Dùng tư liệu đã xác minh là Parmitano trong đúng EVA, hoặc sơ đồ mặt cắt mũ minh họa hướng nước di chuyển."
  },
  {
    "id": "s124",
    "ch": "ch04",
    "current": {
      "id": "s124",
      "at": "ch04_1",
      "kind": "still",
      "src": "I123",
      "year": 2009,
      "anchor": {
        "x": 0.5,
        "y": 0.25
      },
      "motion": "auto",
      "why": "David Korth im FCR-1 (ULF2 2009 NASA PD); einziges verfügbares Bild von Korth, Jahr weicht ab"
    },
    "gpt_issue": "[major] Khung là ảnh tập thể phòng điều khiển năm 2009, không nhận ra David Korth; lời kể quyết định kết thúc EVA năm 2013.",
    "gpt_fix": "Dùng tư liệu phòng điều khiển của chính ca EVA ngày 16/7/2013, ưu tiên khung thấy rõ David Korth ở bàn giám đốc bay; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s307",
    "ch": "ch04",
    "current": {
      "id": "s307",
      "at": "ch04_1:Am+1.6",
      "kind": "still",
      "src": "I122",
      "year": 2008,
      "anchor": {
        "x": 0.5,
        "y": 0.25
      },
      "motion": "auto",
      "why": "Shane Kimbrough am aft FD (STS-126 2008 NASA PD); einziges verfügbares Bild von Kimbrough"
    },
    "gpt_issue": "[major] Khung nội thất tàu năm 2008 không khớp lời giới thiệu Shane Kimbrough đang làm Capcom ở phòng điều khiển mặt đất trong EVA năm 2013.",
    "gpt_fix": "Thay bằng tư liệu đã xác minh có Kimbrough tại bàn Capcom của ca EVA; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s110",
    "ch": "ch04",
    "current": {
      "id": "s110",
      "at": "ch04_3:Cassidy",
      "kind": "still",
      "src": "I110",
      "year": 2011,
      "motion": "auto",
      "why": "ISS-Traversen und Kühlmodule (2011 NASA PD); kein verifiziertes Bild von Cassidy am Z1 während EVA-23"
    },
    "gpt_issue": "[major] Khung toàn ISS năm 2011 không cho thấy Cassidy thu dọn tại giàn Z1 trong EVA năm 2013.",
    "gpt_fix": "Dùng footage đúng ca EVA hoặc sơ đồ ISS chỉ vị trí Z1; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s327",
    "ch": "ch04",
    "current": {
      "id": "s327",
      "at": "ch04_4",
      "kind": "still",
      "src": "I111",
      "year": 2011,
      "motion": "auto",
      "why": "ISS-Solarmodule und Traversen (2011 NASA PD); kein Bildmaterial vom Rückweg bei EVA-23"
    },
    "gpt_issue": "[major] Khung ISS năm 2011 không thể hiện Parmitano bắt đầu di chuyển lúc 13:06 trong EVA năm 2013; góc toàn trạm còn lặp bố cục s110.",
    "gpt_fix": "Dùng footage EVA đúng mốc 13:06 UTC hoặc sơ đồ chỉ hướng Parmitano di chuyển; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s336",
    "ch": "ch04",
    "current": {
      "id": "s336",
      "at": "ch04_4:Er",
      "kind": "still",
      "src": "I151",
      "year": 2006,
      "motion": "auto",
      "why": "ISS mit Quest von außen (2006 NASA PD); zeigt Außenstruktur mit Handgriffen, kein verifizierter EVA-23-Clip"
    },
    "gpt_issue": "[major] Khung năm 2006 cho thấy một phi hành gia khác ở trong khoang, không phải Parmitano lần theo các tay vịn bên ngoài ISS.",
    "gpt_fix": "Thay bằng footage Parmitano di chuyển ngoài ISS trong EVA ngày 16/7/2013; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s145",
    "ch": "ch04",
    "current": {
      "id": "s145",
      "at": "ch04_4:Eine",
      "kind": "still",
      "src": "I152",
      "year": 2001,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "13:08 UTC · Funk gestört",
        "at": 2.6,
        "dur": 3.0
      },
      "why": "Quest-Schleuse an ISS (STS-104 2001 NASA PD); Meilenstein 13:08 UTC aus der Erzählung, kein passendes EVA-23-Bildmaterial"
    },
    "gpt_issue": "[major] Khung ngoài ISS và ô năm sự kiện đều ghi 2001, nhưng mốc mất liên lạc 13:08 UTC ở đoạn này thuộc sự cố EVA của Parmitano năm 2013. Thẻ giờ khiến ảnh cũ dễ bị hiểu là tư liệu đúng lúc.",
    "gpt_fix": "Sửa năm sự kiện thành 2013. Dùng tư liệu đúng EVA cho chi tiết dây an toàn; nếu không có hình đúng lúc liên lạc chập chờn, đặt mốc 13:08 UTC trên đồ họa dòng thời gian."
  },
  {
    "id": "s107",
    "ch": "ch04",
    "current": {
      "id": "s107",
      "at": "ch04_5:Um#2",
      "kind": "still",
      "src": "I81",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "13:09 UTC · Erdschatten",
        "at": 0.1,
        "dur": 3.2
      },
      "why": "Erde von ISS-Cupola (ISS042E099123 NASA PD); Meilenstein 13:09 UTC, kein Bild des tatsächlichen Schatteneintritts"
    },
    "gpt_issue": "[major] Ảnh Cupola ISS042 thuộc giai đoạn 2014–2015, nhưng thẻ 13:09 UTC khiến khung trông như tư liệu ghi đúng lúc Mặt Trời lặn trong sự cố năm 2013.",
    "gpt_fix": "Thay bằng tư liệu đúng thời điểm nếu có, hoặc chuyển mốc 13:09 UTC sang sơ đồ ISS đi vào bóng Trái Đất."
  },
  {
    "id": "s096",
    "ch": "ch05",
    "current": {
      "id": "s096",
      "ch": "ch05",
      "at": "ch05_1",
      "kind": "still",
      "src": "I79",
      "year": 2013,
      "motion": "auto",
      "reason": "Erde von ISS-Cupola (ISS039E005387 NASA PD); Kapitelöffnung zum Erdschatten, kein direktes Bildmaterial"
    },
    "gpt_issue": "[major] Ảnh Cupola ISS039 thuộc năm 2014, không phải 2013; khung nhìn ra Trái Đất sáng cũng không cho thấy trạm đi vào bóng tối.",
    "gpt_fix": "Dùng tư liệu đúng lúc ISS vào bóng Trái Đất, hoặc dựng sơ đồ ranh giới sáng–tối theo mốc 13:09 UTC."
  },
  {
    "id": "s091",
    "ch": "ch05",
    "current": {
      "id": "s091",
      "ch": "ch05",
      "at": "ch05_1:dreht",
      "kind": "still",
      "src": "I52",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "reason": "Parmitano im EMU (JSC2013E002343 NASA PD); zeigt Raumanzug, kein Bild der Kopfüber-Drehung bei EVA-23"
    },
    "gpt_issue": "[major] Đúng Parmitano, nhưng khung là cảnh anh mặc đồ tập trên mặt đất, không phải lúc anh xoay người treo ngược bên ngoài ISS.",
    "gpt_fix": "Dùng tư liệu đúng đoạn EVA nếu có; nếu không, dùng sa bàn thể hiện rõ tư thế treo ngược của Parmitano so với thân trạm."
  },
  {
    "id": "s084",
    "ch": "ch05",
    "current": {
      "id": "s084",
      "at": "ch05_4:Parmitano",
      "kind": "still",
      "src": "I45",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      },
      "why": "JSC2013E002334 (NASA PD); kein verifiziertes Bild von Parmitanos Routenwahl bei EVA-23"
    },
    "gpt_issue": "[major] Khung là Chris Cassidy trong buổi tập, nhưng lời kể Parmitano đang cân nhắc các phương án.",
    "gpt_fix": "Đổi sang tư liệu đúng Luca Parmitano của nhiệm vụ năm 2013; nếu dùng ảnh tập, ghi rõ thời điểm chụp để không nhầm với lúc xảy ra sự cố."
  },
  {
    "id": "s143",
    "ch": "ch05",
    "current": {
      "id": "s143",
      "at": "ch05_5:Seine",
      "kind": "still",
      "src": "I150",
      "year": 2002,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      },
      "why": "Pettit hilft Herrington beim EMU (STS-113 2002 NASA PD); zeigt Ausrüstung, kein Bild der Sicherungsleine bei EVA-23"
    },
    "gpt_issue": "[major] Ảnh năm 2002 cho thấy thao tác trên bộ đồ trong khoang, không cho thấy dây an toàn tự thu neo ở Quest trong sự cố năm 2013.",
    "gpt_fix": "Sửa năm sự kiện thành 2013; dùng ảnh đúng cụm dây và điểm neo ở Quest hoặc sơ đồ thể hiện cơ cấu tự thu."
  },
  {
    "id": "s302",
    "ch": "ch05",
    "current": {
      "id": "s302",
      "at": "ch05_5:Der#2",
      "kind": "still",
      "src": "I133",
      "year": 2000,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "Grunsfeld bei EVA-Vorbereitung (STS-103 2000 NASA PD); zeigt LCVG und Sicherheitsausrüstung, kein EVA-23-Bild"
    },
    "gpt_issue": "[major] Ảnh năm 2000 cho thấy một người trong khoang, không có dây an toàn đang dẫn Luca về Quest trong sự cố năm 2013.",
    "gpt_fix": "Sửa năm sự kiện thành 2013; nối tiếp bằng sơ đồ thể hiện hướng lực kéo của dây về điểm neo ở Quest."
  },
  {
    "id": "s080",
    "ch": "ch05",
    "current": {
      "id": "s080",
      "at": "ch05_5:Faden",
      "kind": "still",
      "src": "I41",
      "year": 2013,
      "motion": "auto",
      "why": "JSC2013E007740 (NASA PD); kein verifiziertes Bild von Parmitanos Rückweg im Erdschatten"
    },
    "gpt_issue": "[major] Khung người đeo kính mô phỏng và mỉm cười không khớp cảnh Luca lần tay trong bóng tối ngoài ISS.",
    "gpt_fix": "Đổi sang tư liệu EVA phù hợp hoặc sơ đồ dây an toàn và tay vịn dẫn về Quest."
  },
  {
    "id": "ch03_s19",
    "ch": "ch05",
    "current": {
      "id": "ch03_s19",
      "ch": "ch05",
      "at": "ch05_6",
      "kind": "still",
      "src": "I08",
      "year": 2013,
      "motion": "auto",
      "reason": "Quest-Schleuse mit dem defekten EMU 3011 nach EVA-23 (ISS036-E-038552 NASA PD); direkt aus dem Vorfall",
      "anchor": {
        "x": 0.5,
        "y": 0.1
      }
    },
    "gpt_issue": "[major] Khung cho thấy Chris Cassidy mặc áo polo bên trong Quest, không phải Luca Parmitano mặc bộ EVA lần tay tới cửa khoang như lời kể.",
    "gpt_fix": "Đổi sang tư liệu đúng lúc Luca tới cửa Quest; nếu không có, dùng sơ đồ đường di chuyển tới cửa khoang."
  },
  {
    "id": "s079",
    "ch": "ch05",
    "current": {
      "id": "s079",
      "ch": "ch05",
      "at": "ch05_6:Warum",
      "kind": "still",
      "src": "I40",
      "year": 2013,
      "motion": "auto",
      "reason": "JSC2013E007742 (NASA PD); kein verifiziertes Bild der Quest-Schleuse unter Vakuum bei EVA-23"
    },
    "gpt_issue": "[major] Khung tĩnh là cảnh đeo kính mô phỏng, không phải khoang khóa khí Quest mà lời đang hỏi tới.",
    "gpt_fix": "Đổi sang tư liệu khoang Quest của chuyến đi bộ ngoài không gian năm 2013 hoặc sơ đồ Quest."
  },
  {
    "id": "s363",
    "ch": "ch06",
    "current": {
      "id": "s363",
      "at": "ch06_1",
      "kind": "still",
      "src": "I120",
      "year": 2013,
      "motion": "auto",
      "why": "EVA-23-Vorbereitung in Quest (NASA PD); passender Ort, kein Bild des Lukenverschlusses durch Cassidy"
    },
    "gpt_issue": "[major] Khung cho thấy một người chụp qua ô cửa; không nhận ra Cassidy và không thấy thao tác đóng, khóa cửa ngoài lúc 13:26.",
    "gpt_fix": "Đổi sang tư liệu đúng thao tác của Cassidy hoặc sơ đồ cửa ngoài Quest thể hiện bước đóng và khóa."
  },
  {
    "id": "s334",
    "ch": "ch06",
    "current": {
      "id": "s334",
      "at": "ch06_1:In",
      "kind": "still",
      "src": "I147",
      "year": 2002,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "Herrington im EMU in Quest (STS-113 2002 NASA PD); zeigt Helm im Schleusenkontext, anderer Astronaut und Jahr"
    },
    "gpt_issue": "[major] Ảnh năm 2002 cho thấy phi hành gia đã tháo mũ, trái với lời rằng khoang vẫn còn chân không và chưa thể tháo mũ.",
    "gpt_fix": "Dùng tư liệu năm 2013 khi Parmitano còn đội mũ trong Quest hoặc sơ đồ tái tăng áp; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s317",
    "ch": "ch06",
    "current": {
      "id": "s317",
      "at": "ch06_3",
      "kind": "still",
      "src": "I135",
      "year": 2001,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      },
      "why": "Gernhardt in Quest-Schleuse (STS-104 2001 NASA PD); passende Umgebung, kein EVA-23-Bild der Kommunikationsprobleme"
    },
    "gpt_issue": "[major] Ảnh năm 2001 cho thấy người mặc thường phục ở cửa khoang, không phải Parmitano còn đội mũ trong Quest khi gặp sự cố năm 2013.",
    "gpt_fix": "Đổi sang tư liệu đúng người và đúng sự kiện; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s318",
    "ch": "ch06",
    "current": {
      "id": "s318",
      "at": "ch06_3:Dann",
      "kind": "still",
      "src": "I136",
      "year": 2001,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      },
      "why": "Reilly in der Schleuse (STS-104 2001 NASA PD); Schleusenkontext, kein Bild des Handschuhdrucks"
    },
    "gpt_issue": "[major] Ảnh năm 2001 không phải cảnh Parmitano bóp găng tay Cassidy trong sự cố năm 2013; khung cũng không cho thấy hai găng tay tiếp xúc.",
    "gpt_fix": "Dùng tư liệu đúng khoảnh khắc nếu có; nếu không, dùng sơ đồ minh họa hai găng tay. Sửa năm sự kiện thành 2013."
  },
  {
    "id": "s089",
    "ch": "ch07",
    "current": {
      "id": "s089",
      "at": "ch07_1:Nach",
      "kind": "still",
      "src": "I50",
      "year": 2013,
      "motion": "auto",
      "why": "JSC2013E066435 (NASA PD); kein verifiziertes Bild der Wasserentdeckung nach EVA-22"
    },
    "gpt_issue": "[major] Ảnh phòng điều khiển không khớp với tình tiết then chốt: tổ bay phát hiện nước trong mũ Parmitano sau EVA-22.",
    "gpt_fix": "Dùng tư liệu kiểm tra mũ sau EVA-22 ngày 9/7/2013 hoặc trích đoạn báo cáo ghi nhận phát hiện này."
  }
]

## EXCLUSIVE UNUSED NASA PD PHOTOS FOR r4_g1
- `I08` (yr=2013): ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011
- `I12` (yr=2013): ISS036-E-017843: Karen Nyberg in Quest Airlock
- `I16` (yr=2012): JSC2012-E-238484: Karen Nyberg Official Portrait
- `I35` (yr=2013): ISS036E019775: Parmitano with food packets in Node 1
- `I40` (yr=2013): JSC2013E007742: jsc2013e007742
- `I41` (yr=2013): JSC2013E007740: jsc2013e007740
- `I45` (yr=2013): JSC2013E002334: jsc2013e002334
- `I48` (yr=2013): JSC2013E002347: jsc2013e002347
- `I50` (yr=2013): JSC2013E066435: jsc2013e066435
- `I52` (yr=2013): JSC2013E002343: jsc2013e002343
- `I70` (yr=2013): ISS036E007508: Parmitano and Cassidy in the Airlock
- `I76` (yr=2013): ISS036E017492: EVA 22 preparations
- `I77` (yr=2013): 1400032: 1400032
- `I78` (yr=2013): 1400019: 1400019
- `I80` (yr=2013): 201309110037HQ: Expedition 36 Soyuz TMA-08M Landing
- `I89` (yr=2013): ISS036E019144: Earth observation taken during Expedition 36 mission
- `I93` (yr=2013): ISS036E037116: Earth Observation taken during the Expedition 36 mission
- `I96` (yr=2013): ISS036E017766: Earth Observation
- `I99` (yr=2013): ISS036E015274: Earth Observation
- `I101` (yr=2013): ISS036E006938: Earth Observation
- `I105` (yr=2013): ISS036E011825: Earth Observation
- `I81` (yr=2013): ISS042E099123: ISS Cupola Earth
- `I111` (yr=2011): Overall view of International Space Station solar arrays and truss (NASA PD)
- `I116` (yr=2013): Parmitano at work in airlock (eva22, NASA PD)
- `I120` (yr=2013): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I123` (yr=2009): ISS ULF2 Flight Control Team in FCR-1 - Orbit 3 - Flight Director David Korth (korth, NASA PD)
- `I133` (yr=2000): MS Grunsfeld prepares for EVA (lcvg, NASA PD)
- `I134` (yr=2013): KSC-2013-2931 (shuttle_emu, NASA PD)
- `I135` (yr=2001): MS Gernhardt  in Quest airlock (quest_airlock, NASA PD)
- `I147` (yr=2002): STS-113 Mission Specialist Herrington wearing an EMU Spacesuit while in the Ques (emu_suit, NASA PD)
- `I148` (yr=2023): ISS EVA Maintenance 4 in NBL (emu_suit, NASA PD)
- `I150` (yr=2002): Expedition Six Flight Engineer Pettit is assisting STS-113 MS Herrington with hi (emu_suit, NASA PD)
- `I151` (yr=2006): International Space Station (ISS) (quest_iss, NASA PD)
- `I152` (yr=2001): Quest airlock installed on ISS (quest_iss, NASA PD)
- `I153` (yr=2002): Astronaut Peggy Whitson floats in the Quest/Airlock during Expedition Five on th (quest_iss, NASA PD)
- `I155` (yr=2013): jsc2013e048424 (soyuz_liftoff_2013, NASA PD)
- `I156` (yr=2013): jsc2013e048423 (soyuz_liftoff_2013, NASA PD)
- `I176` (yr=2013): jsc2013e066469 (eva23_more, NASA PD)
- `I177` (yr=2013): jsc2013e066473 (eva23_more, NASA PD)
- `I179` (yr=2013): jsc2013e066476 (eva23_more, NASA PD)
- `I185` (yr=2013): EVA 22 (eva22_more, NASA PD)
- `I191` (yr=2013): Parmitano in Columbus module (parmitano_columbus, NASA PD)
- `I192` (yr=2013): Parmitano in Columbus module during Oxygen Uptake measurement session (parmitano_columbus, NASA PD)

## EXCLUSIVE UNUSED NASA MIB 2014 DOCS FOR r4_g1
- `D08` (yr=2014, kind=doc): NASA MIB 2014 Report p.21: 49 Recommendations summary
- `D11` (yr=2014, kind=doc): NASA MIB 2014 Report p.196: Helmet Absorption Pad & Snorkel mitigation
- `D14` (yr=2014, kind=doc): NASA MIB 2014 Report: Water separator drum blocked holes figure
