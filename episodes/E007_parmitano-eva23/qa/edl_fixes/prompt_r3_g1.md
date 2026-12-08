You are Opus 5.5 High doing the FINAL semantic fix (Round 3) for 30 failed scenes in E007 (r3_g1: ['ch00', 'ch01', 'ch02', 'ch03']).
Every asset listed below is EXCLUSIVELY reserved for r3_g1 (disjoint from other groups and from already-passed scenes).

STRICT RULES (ZERO VIOLATIONS):
1. Return ONLY a single valid JSON object mapping scene_id -> complete updated scene dict. No markdown fences, no commentary.
2. Preserve `id`, `at`, `ch` (if present), and `oton` (if present).
3. Use ONLY exact `kind` values:
   - Video: `"kind": "clip"`, `"src": "Fxx"`, `"in": <float>` (MUST be from the video list below, each shot used AT MOST ONCE, never within 12s of another).
   - Photo: `"kind": "still"`, `"src": "Ixxx"`, `"motion": "auto"`, `"year": <int matching photo>`. For portraits/people add `"anchor": {"x": 0.5, "y": 0.2}`. Each photo ID used AT MOST ONCE!
   - Document: `"kind": "doc"`, `"src": "Dxx"`, `"year": 2014`, `"focus": {"at": <same as scene at>, "x": 0.5, "y": 0.45, "scale": 2.5}`. Each doc ID used AT MOST ONCE, max 2 docs per chapter!
   - Illustration (`ch01_s04`, `ch09_s19`, `ch09_s20`): keep `"kind": "illus"` and fix the exact coordinates GPT requested!
4. NEVER pick a photo/clip with the wrong person (no Fyodor Yurchikhin, no Karen Nyberg for EVA-23 exterior) or wrong year!
5. If a scene is an abstract/background sentence and uses a verified NASA photo from a different date/context, either pick the closest verified 2013 EVA-23/Quest/EMU photo OR set `"stand_in": "<brief honest description>"` and REMOVE any misleading `infocard`!
6. Specific fixes required:
   - `ch01_s04`: extend the ice-blue water path from nape -> ear -> eye -> nose -> mouth right across the full scene so the final frame clearly shows water over eyes, nose & mouth!
   - `s287`: shift `in` from `0.0` to `2.5` (skip black opening frame).
   - `ch09_s19`: move HAP highlight circle to nape/back of head (`x: 730, y: 620, r: 55`) and label `"Saugpolster"` outside helmet (`x: 420, y: 620`).
   - `ch09_s20`: point `"Schnorchel"` line directly to the corrugated snorkel tube in front of the mouth (`x: 1140, y: 610`).
   - `s246` / `s252`: `D06` (p.14 Chris Hansen signature) and `D07` (p.97 Normalization of Deviance) have now been re-exported from the REAL PDF pages! Keep `D06`/`D07` (with `focus.scale: 2.5`) on the exact matching scenes!

