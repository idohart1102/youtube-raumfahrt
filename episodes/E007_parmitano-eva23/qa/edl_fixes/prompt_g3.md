You are Opus 5.5 High fixing failed contact-sheet scenes for Raumzeugen E007 (g3: ['ch06', 'ch07', 'ch08']).
Below are 30 scenes that GPT 6.2 sol marked SỬA in qa/sheet_review.md, followed by the verified clean replacement catalog.

CRITICAL RULES (MUST FOLLOW 100%):
1. Return ONLY a single valid JSON object mapping scene_id -> updated scene dict (complete replacement for that scene object in edl.json). No markdown fences, no commentary outside JSON.
2. Preserve `id`, `at`, `ch` (if present), and `oton` (if present) on every scene!
3. NEVER use F11 (Soyuz rollout), F13 > 45s (astronomy graphics), F04 > 50s (NASA_Technology/wildlife), Russian EVA I23-I28/I55-I65, or random Earth/cracker photos I82-I108!
4. Every photo/doc ID (`I...`, `D...`) you pick MUST be unique within your group (never repeat the same photo/doc across two scenes). If a photo is marked `used=True`, ONLY reuse it if you are fixing a scene that already uses it or if you mark `reuse_ok` — better: pick `used=False` photos/docs or clean unused video shots (`F01`, `F02`, `F03`, `F05`, `F06`, `F09`, `F12`)!
5. Keep video clips cleanly spaced: never pick two `in` timestamps within 10s of each other from the same `Fxx` file!
   - Group partition hint to avoid cross-group collisions on F01/F03/F02/F05/F06/F09/F12:
     * g1 (ch00-ch02): prefer F03 (EVA-22), F05, F06, F09, and F01 in=[20..300]
     * g2 (ch03-ch05): prefer F01 in=[300..900], F02 in=[0..300], F12 in=[0..200]
     * g3 (ch06-ch08): prefer F01 in=[900..1500], F02 in=[300..700], F12 in=[200..500], D01-D04, D09, D10, D12
     * g4 (ch09-ch10): prefer F01 in=[1500..2200], F02 in=[700..1200], F12 in=[500..900], D05-D08, D11, I124-I136, I18-I22
6. For `kind: "doc"`, ALWAYS set `focus: {"x": 0.5, "y": 0.45, "z": 1.45, "at": <same string as scene at>}` and `year: 2014`.
7. For `kind: "photo"`, ALWAYS set `kb` (one of `"zoom_in"`, `"zoom_out"`, `"pan_left"`, `"pan_right"`) and accurate `year`. If it is a portrait of a person, add `"anchor": "top"` so faces are not cropped.
8. For `kind: "video"` (or `"clip"`), keep `kind: "video"`, `src`, `in`, and `year` accurate (2013 for EVA-23/22, 2014 for Gerst, etc.).
9. Fix minor layout bugs GPT noted:
   - `ch05_s04`: move `"Erdschatten"` label left/down away from top-right Logo R (e.g. `x: 0.35, y: 0.25`).
   - `ch09_s19` / `ch09_s20`: adjust label coordinates so `"Saugpolster"` is outside helmet contour at nape and `"Schnorchel"` points directly to snorkel at mouth.
   - `s106` / `s107`: keep photo as-is (Logo R is automatically overlaid by Remotion; just ensure no `no_logo` flag).
   - Remove any misleading `infocard` on scenes that do not match the exact moment (or keep `infocard` short <=10 words with `" · "` separator when on matching footage/doc).
   - If a scene is a genuine stand-in for an abstract/general sentence (like `s104`, `s105`), either use `D07` (Normalization of Deviance MIB page) or set `"stand_in": true` and remove `infocard`.

