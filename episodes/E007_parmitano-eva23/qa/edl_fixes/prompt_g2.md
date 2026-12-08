You are Opus 5.5 High fixing failed contact-sheet scenes for Raumzeugen E007 (g2: ['ch03', 'ch04', 'ch05']).
Below are 45 scenes that GPT 6.2 sol marked SỬA in qa/sheet_review.md, followed by the verified clean replacement catalog.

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

## FAILED SCENES IN g2 (45 scenes)
[
  {
    "id": "ch03_s01",
    "ch": "ch03",
    "current": {
      "id": "ch03_s01",
      "at": "ch03_1",
      "kind": "clip",
      "src": "F11",
      "in": 19.34,
      "year": 2013,
      "why": "Mở chương 5,1 s sạch cho tên chương: găng tay nối đầu cáp NOD3, băng EVA-23 thật (F01@227.0)"
    },
    "gpt_issue": "[major] Cảnh mở chương nêu ngày 16/7/2013 lúc 11:57, nhưng cả ba khung đều là cảnh chuẩn bị Soyuz trên mặt đất, không phải EVA-23.",
    "gpt_fix": "Mở chương bằng tư liệu đúng EVA-23 ngày 16/7/2013; nếu hình không ghi lại đúng lúc bắt đầu, giữ 11:57 UTC trên thanh chương như mốc sự kiện, không như giờ quay."
  },
  {
    "id": "ch03_s02",
    "ch": "ch03",
    "current": {
      "id": "ch03_s02",
      "at": "ch03_1:Weltzeit",
      "kind": "still",
      "src": "I26",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "11:57 UTC · EVA-23",
        "at": 0.3,
        "dur": 3.5
      }
    },
    "gpt_issue": "[major] Khung duy nhất là EVA 35 của Nga, không phải Cassidy và Parmitano chuyển bộ đồ sang pin riêng. Thẻ 11:57 UTC · EVA-23 gán nhầm sự kiện cho ảnh.",
    "gpt_fix": "Thay bằng tư liệu đúng của Cassidy và Parmitano lúc mở đầu EVA-23. Nếu không có hình lúc chuyển pin, đặt mốc 11:57 UTC trên đồ họa dòng thời gian."
  },
  {
    "id": "ch03_s03",
    "ch": "ch03",
    "current": {
      "id": "ch03_s03",
      "at": "ch03_1:Der",
      "kind": "still",
      "src": "I27",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cận là EVA 35 của Nga, không phải lần ra ngoài thứ hai của Cassidy và Parmitano mà lời đang kể.",
    "gpt_fix": "Dùng ảnh hoặc video đúng lúc bắt đầu EVA-23; nếu không có, dùng đồ họa đối chiếu giờ bắt đầu thực tế với giờ dự kiến."
  },
  {
    "id": "s068",
    "ch": "ch03",
    "current": {
      "id": "s068",
      "at": "ch03_1:Die#3",
      "kind": "clip",
      "src": "F11",
      "in": 33.75,
      "year": 2013,
      "why": "\"trennen sich\": phi hành gia làm việc gần cửa khoang, băng EVA-23 (F01@56.3), 3,6 s"
    },
    "gpt_issue": "[major] Cả ba khung quay thao tác chuẩn bị Soyuz dưới đất, không phải hai phi hành gia tách ra làm việc bên ngoài ISS.",
    "gpt_fix": "Dùng toàn cảnh EVA-23 hoặc hai cú máy đúng sự kiện cho thấy hai người đi về các vị trí làm việc khác nhau."
  },
  {
    "id": "ch03_s05",
    "ch": "ch03",
    "current": {
      "id": "ch03_s05",
      "at": "ch03_1:Parmitano#2",
      "kind": "clip",
      "src": "F11",
      "in": 70.75,
      "year": 2013,
      "why": "\"verlegt Kabel\": găng tay đi cáp trên vỏ Node 3 (F01@240.4), 3,3 s"
    },
    "gpt_issue": "[major] Cả ba khung là cận cảnh cụm động cơ tên lửa Soyuz, không khớp lời kể Parmitano đi dây bên ngoài ISS.",
    "gpt_fix": "Thay bằng tư liệu Parmitano đi dây trong EVA-23 hoặc sơ đồ minh họa tuyến cáp bên ngoài ISS."
  },
  {
    "id": "ch03_s06",
    "ch": "ch03",
    "current": {
      "id": "ch03_s06",
      "at": "ch03_1:Modul",
      "kind": "clip",
      "src": "F11",
      "in": 93.34,
      "year": 2013,
      "why": "Cáp cho mô-đun Nga sắp tới: cận găng tay thao tác dây cáp (F01@258.4); không có hình Nauka, lời không chỉ hình"
    },
    "gpt_issue": "[major] Toàn cảnh trong nhà lắp ráp là tên lửa Soyuz, dễ khiến người xem tưởng đó là mô-đun Nauka vừa được gọi tên.",
    "gpt_fix": "Dùng ảnh đúng mô-đun Nauka trong giai đoạn chuẩn bị hoặc mô hình đúng cấu hình; nếu dùng ảnh khác ngày, ghi thời điểm tư liệu."
  },
  {
    "id": "ch03_s07",
    "ch": "ch03",
    "current": {
      "id": "ch03_s07",
      "at": "ch03_2",
      "kind": "clip",
      "src": "F11",
      "in": 106.09,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "12:41 UTC · Wasser im Helm",
        "at": 0.3,
        "dur": 3.5
      },
      "why": "Phút 44, 12:41 UTC (F19): phi hành gia di chuyển dọc thân trạm (F01@64.2); thẻ cách o03 hơn 9 s"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh kỹ thuật viên làm việc trên tên lửa Soyuz dưới đất. Thẻ 12:41 UTC · Wasser im Helm gắn nhầm cảnh này với báo cáo có nước trong mũ ở EVA-23.",
    "gpt_fix": "Thay bằng tư liệu đúng của EVA-23 tại mốc báo cáo; nếu không có hình đúng khoảnh khắc, đặt thẻ 12:41 UTC trên đồ họa dòng thời gian."
  },
  {
    "id": "ch03_s08",
    "ch": "ch03",
    "current": {
      "id": "ch03_s08",
      "at": "ch03_2:Nicht",
      "kind": "clip",
      "src": "F11",
      "in": 100.72,
      "year": 2013,
      "why": "\"Nicht aus dem Trinkbeutel\": phi hành gia bám kết cấu (F01@80.0), 2,8 s"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh chuẩn bị Soyuz trong nhà lắp ráp, không khớp lời kể về nghi vấn túi nước trong bộ đồ EVA của Parmitano.",
    "gpt_fix": "Dùng tư liệu EVA ngày 16/7/2013 của Parmitano hoặc sơ đồ đúng loại túi nước trong bộ đồ EVA, không trình bày túi nước như nguồn rò đã được xác nhận."
  },
  {
    "id": "ch03_s09",
    "ch": "ch03",
    "current": {
      "id": "ch03_s09",
      "at": "ch03_2:Und",
      "kind": "clip",
      "src": "F11",
      "in": 118.64,
      "year": 2013,
      "why": "\"sagt zu Cassidy einen Satz\": thân mô-đun, cáp, bộ đồ (F01@103.8), dẫn vào tiếng gốc"
    },
    "gpt_issue": "[major] Cận cảnh bàn tay thao tác trên thiết bị Soyuz không khớp đoạn Parmitano nói với Cassidy trong EVA; không nhận ra hai người trong khung.",
    "gpt_fix": "Đổi sang tư liệu đúng EVA ngày 16/7/2013 có Parmitano hoặc Cassidy để dẫn vào câu trích."
  },
  {
    "id": "ch03_s12",
    "ch": "ch03",
    "current": {
      "id": "ch03_s12",
      "at": "ch03_3",
      "kind": "clip",
      "src": "F11",
      "in": 138.56,
      "year": 2013,
      "why": "\"Wie beim letzten Mal\": băng NASA EVA-22 ngày 9/7 (F03@94.8), 2,5 s"
    },
    "gpt_issue": "[major] Cả ba khung vẫn là cảnh Soyuz trong nhà lắp ráp, trong khi lời nhắc «lần trước» để dẫn về EVA đầu tiên của Parmitano.",
    "gpt_fix": "Cắt sang tư liệu EVA ngày 9/7/2013 ngay từ câu «Wie beim letzten Mal», rồi đổi góc ở cảnh kế tiếp."
  },
  {
    "id": "ch03_s13",
    "ch": "ch03",
    "current": {
      "id": "ch03_s13",
      "at": "ch03_3:den",
      "kind": "still",
      "src": "I28",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh ISS036E035126 thuộc EVA 35 của Nga, không phải EVA đầu tiên của Parmitano ngày 9/7/2013 như lời kể.",
    "gpt_fix": "Thay bằng ảnh hoặc video đã xác minh của EVA ngày 9/7/2013 có Parmitano, không dùng EVA Nga để thay thế."
  },
  {
    "id": "ch03_s14",
    "ch": "ch03",
    "current": {
      "id": "ch03_s14",
      "at": "ch03_3:Diesmal",
      "kind": "clip",
      "src": "F11",
      "in": 169.45,
      "year": 2013,
      "why": "\"Diesmal ... noch draußen\": quay lại băng EVA-23 (F01@147.0)"
    },
    "gpt_issue": "[major] Cả ba khung là người đứng cạnh xe dưới mặt đất, không khớp lời kể Parmitano vẫn ở ngoài ISS và nước vẫn tiếp tục rò.",
    "gpt_fix": "Đổi sang tư liệu đúng buổi EVA năm 2013 cho thấy Parmitano còn ở ngoài ISS."
  },
  {
    "id": "ch03_s15",
    "ch": "ch03",
    "current": {
      "id": "ch03_s15",
      "at": "ch03_4",
      "kind": "clip",
      "src": "F11",
      "in": 174.99,
      "year": 2013,
      "why": "Cassidy tới gần nhìn qua kính, găng tay tiến vào khung (F01 0:48, theo ý đồ; F01@48.4, tránh khung nhiễu của F01@40.5)"
    },
    "gpt_issue": "[major] Cả ba khung là cụm động cơ Soyuz; không thấy Cassidy tiếp cận Parmitano hay nhìn qua kính mũ.",
    "gpt_fix": "Dùng tư liệu đúng buổi EVA có Cassidy tiếp cận Parmitano; nếu không có góc quay thao tác nhìn qua kính, dùng sơ đồ minh họa rõ ràng."
  },
  {
    "id": "ch03_s16",
    "ch": "ch03",
    "current": {
      "id": "ch03_s16",
      "at": "ch03_4:Woher",
      "kind": "clip",
      "src": "F11",
      "in": 192.48,
      "year": 2013,
      "why": "\"Woher kommt es?\": phi hành gia di chuyển ngoài trạm (F01@27.7), 3,1 s"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển Soyuz, sai đối tượng khi lời đặt câu hỏi về túi nước uống trong bộ đồ EVA.",
    "gpt_fix": "Đổi sang ảnh kỹ thuật hoặc sơ đồ đúng bộ đồ EMU, chỉ rõ vị trí túi nước uống."
  },
  {
    "id": "ch03_s17",
    "ch": "ch03",
    "current": {
      "id": "ch03_s17",
      "at": "ch03_4:Parmitano",
      "kind": "clip",
      "src": "F11",
      "in": 238.32,
      "year": 2013,
      "why": "\"saugt den Beutel leer\": cận mũ và bộ đồ Parmitano (F01@128.4), 4,1 s, hết trước 132,7"
    },
    "gpt_issue": "[major] Cả ba khung là tên lửa trên bệ vận chuyển, không khớp hành động Parmitano hút cạn túi nước để loại trừ nghi vấn.",
    "gpt_fix": "Dùng sơ đồ minh họa túi nước và ống uống trong bộ đồ EMU, thể hiện túi cạn dần."
  },
  {
    "id": "ch03_s18",
    "ch": "ch03",
    "current": {
      "id": "ch03_s18",
      "at": "ch03_4:Der",
      "kind": "clip",
      "src": "F11",
      "in": 244.99,
      "year": 2013,
      "why": "\"knapp einen Liter\": ống dẫn, tay áo bộ đồ (F01@215.6), 2,3 s"
    },
    "gpt_issue": "[major] Cả ba khung vẫn là Soyuz, trong khi dung tích gần một lít mà lời nêu là của túi nước uống.",
    "gpt_fix": "Cho thấy đúng túi nước của bộ đồ EMU và ghi ngắn «knapp 1 Liter»."
  },
  {
    "id": "ch03_s19",
    "ch": "ch03",
    "current": {
      "id": "ch03_s19",
      "at": "ch03_4:Jetzt",
      "kind": "still",
      "src": "I29",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      }
    },
    "gpt_issue": "[major] Ảnh cho thấy thao tác với bộ đồ EMU trong khoang khóa khí, không khớp bước ngoặt ngoài ISS: túi đã cạn mà nước sau gáy Parmitano vẫn tăng.",
    "gpt_fix": "Dùng sơ đồ mũ EMU cho thấy nước tiếp tục tích tụ sau gáy dù túi uống đã cạn."
  },
  {
    "id": "s10_25",
    "ch": "ch03",
    "current": {
      "id": "s10_25",
      "at": "ch03_5:Um",
      "kind": "clip",
      "src": "F11",
      "in": 283.73,
      "year": 2013,
      "why": "13:00, Parmitano nêu nghi Kühlunterwäsche: phi hành gia bên dây cáp (F01@154.2); 13:00 chỉ ở lời (ý đồ)"
    },
    "gpt_issue": "[major] Cả bốn khung cho thấy đuôi tên lửa Soyuz trên mặt đất, không khớp mốc 13:00 khi Parmitano nêu nghi vấn về áo làm mát trong EVA.",
    "gpt_fix": "Đổi sang hình Parmitano trong EVA ngày 16/7 hoặc dùng bản ghi liên lạc đúng mốc 13:00."
  },
  {
    "id": "ch03_s26",
    "ch": "ch03",
    "current": {
      "id": "ch03_s26",
      "at": "ch03_6:Durch",
      "kind": "still",
      "src": "I10",
      "motion": "auto",
      "year": 2013,
      "why": "\"Durch diese Schläuche fließt kaltes Wasser\": Cassidy làm sạch mạch nước EMU trên ISS (I10)"
    },
    "gpt_issue": "[major] Khung tĩnh cho thấy Chris Cassidy làm việc cạnh bộ đồ, nhưng không thấy rõ mạng ống làm mát mà câu «diese Schläuche» chỉ tới.",
    "gpt_fix": "Đổi sang cận cảnh mạng ống trên áo làm mát của bộ đồ EVA thời ISS 2013, hoặc dùng sơ đồ đúng cấu tạo."
  },
  {
    "id": "ch03_s28",
    "ch": "ch03",
    "current": {
      "id": "ch03_s28",
      "at": "ch03_6:Houston",
      "kind": "clip",
      "src": "F11",
      "in": 255.87,
      "year": 2013,
      "why": "\"Houston fragt\": phòng điều khiển trên băng EVA-23 (F01@317.5)"
    },
    "gpt_issue": "[major] Cả ba khung cho thấy động vật ngoài bãi cỏ, không liên quan đến lúc Houston hỏi về liên lạc vô tuyến.",
    "gpt_fix": "Đổi sang tư liệu phòng điều khiển Houston hoặc cảnh EVA đúng ngày 16.7.2013, đồng bộ với câu hỏi qua vô tuyến."
  },
  {
    "id": "s070",
    "ch": "ch03",
    "current": {
      "id": "s070",
      "at": "ch03_7:Und",
      "kind": "clip",
      "src": "F11",
      "in": 266.15,
      "year": 2013,
      "why": "\"kriecht weiter nach vorn\": găng tay đưa sát ống kính (F01@161.3)"
    },
    "gpt_issue": "[major] Cả ba khung là cảnh vận chuyển tên lửa Soyuz, không khớp lời kể nước đang lan về phía trước trong mũ bảo hiểm.",
    "gpt_fix": "Đổi sang tư liệu EVA của Parmitano hoặc sơ đồ mũ bảo hiểm minh họa hướng nước lan theo lời kể."
  },
  {
    "id": "s048",
    "ch": "ch03",
    "current": {
      "id": "s048",
      "at": "ch03_8:Aber",
      "kind": "clip",
      "src": "F11",
      "in": 75.53,
      "year": 2013,
      "why": "Kết treo \"nicht das Wort\": phòng điều khiển, người áo trắng rời khung (F01@346.2), cảnh lặng"
    },
    "gpt_issue": "[major] Cả ba khung quay lại xưởng Soyuz ngay khi lời nhấn vào cách Houston gọi quyết định dừng EVA.",
    "gpt_fix": "Dùng một góc khác của phòng điều khiển trong tư liệu F01 hoặc đồ họa ngắn làm nổi bật cụm «EVA Terminate»."
  },
  {
    "id": "s124",
    "ch": "ch04",
    "current": {
      "id": "s124",
      "at": "ch04_1",
      "kind": "still",
      "src": "I94",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất ban đêm không khớp câu giới thiệu giám đốc bay David Korth và chuyển sang người trực micro ở Houston.",
    "gpt_fix": "Dùng ảnh hoặc cảnh tư liệu đã xác minh đúng David Korth khi đọc tên ông; chuyển sang hình người trực micro khi lời giới thiệu đến người đó."
  },
  {
    "id": "s002",
    "ch": "ch04",
    "current": {
      "id": "s002",
      "at": "ch04_1:Am+1.6",
      "kind": "clip",
      "src": "F01",
      "in": 299.45,
      "year": 2013,
      "why": "'Am Mikrofon sitzt ... Shane Kimbrough. Er ist Capcom': máy lia dọc dãy bàn điều khiển, chạy liền tới tiếng gốc o06. Không gắn nhãn tên vì không nhận ra Kimbrough trong khung (H.4 mục 1); tên/vai hiện ở dòng người nói của phụ đề o06, nên bỏ thẻ nhân vật trong y_do để không trùng và giữ trần chữ. Nguồn 353.5-~360.2 (cảnh 353.3-360.5)."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh EVA ngoài ISS, trong khi lời đang giới thiệu Shane Kimbrough và vai trò CAPCOM ở mặt đất.",
    "gpt_fix": "Đổi sang ảnh hoặc video xác thực của Shane Kimbrough, ưu tiên tư liệu ông làm CAPCOM tại phòng điều khiển."
  },
  {
    "id": "s126",
    "ch": "ch04",
    "current": {
      "id": "s126",
      "at": "ch04_3",
      "kind": "still",
      "src": "I96",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ở câu chuyển ý vì sao Parmitano phải quay về một mình, khung chỉ có Trái Đất và một phần tấm pin, không cho thấy người hay tình huống.",
    "gpt_fix": "Dùng tư liệu đúng cuộc EVA hoặc sơ đồ cho thấy Parmitano quay về khoang khóa khí trước còn Cassidy ở lại Z1."
  },
  {
    "id": "s04_12",
    "ch": "ch04",
    "current": {
      "id": "s04_12",
      "at": "ch04_3:Cassidy",
      "kind": "still",
      "src": "I37",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Lời kể Cassidy ở ngoài ISS, thu dọn tại giàn Z1; ảnh lại là Parmitano bên trong Node 3.",
    "gpt_fix": "Thay bằng tư liệu đúng cuộc EVA cho thấy Cassidy tại Z1, hoặc dùng sơ đồ đánh dấu vị trí Cassidy trên giàn Z1."
  },
  {
    "id": "s04_13",
    "ch": "ch04",
    "current": {
      "id": "s04_13",
      "at": "ch04_4",
      "kind": "clip",
      "src": "F11",
      "in": 181.46,
      "year": 2013,
      "why": "'Um 13:06 Uhr macht sich Parmitano auf den Weg': góc nhìn camera mũ dọc thân trạm, tay găng góc dưới phải, cảm giác bắt đầu di chuyển. Nguồn 295.5-~298.7 (cảnh 295.3-301.7). Không trùng ch00 (277.9-282.6) và ch05 (từ 302.0)."
    },
    "gpt_issue": "[major] Cả ba khung là cụm động cơ tên lửa Soyuz dưới mặt đất, không phải Parmitano bắt đầu quay về khoang khóa khí lúc 13:06 UTC.",
    "gpt_fix": "Thay bằng tư liệu EVA đã đối chiếu mốc 13:06 UTC; nếu không có, dùng sơ đồ tuyến quay về khoang khóa khí."
  },
  {
    "id": "s04_14",
    "ch": "ch04",
    "current": {
      "id": "s04_14",
      "at": "ch04_4:Er",
      "kind": "clip",
      "src": "F11",
      "in": 196.11,
      "year": 2013,
      "why": "'Er hangelt sich an den Haltegriffen entlang, Hand über Hand': phi hành gia leo dọc thân trạm, đúng động tác. Nguồn 72.3-~75.9 (cảnh 72.1-80.0, dừng xa khung cuối ám xanh)."
    },
    "gpt_issue": "[major] Cả ba khung chiếu cảnh đưa tên lửa Soyuz ra khỏi nhà lắp ráp, không phải Parmitano bám tay vịn bên ngoài ISS.",
    "gpt_fix": "Đổi sang tư liệu EVA ngày 16/7/2013 cho thấy Parmitano di chuyển dọc tay vịn; nếu không có đúng cú máy, dùng sơ đồ đường di chuyển trên ISS."
  },
  {
    "id": "s04_15",
    "ch": "ch04",
    "current": {
      "id": "s04_15",
      "at": "ch04_4:Eine",
      "kind": "clip",
      "src": "F11",
      "in": 276.19,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "13:08 UTC · Funk gestört",
        "at": 2.6,
        "dur": 3.0
      },
      "why": "'Eine Sicherungsleine ... Um 13:08 Uhr wird der Funk brüchig': ống dẫn, dây cáp, tay áo sát vỏ trạm. Thẻ mốc „13:08 UTC“ (F25) hiện đúng lúc lời đọc giờ, cách o06 hơn 40 s. Nguồn 208.1-~213.8 (cảnh 207.9-215.5)."
    },
    "gpt_issue": "[major] Cả bốn khung là cận cảnh động cơ Soyuz, không liên quan đến dây an toàn hay liên lạc EVA. Thẻ 13:08 UTC dễ khiến người xem tưởng đây là hình ghi đúng lúc liên lạc chập chờn.",
    "gpt_fix": "Dùng tư liệu EVA cho thấy dây an toàn hoặc sơ đồ điểm neo trên ISS. Đặt mốc 13:08 UTC trên đoạn tư liệu đúng thời điểm hoặc trên dòng thời gian minh họa."
  },
  {
    "id": "s04_16",
    "ch": "ch04",
    "current": {
      "id": "s04_16",
      "at": "ch04_4:Das",
      "kind": "clip",
      "src": "F11",
      "in": 291.1,
      "year": 2013,
      "why": "'Das Wasser hat die Kopfhörer und das Mikrofon ... erreicht': cận tay áo và ống dẫn của bộ đồ, không khẳng định thấy nước. Nguồn 215.8-~220.2 (cảnh 215.6-223.3)."
    },
    "gpt_issue": "[major] Cả ba khung tiếp tục chiếu cụm động cơ Soyuz từ cảnh trước, trong khi lời kể nước đã tới tai nghe và micrô trong mũ vải của Parmitano.",
    "gpt_fix": "Thay bằng sơ đồ cắt lớp mũ EVA, chỉ vị trí tai nghe và micrô mà nước đã chạm tới."
  },
  {
    "id": "s075",
    "ch": "ch04",
    "current": {
      "id": "s075",
      "at": "ch04_5:Um#2",
      "kind": "still",
      "src": "I12",
      "year": 2013,
      "motion": "auto",
      "infocard": {
        "type": "time",
        "text": "13:09 UTC · Erdschatten",
        "at": 0.1,
        "dur": 3.2
      }
    },
    "gpt_issue": "[major] Khung duy nhất cho thấy Karen Nyberg trong khoang Quest, không cho thấy hoàng hôn trên quỹ đạo. Thẻ «13:09 UTC · Erdschatten» dễ khiến ảnh được hiểu là ghi đúng khoảnh khắc đó.",
    "gpt_fix": "Thay bằng tư liệu đúng thời điểm hoặc sơ đồ minh họa rõ ISS đi vào bóng Trái Đất; đặt mốc 13:09 UTC trên hình thay thế."
  },
  {
    "id": "s04_21",
    "ch": "ch05",
    "current": {
      "id": "s04_21",
      "ch": "ch05",
      "at": "ch05_1",
      "kind": "clip",
      "src": "F13",
      "in": 56.43,
      "year": 2014,
      "reason": "Mở chương dưới tên chương (~4,8 s, ≥ 3,5 s): cụm khoang trạm tối, ám đỏ trên băng EVA-23 thật đúng 'Im Erdschatten … schlagartig dunkel' (F26); nằm trọn cảnh 14.2-21.0."
    },
    "gpt_issue": "[major] Cả ba khung là sơ đồ sao chổi Siding Spring gần Sao Hỏa, không phải ISS đi vào bóng Trái Đất hay đường trở về khoang Quest. Hình cũng không khớp nguồn EVA đã khai.",
    "gpt_fix": "Thay bằng tư liệu EVA đúng sự kiện năm 2013 hoặc sơ đồ ISS đi vào bóng Trái Đất và chỉ hướng về khoang Quest; cập nhật nguồn và năm."
  },
  {
    "id": "ch05_s01",
    "ch": "ch05",
    "current": {
      "id": "ch05_s01",
      "ch": "ch05",
      "at": "ch05_1:dreht",
      "kind": "clip",
      "src": "F13",
      "in": 82.71,
      "year": 2014,
      "reason": "'dreht sich … kopfüber an der Station hängt': phi hành gia bám kết cấu thân trạm (F01@80.0), ~4,2 s, hết trước 85.0; điểm vào khác ch03."
    },
    "gpt_issue": "[major] Khung đầu là thiết bị không gian, hai khung sau là hình thiên văn; không khung nào cho thấy Parmitano xoay người treo đầu xuống trên ISS. Nguồn EVA của Gerst năm 2014 cũng không phải sự kiện này.",
    "gpt_fix": "Dùng tư liệu đúng EVA của Parmitano năm 2013 nếu có; nếu không, dựng minh họa rõ động tác xoay đầu xuống so với thân trạm và cập nhật khai báo cảnh."
  },
  {
    "id": "ch05_s04",
    "ch": "ch05",
    "current": {
      "id": "ch05_s04",
      "ch": "ch05",
      "at": "ch05_2",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Không có hình thật lúc ISS vào bóng Trái Đất cùng vị trí Parmitano lộn ngược (camera mũ chỉ ghi ánh đỏ tối, không cho thấy toàn cảnh). Sa bàn: nền đêm Trái Đất 9router + mô hình đoạn Mỹ của ISS (Destiny, Unity, Quest) 9router có ảnh tham chiếu thật I01; Remotion lo đường ranh bóng tối, chấm sáng vị trí, mũi tên xoay lộn ngược, camera. Không vẽ người. Dữ kiện F26, F30.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg02",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 30
          },
          {
            "img": "sub05",
            "role": "bg",
            "x": 0.5,
            "y": 0.46,
            "w": 0.82,
            "h": 0.55,
            "depth": 1.2,
            "pan": 40
          }
        ],
        "items": [
          {
            "tag": "path",
            "d": "M1620,90 C1560,330 1540,620 1600,1000",
            "at": "ch05_2:Sonne",
            "dur": 1.6,
            "color": "ice",
            "width": 2,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "text",
            "x": 1660,
            "y": 150,
            "text": "Erdschatten",
            "size": 44,
            "font": "sans",
            "anchor": "start",
            "at": "ch05_2:Sonne",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "circle",
            "x": 1380,
            "y": 430,
            "r": 9,
            "at": "ch05_2+0.6",
            "dur": 0.6,
            "color": "ice",
            "fill": "ice"
          },
          {
            "tag": "circle",
            "x": 1380,
            "y": 430,
            "r": 34,
            "at": "ch05_2+0.8",
            "dur": 0.8,
            "color": "ice",
            "width": 2,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "path",
            "d": "M1336,392 A58,58 0 1,1 1424,392 M1410,374 L1424,392 L1442,380",
            "at": "ch05_2:kopfüber",
            "dur": 1.0,
            "color": "ice",
            "width": 3
          }
        ],
        "camera": {
          "from": {
            "x": 0,
            "y": 0,
            "s": 1.0,
            "tilt": 0
          },
          "to": {
            "x": -60,
            "y": 10,
            "s": 1.14,
            "tilt": 6
          }
        }
      },
      "reason": "ch05_2.s1 (~9,3 s): đường ranh bóng tối vẽ dần đúng từ 'Sonne geht unter', chấm sáng vị trí Parmitano, mũi tên xoay ở 'kopfüber'; camera đẩy về chấm sáng khi 'Sicht … verschwindet'."
    },
    "gpt_issue": "[minor] Ở khung giữa và khung cuối, chữ «Erdschatten» chồng lên vùng logo R.",
    "gpt_fix": "Dời chữ «Erdschatten» xuống hoặc sang trái, giữ chữ sát đường ranh bóng và chừa vùng an toàn cho logo R suốt cảnh."
  },
  {
    "id": "s007",
    "ch": "ch05",
    "current": {
      "id": "s007",
      "ch": "ch05",
      "at": "ch05_4",
      "kind": "clip",
      "src": "F11",
      "in": 54.0,
      "year": 2013,
      "reason": "'Wie findet ein Mann zurück, der nichts sieht': găng tay đưa sát ống kính, khung bị che (F01@161.3), ~3,8 s, điểm vào khác ch03."
    },
    "gpt_issue": "[major] Cả ba khung là cảnh xử lý Soyuz trong nhà xưởng, không phải đường Parmitano quay về Quest; thanh dưới khiến cảnh dễ bị hiểu nhầm là ở cửa khí Quest.",
    "gpt_fix": "Thay bằng sơ đồ dây an toàn dẫn về Quest hoặc tư liệu EVA ngày 16/7/2013 cho thấy đường về cửa khí."
  },
  {
    "id": "s006",
    "ch": "ch05",
    "current": {
      "id": "s006",
      "at": "ch05_4:Parmitano",
      "kind": "clip",
      "src": "F13",
      "in": 154.52,
      "year": 2014
    },
    "gpt_issue": "[major] Cả ba khung cho thấy thao tác trên thiết bị, không nhận ra Parmitano; nguồn Gerst năm 2014 không thuộc sự cố Parmitano năm 2013.",
    "gpt_fix": "Đổi năm sự kiện thành 2013 và dùng tư liệu Parmitano trong chính EVA ngày 16/7/2013 hoặc sơ đồ các lựa chọn quay về Quest."
  },
  {
    "id": "ch05_s13",
    "ch": "ch05",
    "current": {
      "id": "ch05_s13",
      "at": "ch05_4:Neben",
      "kind": "clip",
      "src": "F11",
      "in": 80.83,
      "year": 2013
    },
    "gpt_issue": "[major] Cả ba khung chiếu Soyuz trong nhà lắp ráp, trong khi lời mô tả van an toàn cạnh tai trái của Parmitano.",
    "gpt_fix": "Đổi sang cận cảnh đúng van trên bộ đồ EMU hoặc sơ đồ kỹ thuật chỉ rõ vị trí van."
  },
  {
    "id": "s076",
    "ch": "ch05",
    "current": {
      "id": "s076",
      "at": "ch05_5",
      "kind": "still",
      "src": "I21",
      "year": 2019,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tĩnh năm 2019 cho thấy hai người ở trạm điều khiển trong ISS, không khớp với mạch sự cố EVA năm 2013. Mốc 2019 ở cột sự kiện cũng không khớp với hai cảnh liền kề.",
    "gpt_fix": "Đổi sang tư liệu EVA đúng sự cố năm 2013 hoặc sơ đồ bàn tay đeo găng lần theo dây; sửa mốc sự kiện thành 2013."
  },
  {
    "id": "s077",
    "ch": "ch05",
    "current": {
      "id": "s077",
      "at": "ch05_5:Seine",
      "kind": "still",
      "src": "I31",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tĩnh cho thấy Cassidy thao tác với bộ đồ EMU trong khoang, không cho thấy dây an toàn tự cuộn hay điểm neo tại Quest mà lời mô tả.",
    "gpt_fix": "Dùng ảnh đúng cụm dây và điểm neo tại Quest, hoặc sơ đồ thể hiện điểm neo, cuộn tự thu và chiều dài khoảng 26 m."
  },
  {
    "id": "s078",
    "ch": "ch05",
    "current": {
      "id": "s078",
      "at": "ch05_5:Der#2",
      "kind": "still",
      "src": "I35",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tĩnh đúng người và đúng năm nhưng cho thấy Parmitano với các gói thức ăn trong ISS, không khớp với lời kể về lực kéo của dây an toàn khi ở ngoài trạm.",
    "gpt_fix": "Đổi sang tư liệu EVA đúng sự cố nếu thấy rõ dây, hoặc sơ đồ cho thấy dây căng nhẹ theo hướng về Quest."
  },
  {
    "id": "s128",
    "ch": "ch05",
    "current": {
      "id": "s128",
      "at": "ch05_5:Faden",
      "kind": "still",
      "src": "I86",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất sáng rõ không khớp lời kể Parmitano lần đường bằng tay trong bóng tối.",
    "gpt_fix": "Dùng tư liệu EVA-23 ở đoạn tối có tay bám tay vịn, hoặc sơ đồ đường về Quest."
  },
  {
    "id": "s079",
    "ch": "ch05",
    "current": {
      "id": "s079",
      "at": "ch05_5:Sie",
      "kind": "still",
      "src": "I40",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy mô phỏng bằng kính thực tế ảo, không phải buổi tập dưới nước ở Köln hay Houston.",
    "gpt_fix": "Thay bằng tư liệu Parmitano tập với tay vịn trong bể ở một trong hai địa điểm; ghi mốc nếu tư liệu quay ngày khác ngày được kể."
  },
  {
    "id": "ch05_s19",
    "ch": "ch05",
    "current": {
      "id": "ch05_s19",
      "ch": "ch05",
      "at": "ch05_6",
      "kind": "clip",
      "src": "F11",
      "in": 185.59,
      "year": 2013,
      "reason": "'Stück für Stück … erreicht die Luftschleuse Quest': găng tay lần tới, camera trong vùng chốt gió (F01@139.8), ~4,8 s, hết trước 146.0."
    },
    "gpt_issue": "[major] Cả ba khung là cụm động cơ tên lửa Soyuz dưới mặt đất, không phải lúc Parmitano tới khoang khóa khí Quest.",
    "gpt_fix": "Dùng đoạn EVA-23 ở cửa ngoài Quest hoặc sơ đồ đúng vị trí cửa và đường tiếp cận."
  },
  {
    "id": "s129",
    "ch": "ch05",
    "current": {
      "id": "s129",
      "at": "ch05_6:Er#4",
      "kind": "still",
      "src": "I87",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất bỏ mất bước ngoặt: Parmitano đã vào Quest và đang chờ Chris Cassidy.",
    "gpt_fix": "Dùng tư liệu đúng lúc Parmitano vào Quest; nếu không có, dùng sơ đồ vị trí hai phi hành gia tại khoang khóa khí."
  },
  {
    "id": "ch05_s21",
    "ch": "ch05",
    "current": {
      "id": "ch05_s21",
      "ch": "ch05",
      "at": "ch05_6:Warum",
      "kind": "clip",
      "src": "F11",
      "in": 296.33,
      "year": 2013,
      "reason": "Câu treo 'Warum ist es in der Schleuse nicht vorbei?': camera trong chốt gió (F01@147.0), ~2,5 s tới hết chương, hết trước 153.0."
    },
    "gpt_issue": "[major] Lặp hình cụm động cơ Soyuz dưới mặt đất ngay khi lời hỏi vì sao nguy hiểm chưa qua trong Quest.",
    "gpt_fix": "Thay bằng tư liệu khoang Quest hoặc sơ đồ quá trình tái điều áp trước khi tháo mũ."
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
