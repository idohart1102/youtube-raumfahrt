You are Opus 5.5 High doing the FINAL semantic fix (Round 3) for 29 failed scenes in E007 (r3_g2: ['ch04', 'ch05', 'ch06', 'ch07']).
Every asset listed below is EXCLUSIVELY reserved for r3_g2 (disjoint from other groups and from already-passed scenes).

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

## FAILED SCENES IN r3_g2 (29 scenes)
[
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
      "why": "David Korth (Flight Director) tại phòng FCR-1 (ULF2 2009 NASA PD), nhận diện khi lời đọc tên ông",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là ảnh tập thể phòng điều khiển năm 2009, có dải màu kiểm tra, trong khi lời kể quyết định của David Korth trong sự cố năm 2013.",
    "gpt_fix": "Đổi sang tư liệu đã xác minh có David Korth tại phòng điều khiển trong giai đoạn EVA tháng 7/2013; cắt sang Shane Kimbrough khi lời chuyển sang người cầm mic."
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
      "why": "Shane Kimbrough tại bàn điều khiển aft FD (STS-126 2008 NASA PD), nhận diện vai CAPCOM",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung năm 2008 cho thấy người trong khoang tàu, không phải Shane Kimbrough ở vị trí CAPCOM dưới mặt đất trong sự cố năm 2013.",
    "gpt_fix": "Đổi sang tư liệu đã xác minh có Shane Kimbrough tại bàn CAPCOM của phòng điều khiển trong giai đoạn EVA tháng 7/2013."
  },
  {
    "id": "s309",
    "ch": "ch04",
    "current": {
      "id": "s309",
      "at": "ch04_3:Cassidy",
      "kind": "still",
      "src": "I117",
      "year": 2013,
      "why": "Cassidy trong khoang khóa khí EVA-22 (NASA PD); lời kể Cassidy thu dọn ở Z1, không có hình ở Z1",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh cho thấy một người mặc áo thường bên trong ISS, trong khi lời kể Cassidy còn ở ngoài tại giàn Z1 để thu dọn.",
    "gpt_fix": "Thay bằng tư liệu EVA của Cassidy tại Z1; nếu không có, dùng sơ đồ ISS chỉ vị trí Z1."
  },
  {
    "id": "s088",
    "ch": "ch04",
    "current": {
      "id": "s088",
      "at": "ch04_4",
      "kind": "still",
      "src": "I49",
      "year": 2013,
      "why": "Cận tay phi hành gia cầm bộ phận EMU (F01@490.9), mốc 13:06 Parmitano bắt đầu về",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.45
      }
    },
    "gpt_issue": "[major] Ảnh chụp bên bể huấn luyện dưới mặt đất, không phải lúc Parmitano bắt đầu trở về bên ngoài ISS lúc 13:06.",
    "gpt_fix": "Thay bằng tư liệu đúng lượt EVA hoặc sơ đồ hành trình có mốc 13:06 UTC."
  },
  {
    "id": "s04_14",
    "ch": "ch04",
    "current": {
      "id": "s04_14",
      "at": "ch04_4:Er",
      "kind": "clip",
      "src": "F01",
      "in": 506.3,
      "year": 2013,
      "why": "Phi hành gia lơ lửng thao tác (F01@506.3), 'Hand über Hand' di chuyển dọc tay vịn"
    },
    "gpt_issue": "[major] Cả ba khung cho thấy tổ bay ở cửa khoang, không phải Parmitano đang chuyền tay dọc các tay vịn bên ngoài ISS.",
    "gpt_fix": "Đổi sang tư liệu EVA đúng lượt trở về; nếu không có, dùng sơ đồ minh họa đường về và các tay vịn."
  },
  {
    "id": "s04_15",
    "ch": "ch04",
    "current": {
      "id": "s04_15",
      "at": "ch04_4:Eine",
      "kind": "clip",
      "src": "F01",
      "in": 521.8,
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "13:08 UTC · Funk gestört",
        "at": 2.6,
        "dur": 3.0
      },
      "why": "Phi hành gia thao tác thiết bị (F01@521.8), thẻ mốc 13:08 UTC khi liên lạc chập chờn"
    },
    "gpt_issue": "[major] Cả bốn khung là cảnh tổ bay hỗ trợ ở cửa khoang. Thẻ «13:08 UTC · Funk gestört» dễ khiến người xem tưởng đây là hình đúng lúc liên lạc chập chờn khi Parmitano còn ở ngoài.",
    "gpt_fix": "Dùng tư liệu EVA đã xác minh hoặc sơ đồ dây an toàn; đặt mốc 13:08 ở nhịp lời nói về liên lạc."
  },
  {
    "id": "s096",
    "ch": "ch04",
    "current": {
      "id": "s096",
      "at": "ch04_5:Um#2",
      "kind": "still",
      "src": "I79",
      "year": 2013,
      "infocard": {
        "type": "time",
        "text": "13:09 UTC · Erdschatten",
        "at": 0.1,
        "dur": 3.2
      },
      "why": "Trái Đất nhìn từ Cupola ISS (NASA PD), bối cảnh ISS đi vào bóng Trái Đất 13:09 UTC",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Cupola ISS039E005387 thuộc Expedition 39 năm 2014, không phải EVA năm 2013; khung Trái Đất sáng ghép với thẻ 13:09 UTC dễ bị hiểu là ảnh đúng lúc trạm vào bóng tối.",
    "gpt_fix": "Thay bằng tư liệu đúng EVA-23 đã xác minh mốc 13:09 UTC hoặc đặt thẻ giờ trên đồ họa ISS đi vào bóng Trái Đất."
  },
  {
    "id": "s089",
    "ch": "ch05",
    "current": {
      "id": "s089",
      "ch": "ch05",
      "at": "ch05_1",
      "kind": "still",
      "src": "I50",
      "year": 2013,
      "reason": "Parmitano trong khoang Quest (ISS036-E-022368), mở chương bóng Trái Đất; không có hình tối từ EVA-23",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung phòng điều khiển sáng đèn không cho thấy bước ngoặt mà lời kể nhấn mạnh: bên ngoài ISS đột ngột tối khi trạm vào bóng Trái Đất.",
    "gpt_fix": "Dùng cảnh ngoài ISS đúng lúc vào vùng tối hoặc đưa đoạn sa bàn chuyển sáng–tối lên ngay câu này."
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
      "reason": "Parmitano trong mô-đun Columbus (ISS036-E-022498); lời kể xoay người lộn ngược, không có hình đúng lúc xoay",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung cho thấy Parmitano mặc bộ đồ EVA trong buổi chuẩn bị, không phải đang xoay đầu xuống bên ngoài ISS.",
    "gpt_fix": "Đổi sang tư liệu EVA-23 có đúng tư thế hoặc dùng sa bàn thể hiện rõ cú xoay so với thân trạm."
  },
  {
    "id": "s04_12",
    "ch": "ch05",
    "current": {
      "id": "s04_12",
      "at": "ch05_4:Parmitano",
      "kind": "still",
      "src": "I37",
      "year": 2013,
      "why": "Parmitano trong Node 3 (ISS036-E-036830); lời kể chọn đường về, không có tư liệu ngoài trạm đúng lúc",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung là Parmitano trong khoang Node 3, không phải lúc anh còn ở ngoài ISS và đang cân nhắc cách quay về.",
    "gpt_fix": "Đổi sang tư liệu EVA-23 đúng đoạn quay về hoặc sơ đồ đường tới khóa khí Quest."
  },
  {
    "id": "s117",
    "ch": "ch05",
    "current": {
      "id": "s117",
      "at": "ch05_5:Seine",
      "kind": "still",
      "src": "I76",
      "year": 2013,
      "why": "Cassidy trong khoang chuẩn bị EVA (ISS036-E-014640), ngữ cảnh dây an toàn và điểm neo Quest",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh ghi là khâu chuẩn bị EVA 22, còn lời mô tả dây an toàn của Parmitano trong EVA 23. Khung không cho thấy cuộn dây hay điểm neo ở Quest.",
    "gpt_fix": "Đổi sang tư liệu đúng EVA 23 thấy dây hoặc điểm neo, hoặc dùng sơ đồ đã đối chiếu vị trí neo và cơ cấu tự cuộn."
  },
  {
    "id": "s315",
    "ch": "ch05",
    "current": {
      "id": "s315",
      "at": "ch05_5:Der#2",
      "kind": "clip",
      "src": "F01",
      "in": 436.7,
      "year": 2013,
      "why": "Nữ phi hành gia và đồng đội kiểm tra bộ đồ EVA (F01@436.7), lực kéo dây khi ở ngoài trạm"
    },
    "gpt_issue": "[major] Cả ba khung đều cho thấy tổ bay hỗ trợ bộ đồ bên trong ISS, trong khi lời kể lực kéo nhẹ của dây dẫn Parmitano về Quest từ bên ngoài.",
    "gpt_fix": "Dời đoạn hỗ trợ trong khoang đến lúc lời kể anh đã vào Quest; tại đây dùng tư liệu ngoài trạm đúng chặng hoặc sơ đồ hướng kéo của dây."
  },
  {
    "id": "s118",
    "ch": "ch05",
    "current": {
      "id": "s118",
      "at": "ch05_5:Faden",
      "kind": "still",
      "src": "I77",
      "year": 2013,
      "why": "Chuẩn bị EVA-23 trong Quest (ISS036-E-020248), lời kể lần đường trong bóng tối",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là buổi thuyết trình trên sân khấu, không khớp với đoạn Parmitano lần theo dây và tay vịn ngoài ISS trong bóng tối.",
    "gpt_fix": "Dùng tư liệu đúng chặng quay về Quest hoặc sơ đồ đường về qua các tay vịn."
  },
  {
    "id": "s119",
    "ch": "ch05",
    "current": {
      "id": "s119",
      "at": "ch05_5:Sie",
      "kind": "still",
      "src": "I78",
      "year": 2013,
      "why": "Ảnh JSC 2013 (JSC2013E066477), ngữ cảnh huấn luyện tại trung tâm vũ trụ",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy một buổi nói chuyện trước khán giả, không phải các buổi tập dưới nước ở Köln và Houston mà lời nêu đích danh.",
    "gpt_fix": "Thay bằng tư liệu tập dưới nước đúng địa điểm đang được nhắc; ghi mốc thời gian nếu dùng tư liệu từ buổi tập khác ngày."
  },
  {
    "id": "s317",
    "ch": "ch05",
    "current": {
      "id": "s317",
      "ch": "ch05",
      "at": "ch05_6",
      "kind": "still",
      "src": "I135",
      "year": 2001,
      "reason": "Gernhardt trong khoang khóa khí Quest (STS-104 2001 NASA PD), không có hình Parmitano tới Quest từ EVA-23",
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh năm 2001 cho thấy người mặc thường phục qua cửa khoang, không phải Parmitano mặc đồ EVA lần vào Quest trong sự cố năm 2013.",
    "gpt_fix": "Sửa năm sự kiện thành 2013; thay ảnh bằng tư liệu đúng sự cố hoặc sơ đồ đường Parmitano trở về Quest."
  },
  {
    "id": "s357",
    "ch": "ch05",
    "current": {
      "id": "s357",
      "at": "ch05_6:Er#4",
      "kind": "still",
      "src": "I80",
      "year": 2013,
      "why": "Video troubleshoot trong khoang khóa khí (ISS036-E-028137), Parmitano chờ Cassidy trong Quest",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung đúng là Cassidy, nhưng là ảnh sau khi Soyuz hạ cánh, không phải Parmitano đang vào Quest và chờ Cassidy.",
    "gpt_fix": "Thay bằng tư liệu Parmitano tại Quest trong sự cố ngày 16/7/2013, hoặc sơ đồ minh họa anh đã vào khoang và đang chờ."
  },
  {
    "id": "s318",
    "ch": "ch05",
    "current": {
      "id": "s318",
      "ch": "ch05",
      "at": "ch05_6:Warum",
      "kind": "still",
      "src": "I136",
      "year": 2001,
      "reason": "Reilly trong khoang khóa khí cuối EVA (STS-104 2001 NASA PD), ngữ cảnh Quest khi lời hỏi vì sao chưa hết nguy hiểm",
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung phi hành gia trong khoang lấy từ năm 2001, còn câu hỏi nối tiếp sự cố Quest năm 2013; ảnh không được khai đứng thay.",
    "gpt_fix": "Sửa năm sự kiện thành 2013 và dùng tư liệu đúng khoang Quest trong sự cố, hoặc sơ đồ cho thấy khoang chưa được tái tăng áp."
  },
  {
    "id": "s130",
    "ch": "ch06",
    "current": {
      "id": "s130",
      "at": "ch06_1",
      "kind": "still",
      "src": "I119",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Không nhận ra Cassidy trong khung; ảnh tĩnh cũng không xác nhận thao tác đóng và khóa cửa ngoài Quest lúc 13:26.",
    "gpt_fix": "Dùng tư liệu xác minh được Cassidy tại cửa ngoài Quest trong sự cố 2013; nếu không có, dùng sơ đồ minh họa cửa đóng rồi chốt khóa."
  },
  {
    "id": "s128",
    "ch": "ch06",
    "current": {
      "id": "s128",
      "at": "ch06_1:In",
      "kind": "still",
      "src": "I86",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung Trái Đất không minh họa chi tiết then chốt: khoang Quest vẫn ở chân không nên chưa thể tháo mũ.",
    "gpt_fix": "Đổi sang sơ đồ Quest thể hiện áp suất đang tăng và mũ vẫn đóng cho đến khi khoang đủ áp."
  },
  {
    "id": "s358",
    "ch": "ch06",
    "current": {
      "id": "s358",
      "at": "ch06_3",
      "kind": "still",
      "src": "I88",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung chỉ cho thấy địa hình Trái Đất, không khớp đoạn kể Parmitano không thể nói hay nghe trong khoang khí.",
    "gpt_fix": "Đổi sang tư liệu khoang khí trong chính sự cố; nếu không có, dùng sơ đồ khoang và đường liên lạc."
  },
  {
    "id": "s131",
    "ch": "ch06",
    "current": {
      "id": "s131",
      "at": "ch06_3:Dann",
      "kind": "still",
      "src": "I89",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung là ảnh địa hình Trái Đất, không có Parmitano, Cassidy hay động tác bóp găng được kể ở điểm ngoặt này.",
    "gpt_fix": "Dùng tư liệu đúng khoảnh khắc nếu có; nếu không, minh họa hai găng tay bằng sơ đồ rõ là đồ họa."
  },
  {
    "id": "ch06_s14",
    "ch": "ch06",
    "current": {
      "id": "ch06_s14",
      "at": "ch06_3:hebt",
      "kind": "clip",
      "src": "F01",
      "in": 490.9,
      "year": 2013
    },
    "gpt_issue": "[major] Không khung nào cho thấy động tác giơ ngón cái; cánh tay áo xanh che phần giữa hình và không nhận ra Parmitano.",
    "gpt_fix": "Dời điểm vào hoặc đổi góc quay để thấy rõ Parmitano giơ ngón cái; nếu không có hình xác thực, dùng minh họa rõ là đồ họa."
  },
  {
    "id": "s351",
    "ch": "ch06",
    "current": {
      "id": "s351",
      "at": "ch06_4",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "in": 349.4
    },
    "gpt_issue": "[major] Hai khung đầu là chân dung Karen Nyberg trong khi lời gọi tên Chris Cassidy và kể việc ông nhìn qua kính mũ rồi báo Houston. Ảnh nhóm cuối không làm rõ ai đang nói.",
    "gpt_fix": "Đổi sang đoạn đúng lúc Cassidy kiểm tra Parmitano và báo Houston; nếu không có, dùng trích lục liên lạc ghi rõ người nói."
  },
  {
    "id": "s352",
    "ch": "ch07",
    "current": {
      "id": "s352",
      "at": "ch07_1:Nach",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "in": 364.7
    },
    "gpt_issue": "[major] Các khung hồ sơ tổ bay không cho thấy mũ của Parmitano hay việc phát hiện nước sau EVA-22. Thanh ngày bên dưới dễ làm người xem tưởng đây là hình đúng lúc phát hiện.",
    "gpt_fix": "Dùng tư liệu xác minh được của EVA-22 ngày 9 tháng 7 năm 2013 hoặc phóng vào đoạn báo cáo ghi nhận nước trong mũ sau lần EVA đó."
  },
  {
    "id": "s353",
    "ch": "ch07",
    "current": {
      "id": "s353",
      "at": "ch07_1:Damals",
      "kind": "clip",
      "src": "F05",
      "year": 2013,
      "in": 379.9
    },
    "gpt_issue": "[major] Khung đầu chồng hình cửa khoang với Karen Nyberg; các khung sau vẫn là Nyberg, trong khi lời kể Parmitano cúi người trong khoang khóa khí.",
    "gpt_fix": "Thay clip Nyberg bằng tư liệu đúng về Parmitano trong khoang khóa khí; nếu không có, dùng sơ đồ minh họa giả thuyết túi nước."
  },
  {
    "id": "s014",
    "ch": "ch07",
    "current": {
      "id": "s014",
      "at": "ch07_2:Juli",
      "kind": "clip",
      "src": "F09",
      "year": 2013,
      "in": 0.2
    },
    "gpt_issue": "[minor] Khung đầu đen, chỉ còn logo R và thanh thời gian. Hai khung sau đúng là Luca Parmitano.",
    "gpt_fix": "Dời điểm vào clip đến khung đầu tiên thấy rõ Parmitano."
  },
  {
    "id": "s133",
    "ch": "ch07",
    "current": {
      "id": "s133",
      "at": "ch07_2:Und",
      "kind": "still",
      "src": "I92",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất không minh họa bước ngoặt: túi đã cạn nhưng nước vẫn xuất hiện, bác bỏ giả thuyết rò túi.",
    "gpt_fix": "Dùng đoạn báo cáo điều tra nêu chẩn đoán sai, hoặc sơ đồ cho thấy nước vẫn vào mũ dù túi đã cạn."
  },
  {
    "id": "s359",
    "ch": "ch07",
    "current": {
      "id": "s359",
      "at": "ch07_3",
      "kind": "still",
      "src": "I93",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh đường chân trời Trái Đất không khớp với các việc cụ thể sau EVA-22: không mở điều tra, không phân tích nước và thay túi uống.",
    "gpt_fix": "Dùng đoạn báo cáo ghi cách xử lý sau EVA-22, tập trung vào chi tiết thay túi mà không phân tích mẫu nước."
  },
  {
    "id": "s360",
    "ch": "ch07",
    "current": {
      "id": "s360",
      "at": "ch07_3$",
      "kind": "still",
      "src": "I94",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Trái Đất ban đêm không khớp với câu kết then chốt dẫn báo cáo điều tra: sự cố có thể đã được ngăn chặn.",
    "gpt_fix": "Cắt sang đúng đoạn báo cáo khi lời dẫn nhắc tới tài liệu và làm nổi câu kết luận khi lời đọc đến."
  }
]

## EXCLUSIVE UNUSED NASA PD PHOTOS FOR r3_g2
- `I08` (yr=2013): ISS036-E-038552: Quest Airlock with Malfunctioning EMU 3011
- `I12` (yr=2013): ISS036-E-017843: Karen Nyberg in Quest Airlock
- `I16` (yr=2012): JSC2012-E-238484: Karen Nyberg Official Portrait
- `I39` (yr=2013): ISS036E034881: Material Science Laboratory (MSL) Solidification and Quench Furnace (S
- `I40` (yr=2013): JSC2013E007742: jsc2013e007742
- `I41` (yr=2013): JSC2013E007740: jsc2013e007740
- `I45` (yr=2013): JSC2013E002334: jsc2013e002334
- `I48` (yr=2013): JSC2013E002347: jsc2013e002347
- `I49` (yr=2013): JSC2013E002336: jsc2013e002336
- `I50` (yr=2013): JSC2013E066435: jsc2013e066435
- `I52` (yr=2013): JSC2013E002343: jsc2013e002343
- `I77` (yr=2013): 1400032: 1400032
- `I78` (yr=2013): 1400019: 1400019
- `I79` (yr=2013): ISS039E005387: ISS Cupola Earth
- `I81` (yr=2013): ISS042E099123: ISS Cupola Earth
- `I110` (yr=2011): Overall view of International Space Station exterior truss and cooling modules (NASA PD)
- `I111` (yr=2011): Overall view of International Space Station solar arrays and truss (NASA PD)
- `I119` (yr=2013): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I120` (yr=2013): EVA 23 prep in the Quest airlock (eva23, NASA PD)
- `I122` (yr=2008): Kimbrough and Boe on aft FD (kimbrough, NASA PD)
- `I123` (yr=2009): ISS ULF2 Flight Control Team in FCR-1 - Orbit 3 - Flight Director David Korth (korth, NASA PD)
- `I133` (yr=2000): MS Grunsfeld prepares for EVA (lcvg, NASA PD)
- `I135` (yr=2001): MS Gernhardt  in Quest airlock (quest_airlock, NASA PD)
- `I136` (yr=2001): MS Reilly in airlock at the end of the third EVA (quest_airlock, NASA PD)
- `I147` (yr=2002): STS-113 Mission Specialist Herrington wearing an EMU Spacesuit while in the Ques (emu_suit, NASA PD)
- `I150` (yr=2002): Expedition Six Flight Engineer Pettit is assisting STS-113 MS Herrington with hi (emu_suit, NASA PD)
- `I151` (yr=2006): International Space Station (ISS) (quest_iss, NASA PD)
- `I152` (yr=2001): Quest airlock installed on ISS (quest_iss, NASA PD)

## EXCLUSIVE UNUSED NASA MIB 2014 DOCS FOR r3_g2


## EXCLUSIVE UNUSED CLEAN NASA VIDEO SHOTS FOR r3_g2
- `F01` in=498.6 (dur=7.7s, CL=3): nhóm phi hành gia thao tác với bộ đồ vũ trụ trắng, người áo xanh di chuyển bên trái | khoang trạm vũ trụ | không rõ
- `F01` in=521.8 (dur=7.7s, CL=4): phi hành gia thao tác thiết bị | khoang trạm vũ trụ | không rõ
- `F09` in=7.9 (dur=7.9s, CL=3): Ảnh tư liệu cậu bé ở hồ bơi, đứng bên chó và ngồi trên sườn núi | Ngoài trời và vùng núi | không rõ
- `F09` in=31.7 (dur=7.9s, CL=4): Người đàn ông trọc đầu mặc áo đen trả lời phỏng vấn | Trường quay | không rõ