## FAILED SCENES IN r3_g1 (30 scenes)
[
  {
    "id": "ch01_s04",
    "ch": "ch01",
    "current": {
      "id": "ch01_s04",
      "ch": "ch01",
      "at": "ch01_2:Im",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Mặt cắt mũ EMU: lộ trình nước từ gáy → tai → mắt → mũi → miệng. Tăng độ dày đường nước (width 7, glow) và tương phản, camera zoom sâu hơn về phía mặt.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg01",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 30
          },
          {
            "img": "sub01",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.62,
            "h": 0.735,
            "depth": 1.2,
            "pan": 40
          }
        ],
        "items": [
          {
            "tag": "path",
            "d": "M770,650 C790,590 840,540 900,525",
            "at": "ch01_2:Nacken",
            "dur": 1.2,
            "color": "ice",
            "width": 7,
            "glow": true
          },
          {
            "tag": "circle",
            "x": 905,
            "y": 522,
            "r": 42,
            "at": "ch01_2:Ohren",
            "dur": 0.7,
            "color": "ice",
            "width": 5,
            "grow": true,
            "glow": true
          },
          {
            "tag": "path",
            "d": "M905,522 C960,480 1020,462 1078,470",
            "at": "ch01_2:Augen",
            "dur": 1.0,
            "color": "ice",
            "width": 7,
            "glow": true
          },
          {
            "tag": "path",
            "d": "M1078,470 C1130,490 1150,530 1140,575 M1122,560 L1140,575 L1155,555",
            "at": "ch01_2:Nase",
            "dur": 1.0,
            "color": "ice",
            "width": 7,
            "glow": true
          },
          {
            "tag": "circle",
            "x": 1135,
            "y": 565,
            "r": 65,
            "at": "ch01_2:Mund",
            "dur": 0.8,
            "color": "ice",
            "width": 5,
            "grow": true,
            "glow": true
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
            "y": 15,
            "s": 1.25,
            "tilt": 10
          }
        }
      },
      "reason": "Sa bàn chiều sâu (~9,3 s): đường nước dày hơn (width 7, glow), lớp water_overlay bán trong, camera zoom 1.25× tới vùng mặt; nước gáy → tai → mắt → mũi → miệng rõ hơn."
    },
    "gpt_issue": "[minor] Ở khung cuối, vệt nước mới tới vùng trán; chưa minh họa đoạn qua mắt rồi tới trước mũi và miệng như lời kể.",
    "gpt_fix": "Kéo dài chuyển động của lớp nước mỏng từ gáy qua tai, qua mắt rồi tới trước mũi và miệng, đồng bộ với lời đọc."
  },
  {
    "id": "c02_01",
    "ch": "ch02",
    "current": {
      "id": "c02_01",
      "ch": "ch02",
      "at": "ch02_1",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "I14 official portrait in EMU (JSC2013-E-007948, NASA PD); first on-screen introduction with person infocard after chapter title.",
      "in": 16.1
    },
    "gpt_issue": "[major] Khung đầu cho thấy một thành viên tổ bay khác đúng lúc lời giới thiệu Luca Parmitano.",
    "gpt_fix": "Cắt bỏ khung người khác; mở cảnh bằng chân dung Luca đã xác minh, ưu tiên ảnh năm 2013."
  },
  {
    "id": "s287",
    "ch": "ch02",
    "current": {
      "id": "s287",
      "at": "ch02_1:ESA",
      "kind": "clip",
      "src": "F05",
      "in": 0.0,
      "year": 2013,
      "why": "F05@0.0: training room with spacecraft models and group around table; matches ESA basic training in Köln. Removed misleading age-36 infocard from flashback."
    },
    "gpt_issue": "[minor] Khung đầu tại điểm cắt chỉ có nền đen, logo R và thanh thời gian. Các khung sau cho thấy phòng huấn luyện nhưng chưa xác nhận được đó là Köln.",
    "gpt_fix": "Cắt bỏ phần khung đen. Kiểm tra địa điểm của đoạn F05; nếu không xác nhận được, dùng tư liệu ESA đã xác minh tại trung tâm huấn luyện ở Köln."
  },
  {
    "id": "s066",
    "ch": "ch02",
    "current": {
      "id": "s066",
      "at": "ch02_2",
      "kind": "clip",
      "src": "F05",
      "in": 87.6,
      "year": 2013,
      "why": "F05@87.6: astronaut group in station and astronaut through hatch; stand-in for six ESA 2009 astronauts meeting at EAC Köln-Porz."
    },
    "gpt_issue": "[major] Các khung cho thấy ảnh nhóm, phi hành đoàn trên quỹ đạo và cảnh đi bộ ngoài không gian, không phải nhóm sáu tân binh ESA «The Shenanigans» tại Köln-Porz. Không nhận ra Alexander trong đoạn giới thiệu.",
    "gpt_fix": "Dùng tư liệu đúng nhóm sáu tân binh tại trung tâm ESA ở Köln-Porz; cắt sang Alexander Gerst khi lời gọi tên và xác minh lại mốc năm theo tư liệu gốc."
  },
  {
    "id": "s067",
    "ch": "ch02",
    "current": {
      "id": "s067",
      "at": "ch02_3",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "I11 Parmitano at work in Quest Airlock (ISS036-E-014852, NASA PD); stand-in for Köln pool training (no pool footage available).",
      "in": 32.0
    },
    "gpt_issue": "[major] Ba khung đầu là ảnh chân dung và ảnh nhóm cũ; khung cuối có thẻ Fyodor Yurchikhin, trong khi lời kể Hervé Stevenin hướng dẫn tập dưới nước tại Köln.",
    "gpt_fix": "Thay bằng tư liệu bể huấn luyện ở Köln-Porz và cho thấy đúng Hervé Stevenin khi lời gọi tên."
  },
  {
    "id": "s289",
    "ch": "ch02",
    "current": {
      "id": "s289",
      "ch": "ch02",
      "at": "ch02_4",
      "kind": "still",
      "src": "I113",
      "year": 2013,
      "why": "I113 Expedition 36 Soyuz (soyuz_launch, NASA PD); matches 'Am 28. Mai 2013 startet er'.",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh cho thấy tên lửa còn nằm ngang trong nhà lắp ráp, không phải cú phóng Soyuz TMA-09M ngày 28.5.2013 mà lời đang kể.",
    "gpt_fix": "Dùng cảnh phóng đúng chuyến Soyuz TMA-09M ngày 28.5.2013; nếu giữ ảnh nhà lắp ráp, chuyển nó sang câu kể về khâu chuẩn bị và ghi thời điểm đã xác minh nếu khác ngày."
  },
  {
    "id": "s337",
    "ch": "ch02",
    "current": {
      "id": "s337",
      "at": "ch02_4:Ein",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "I36 Parmitano in Columbus module (ISS036E022498, NASA PD); matches Columbus lab/experiment context.",
      "in": 48.0
    },
    "gpt_issue": "[major] Cả ba khung là phỏng vấn Fyodor Yurchikhin, trong khi lời đang nói về các thí nghiệm của Parmitano trong mô-đun Columbus.",
    "gpt_fix": "Thay bằng tư liệu Parmitano làm thí nghiệm trong Columbus, hoặc cảnh nội thất Columbus đã xác minh thuộc đúng giai đoạn nhiệm vụ."
  },
  {
    "id": "s338",
    "ch": "ch02",
    "current": {
      "id": "s338",
      "at": "ch02_5:Parmitano",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "I07 Parmitano EVA-22 Spacewalk Selfie July 9 2013; white suit no stripes, first EVA with Cassidy.",
      "in": 63.9
    },
    "gpt_issue": "[major] Cả bốn khung là ảnh hồ sơ và phòng điều khiển; không nhận ra Parmitano hay Cassidy và không thấy bộ đồ trắng không sọc hoặc cảnh bước ra ngoài.",
    "gpt_fix": "Thay bằng tư liệu EVA-22 thấy rõ Parmitano mặc bộ đồ trắng không sọc, rồi cắt sang cảnh anh ra ngoài cùng Cassidy."
  },
  {
    "id": "s075",
    "ch": "ch02",
    "current": {
      "id": "s075",
      "ch": "ch02",
      "at": "ch02_6",
      "kind": "still",
      "src": "I12",
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "9. Juli 2013 · 12:02 UTC · EVA-22",
        "at": 1.0,
        "dur": 3.5
      },
      "why": "F03@39.1: two robotic arms working outside ISS (EVA-22 footage); infocard marks date/time/event.",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy Karen Nyberg làm việc trong khoang Quest, không phải Cassidy và Parmitano ra ngoài như lời kể và mốc EVA-22 gợi ra.",
    "gpt_fix": "Giữ thẻ thời điểm nhưng đặt trên cảnh hai phi hành gia ra khỏi khoang Quest hoặc tư liệu ngoài ISS của chính EVA-22 ngày 9/7/2013."
  },
  {
    "id": "ch03_s01",
    "ch": "ch03",
    "current": {
      "id": "ch03_s01",
      "at": "ch03_1",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Mở chương bằng ảnh thật EVA-23 (ISS036-E-020862), đúng ngày 16/7/2013",
      "in": 119.6
    },
    "gpt_issue": "[major] Các khung hồ sơ tổ bay trong ISS không cho thấy thời điểm mở đầu EVA-23 ngày 16/7/2013 mà lời đang dẫn vào.",
    "gpt_fix": "Mở chương bằng tư liệu Cassidy và Parmitano chuẩn bị trong khoang Quest hoặc bắt đầu EVA-23 ngày 16/7/2013."
  },
  {
    "id": "ch06_s18",
    "ch": "ch03",
    "current": {
      "id": "ch06_s18",
      "at": "ch03_1:Weltzeit",
      "kind": "still",
      "src": "I16",
      "year": 2012,
      "infocard": {
        "type": "time",
        "text": "11:57 UTC · EVA-23",
        "at": 0.3,
        "dur": 3.5
      },
      "why": "Trang timeline EVA-23 từ MIB 2014 (D12 p.38), thẻ mốc 11:57 UTC đặt trên tài liệu gốc",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Chân dung Karen Nyberg năm 2012 đặt dưới thẻ EVA-23 không khớp lời kể về Cassidy và Parmitano chuyển bộ đồ sang pin riêng ngày 16/7/2013; trường năm sự kiện cũng ghi nhầm 2012.",
    "gpt_fix": "Đổi sang tư liệu đúng hai phi hành gia trong bộ đồ ở khoang Quest lúc bắt đầu EVA-23; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s339",
    "ch": "ch03",
    "current": {
      "id": "s339",
      "at": "ch03_1:Der",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Ảnh thật EVA-23 Camera 1 (ISS036-E-019558), ngày 16/7/2013",
      "in": 135.5
    },
    "gpt_issue": "[major] Khung đầu ở trong trạm, ba khung sau là phỏng vấn; không khung nào cho thấy EVA-23 bắt đầu. Khung đầu còn có viền đen hai bên.",
    "gpt_fix": "Thay bằng tư liệu mở đầu EVA-23 ngày 16.07.2013 hoặc dùng dòng thời gian thể hiện giờ bắt đầu thực tế và giờ dự kiến."
  },
  {
    "id": "ch03_s05",
    "ch": "ch03",
    "current": {
      "id": "ch03_s05",
      "at": "ch03_1:Parmitano#2",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Ảnh thật EVA-23 Camera 2 (ISS036-E-019660), Parmitano làm việc ngoài trạm",
      "in": 183.3
    },
    "gpt_issue": "[major] Cả ba khung là ảnh đời thường, sai bối cảnh với thao tác đi dây ngoài ISS trong EVA-23.",
    "gpt_fix": "Dùng đoạn EVA-23 cho thấy Parmitano đi dây; nếu không có, dùng sơ đồ tuyến cáp đã kiểm chứng."
  },
  {
    "id": "s296",
    "ch": "ch03",
    "current": {
      "id": "s296",
      "at": "ch03_1:Modul",
      "kind": "still",
      "src": "I131",
      "year": 2023,
      "why": "Ảnh mô-đun Nauka (ISS069-E-030000, 2023 NASA PD); lời nhắc mô-đun Nga sắp tới, 2013 chưa có hình Nauka",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh ISS năm 2023 nằm trên dòng thời gian EVA-23 mà không ghi thời điểm ảnh. Lời kể nói Nauka còn chưa đến trạm, theo bối cảnh năm 2013, không phải 2023.",
    "gpt_fix": "Sửa năm sự kiện thành 2013. Nếu giữ ảnh, xác minh Nauka hiện rõ và ghi thời điểm chụp năm 2023; nếu không, dùng sơ đồ vị trí dự kiến của Nauka năm 2013."
  },
  {
    "id": "ch03_s07",
    "ch": "ch03",
    "current": {
      "id": "ch03_s07",
      "at": "ch03_2",
      "kind": "clip",
      "src": "F12",
      "in": 0.0,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "12:41 UTC · Wasser im Helm",
        "at": 0.3,
        "dur": 3.5
      },
      "why": "Phòng điều khiển Mission Operations (F12@0.0), đúng ngữ cảnh báo cáo nước trong mũ 12:41 UTC"
    },
    "gpt_issue": "[major] Hai khung phòng điều khiển và khung cuối trong ISS lấy từ nguồn họp báo. Thẻ 12:41 UTC khiến chúng trông như tư liệu ghi đúng lúc báo nước trong mũ.",
    "gpt_fix": "Đặt thẻ 12:41 UTC trên tư liệu đúng thời điểm hoặc trên đồ họa dòng thời gian đồng bộ với bản ghi liên lạc."
  },
  {
    "id": "s368",
    "ch": "ch03",
    "current": {
      "id": "s368",
      "at": "ch03_2:Nicht",
      "kind": "still",
      "src": "I137",
      "year": 2020,
      "why": "Chân dung Parmitano trong bộ EMU (JSC2013-E-007948), nhận diện khi lời bàn về túi nước",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.05
      }
    },
    "gpt_issue": "[major] Ảnh chân dung đúng Parmitano nhưng chụp năm 2020, còn nhận định về túi nước thuộc EVA-23 năm 2013. Ảnh không có chú thích thời điểm.",
    "gpt_fix": "Sửa năm sự kiện thành 2013 và ưu tiên tư liệu Parmitano từ EVA-23; nếu giữ chân dung, ghi rõ thời điểm ảnh năm 2020."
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
      "why": "Parmitano và Cassidy trong khoang khóa khí (ISS036-E-007508), hai người cùng khung khi lời kể câu nói giữa hai người",
      "motion": "auto"
    },
    "gpt_issue": "[minor] Ảnh đúng cặp Parmitano–Cassidy cho câu dẫn, nhưng khung tĩnh thiếu logo R ở góc trên phải.",
    "gpt_fix": "Thêm logo R ở góc trên phải, độ đậm 80%, suốt cảnh."
  },
  {
    "id": "ch03_s12",
    "ch": "ch03",
    "current": {
      "id": "ch03_s12",
      "at": "ch03_3",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Ảnh thật EVA-22 Parmitano ngày 9/7/2013 (ISS036-E-016625), đúng lần đi bộ trước mà lời nhắc lại",
      "in": 263.0
    },
    "gpt_issue": "[major] Hai khung đầu là Karen Nyberg, khung cuối chuyển sang ảnh gia đình; lời đang giải thích Luca nói «như lần trước» là nhắc đến lần EVA đầu.",
    "gpt_fix": "Cắt thẳng từ EVA ngày 16/7 sang tư liệu EVA ngày 9/7 của Luca, ghi mốc «9. Juli 2013» khi chuyển sang hồi tưởng."
  },
  {
    "id": "s340",
    "ch": "ch03",
    "current": {
      "id": "s340",
      "at": "ch03_3:den",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Ảnh thật EVA-22 Cassidy ngày 9/7/2013 (ISS036-E-016781), nối tiếp lời về lần đi bộ đầu",
      "in": 294.9
    },
    "gpt_issue": "[major] Cả ba khung là ảnh thời nhỏ của Karen Nyberg, không liên quan đến lần EVA đầu ngày 9/7 và việc Luca phát hiện đầu mình ướt sau khi tháo mũ.",
    "gpt_fix": "Nối tiếp tư liệu EVA ngày 9/7 ở cảnh trước; nếu không có hình lúc tháo mũ, dùng tư liệu đúng ngày kèm lời kể, không dùng ảnh tiểu sử Karen."
  },
  {
    "id": "ch03_s14",
    "ch": "ch03",
    "current": {
      "id": "ch03_s14",
      "at": "ch03_3:Diesmal",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "why": "Ảnh tự chụp Parmitano EVA-22 (ISS036-E-016704), quay lại EVA-23 với người xem nhận ra phi hành gia",
      "in": 310.9
    },
    "gpt_issue": "[major] Cả ba khung là phỏng vấn Karen Nyberg trong nhà, trong khi lời nhấn mạnh Luca vẫn ở ngoài ISS và nước vẫn tiếp tục vào mũ.",
    "gpt_fix": "Trở lại tư liệu EVA ngày 16/7, chọn góc thấy Luca ở ngoài ISS khi lời chuyển từ lần EVA trước về sự cố hiện tại."
  },
  {
    "id": "ch03_s15",
    "ch": "ch03",
    "current": {
      "id": "ch03_s15",
      "at": "ch03_4",
      "kind": "clip",
      "src": "F06",
      "year": 2013,
      "why": "Kiểm tra EMU 3011 trong khoang Quest (ISS036-E-038556), ngữ cảnh sự cố khi Cassidy tới gần kiểm tra",
      "in": 0.2
    },
    "gpt_issue": "[major] Cả ba khung là phòng điều khiển từ nguồn về lần EVA đầu, không khớp đoạn then chốt Cassidy áp sát Luca và nhìn thấy nước qua kính mũ ngày 16/7.",
    "gpt_fix": "Đổi sang tư liệu EVA ngày 16/7 tại đoạn Cassidy tiếp cận Luca. Nếu không có góc ghi được lúc kiểm tra kính mũ, dùng sơ đồ minh họa rõ thay vì cảnh phòng điều khiển."
  },
  {
    "id": "s302",
    "ch": "ch03",
    "current": {
      "id": "s302",
      "at": "ch03_4:Woher",
      "kind": "still",
      "src": "I133",
      "year": 2000,
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "why": "Phi hành gia mặc LCVG chuẩn bị EVA (STS-103 NASA PD), minh họa hệ ống làm mát và túi nước trong bộ đồ",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tư liệu năm 2000 không làm rõ túi uống và dễ bị hiểu là ảnh của sự cố năm 2013 khi đặt trên thanh thời gian của chương.",
    "gpt_fix": "Dùng ảnh đúng túi uống của EMU hoặc sơ đồ chỉ rõ túi và ống uống; nếu câu vẫn kể sự cố EVA, sửa năm sự kiện trong metadata thành 2013."
  },
  {
    "id": "s303",
    "ch": "ch03",
    "current": {
      "id": "s303",
      "at": "ch03_4:Parmitano",
      "kind": "still",
      "src": "I134",
      "year": 2013,
      "why": "Bộ đồ EMU tại KSC (KSC-2013-2931), cận chi tiết phần túi nước khi lời kể Parmitano hút cạn",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung chỉ thấy bộ đồ EMU chính diện, không nhận ra Parmitano và không thấy túi hay thao tác uống cạn.",
    "gpt_fix": "Dùng đoạn EVA của Parmitano đúng thời điểm nếu có; nếu không, dùng sơ đồ túi và ống uống để minh họa thao tác."
  },
  {
    "id": "ch03_s19",
    "ch": "ch03",
    "current": {
      "id": "ch03_s19",
      "at": "ch03_4:Jetzt",
      "kind": "still",
      "src": "I08",
      "year": 2013,
      "why": "Khoang Quest với EMU 3011 lỗi (ISS036-E-038552), bước ngoặt: túi cạn mà nước vẫn tăng",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.1
      }
    },
    "gpt_issue": "[major] Ảnh cận trong khoang Quest không khớp khoảnh khắc Parmitano đang ở ngoài trạm: túi đã cạn nhưng nước vẫn dồn sau đầu.",
    "gpt_fix": "Dùng đoạn EVA đúng mốc, hoặc sơ đồ mũ EMU thể hiện túi đã cạn và nước vẫn tích sau đầu."
  },
  {
    "id": "s10_25",
    "ch": "ch03",
    "current": {
      "id": "s10_25",
      "at": "ch03_5:Um",
      "kind": "clip",
      "src": "F01",
      "in": 452.2,
      "year": 2013,
      "why": "Phi hành đoàn nâng và chỉnh bộ đồ EVA (F01@452.2), ngữ cảnh thảo luận áo làm mát mốc 13:00"
    },
    "gpt_issue": "[major] Các khung cho thấy tổ bay hỗ trợ trong khoang, không phải lúc Parmitano nêu nghi vấn về đồ lót làm mát lúc 13:00 UTC.",
    "gpt_fix": "Dùng đoạn EVA đồng bộ với lời gọi lúc 13:00 UTC; dời clip hỗ trợ sang đoạn kể việc trở vào khoang."
  },
  {
    "id": "s078",
    "ch": "ch03",
    "current": {
      "id": "s078",
      "at": "ch03_6:Durch",
      "kind": "still",
      "src": "I35",
      "year": 2013,
      "why": "Cassidy làm sạch mạch nước EMU (ISS036-E-027932), cận hệ ống mà lời đọc 'diese Schläuche' chỉ tới",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy Parmitano với các gói thức ăn, không phải các ống nước làm mát mà lời đang chỉ tới.",
    "gpt_fix": "Thay bằng ảnh NASA cận bộ áo làm mát của EMU, thấy rõ các ống dẫn nước."
  },
  {
    "id": "s356",
    "ch": "ch03",
    "current": {
      "id": "s356",
      "at": "ch03_6:Kalt#2",
      "kind": "still",
      "src": "I138",
      "year": 2020,
      "why": "\"Die Spur führt ... zum Kühlkreislauf\": phi hành gia với dây cáp, thiết bị (F01@175.6), 6,3 s",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh đội mũ lễ năm 2020 không minh họa manh mối về túi nước uống và vòng làm mát trong sự cố EVA năm 2013.",
    "gpt_fix": "Thay bằng sơ đồ EMU phân biệt túi nước uống và vòng làm mát; sửa năm sự kiện trong hồ sơ cảnh thành 2013."
  },
  {
    "id": "s080",
    "ch": "ch03",
    "current": {
      "id": "s080",
      "at": "ch03_6:Houston",
      "kind": "still",
      "src": "I41",
      "year": 2013,
      "why": "Toàn cảnh phòng họp báo NASA (F02@0.0), đúng ngữ cảnh Houston hỏi qua vô tuyến",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy người đeo kính mô phỏng, không phải phòng điều khiển Houston đang hỏi về liên lạc vô tuyến.",
    "gpt_fix": "Dùng tư liệu phòng điều khiển Houston của chính nhiệm vụ, ưu tiên đoạn liên lạc EVA ngày 16.07.2013."
  },
  {
    "id": "s084",
    "ch": "ch03",
    "current": {
      "id": "s084",
      "at": "ch03_7:Und",
      "kind": "still",
      "src": "I45",
      "year": 2013,
      "why": "Parmitano làm việc trong khoang Quest (ISS036-E-014852), khi lời kể nước lan tiếp trong mũ",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy Chris Cassidy trong bộ đồ với mũ mở, trong khi lời kể nước đang lan về phía trước bên trong mũ của Parmitano.",
    "gpt_fix": "Dùng sơ đồ mặt cắt mũ EMU, minh họa hướng nước lan từ phía sau ra phía trước."
  },
  {
    "id": "s087",
    "ch": "ch03",
    "current": {
      "id": "s087",
      "at": "ch03_8:Aber",
      "kind": "still",
      "src": "I48",
      "year": 2013,
      "why": "Kenneth Todd phát biểu họp báo (F02@64.3), ngữ cảnh Houston quyết định cách gọi lệnh dừng EVA",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy buổi tập cạnh bể, không phải EVA đang được kể, nhưng chưa khai hình đứng thay.",
    "gpt_fix": "Ưu tiên tư liệu EVA ngày 16/7/2013; nếu giữ ảnh tập dưới câu bình luận này, khai stand_in và không thêm nhãn lên hình."
  }
]

## EXCLUSIVE UNUSED NASA PD PHOTOS FOR r3_g1
- `I35` (yr=2013): ISS036E019775: Parmitano with food packets in Node 1
- `I37` (yr=2013): ISS036E036830: Parmitano in Node 3
- `I70` (yr=2013): ISS036E007508: Parmitano and Cassidy in the Airlock
- `I76` (yr=2013): ISS036E017492: EVA 22 preparations
- `I113` (yr=2013): Expedition 36 Soyuz (soyuz_launch, NASA PD)
- `I116` (yr=2013): Parmitano at work in airlock (eva22, NASA PD)
- `I117` (yr=2013): Cassidy in Airlock (eva22, NASA PD)
- `I118` (yr=2013): Cassidy in Airlock (eva22, NASA PD)
- `I155` (yr=2013): jsc2013e048424 (soyuz_liftoff_2013, NASA PD)
- `I156` (yr=2013): jsc2013e048423 (soyuz_liftoff_2013, NASA PD)
- `I157` (yr=2013): EVA 22 (eva23_2013, NASA PD)
- `I158` (yr=2013): EVA 23 imagery (eva23_2013, NASA PD)
- `I159` (yr=2013): EVA 23 (eva23_2013, NASA PD)
- `I160` (yr=2013): EVA 23 imagery (eva23_2013, NASA PD)
- `I161` (yr=2013): EVA 23,Camera 2 (eva23_2013, NASA PD)
- `I162` (yr=2013): EVA 23,Camera 2 (eva23_2013, NASA PD)
- `I174` (yr=2013): EVA 23,Camera 2 (eva23_more, NASA PD)
- `I175` (yr=2013): jsc2013e066447 (eva23_more, NASA PD)
- `I176` (yr=2013): jsc2013e066469 (eva23_more, NASA PD)
- `I177` (yr=2013): jsc2013e066473 (eva23_more, NASA PD)
- `I178` (yr=2013): jsc2013e066479 (eva23_more, NASA PD)
- `I179` (yr=2013): jsc2013e066476 (eva23_more, NASA PD)
- `I182` (yr=2013): EVA 22 taken with camera 2 (eva22_more, NASA PD)
- `I183` (yr=2013): EVA 22 taken with camera 2 (eva22_more, NASA PD)
- `I184` (yr=2013): EVA 22 (eva22_more, NASA PD)
- `I185` (yr=2013): EVA 22 (eva22_more, NASA PD)
- `I186` (yr=2013): EVA 22 (eva22_more, NASA PD)

## EXCLUSIVE UNUSED NASA MIB 2014 DOCS FOR r3_g1


## EXCLUSIVE UNUSED CLEAN NASA VIDEO SHOTS FOR r3_g1
- `F01` in=490.9 (dur=7.7s, CL=4): cận tay phi hành gia cầm bộ phận đồ vũ trụ trắng viền đỏ ở tiền cảnh | khoang trạm vũ trụ | không rõ
- `F01` in=514.1 (dur=7.7s, CL=4): phi hành gia lơ lửng trong khoang | khoang trạm vũ trụ | không rõ
- `F09` in=0.0 (dur=7.9s, CL=3): Người đàn ông trọc đầu mặc áo xanh và ảnh cũ em bé mặc đồ trắng | Trong nhà | không rõ
- `F09` in=23.8 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
- `F09` in=46.9 (dur=7.3s, CL=3): Ảnh thanh niên chơi đàn guitar điện, cắt bánh sinh nhật và cặp đôi mặc lễ phục | Trong nhà | không rõ