## FAILED SCENES IN g3 (30 scenes)
[
  {
    "id": "s130",
    "ch": "ch06",
    "current": {
      "id": "s130",
      "at": "ch06_1",
      "kind": "still",
      "src": "I88",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất không cho thấy Chris Cassidy hay thao tác đóng và khóa cửa ngoài lúc 13:26 UTC.",
    "gpt_fix": "Đổi sang tư liệu EVA 2013 đúng cảnh đóng cửa; nếu không có, dùng sơ đồ cửa ngoài của khoang khí và đặt mốc 13:26 UTC tại đây."
  },
  {
    "id": "s080",
    "ch": "ch06",
    "current": {
      "id": "s080",
      "at": "ch06_1:In",
      "kind": "still",
      "src": "I41",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "13:26 UTC · Luke zu",
        "at": 0.3,
        "dur": 3.5
      }
    },
    "gpt_issue": "[major] Khung cho thấy người đeo kính mô phỏng, không phải phi hành gia đội mũ EVA trong khoang khí. Thẻ «13:26 UTC · Luke zu» dễ khiến ảnh bị hiểu là tư liệu đúng lúc đóng cửa.",
    "gpt_fix": "Bỏ thẻ khỏi ảnh này. Đổi sang tư liệu đúng khoang khí hoặc sơ đồ cho thấy mũ EVA vẫn đóng khi khoang chưa được tái tăng áp."
  },
  {
    "id": "ch06_s06",
    "ch": "ch06",
    "current": {
      "id": "ch06_s06",
      "at": "ch06_2:Es",
      "kind": "clip",
      "src": "F13",
      "in": 60.86,
      "year": 2014,
      "why": "'das normale Verfahren, nicht die Notfallvariante': bộ đồ cạnh cáp, thiết bị trong khoang (F01@154.2), 4,0 s"
    },
    "gpt_issue": "[major] Cả ba khung là đồ họa sao chổi Siding Spring bay qua Sao Hỏa, không liên quan đến quy trình khoang khí ISS và không khớp nguồn EVA đã khai.",
    "gpt_fix": "Thay bằng tư liệu ISS đã kiểm chứng hoặc sơ đồ tiếng Đức về quy trình tái tăng áp thông thường; kiểm lại nguồn và năm để không gán nhầm sang năm 2014 nếu lời vẫn nói về sự cố năm 2013."
  },
  {
    "id": "ch06_s07",
    "ch": "ch06",
    "current": {
      "id": "ch06_s07",
      "at": "ch06_2:Am",
      "kind": "clip",
      "src": "F13",
      "in": 88.28,
      "year": 2014,
      "why": "'Am Boden weiß niemand genau': cắt đúng chữ 'Am Boden' vào phòng điều khiển, người áo trắng đứng trao đổi (F01@339.0), 3,5 s"
    },
    "gpt_issue": "[major] Cả ba khung là đồ họa đĩa bồi tụ, không liên quan đến việc đội mặt đất chưa biết nước đã dâng tới đâu trong mũ. Metadata ghi EVA năm 2014, không khớp sự cố Parmitano năm 2013.",
    "gpt_fix": "Thay bằng tư liệu phòng điều khiển trong EVA ngày 16/7/2013 và sửa năm sự kiện trong metadata thành 2013."
  },
  {
    "id": "s084",
    "ch": "ch06",
    "current": {
      "id": "s084",
      "at": "ch06_3",
      "kind": "still",
      "src": "I45",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy một phi hành gia không đội mũ trong khu huấn luyện, không phải Parmitano mắc kẹt trong khoang khóa khí, không thể nói hay nghe.",
    "gpt_fix": "Dùng tư liệu đúng về Parmitano trong khoang khóa khí ISS ngày 16/7/2013; nếu không có, dùng sơ đồ khoang và đường liên lạc thay cho ảnh huấn luyện."
  },
  {
    "id": "s086",
    "ch": "ch06",
    "current": {
      "id": "s086",
      "at": "ch06_3:Dann",
      "kind": "still",
      "src": "I47",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung hai người ở phòng điều khiển không khớp với hành động then chốt: Parmitano bóp găng tay của Chris Cassidy trong khoang khóa khí.",
    "gpt_fix": "Dùng tư liệu đúng khoảnh khắc nếu có; nếu không, minh họa rõ động tác bóp găng trong khoang khóa khí bằng sơ đồ."
  },
  {
    "id": "s087",
    "ch": "ch06",
    "current": {
      "id": "s087",
      "at": "ch06_3:Es",
      "kind": "still",
      "src": "I48",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là buổi huấn luyện bên bể, không phải chuyến EVA đầu tiên của Parmitano cùng Cassidy một tuần trước; không nhận ra người dưới mũ.",
    "gpt_fix": "Thay bằng tư liệu EVA ngày 9/7/2013 có Cassidy và Parmitano, kèm mốc ngày để phân biệt với sự cố ngày 16/7."
  },
  {
    "id": "ch06_s14",
    "ch": "ch06",
    "current": {
      "id": "ch06_s14",
      "at": "ch06_3:hebt",
      "kind": "clip",
      "src": "F01",
      "in": 305.28,
      "year": 2013,
      "why": "'hebt Parmitano den Daumen': bộ đồ trong khoang (F01@154.2, đoạn sau s06), ~2,1 s, dư tới 161,3"
    },
    "gpt_issue": "[minor] Khung cuối bị nhiễu màu và sọc ngang; các khung trước cũng khó đọc được động tác giơ ngón cái.",
    "gpt_fix": "Cắt trước khung nhiễu hoặc thay bằng đoạn sạch trong F01 cho thấy rõ Parmitano giơ ngón cái."
  },
  {
    "id": "s088",
    "ch": "ch06",
    "current": {
      "id": "s088",
      "at": "ch06_4",
      "kind": "still",
      "src": "I49",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.45
      }
    },
    "gpt_issue": "[major] Ảnh chụp ở bể huấn luyện, không phải cảnh Cassidy nhìn qua kính mũ của Parmitano rồi báo về Houston trong vụ việc trên ISS.",
    "gpt_fix": "Dùng tư liệu đúng vụ việc trên ISS. Nếu không có hình đúng khoảnh khắc, trình bày câu báo về Houston bằng thẻ trích dẫn thay cho ảnh bể huấn luyện."
  },
  {
    "id": "ch06_s18",
    "ch": "ch06",
    "current": {
      "id": "ch06_s18",
      "at": "ch06_4:ziehen",
      "kind": "still",
      "src": "I16",
      "motion": "in",
      "year": 2012,
      "infocard": {
        "type": "person",
        "text": "Karen Nyberg · NASA-Astronautin, 43",
        "at": 0.3,
        "dur": 3.5
      },
      "why": "Karen Nyberg (người hỗ trợ trong trạm F06): chân dung chính thức (I16, JSC2012-E-238484), 4,8 s tới chữ 'Helm ab'; thẻ F05 tuổi 43, bắt đầu 0,34 s sau thẻ Winogradow",
      "anchor": {
        "x": 0.5,
        "y": 0.15
      }
    },
    "gpt_issue": "[major] Ảnh chân dung Nyberg chụp năm 2012 nhận diện đúng người nhưng không khớp đoạn cao trào tháo găng và nới mũ cho Parmitano trên ISS. Sự kiện là năm 2013, không phải 2012 như cột năm sự kiện.",
    "gpt_fix": "Dời chân dung về đúng lúc lời gọi tên Nyberg, sửa năm sự kiện thành 2013 và dành đoạn này cho tư liệu cứu hộ đúng sự kiện hoặc dòng thời gian ghi mốc 13:38 UTC."
  },
  {
    "id": "ch06_s15",
    "ch": "ch06",
    "current": {
      "id": "ch06_s15",
      "at": "ch06_4:Helm#2",
      "kind": "clip",
      "src": "F01",
      "in": 330.9,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "13:38 UTC · Helm ab",
        "at": 0.1,
        "dur": 3.5
      },
      "why": "Cắt đúng chữ 'Helm ab': Nyberg tóc bay cùng đồng đội quanh bộ đồ trắng trong trạm (F01@436.7), 5,0 s; thẻ mốc F34; khối nước chỉ ở lời, không hiệu ứng (ý đồ)"
    },
    "gpt_issue": "[major] Cả ba khung đều là phòng điều khiển, nhưng thẻ «13:38 UTC · Helm ab» và lời đang kể khoảnh khắc tháo mũ, hứng nước bằng khăn trong khoang khí.",
    "gpt_fix": "Đặt thẻ lên tư liệu đúng khoảnh khắc tháo mũ. Nếu không có, dùng sơ đồ ghi rõ mốc 13:38 UTC thay cho hình phòng điều khiển."
  },
  {
    "id": "ch06_s20",
    "ch": "ch06",
    "current": {
      "id": "ch06_s20",
      "at": "ch06_4:Seit",
      "kind": "clip",
      "src": "F11",
      "in": 85.66,
      "year": 2013,
      "why": "'57 Minuten vergangen': hai phi hành gia lơ lửng thao tác với bộ đồ trắng (F01@444.4), ~4,1 s, nhịp chậm thở ra"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển Soyuz TMA-09M dưới mặt đất, không liên quan đến 57 phút từ lời báo qua vô tuyến đến lúc tháo mũ.",
    "gpt_fix": "Thay bằng dòng thời gian nối mốc báo qua vô tuyến đã xác minh với mốc tháo mũ 13:38 UTC, làm rõ khoảng 57 phút."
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
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung phòng điều khiển không thể hiện phát hiện then chốt: tổ bay thấy nước trong mũ Parmitano sau khi khoang khí được tái tăng áp ngày 9/7.",
    "gpt_fix": "Dùng tư liệu đã xác minh về khoang Quest hoặc mũ của Parmitano sau EVA-22; nếu không có, dùng sơ đồ mũ với mốc 9/7 và vị trí phát hiện nước."
  },
  {
    "id": "s091",
    "ch": "ch07",
    "current": {
      "id": "s091",
      "at": "ch07_1:Damals",
      "kind": "still",
      "src": "I52",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Đúng Parmitano, nhưng ảnh cho thấy anh đang được hỗ trợ chỉnh đồ, không phải đang cúi trong khoang khóa khí ISS như lời kể.",
    "gpt_fix": "Giữ ảnh ở câu nêu giả thuyết túi nước và ghi ngày chụp đã xác minh; khi lời chuyển sang động tác cúi, cắt sang sơ đồ khoang khóa khí minh họa giả thuyết."
  },
  {
    "id": "s012",
    "ch": "ch07",
    "current": {
      "id": "s012",
      "at": "ch07_1:Kinn",
      "kind": "clip",
      "src": "F11",
      "in": 206.94,
      "year": 2013,
      "why": "'Kinn oder Oberkörper hätten auf das Beißventil gedrückt. Ein banales Leck': quay lại chính Parmitano trên ISS 12.7.2013, đúng tuần giải thích túi uống còn được tin (F14, F15); đoạn lời vẫn về EVA-22. Khác đoạn s07_02 (cảnh F06 kế tiếp). Nguồn 128.4-~133.5 (cảnh 128.0-135.0)."
    },
    "gpt_issue": "[major] Cả ba khung quay Soyuz TMA-09M trên mặt đất, không liên quan đến van cắn của túi nước trong bộ đồ EMU.",
    "gpt_fix": "Thay bằng ảnh cận van cắn của túi nước EMU hoặc sơ đồ cho thấy cằm hay thân trên có thể đè vào van theo giả thuyết lúc đó."
  },
  {
    "id": "s014",
    "ch": "ch07",
    "current": {
      "id": "s014",
      "at": "ch07_2:Juli",
      "kind": "clip",
      "src": "F11",
      "in": 300.83,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung cho thấy Soyuz trên mặt đất trong khi lời kể Parmitano uống cạn túi nước trong EVA ngày 16 tháng 7.",
    "gpt_fix": "Đổi sang tư liệu Parmitano trong EVA-23 hoặc sơ đồ túi nước EMU minh họa việc anh uống cạn túi."
  },
  {
    "id": "s131",
    "ch": "ch07",
    "current": {
      "id": "s131",
      "at": "ch07_2:Und",
      "kind": "still",
      "src": "I89",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh bề mặt Trái Đất không minh họa được túi nước đã cạn hay kết luận chẩn đoán sai ở điểm chốt.",
    "gpt_fix": "Dùng trang báo cáo điều tra gốc và làm nổi đoạn kết luận về chẩn đoán sai ban đầu."
  },
  {
    "id": "s017",
    "ch": "ch07",
    "current": {
      "id": "s017",
      "at": "ch07_3$",
      "kind": "clip",
      "src": "F13",
      "in": 125.0,
      "year": 2014
    },
    "gpt_issue": "[major] Cả bốn khung là hình thiên thực và bản đồ quan sát, không khớp lời dẫn kết luận của báo cáo điều tra NASA.",
    "gpt_fix": "Thay bằng đoạn báo cáo MIB nêu kết luận rằng sự cố có thể ngăn được; phóng đủ để đọc."
  },
  {
    "id": "s018",
    "ch": "ch07",
    "current": {
      "id": "s018",
      "at": "ch07_4:Wasser",
      "kind": "clip",
      "src": "F13",
      "in": 93.81,
      "year": 2014
    },
    "gpt_issue": "[major] Cả bốn khung là hình thiên văn, không liên quan đến nước phát hiện khi kết thúc EVA-22.",
    "gpt_fix": "Nối tiếp trích đoạn MIB về việc nước không được kiểm tra đúng cách, hoặc dùng tư liệu NASA đã xác minh của EVA-22 ngày 9/7/2013."
  },
  {
    "id": "s094",
    "ch": "ch08",
    "current": {
      "id": "s094",
      "at": "ch08_1",
      "kind": "still",
      "src": "I55",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung từ Russian EVA 35 cho thấy cửa khoang Nga, không phải cụm Fan-Pump-Separator trong ba lô EMU 3011.",
    "gpt_fix": "Đổi sang ảnh kiểm tra FPS của EMU 3011 trong phòng thí nghiệm hoặc sơ đồ NASA chỉ đúng vị trí FPS trong ba lô."
  },
  {
    "id": "ch08_s02",
    "ch": "ch08",
    "current": {
      "id": "ch08_s02",
      "ch": "ch08",
      "at": "ch08_1:Eine",
      "kind": "still",
      "src": "I08",
      "motion": "auto",
      "year": 2013,
      "infocard": {
        "type": "craft",
        "text": "FPS · 19.000 U/min · 1 Welle",
        "at": 0.3,
        "dur": 3.6
      },
      "reason": "'Eine einzige Welle dreht sich darin rund 19.000 Mal pro Minute': ảnh thật bộ đồ EMU 3011 hỏng trong chốt gió Quest (ISS036-E-038552), chính bộ đồ chứa cụm FPS. Thẻ thiết bị FPS (F38), ~4,9 s.",
      "anchor": {
        "x": 0.5,
        "y": 0.1
      }
    },
    "gpt_issue": "[major] Thẻ «FPS · 19.000 U/min · 1 Welle» nằm trên ảnh Chris Cassidy; khung không cho thấy cụm FPS hay trục đang được mô tả.",
    "gpt_fix": "Chuyển thẻ sang khung cận cụm FPS hoặc sơ đồ đúng của cụm này, có chỉ rõ trục."
  },
  {
    "id": "s010",
    "ch": "ch08",
    "current": {
      "id": "s010",
      "at": "ch08_3:Im",
      "kind": "clip",
      "src": "F01",
      "in": 145.85,
      "year": 2013
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh EVA, không phải cảnh kiểm tra trong phòng thí nghiệm và không cho thấy phát hiện then chốt: cả tám lỗ đều bị tắc.",
    "gpt_fix": "Dùng ảnh kiểm tra đúng cụm tách nước hoặc hình từ báo cáo điều tra; nếu không có, dùng sơ đồ thể hiện cả tám lỗ bị bít."
  },
  {
    "id": "s095",
    "ch": "ch08",
    "current": {
      "id": "s095",
      "at": "ch08_3:Und#2",
      "kind": "still",
      "src": "I56",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung EVA 35 cho thấy một người bên cửa sổ ISS, không phải ống dẫn sau gáy đưa nước vào mũ EMU.",
    "gpt_fix": "Dùng sơ đồ kỹ thuật EMU, chỉ rõ luồng khí cuốn nước qua ống sau gáy vào mũ."
  },
  {
    "id": "s096",
    "ch": "ch08",
    "current": {
      "id": "s096",
      "at": "ch08_3:Genau",
      "kind": "still",
      "src": "I79",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Lời gọi tên Parmitano và nói anh cảm thấy nước ở sau đầu, nhưng khung chỉ có cửa sổ Cupola nhìn xuống Trái Đất.",
    "gpt_fix": "Dùng ảnh xác thực của Parmitano trong bộ EMU thuộc đợt EVA tháng 7/2013; nếu dùng ảnh chụp ngày khác, ghi rõ ngày để không nhầm với khoảnh khắc sự cố."
  },
  {
    "id": "s097",
    "ch": "ch08",
    "current": {
      "id": "s097",
      "at": "ch08_4:Spur",
      "kind": "still",
      "src": "I58",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung EVA 36 cho thấy phi hành gia trong đồ Orlan, không phải bộ lọc trao đổi ion ALCLR mà lời vừa định danh.",
    "gpt_fix": "Thay bằng ảnh hoặc sơ đồ kỹ thuật đúng bộ lọc ALCLR từ tài liệu điều tra."
  },
  {
    "id": "s098",
    "ch": "ch08",
    "current": {
      "id": "s098",
      "at": "ch08_4:Er",
      "kind": "still",
      "src": "I59",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung phi hành gia Orlan cầm máy ảnh ngoài ISS không cho thấy bộ lọc hay đường cấp nước cho bộ EMU trong khoang khóa khí.",
    "gpt_fix": "Dùng sơ đồ hệ thống đúng thiết bị, làm nổi đường nước qua ALCLR đến bộ EMU trong khoang khóa khí."
  },
  {
    "id": "s099",
    "ch": "ch08",
    "current": {
      "id": "s099",
      "at": "ch08_4:Bei",
      "kind": "clip",
      "src": "F11",
      "in": 212.77,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung là cảnh di chuyển Soyuz TMA-09M, dễ khiến người xem hiểu trục trặc xảy ra khi chuẩn bị tàu thay vì khi chuẩn bị bộ lọc ALCLR.",
    "gpt_fix": "Thay bằng tư liệu chuẩn bị ALCLR dưới mặt đất hoặc trang báo cáo điều tra ghi nhận sai sót ở công đoạn này."
  },
  {
    "id": "s100",
    "ch": "ch08",
    "current": {
      "id": "s100",
      "at": "ch08_4:Silizium",
      "kind": "still",
      "src": "I60",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh EVA Nga không minh họa đường nước hay cặn trong bộ đồ EMU của Parmitano, dễ khiến người xem gán sự cố cho nhầm bộ đồ.",
    "gpt_fix": "Dùng ảnh kiểm tra EMU 3011 hoặc sơ đồ kỹ thuật chỉ đường nước và vị trí cặn trong cụm tách nước."
  },
  {
    "id": "s031",
    "ch": "ch08",
    "current": {
      "id": "s031",
      "at": "ch08_5:Er",
      "kind": "clip",
      "src": "F11",
      "in": 306.03,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển Soyuz, không liên quan đến bộ lọc được chuẩn bị trên mặt đất mà lời đang nêu là nguồn sự cố.",
    "gpt_fix": "Thay bằng ảnh hoặc sơ đồ đúng bộ lọc trong hệ thống nạp nước, dựa trên báo cáo điều tra NASA."
  },
  {
    "id": "s101",
    "ch": "ch08",
    "current": {
      "id": "s101",
      "at": "ch08_5:Und",
      "kind": "still",
      "src": "I61",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh EVA Nga không phải cuộc EVA của Parmitano một tuần trước sự cố, khi dấu hiệu nước trong mũ đã xuất hiện.",
    "gpt_fix": "Dùng tư liệu EVA 22 ngày 9.7.2013 hoặc trích đoạn báo cáo NASA ghi nhận dấu hiệu sau EVA 22."
  }
]

## VERIFIED CLEAN REPLACEMENT CATALOG
# Verified Clean Replacement Catalog for E007

STRICT RULES:

- NEVER use F11 (Soyuz rollout), F13 > 45s (astronomy graphics), F04 > 50s (NASA_Technology/wildlife), Russian EVA I23-I28/I55-I65, or random Earth/cracker I82-I108.

- Each photo/doc ID may ONLY be used ONCE in the entire episode (check used=False).

- Each video Fxx@in may NOT overlap another scene within 8s.

- For kind=doc, ALWAYS include focus: {x: 0.5, y: 0.45, z: 1.5, at: <same as scene at>} or kb.

- For kind=photo, ALWAYS include kb (e.g. zoom_in, zoom_out, pan_left, pan_right) and year matching the event/photo.

- Keep real footage ratio >= 75% (prefer video/photo/doc; only use illus if no real visual fits).

## 1. Official NASA MIB 2014 Documents (kind: doc, year: 2014)
- `D01` (used=True): media/raw/D01-NASA-MIB-2014-Cover.png
- `D02` (used=True): media/raw/D02-NASA-MIB-2014-Fig1-1-Water-In-Helmet.png
- `D03` (used=True): media/raw/D03-NASA-MIB-2014-Fig3-1-EMU-Components.png
- `D04` (used=True): media/raw/D04-NASA-MIB-2014-FPS-Separator-Blocked.png
- `D05` (used=False): NASA MIB 2014 Report p.19: High Visibility Close Call & Executive Summary
- `D06` (used=False): NASA MIB 2014 Report p.2: Board Signature / Chris Hansen Chair, Feb 2014
- `D07` (used=False): NASA MIB 2014 Report p.8: Normalization of Deviance finding
- `D08` (used=False): NASA MIB 2014 Report p.21: 49 Recommendations summary
- `D09` (used=False): NASA MIB 2014 Report p.20: EVA-22 post-EVA water misdiagnosis
- `D10` (used=False): NASA MIB 2014 Report p.3: ALCLR silicate contamination root cause
- `D11` (used=False): NASA MIB 2014 Report p.196: Helmet Absorption Pad & Snorkel mitigation
- `D12` (used=False): NASA MIB 2014 Report p.38: EVA-23 Timeline 12:41-13:38 UTC

## 2. Verified NASA PD Photos (kind: photo)
- `I01` (yr=2013, used=False): media/raw/I01-ISS036-E-020862-EVA-23-Spacewalk-July-16-2013.jpg
- `I02` (yr=2013, used=False): media/raw/I02-ISS036-E-019558-EVA-23-Camera-1-July-16-2013.jpg
- `I03` (yr=2013, used=False): media/raw/I03-ISS036-E-019555-EVA-23-Camera-1-July-16-2013.jpg
- `I04` (yr=2013, used=False): media/raw/I04-ISS036-E-019660-EVA-23-Camera-2-July-16-2013.jpg
- `I05` (yr=2013, used=False): media/raw/I05-ISS036-E-016625-EVA-22-Parmitano-July-9-2013.jpg
- `I06` (yr=2013, used=False): media/raw/I06-ISS036-E-016781-EVA-22-Cassidy-July-9-2013.jpg
- `I07` (yr=2013, used=False): media/raw/I07-ISS036-E-016704-Luca-Parmitano-EVA-22-Spacewalk-Selfie-July-.jpg
- `I08` (yr=2013, used=False): media/raw/I08-ISS036-E-038552-Quest-Airlock-with-Malfunctioning-EMU-3011.jpg
- `I09` (yr=2013, used=False): media/raw/I09-ISS036-E-038556-Quest-Airlock-EMU-3011-Inspection.jpg
- `I10` (yr=2013, used=False): media/raw/I10-ISS036-E-027931-Chris-Cassidy-Working-EMU-Loop-Scrub.jpg
- `I11` (yr=2013, used=False): media/raw/I11-ISS036-E-014852-Luca-Parmitano-at-Work-in-Quest-Airlock.jpg
- `I12` (yr=2013, used=False): media/raw/I12-ISS036-E-017843-Karen-Nyberg-in-Quest-Airlock.jpg
- `I13` (yr=2013, used=False): media/raw/I13-ISS036-E-005771-Luca-Parmitano-in-ISS-Cupola.jpg
- `I14` (yr=2013, used=False): media/raw/I14-JSC2013-E-007948-Luca-Parmitano-Official-Portrait-in-EMU.jpg
- `I15` (yr=2013, used=False): media/raw/I15-JSC2013-E-013362-Chris-Cassidy-Official-Portrait.jpg
- `I16` (yr=2012, used=False): media/raw/I16-JSC2012-E-238484-Karen-Nyberg-Official-Portrait.jpg
- `I17` (yr=2013, used=False): media/raw/I17-JSC2013-E-013363-Pavel-Vinogradov-Official-Portrait.jpg
- `I18` (yr=2016, used=False): media/raw/I18-ISS047-E-048133-Tim-Kopra-EMU-Cooling-Loop-Maintenance-2016.jpg
- `I19` (yr=2022, used=False): media/raw/I19-ISS066-E-174224-Matthias-Maurer-EVA-80-Spacewalk-March-23-20.jpg
- `I20` (yr=2022, used=False): media/raw/I20-ISS066-E-173933-Matthias-Maurer-EVA-80-Outside-ISS-March-23-.jpg
- `I21` (yr=2019, used=False): media/raw/I21-ISS061-E-045472-Luca-Parmitano-AMS-02-Spacewalk-November-201.jpg
- `I22` (yr=2019, used=False): media/raw/I22-ISS061-E-064794-Luca-Parmitano-Expedition-61-AMS-02-EVA-2019.jpg
- `I29` (yr=2013, used=False): media/raw/I29-ISS036E038678-working-in-airlock-on-EMU-repairs.jpg
- `I30` (yr=2013, used=False): media/raw/I30-ISS036E027932-Cassidy-working-EMU-loop-scrub.jpg
- `I31` (yr=2013, used=False): media/raw/I31-ISS036E027923-Cassidy-working-EMU-loop-scrub.jpg
- `I32` (yr=2013, used=False): media/raw/I32-ISS036E022368-Parmitano-in-Quest-airlock.jpg
- `I33` (yr=2013, used=False): media/raw/I33-ISS036E014640-Cassidy-in-in-Airlock-preparing-for-EVA.jpg
- `I34` (yr=2013, used=False): media/raw/I34-ISS036E017393-USOS-Extravehicular-Activity-EVA-22-Preparatio.jpg
- `I35` (yr=2013, used=False): media/raw/I35-ISS036E019775-Parmitano-with-food-packets-in-Node-1.jpg
- `I36` (yr=2013, used=False): media/raw/I36-ISS036E022498-Parmitano-in-Columbus-module.jpg
- `I37` (yr=2013, used=False): media/raw/I37-ISS036E036830-Parmitano-in-Node-3.jpg
- `I38` (yr=2013, used=False): media/raw/I38-ISS036E005522-Parmitano-in-the-Node-1-module.jpg
- `I39` (yr=2013, used=False): media/raw/I39-ISS036E034881-Material-Science-Laboratory-MSL-Solidification.jpg
- `I40` (yr=2013, used=False): media/raw/I40-JSC2013E007742-jsc2013e007742.jpg
- `I41` (yr=2013, used=False): media/raw/I41-JSC2013E007740-jsc2013e007740.jpg
- `I42` (yr=2013, used=False): media/raw/I42-JSC2013E066477-jsc2013e066477.jpg
- `I43` (yr=2013, used=False): media/raw/I43-JSC2013E066462-jsc2013e066462.jpg
- `I44` (yr=2013, used=False): media/raw/I44-JSC2013E066472-jsc2013e066472.jpg
- `I45` (yr=2013, used=False): media/raw/I45-JSC2013E002334-jsc2013e002334.jpg
- `I46` (yr=2013, used=False): media/raw/I46-JSC2013E066482-jsc2013e066482.jpg
- `I47` (yr=2013, used=False): media/raw/I47-JSC2013E066458-jsc2013e066458.jpg
- `I48` (yr=2013, used=False): media/raw/I48-JSC2013E002347-jsc2013e002347.jpg
- `I49` (yr=2013, used=False): media/raw/I49-JSC2013E002336-jsc2013e002336.jpg
- `I50` (yr=2013, used=False): media/raw/I50-JSC2013E066435-jsc2013e066435.jpg
- `I51` (yr=2013, used=False): media/raw/I51-JSC2013E002345-jsc2013e002345.jpg
- `I52` (yr=2013, used=False): media/raw/I52-JSC2013E002343-jsc2013e002343.jpg
- `I53` (yr=2013, used=False): media/raw/I53-JSC2013E066455-jsc2013e066455.jpg
- `I54` (yr=2013, used=False): media/raw/I54-JSC2013E007728-jsc2013e007728.jpg
- `I66` (yr=2013, used=False): media/raw/I66-ISS036E019886-EVA-23-prep-in-the-Quest-airlock.jpg
- `I67` (yr=2013, used=False): media/raw/I67-ISS036E008124-EMUs-in-Airlock.jpg
- `I68` (yr=2013, used=False): media/raw/I68-ISS036E020248-EVA-23-prep-in-the-Quest-airlock.jpg
- `I69` (yr=2013, used=False): media/raw/I69-ISS036E028137-AL-video-troubleshoot.jpg
- `I70` (yr=2013, used=False): media/raw/I70-ISS036E007508-Parmitano-and-Cassidy-in-the-Airlock.jpg
- `I71` (yr=2013, used=False): media/raw/I71-ISS036E028167-AL-video-troubleshoot.jpg
- `I72` (yr=2013, used=False): media/raw/I72-ISS036E028183-AL-video-troubleshoot.jpg
- `I73` (yr=2013, used=False): media/raw/I73-ISS036E013069-Cassidy-in-Airlock.jpg
- `I74` (yr=2013, used=False): media/raw/I74-ISS036E013240-ISS036-flight-engineers.jpg
- `I75` (yr=2013, used=False): media/raw/I75-ISS036E013216-ISS036-flight-engineers.jpg
- `I76` (yr=2013, used=False): media/raw/I76-ISS036E017492-EVA-22-preparations.jpg
- `I77` (yr=2013, used=False): media/raw/I77-1400032-1400032.jpg
- `I78` (yr=2013, used=False): media/raw/I78-1400019-1400019.jpg
- `I80` (yr=2013, used=False): media/raw/I80-201309110037HQ-Expedition-36-Soyuz-TMA-08M-Landing.jpg
- `I109` (yr=2013, used=False): media/raw/I109-ISS036E026298-Crew-participates-in-onboard-training-activity.jpg
- `I79` (yr=2013, used=False): media/raw/I79-ISS039E005387-ISS-Cupola-Earth.jpg
- `I81` (yr=2013, used=False): media/raw/I81-ISS042E099123-ISS-Cupola-Earth.jpg
- `I110` (yr=2011, used=True): Overall view of International Space Station exterior truss and cooling modules (NASA PD)
- `I111` (yr=2011, used=True): Overall view of International Space Station solar arrays and truss (NASA PD)
- `I112` (yr=2013, used=False): Expedition 36 Soyuz TMA-09M Rollout (soyuz_launch, NASA PD)
- `I113` (yr=2013, used=False): Expedition 36 Soyuz (soyuz_launch, NASA PD)
- `I114` (yr=2013, used=False): Expedition 37 Soyuz Landing Preparation (soyuz_landing, NASA PD)
- `I115` (yr=2013, used=False): Expedition 37 Landing (soyuz_landing, NASA PD)
- `I116` (yr=2013, used=False): Parmitano at work in airlock (eva22, NASA PD)
- `I117` (yr=2013, used=False): Cassidy in Airlock (eva22, NASA PD)
- `I118` (yr=2013, used=False): Cassidy in Airlock (eva22, NASA PD)
- `I119` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I120` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I121` (yr=2013, used=False): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I122` (yr=2008, used=False): Kimbrough and Boe on aft FD (kimbrough, NASA PD)
- `I123` (yr=2009, used=False): ISS ULF2 Flight Control Team in FCR-1 - Orbit 3 - Flight Director David Korth (korth, NASA PD)
- `I124` (yr=2014, used=False): Wiseman and Gerst in the A/L (gerst_eva27, NASA PD)
- `I125` (yr=2014, used=False): Expedition 40 Press Conference (gerst_portrait, NASA PD)
- `I126` (yr=2022, used=False): iss066e174224 (maurer_eva80, NASA PD)
- `I127` (yr=2022, used=False): iss066e173933 (maurer_eva80, NASA PD)
- `I128` (yr=2019, used=False): iss061e093907 (parmitano_cmd, NASA PD)
- `I129` (yr=2011, used=False): Exterior view of ISS taken with a Fisheye Camera during EVA (ams02, NASA PD)
- `I130` (yr=2011, used=False): View of ISS taken during STS-134 Flyaround (ams02, NASA PD)
- `I131` (yr=2023, used=False): iss069e030000 (nauka, NASA PD)
- `I132` (yr=2022, used=False): iss068e024067 (nauka, NASA PD)
- `I133` (yr=2000, used=False): MS Grunsfeld prepares for EVA (lcvg, NASA PD)
- `I134` (yr=2013, used=False): KSC-2013-2931 (shuttle_emu, NASA PD)
- `I135` (yr=2001, used=False): MS Gernhardt  in Quest airlock (quest_airlock, NASA PD)
- `I136` (yr=2001, used=False): MS Reilly in airlock at the end of the third EVA (quest_airlock, NASA PD)

## 3. Unused Clean NASA Video Shots (F01 EVA-23, F02 Briefing, F03 EVA-22, F05 Crew, F06/F09 Parmitano, F12 EVA-23 Media)
### F01 (26 clean unused shots)
- `F01` in=48.4 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng làm việc cạnh vách kim loại tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=56.3 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng thao tác gần cửa khoang tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=64.2 (dur=7.9s, CL=4): phi hành gia mặc đồ bảo hộ trắng di chuyển dọc thân kim loại tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=72.1 (dur=7.9s, CL=3): phi hành gia mặc đồ bảo hộ trắng leo dọc thân tàu vũ trụ | ngoài trạm vũ trụ | không rõ
- `F01` in=103.8 (dur=6.1s, CL=4): thân mô-đun tàu vũ trụ với dây cáp, thiết bị cơ khí và đồ bảo hộ phi hành gia | ngoài trạm vũ trụ | không rõ
- `F01` in=110.0 (dur=6.1s, CL=4): thân mô-đun tàu vũ trụ, hệ thống dây cáp và phi hành gia đang thao tác | ngoài trạm vũ trụ | không rõ
- `F01` in=168.4 (dur=7.2s, CL=4): găng tay phi hành gia che ống kính rồi thao tác với thiết bị | trong khoang tàu vũ trụ | không rõ
- `F01` in=207.9 (dur=7.6s, CL=4): ống dẫn màu trắng, dây cáp và tay áo phi hành gia gần vỏ kim loại | bên ngoài tàu vũ trụ | không rõ
- `F01` in=215.6 (dur=7.7s, CL=4): ống dẫn màu trắng, dây cáp và tay áo phi hành gia | bên ngoài tàu vũ trụ | không rõ
- `F01` in=277.7 (dur=6.9s, CL=4): phi hành gia mặc đồ bảo hộ và vỏ mô-đun vũ trụ | ngoài không gian | không rõ
- `F01` in=421.2 (dur=7.7s, CL=4): phi hành gia áo xanh che tiền cảnh, phía sau đồng đội chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=429.0 (dur=7.7s, CL=4): nhóm phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=436.7 (dur=7.7s, CL=4): nữ phi hành gia tóc bay và đồng đội kiểm tra bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=444.4 (dur=7.7s, CL=4): hai phi hành gia lơ lửng thao tác với bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=452.2 (dur=7.7s, CL=4): nhóm phi hành gia nâng và chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=459.9 (dur=7.7s, CL=4): phi hành gia áo xanh di chuyển qua tiền cảnh trước nhóm đang làm việc | khoang trạm vũ trụ | không rõ
- `F01` in=467.6 (dur=7.7s, CL=4): phi hành gia áo xanh quay lưng ở tiền cảnh, phía sau chuyển chi tiết đồ vũ trụ | khoang trạm vũ trụ | không rõ
- `F01` in=475.4 (dur=7.7s, CL=4): phi hành gia áo xanh đỡ và chuyển bộ phận bộ đồ vũ trụ màu trắng | khoang trạm vũ trụ | không rõ
- `F01` in=483.1 (dur=7.7s, CL=4): phi hành gia áo xanh kéo gần bộ phận bộ đồ vũ trụ trắng có vòng nối | khoang trạm vũ trụ | không rõ
- `F01` in=490.9 (dur=7.7s, CL=4): cận tay phi hành gia cầm bộ phận đồ vũ trụ trắng viền đỏ ở tiền cảnh | khoang trạm vũ trụ | không rõ
- `F01` in=498.6 (dur=7.7s, CL=3): nhóm phi hành gia thao tác với bộ đồ vũ trụ trắng, người áo xanh di chuyển bên trái | khoang trạm vũ trụ | không rõ
- `F01` in=506.3 (dur=7.7s, CL=4): nữ phi hành gia tóc bay và đồng đội áo sọc chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F01` in=514.1 (dur=7.7s, CL=4): phi hành gia lơ lửng trong khoang | khoang trạm vũ trụ | không rõ
- `F01` in=521.8 (dur=7.7s, CL=4): phi hành gia thao tác thiết bị | khoang trạm vũ trụ | không rõ
- `F01` in=529.5 (dur=7.7s, CL=4): phi hành gia lắp thiết bị | khoang trạm vũ trụ | không rõ
- `F01` in=537.3 (dur=7.7s, CL=4): phi hành gia trao đổi, lắp thiết bị | khoang trạm vũ trụ | không rõ
### F03 (4 clean unused shots)
- `F03` in=9.6 (dur=7.9s, CL=3): cánh tay robot ngoài không gian | bên ngoài trạm vũ trụ | không rõ
- `F03` in=25.5 (dur=6.8s, CL=3): cánh tay robot trạm vũ trụ | bên ngoài trạm vũ trụ | không rõ
- `F03` in=32.3 (dur=6.8s, CL=3): cánh tay robot trạm vũ trụ | bên ngoài trạm vũ trụ | không rõ
- `F03` in=39.1 (dur=5.5s, CL=4): hai cánh tay robot thao tác thiết bị | bên ngoài trạm vũ trụ | không rõ
### F02 (39 clean unused shots)
- `F02` in=0.0 (dur=6.7s, CL=4): toàn cảnh 4 người ngồi sau bàn họp báo, phía dưới có màn hình nhỏ | phòng họp báo | không rõ
- `F02` in=6.7 (dur=6.6s, CL=4): toàn cảnh 4 người ngồi sau bàn họp báo, người nam thứ hai từ trái sang đang phát biểu | phòng họp báo | không rõ
- `F02` in=64.3 (dur=7.8s, CL=4): cận cảnh người đàn ông mặc vest cà vạt sọc tiếp tục phát biểu tại bàn họp báo, cuối cảnh cúi nhìn xuống | phòng họp báo | Kenneth Todd
- `F02` in=72.0 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=79.8 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=87.5 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=95.3 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=103.1 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=110.8 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=118.6 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=126.3 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=134.1 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=141.9 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=149.6 (dur=7.8s, CL=4): người đàn ông mặc vest sẫm, đeo cà vạt sọc đang ngồi phát biểu | phòng họp báo | không rõ
- `F02` in=157.4 (dur=4.2s, CL=4): toàn cảnh bốn người ngồi sau bàn họp báo, phía trước có màn hình hiển thị biểu trưng | phòng họp báo | không rõ
- `F02` in=161.6 (dur=7.9s, CL=4): Người đàn ông mặc vest xám, cà vạt hoa văn ngồi nói trước phông xanh, có thẻ tên hiện ở phần giữa và cuối cảnh | phòng họp báo | David Korth
- `F02` in=169.5 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, nhìn xuống rồi ngẩng lên trước phông xanh, có thẻ tên ở đầu cảnh | phòng họp báo | David Korth
- `F02` in=177.5 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=185.4 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cúi nhìn xuống rồi nhìn thẳng trước phông xanh | phòng họp báo | không rõ
- `F02` in=193.3 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu, lúc cúi nhìn xuống bàn trước phông xanh | phòng họp báo | không rõ
- `F02` in=201.3 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cuối cảnh đưa tay phải diễn đạt trước phông xanh | phòng họp báo | không rõ
- `F02` in=209.2 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=217.1 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, quay đầu nhìn sang bên rồi cúi xuống trước phông xanh | phòng họp báo | không rõ
- `F02` in=225.1 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=233.0 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=240.9 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi nói, cúi nhìn xuống bàn rồi ngẩng lên trước phông xanh | phòng họp báo | không rõ
- `F02` in=248.9 (dur=7.9s, CL=4): Người đàn ông mặc vest xám ngồi phát biểu trước phông xanh | phòng họp báo | không rõ
- `F02` in=256.8 (dur=7.9s, CL=4): Người đàn ông mặc vest nói chuyện tại bàn họp báo, đưa tay lên đầu | phòng họp báo | không rõ
- `F02` in=264.8 (dur=7.9s, CL=4): Người đàn ông mặc vest nói chuyện tại bàn họp báo, giơ tay diễn đạt | phòng họp báo | không rõ
- `F02` in=272.7 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ra hiệu bằng tay | phòng họp báo | không rõ
- `F02` in=280.6 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, hơi cúi người về trước | phòng họp báo | không rõ
- `F02` in=288.6 (dur=7.9s, CL=4): Người đàn ông mặc vest ngồi nói chuyện tại bàn họp báo, hai tay đặt trên bàn | phòng họp báo | không rõ
- `F02` in=296.5 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, nhìn xuống rồi nhìn thẳng | phòng họp báo | không rõ
- `F02` in=304.4 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, có bóng vai người bên trái khung hình | phòng họp báo | không rõ
- `F02` in=312.4 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, cúi nhìn rồi ngẩng lên nói | phòng họp báo | không rõ
- `F02` in=320.3 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ra hiệu tay và quay đầu | phòng họp báo | không rõ
- `F02` in=328.2 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, quay đầu sang bên rồi nhìn xuống | phòng họp báo | không rõ
- `F02` in=336.2 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, nhìn xuống rồi ngẩng đầu nói | phòng họp báo | không rõ
- `F02` in=344.1 (dur=7.9s, CL=4): Người đàn ông mặc vest phát biểu tại bàn họp báo, ngẩng đầu nói và ra hiệu tay | phòng họp báo | không rõ
### F05 (35 clean unused shots)
- `F05` in=0.0 (dur=8.0s, CL=4): Phòng huấn luyện rộng có mô hình tàu vũ trụ và nhóm người quanh bàn dài | trong phòng huấn luyện | không rõ
- `F05` in=8.0 (dur=8.0s, CL=4): Nhóm người họp quanh bàn và ba phi hành gia mặc đồ bay xanh | trong phòng họp | không rõ
- `F05` in=15.9 (dur=8.0s, CL=3): Ảnh chân dung cũ của thanh niên tóc xoăn trên nền đen |  | không rõ
- `F05` in=23.9 (dur=8.0s, CL=3): Ảnh đen trắng thanh niên ngồi trên thân cây đổ trong rừng và ảnh chân dung | trong rừng | không rõ
- `F05` in=31.8 (dur=8.0s, CL=3): Ảnh chân dung đen trắng và ảnh nhóm ba thanh niên |  | không rõ
- `F05` in=39.8 (dur=8.0s, CL=4): Ảnh nhóm đen trắng chuyển sang cảnh phỏng vấn phi hành gia mặc áo polo đen | trong phòng phỏng vấn | Fyodor Yurchikhin
- `F05` in=47.8 (dur=8.0s, CL=5): Người đàn ông mặc áo polo đen đang trả lời phỏng vấn và cử chỉ tay | trong phòng phỏng vấn | không rõ
- `F05` in=63.7 (dur=8.0s, CL=3): Ảnh tư liệu các kỹ sư đeo tai nghe, nghe điện thoại và ngồi trong phòng điều khiển | phòng điều khiển | không rõ
- `F05` in=71.6 (dur=8.0s, CL=3): Ảnh tư liệu người đàn ông có ria mép ngồi trong phòng máy tính, ảnh chân dung cận mặt rồi chuyển mờ sang ảnh nhóm nam giới | phòng điều khiển, trong nhà | không rõ
- `F05` in=87.6 (dur=8.0s, CL=4): Ảnh nhóm nam giới, chuyển sang ảnh tập thể phi hành đoàn trong trạm vũ trụ và ảnh phi hành gia mặc áo xanh nhìn qua cửa sập tròn | trong nhà, trong trạm vũ trụ | không rõ
- `F05` in=119.4 (dur=8.0s, CL=4): Phi hành gia mặc áo xanh cười chui qua cửa sập tròn, chuyển mờ sang ảnh dọc phi hành gia cầm máy ảnh ống kính lớn | trong trạm vũ trụ | không rõ
- `F05` in=135.3 (dur=8.0s, CL=5): Chuyển mờ từ ảnh phi hành gia cầm máy ảnh sang cảnh phỏng vấn người đàn ông mặc áo đen đang nói và cử động tay trước nền xanh | trong trạm vũ trụ, phòng phỏng vấn | không rõ
- `F05` in=143.3 (dur=8.0s, CL=4): Người đàn ông áo đen phỏng vấn mỉm cười, chuyển sang người đàn ông đầu trọc mặc áo xanh, rồi sang ảnh dọc em bé mặc đồ trắng | phòng phỏng vấn | không rõ
- `F05` in=151.2 (dur=8.0s, CL=4): Chuỗi ảnh thời thơ ấu: bé trai trong phao bơi, bé trai đứng ngoài trời ôm chó và cậu bé áo xanh ngồi trước dãy núi cao | ngoài trời, vùng núi | không rõ
- `F05` in=159.2 (dur=8.0s, CL=5): Ảnh cậu bé ngồi trước dãy núi, chuyển sang cảnh phỏng vấn người đàn ông đầu trọc mặc áo đen có thẻ tên trước nền xanh | vùng núi, phòng phỏng vấn | Luca Parmitano
- `F05` in=167.2 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=175.1 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=183.1 (dur=8.0s, CL=3): Ảnh tư liệu thanh niên mặc áo khoác xanh đứng ở quảng trường, chuyển sang ảnh chơi đàn guitar điện | Quảng trường có chim bồ câu; phòng trong nhà | không rõ
- `F05` in=191.1 (dur=8.0s, CL=3): Loạt ảnh tư liệu: thanh niên chơi đàn guitar, thổi nến bánh sinh nhật và đôi nam nữ mặc lễ phục | Trong nhà | không rõ
- `F05` in=199.0 (dur=8.0s, CL=3): Ảnh tư liệu chàng trai mặc lễ phục tuxedo đứng ngoài trời, chồng hình chuyển sang ảnh đứng giữa đồng cỏ | Ngoài trời có cây xanh | không rõ
- `F05` in=207.0 (dur=8.0s, CL=3): Ảnh tư liệu người mặc đồ bảo hộ đứng giữa cánh đồng vùng núi, chồng hình chuyển sang ảnh người đàn ông mặc quân phục xanh đậm | Cánh đồng vùng núi; phòng trưng bày trong nhà | không rõ
- `F05` in=215.0 (dur=8.0s, CL=4): Ảnh người đàn ông mặc quân phục chuyển sang ảnh cận cảnh mặc áo khoác xanh đậm có logo ESA | Trong nhà | không rõ
- `F05` in=230.9 (dur=8.0s, CL=4): Ảnh chân dung người đàn ông mặc áo polo đen chuyển sang ảnh mặc đồ phi hành gia trước lá cờ ba màu xanh trắng đỏ | Phông nền chụp ảnh studio | không rõ
- `F05` in=238.9 (dur=8.0s, CL=4): Ảnh chân dung người đàn ông mặc đồ phi hành gia mờ dần chuyển sang cảnh phỏng vấn mặc áo polo đen | Phòng chụp ảnh studio; phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=246.9 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=254.8 (dur=8.0s, CL=4): Người đàn ông mặc áo polo đen trả lời phỏng vấn | Phòng phỏng vấn nền xanh dương | không rõ
- `F05` in=262.8 (dur=8.0s, CL=3): Nữ phi hành gia mặc đồ xanh mỉm cười, chuyển sang ảnh gia đình và ảnh hai trẻ em trên đường đất | Trong nhà và cánh đồng ngoài trời | không rõ
- `F05` in=294.7 (dur=8.0s, CL=3): Ảnh chân dung bé gái áo hồng, chuyển sang ảnh cô gái ngồi chơi đàn piano | Trong nhà | không rõ
- `F05` in=310.7 (dur=8.0s, CL=4): Phụ nữ tóc vàng mặc áo polo đen đang trả lời phỏng vấn | Phòng phỏng vấn phông xanh | không rõ
- `F05` in=349.2 (dur=7.6s, CL=4): Ảnh chân dung nữ phi hành gia áo xanh bên cờ Mỹ, chuyển chồng hình sang ảnh tập thể phi hành gia làm mờ xung quanh | Studio | không rõ
- `F05` in=356.8 (dur=7.6s, CL=4): Nhóm phi hành gia trong trạm vũ trụ và tàu vũ trụ gắn cánh tay robot ngoài không gian | Trong trạm vũ trụ và ngoài không gian | không rõ
- `F05` in=364.5 (dur=7.6s, CL=4): Nữ phi hành gia bay lơ lửng và hai phi hành gia làm việc trong khoang quan sát | Trong trạm vũ trụ | không rõ
- `F05` in=372.1 (dur=7.6s, CL=4): Hai phi hành gia bên máy tính và nữ phi hành gia cười bên cửa sổ tròn | Trong trạm vũ trụ | không rõ
- `F05` in=379.7 (dur=7.6s, CL=4): Nữ nhân vật mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F05` in=387.4 (dur=7.6s, CL=4): Nữ nhân vật phỏng vấn chuyển sang cảnh Trái Đất nhìn từ quỹ đạo | Trường quay và ngoài không gian | không rõ
### F06 (30 clean unused shots)
- `F06` in=0.0 (dur=8.0s, CL=4): dãy bàn máy tính có nhân viên ngồi làm việc, sau đó chuyển sang phi hành gia cầm micro | phòng điều khiển và bên trong khoang trạm vũ trụ | không rõ
- `F06` in=8.0 (dur=8.0s, CL=4): phi hành gia mặc áo tối màu cầm micro nói chuyện trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=16.0 (dur=8.0s, CL=4): phi hành gia cầm micro ở tầm ngực nói chuyện trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=24.0 (dur=8.0s, CL=4): phi hành gia cầm micro rồi đưa lên miệng nói trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=32.0 (dur=8.0s, CL=4): phi hành gia đưa micro gần miệng nói rồi hạ xuống trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=40.0 (dur=8.0s, CL=4): phi hành gia cầm micro đứng lơ lửng lắng nghe trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=48.0 (dur=8.0s, CL=4): phi hành gia cầm micro nhìn thẳng máy quay trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=56.0 (dur=8.0s, CL=4): phi hành gia cầm micro mỉm cười lắng nghe trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=64.0 (dur=8.0s, CL=4): phi hành gia cầm micro khẽ cử động hai tay trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=72.0 (dur=8.0s, CL=4): phi hành gia cầm micro chắp tay phía trước và mỉm cười trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=80.0 (dur=8.0s, CL=4): phi hành gia mỉm cười, thả lỏng tay rồi cầm micro đưa lên trước cờ Ý và biểu ngữ ESA | bên trong khoang trạm vũ trụ | không rõ
- `F06` in=88.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro mỉm cười nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=96.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=104.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen hạ micro xuống ngang bụng khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=112.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen đặt hai tay trước bụng rồi cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=120.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro rồi hạ tay trước bụng khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=128.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen nói chuyện, đưa tay cầm micro trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=136.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=144.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro đưa lên trước ngực nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=152.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro và ra hiệu bằng tay khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=160.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro, tay trái cử chỉ khi nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=168.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện và cử chỉ tay trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=176.0 (dur=8.0s, CL=4): Phi hành gia mặc áo polo đen cầm micro nói chuyện trước cờ ESA và cờ Ý | Trong khoang trạm vũ trụ nhiều thiết bị | không rõ
- `F06` in=184.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện trước cờ ESA và cờ Ý | khoang trạm vũ trụ | không rõ
- `F06` in=192.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, cử chỉ tay | khoang trạm vũ trụ | không rõ
- `F06` in=200.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, giơ tay phải | khoang trạm vũ trụ | không rõ
- `F06` in=208.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, mở hai tay | khoang trạm vũ trụ | không rõ
- `F06` in=216.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, giơ hai tay | khoang trạm vũ trụ | không rõ
- `F06` in=224.0 (dur=8.0s, CL=4): phi hành gia cầm micro nói chuyện, cử chỉ tay | khoang trạm vũ trụ | không rõ
- `F06` in=232.0 (dur=8.0s, CL=4): phi hành gia cầm micro, vươn tay lấy và cầm tờ giấy | khoang trạm vũ trụ | không rõ
### F09 (10 clean unused shots)
- `F09` in=0.0 (dur=7.9s, CL=3): Người đàn ông trọc đầu mặc áo xanh và ảnh cũ em bé mặc đồ trắng | Trong nhà | không rõ
- `F09` in=7.9 (dur=7.9s, CL=3): Ảnh tư liệu cậu bé ở hồ bơi, đứng bên chó và ngồi trên sườn núi | Ngoài trời và vùng núi | không rõ
- `F09` in=15.8 (dur=7.9s, CL=4): Ảnh cậu bé trên núi chuyển sang người đàn ông mặc áo đen trả lời phỏng vấn | Vùng núi và trường quay | không rõ
- `F09` in=23.8 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F09` in=31.7 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F09` in=39.6 (dur=7.3s, CL=3): Ảnh thanh niên mặc áo khoác xanh ở quảng trường và ảnh chơi đàn guitar điện | Quảng trường và trong phòng | không rõ
- `F09` in=46.9 (dur=7.3s, CL=3): Ảnh thanh niên chơi đàn guitar điện, cắt bánh sinh nhật và cặp đôi mặc lễ phục | Trong nhà | không rõ
- `F09` in=98.1 (dur=7.3s, CL=4): ảnh phi hành gia mặc đồ vũ trụ chuyển sang cảnh phỏng vấn người đàn ông trọc đầu mặc áo polo đen | trường quay nền xanh đậm | không rõ
- `F09` in=105.4 (dur=7.3s, CL=5): người đàn ông trọc đầu mặc áo polo đen đang trả lời phỏng vấn | trường quay nền xanh đậm | không rõ
- `F09` in=112.7 (dur=7.3s, CL=4): Người đàn ông mặc áo thun đen có logo ESA đang nói chuyện phỏng vấn | Phòng ghi hình phông xanh | không rõ
### F12 (1 clean unused shots)
- `F12` in=0.0 (dur=7.9s, CL=3): nhân viên ngồi tại bàn điều khiển có logo Mission Operations | phòng điều khiển | không rõ
