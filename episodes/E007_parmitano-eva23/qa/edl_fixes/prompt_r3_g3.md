You are Opus 5.5 High doing the FINAL semantic fix (Round 3) for 41 failed scenes in E007 (r3_g3: ['ch08', 'ch09', 'ch10']).
Every asset listed below is EXCLUSIVELY reserved for r3_g3 (disjoint from other groups and from already-passed scenes).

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

## FAILED SCENES IN r3_g3 (41 scenes)
[
  {
    "id": "s094",
    "ch": "ch08",
    "current": {
      "id": "s094",
      "at": "ch08_1",
      "kind": "still",
      "src": "I139",
      "year": 2020,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh tập thể năm 2020 không cho thấy bộ Fan-Pump-Separator (FPS), vị trí của nó trong ba lô EMU hay việc kiểm tra tại phòng thí nghiệm.",
    "gpt_fix": "Dùng ảnh FPS từ hồ sơ điều tra EVA-23 hoặc sơ đồ ba lô EMU đánh dấu đúng vị trí bộ phận; đối chiếu lại mốc năm 2020 với hồ sơ."
  },
  {
    "id": "ch08_s02",
    "ch": "ch08",
    "current": {
      "id": "ch08_s02",
      "ch": "ch08",
      "at": "ch08_1:Eine",
      "kind": "still",
      "src": "I140",
      "year": 2020,
      "infocard": {
        "type": "craft",
        "text": "FPS · 19.000 U/min · 1 Welle",
        "at": 0.3,
        "dur": 3.6
      },
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh đón tiếp năm 2020 không liên quan đến cơ cấu một trục của FPS; thẻ thông số đang nằm trên ảnh người thay vì thiết bị.",
    "gpt_fix": "Thay bằng ảnh cắt bổ hoặc sơ đồ kỹ thuật FPS chỉ rõ trục duy nhất, với chú thích tiếng Đức ghi khoảng 19.000 vòng/phút."
  },
  {
    "id": "s010",
    "ch": "ch08",
    "current": {
      "id": "s010",
      "at": "ch08_3:Im",
      "kind": "clip",
      "src": "F09",
      "year": 2013,
      "in": 47.1
    },
    "gpt_issue": "[major] Cả bốn khung là ảnh đời tư, không cho thấy phát hiện trong phòng thí nghiệm về tám lỗ bị bít kín.",
    "gpt_fix": "Dùng ảnh kiểm tra hoặc trang báo cáo điều tra cho thấy tám lỗ bị tắc; nếu không có ảnh rõ, dựng sơ đồ dựa trên báo cáo."
  },
  {
    "id": "s126",
    "ch": "ch08",
    "current": {
      "id": "s126",
      "at": "ch08_3:Und#2",
      "kind": "still",
      "src": "I96",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung Trái Đất nhìn từ ISS không cho thấy đường nước bị luồng khí đẩy qua ống sau gáy vào mũ.",
    "gpt_fix": "Thay bằng sơ đồ đúng cấu tạo EMU, dùng mũi tên chỉ đường nước qua ống sau gáy vào mũ."
  },
  {
    "id": "s325",
    "ch": "ch08",
    "current": {
      "id": "s325",
      "at": "ch08_3:Genau",
      "kind": "still",
      "src": "I98",
      "year": 2013,
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung Trái Đất không minh họa vị trí sau đầu nơi Parmitano lần đầu cảm thấy nước; điểm cắt từ s126 lại nối hai góc nhìn Trái Đất tương tự nhau.",
    "gpt_fix": "Nối tiếp sơ đồ EMU ở s126 bằng góc nhìn từ sau, đánh dấu vị trí sau đầu bên trong mũ."
  },
  {
    "id": "s098",
    "ch": "ch08",
    "current": {
      "id": "s098",
      "at": "ch08_4:Er",
      "kind": "still",
      "src": "I99",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung bờ biển chụp từ quỹ đạo không minh họa việc ALCLR lọc nước cấp cho bộ đồ trong khoang khóa khí.",
    "gpt_fix": "Đổi sang ảnh hoặc sơ đồ kỹ thuật cho thấy vị trí ALCLR trên đường cấp nước cho bộ đồ."
  },
  {
    "id": "s361",
    "ch": "ch08",
    "current": {
      "id": "s361",
      "at": "ch08_4:Bei",
      "kind": "still",
      "src": "I100",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung sông hồ nhìn từ quỹ đạo không liên quan đến sai sót khi chuẩn bị bộ lọc trên mặt đất.",
    "gpt_fix": "Dùng đoạn báo cáo điều tra mô tả sai sót trong khâu chuẩn bị ALCLR, phóng đúng phần liên quan."
  },
  {
    "id": "s246",
    "ch": "ch08",
    "current": {
      "id": "s246",
      "at": "ch08_5:Er",
      "kind": "doc",
      "src": "D06",
      "year": 2014,
      "focus": {
        "x": 0.5,
        "y": 0.45,
        "at": "ch08_5:Er",
        "scale": 2.5
      }
    },
    "gpt_issue": "[major] Khung là trang cố ý để trắng, không chứng minh kết luận rằng chất nhiễm bẩn đến từ bộ lọc được chuẩn bị trên Trái Đất.",
    "gpt_fix": "Thay trang trắng bằng trang kết luận của báo cáo và phóng đoạn truy nguồn về bộ lọc ALCLR."
  },
  {
    "id": "s101",
    "ch": "ch08",
    "current": {
      "id": "s101",
      "at": "ch08_5:Und",
      "kind": "still",
      "src": "I101",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung núi hồ chụp từ quỹ đạo không khớp với câu chuyển đoạn về dấu hiệu rò nước đã xuất hiện một tuần trước.",
    "gpt_fix": "Dùng trích đoạn báo cáo ghi nhận nước trong mũ sau EVA 22, làm rõ mốc ngày 9. Juli 2013."
  },
  {
    "id": "s141",
    "ch": "ch09",
    "current": {
      "id": "s141",
      "at": "ch09_1:Die#2",
      "kind": "still",
      "src": "I104",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Lời giới thiệu Chris Hansen và vai trò trưởng nhóm điều tra, nhưng khung chỉ có cánh pin và Trái Đất.",
    "gpt_fix": "Dùng ảnh Chris Hansen đã xác minh hoặc trang báo cáo ghi tên ông là trưởng nhóm điều tra."
  },
  {
    "id": "s103",
    "ch": "ch09",
    "current": {
      "id": "s103",
      "at": "ch09_1:Dezember",
      "kind": "still",
      "src": "I105",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      }
    },
    "gpt_issue": "[major] Khung ảnh Trái Đất không minh họa hai mốc ký và công bố báo cáo.",
    "gpt_fix": "Dùng trang ký ngày 20.12.2013 và hồ sơ NASA công bố ngày 26.02.2014; nếu thiếu tư liệu, dựng hai mốc ngày."
  },
  {
    "id": "s370",
    "ch": "ch09",
    "current": {
      "id": "s370",
      "at": "ch09_1:Er#3",
      "kind": "still",
      "src": "I102",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung bánh quy nổi không liên quan đến 49 khuyến nghị về kỹ thuật và văn hóa an toàn.",
    "gpt_fix": "Dùng các trang khuyến nghị của báo cáo hoặc đồ họa tiếng Đức nêu con số 49 và hai chủ đề."
  },
  {
    "id": "s252",
    "ch": "ch09",
    "current": {
      "id": "s252",
      "at": "ch09_2",
      "kind": "doc",
      "src": "D07",
      "year": 2014,
      "focus": {
        "x": 0.5,
        "y": 0.45,
        "at": "ch09_2",
        "scale": 2.5
      }
    },
    "gpt_issue": "[major] Khung chiếu trang «Acknowledgments» thay vì phát hiện về sự bình thường hóa sai lệch.",
    "gpt_fix": "Thay bằng đúng trang nêu phát hiện và phóng vào đoạn liên quan."
  },
  {
    "id": "s107",
    "ch": "ch09",
    "current": {
      "id": "s107",
      "at": "ch09_2:Beim",
      "kind": "still",
      "src": "I81",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh Cupola ISS042E099123 thuộc Expedition 42, không phải năm 2013 như mục nguồn ghi; chưa khai hình đứng thay.",
    "gpt_fix": "Dùng ảnh Cupola thời Expedition 36 năm 2013, hoặc sửa năm nguồn theo hồ sơ NASA và khai stand_in nội bộ. Không thêm nhãn lên hình."
  },
  {
    "id": "s110",
    "ch": "ch09",
    "current": {
      "id": "s110",
      "at": "ch09_3:Und",
      "kind": "still",
      "src": "I110",
      "year": 2011,
      "motion": "auto"
    },
    "gpt_issue": "[major] Toàn cảnh ISS năm 2011 không minh họa dấu hiệu cảnh báo ngày 16/7/2013 trong EVA-23. Năm sự kiện khai ở hàng này cũng sai.",
    "gpt_fix": "Sửa năm sự kiện thành 2013; thay ảnh bằng tư liệu hoặc trích báo cáo NASA về dấu hiệu trong EVA-23 ngày 16/7."
  },
  {
    "id": "ch09_s19",
    "ch": "ch09",
    "current": {
      "id": "ch09_s19",
      "ch": "ch09",
      "at": "ch09_5:Ein",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Không có ảnh thật hợp pháp của đệm HAP bên trong mũ EMU trong footage.yaml. Sa bàn mặt cắt mũ sau 2013: nền 9router + mũ EMU cắt dọc 9router bám D03/D02/I14; Remotion lo vòng đánh dấu, đường nước, nhãn. Đầu ma-nơ-canh xám không mặt. Dữ kiện F45.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg03",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 20
          },
          {
            "img": "sub06",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.7,
            "h": 0.71,
            "depth": 1.2,
            "pan": 30
          }
        ],
        "items": [
          {
            "tag": "circle",
            "x": 940,
            "y": 570,
            "r": 72,
            "at": "ch09_5:Polster",
            "dur": 0.8,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "text",
            "x": 1070,
            "y": 490,
            "text": "HAP · Saugpolster",
            "size": 44,
            "font": "sans",
            "anchor": "start",
            "at": "ch09_5:HAP",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "path",
            "d": "M960,640 C955,615 950,595 942,575",
            "at": "ch09_5:Wasser",
            "dur": 1.4,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "circle",
            "x": 960,
            "y": 640,
            "r": 7,
            "at": "ch09_5:Wasser",
            "dur": 0.4,
            "color": "ice",
            "fill": "ice"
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
            "x": 80,
            "y": 0,
            "s": 1.12,
            "tilt": 3
          }
        }
      },
      "reason": "ch09_5.s2 (~8,5 s): đệm sau gáy sáng lên đúng chữ Polster, nhãn ở HAP, đường nước bò về đệm ở Wasser; camera dịch về gáy. Sửa vòng đánh dấu HAP về đúng sau gáy và nhãn ra ngoài đường viền mũ."
    },
    "gpt_issue": "[major] Ở khung giữa và cuối, vòng chỉ HAP khoanh vùng thái dương, trong khi lời nói miếng thấm nằm sau đầu.",
    "gpt_fix": "Chuyển vòng chỉ và hiệu ứng thấm nước ra miếng đệm phía sau đầu, đối chiếu ảnh kỹ thuật NASA."
  },
  {
    "id": "ch09_s20",
    "ch": "ch09",
    "current": {
      "id": "ch09_s20",
      "ch": "ch09",
      "at": "ch09_5:Dazu",
      "kind": "illus",
      "depth": true,
      "year": 2013,
      "illus_method": "c",
      "illus_reason": "Tiếp sa bàn mũ (cùng asset sub06): ống thở khẩn từ thân áo lên trước miệng và luồng khí khi mũ ngập; không có ảnh thật ống thở trong tư liệu đã khai. Dữ kiện F45.",
      "illus": {
        "method": "c",
        "layers": [
          {
            "img": "bg03",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 1.0,
            "h": 1.0,
            "depth": 0.3,
            "pan": 20
          },
          {
            "img": "sub06",
            "role": "bg",
            "x": 0.5,
            "y": 0.5,
            "w": 0.7,
            "h": 0.71,
            "depth": 1.2,
            "pan": 30
          }
        ],
        "items": [
          {
            "tag": "path",
            "d": "M1041,771 C1050,740 1055,710 1060,685",
            "at": "ch09_5:Schlauch",
            "dur": 1.4,
            "color": "ice",
            "width": 6,
            "grow": true
          },
          {
            "tag": "text",
            "x": 1140,
            "y": 690,
            "text": "Schnorchel",
            "size": 44,
            "font": "sans",
            "anchor": "start",
            "at": "ch09_5:Schnorchel",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "path",
            "d": "M820,430 C890,405 960,450 1030,420 S1150,400 1190,430",
            "at": "ch09_5:Läuft",
            "dur": 1.2,
            "color": "ice",
            "width": 2,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "path",
            "d": "M1027,886 L1041,771 M1065,690 L1060,685 L1070,680",
            "at": "ch09_5:Luft",
            "dur": 1.0,
            "color": "white",
            "width": 3
          }
        ],
        "camera": {
          "from": {
            "x": 80,
            "y": 0,
            "s": 1.12,
            "tilt": 3
          },
          "to": {
            "x": -90,
            "y": -20,
            "s": 1.18,
            "tilt": -2
          }
        }
      },
      "reason": "ch09_5.s3-s4 (~11,7 s): ống thở vẽ dần ở Schlauch, nhãn ở Schnorchel, mực nước trong mũ ở Läuft, mũi tên khí từ thân áo lên miệng ở Luft; camera chuyển từ gáy sang trước miệng. Sửa đường ống và nhãn trỏ đúng vùng miệng thay vì trán."
    },
    "gpt_issue": "[major] Ở khung giữa và cuối, nét xanh cạnh má không nối với ống gân trước miệng và không cho thấy đường lấy khí từ thân bộ đồ.",
    "gpt_fix": "Vẽ mặt cắt theo ảnh kỹ thuật NASA để thấy ống chạy liên tục từ thân bộ đồ lên trước miệng; đặt nhãn vào đúng ống."
  },
  {
    "id": "s327",
    "ch": "ch09",
    "current": {
      "id": "s327",
      "ch": "ch09",
      "at": "ch09_6",
      "kind": "still",
      "src": "I111",
      "year": 2011,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.1
      }
    },
    "gpt_issue": "[major] Khung toàn cảnh ISS năm 2011 không cho thấy hai bổ sung cho mũ và không khớp mốc tháng 12/2013 trong lời Đức.",
    "gpt_fix": "Dùng tư liệu EVA tháng 12/2013 hoặc sơ đồ đúng vị trí miếng đệm và ống thở trong mũ; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s328",
    "ch": "ch09",
    "current": {
      "id": "s328",
      "ch": "ch09",
      "at": "ch09_6:Rick",
      "kind": "still",
      "src": "I114",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung trực thăng không liên quan đến chuyến EVA sửa bơm amoniac của Mastracchio và Hopkins.",
    "gpt_fix": "Thay bằng tư liệu NASA về hai phi hành gia xử lý cụm bơm ngoài ISS trong tháng 12/2013."
  },
  {
    "id": "s329",
    "ch": "ch09",
    "current": {
      "id": "s329",
      "ch": "ch09",
      "at": "ch09_7",
      "kind": "still",
      "src": "I116",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Lời chuyển sang ngày 7/10/2014 nhưng hình vẫn là tư liệu bên trong ISS năm 2013.",
    "gpt_fix": "Cắt sang tư liệu EVA của Gerst ngày 7/10/2014 ngay khi đọc ngày; cập nhật năm sự kiện thành 2014."
  },
  {
    "id": "s330",
    "ch": "ch09",
    "current": {
      "id": "s330",
      "ch": "ch09",
      "at": "ch09_7:steigt",
      "kind": "still",
      "src": "I124",
      "year": 2014,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh tạo dáng cạnh bộ đồ trong khoang không thể hiện việc Gerst ra ngoài ISS ở đoạn chuyển sang chuyến EVA.",
    "gpt_fix": "Dùng khung Gerst qua cửa khoang hoặc làm việc bên ngoài ISS trong chuyến EVA ngày 7/10/2014."
  },
  {
    "id": "s079",
    "ch": "ch09",
    "current": {
      "id": "s079",
      "ch": "ch09",
      "at": "ch09_7:Fünf",
      "kind": "still",
      "src": "I40",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung huấn luyện thực tế ảo năm 2013 không minh họa việc Gerst và Parmitano cùng bắt đầu ở Köln năm 2009; không nhận ra người dưới kính.",
    "gpt_fix": "Dùng ảnh ESA năm 2009 có cả Gerst và Parmitano ở Köln; cắt sang tư liệu đúng về Reid Wiseman khi lời nhắc tên anh."
  },
  {
    "id": "s362",
    "ch": "ch09",
    "current": {
      "id": "s362",
      "at": "ch09_7:bleibt",
      "kind": "still",
      "src": "I118",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung năm 2013 cho thấy một người bên trong ISS, trong khi lời kể Gerst ở ngoài trạm 6 giờ 13 phút trong chuyến EVA tháng 10/2014.",
    "gpt_fix": "Dùng tư liệu Gerst bên ngoài ISS trong chuyến EVA ngày 07/10/2014; sửa năm sự kiện thành 2014."
  },
  {
    "id": "s363",
    "ch": "ch09",
    "current": {
      "id": "s363",
      "at": "ch09_7:Er#2",
      "kind": "still",
      "src": "I120",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung năm 2013 cho thấy người chụp ảnh qua cửa sổ, không cho thấy Gerst ngoài ISS. Ngày 16/07/2013 chỉ là mốc đối chiếu, không phải ngày Gerst ra ngoài.",
    "gpt_fix": "Dùng một góc khác của Gerst ngoài ISS trong chuyến EVA ngày 07/10/2014; ghi năm sự kiện là 2014."
  },
  {
    "id": "s10_01",
    "ch": "ch10",
    "current": {
      "id": "s10_01",
      "at": "ch10_1",
      "kind": "still",
      "src": "I18",
      "year": 2016,
      "infocard": {
        "type": "time",
        "text": "15. Januar 2016 · EVA-35",
        "at": 4.0,
        "dur": 3.5
      },
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh ISS047 cho thấy Kopra thao tác với bộ đồ trong trạm ở giai đoạn sau, nhưng thẻ «15. Januar 2016 · EVA-35» khiến ảnh trông như tư liệu của chính buổi EVA được kể.",
    "gpt_fix": "Thay bằng ảnh NASA đúng buổi EVA-35 ngày 15/01/2016 của Kopra và Peake; giữ thẻ ngày trên tư liệu đúng sự kiện."
  },
  {
    "id": "s365",
    "ch": "ch10",
    "current": {
      "id": "s365",
      "at": "ch10_1:In",
      "kind": "still",
      "src": "I126",
      "year": 2022,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung EVA năm 2022 không phải sự cố nước trong mũ Kopra ngày 15/01/2016 đang được kể tiếp từ cảnh trước.",
    "gpt_fix": "Sửa năm sự kiện thành 2016. Dùng tư liệu đúng EVA-35 hoặc sơ đồ minh họa rõ vị trí bọt nước và miếng đệm ẩm trong mũ."
  },
  {
    "id": "s366",
    "ch": "ch10",
    "current": {
      "id": "s366",
      "at": "ch10_1:Houston",
      "kind": "still",
      "src": "I127",
      "year": 2022,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung EVA năm 2022 không khớp với việc Houston kết thúc EVA-35 của Kopra sau 4 giờ 43 phút vào năm 2016.",
    "gpt_fix": "Sửa năm sự kiện thành 2016; dùng tư liệu trở về khoang khí của EVA-35 hoặc trích báo cáo NASA xác nhận thời lượng và số bộ đồ 3011."
  },
  {
    "id": "s331",
    "ch": "ch10",
    "current": {
      "id": "s331",
      "at": "ch10_2:Nach",
      "kind": "still",
      "src": "I129",
      "year": 2011,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung ISS năm 2011 không phải tư liệu của chuyến đi bộ ngoài không gian kéo dài 6 giờ 54 phút của Maurer ngày 23/3/2022; ảnh không khai đứng thay.",
    "gpt_fix": "Đổi sang tư liệu cuối chuyến EVA ngày 23/3/2022 và sửa năm sự kiện trong metadata."
  },
  {
    "id": "s367",
    "ch": "ch10",
    "current": {
      "id": "s367",
      "at": "ch10_2:Am#2",
      "kind": "still",
      "src": "I130",
      "year": 2011,
      "motion": "auto"
    },
    "gpt_issue": "[major] Cận cảnh thiết bị ngoài ISS năm 2011 không khớp lời về nước trong mũ và việc Maurer trở về an toàn sau chuyến EVA năm 2022.",
    "gpt_fix": "Dùng sơ đồ đúng của mũ EMU dưới câu mô tả nước, rồi cắt sang tư liệu Maurer trở về khoang Quest ngày 23/3/2022; sửa năm sự kiện trong metadata."
  },
  {
    "id": "s137",
    "ch": "ch10",
    "current": {
      "id": "s137",
      "at": "ch10_3",
      "kind": "still",
      "src": "I142",
      "year": 2015,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.5
      }
    },
    "gpt_issue": "[major] Khung chỉ thấy người mặc áo khoác, không thấy bộ EMU mà lời đang giải thích có thiết kế từ thời tàu con thoi.",
    "gpt_fix": "Thay bằng ảnh NASA cho thấy rõ bộ EMU thời tàu con thoi, dưới lời nói về nguồn gốc thiết kế."
  },
  {
    "id": "s138",
    "ch": "ch10",
    "current": {
      "id": "s138",
      "at": "ch10_3:Reicht",
      "kind": "still",
      "src": "I143",
      "year": 2015,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung năm 2015 cho thấy bộ Sokol, không phải mũ EMU có đệm thấm nước và kính che mặt mà lời mô tả trong sự cố Maurer năm 2022.",
    "gpt_fix": "Dùng tư liệu đúng về mũ EMU của Maurer trong sự cố năm 2022; nếu không có, dùng sơ đồ EMU chỉ vị trí đệm và lớp nước trên kính."
  },
  {
    "id": "s332",
    "ch": "ch10",
    "current": {
      "id": "s332",
      "at": "ch10_3:Der#2",
      "kind": "still",
      "src": "I144",
      "year": 2022,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung duy nhất cho thấy bộ đồ EVA và một ống lớn bên ngoài, nhưng không cho thấy ống thở khẩn cấp bên trong mũ như lời đang giải thích.",
    "gpt_fix": "Dùng ảnh đúng ống thở khẩn cấp hoặc sơ đồ cắt lớp mũ cho thấy ống lấy khí từ đâu."
  },
  {
    "id": "s147",
    "ch": "ch10",
    "current": {
      "id": "s147",
      "at": "ch10_3:Zeit#2",
      "kind": "still",
      "src": "I145",
      "year": 2022,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung duy nhất cho thấy người mặc áo đỏ giữa các túi chứa đồ trong ISS, không minh họa đường quay về khoang khóa khí khi đang EVA.",
    "gpt_fix": "Đổi sang tư liệu đúng khoang khóa khí ISS nhìn từ phía ngoài hoặc sơ đồ đường quay về khoang này."
  },
  {
    "id": "s333",
    "ch": "ch10",
    "current": {
      "id": "s333",
      "at": "ch10_4",
      "kind": "still",
      "src": "I146",
      "year": 2021,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung năm 2021 cho thấy sinh hoạt bên trong ISS, trong khi lời nhắc công việc EVA dang dở ngày 16.7.2013.",
    "gpt_fix": "Đổi sang tư liệu EVA ngày 16.7.2013 hoặc sơ đồ nhiệm vụ chỉ rõ phần việc chưa hoàn tất; sửa năm sự kiện thành 2013."
  },
  {
    "id": "s334",
    "ch": "ch10",
    "current": {
      "id": "s334",
      "at": "ch10_4:Auch",
      "kind": "still",
      "src": "I147",
      "year": 2002,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung năm 2002 là chân dung phi hành gia trong bộ đồ mang cờ Mỹ, không khớp với lời về việc Parmitano đi dây bên ngoài ISS cho mô-đun tới muộn.",
    "gpt_fix": "Dùng tư liệu Parmitano trong EVA năm 2013 hoặc sơ đồ tuyến cáp chuẩn bị cho Nauka; bỏ mốc sự kiện 2002."
  },
  {
    "id": "s335",
    "ch": "ch10",
    "current": {
      "id": "s335",
      "at": "ch10_4:Nauka-0.3",
      "kind": "still",
      "src": "I148",
      "year": 2023,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung năm 2023 là ảnh phi hành gia mặc đồ EVA, không phải mô-đun Nauka hay vụ phóng ngày 21.7.2021.",
    "gpt_fix": "Đổi sang tư liệu tên lửa Proton-M mang Nauka trong vụ phóng ngày 21.7.2021 và sửa năm sự kiện thành 2021."
  },
  {
    "id": "s076",
    "ch": "ch10",
    "current": {
      "id": "s076",
      "at": "ch10_5:Sechs",
      "kind": "still",
      "src": "I21",
      "year": 2019,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung cho thấy hai phi hành gia trong khoang ISS, không phải Luca Parmitano ra ngoài sửa AMS-02 như lời kể.",
    "gpt_fix": "Thay bằng ảnh NASA hoặc ESA đã đối chiếu cho thấy Parmitano làm việc tại AMS-02 trong một chuyến EVA sửa thiết bị."
  },
  {
    "id": "s142",
    "ch": "ch10",
    "current": {
      "id": "s142",
      "at": "ch10_5:An",
      "kind": "still",
      "src": "I149",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh EVA năm 2013 không cho thấy AMS-02 đủ rõ để minh họa câu nói về chính thiết bị này và đóng góp của RWTH Aachen, KIT.",
    "gpt_fix": "Thay bằng ảnh tư liệu xác minh được của AMS-02 trên ISS, với thiết bị hiện rõ trong khung."
  },
  {
    "id": "s143",
    "ch": "ch10",
    "current": {
      "id": "s143",
      "at": "ch10_6",
      "kind": "still",
      "src": "I150",
      "year": 2002,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Lời quay về sự cố tháng 7/2013, nhưng ảnh năm 2002 cho thấy thao tác với bộ đồ trong khoang, không phải Parmitano đang lần dây bên ngoài ISS.",
    "gpt_fix": "Dùng tư liệu xác minh được của EVA ngày 16/7/2013; nếu không có hình đúng khoảnh khắc, dùng sơ đồ đường về khoang điều áp. Sửa năm sự kiện trong danh mục thành 2013."
  },
  {
    "id": "s336",
    "ch": "ch10",
    "current": {
      "id": "s336",
      "at": "ch10_6:Griff",
      "kind": "still",
      "src": "I151",
      "year": 2006,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh năm 2006 cho thấy một phi hành gia khác trong khoang, trong khi lời tiếp tục kể Parmitano lần từng tay nắm về khoang điều áp tháng 7/2013.",
    "gpt_fix": "Dùng tư liệu đúng EVA ngày 16/7/2013 hoặc nối tiếp sơ đồ đường về khoang điều áp từ s143. Sửa năm sự kiện trong danh mục thành 2013."
  },
  {
    "id": "s145",
    "ch": "ch10",
    "current": {
      "id": "s145",
      "at": "ch10_6:Sein",
      "kind": "still",
      "src": "I152",
      "year": 2001,
      "anchor": {
        "x": 0.5,
        "y": 0.25
      },
      "motion": "auto"
    },
    "gpt_issue": "[major] Câu «Sein Text endet so» nối trực tiếp với đoạn Luca Parmitano viết trên ISS năm 2013 ở s144. Khung dùng ảnh năm 2001 không khai đứng thay; mốc sự kiện 2001 trong bảng cũng sai theo mạch lời.",
    "gpt_fix": "Đổi mốc sự kiện thành 2013 và thay ảnh bằng đoạn trích bài viết gốc của Parmitano hoặc tư liệu ISS đúng chuyến bay năm 2013."
  }
]

## EXCLUSIVE UNUSED NASA PD PHOTOS FOR r3_g3
- `I18` (yr=2016): ISS047-E-048133: Tim Kopra EMU Cooling Loop Maintenance 2016
- `I21` (yr=2019): ISS061-E-045472: Luca Parmitano AMS-02 Spacewalk November 2019
- `I80` (yr=2013): 201309110037HQ: Expedition 36 Soyuz TMA-08M Landing
- `I114` (yr=2013): Expedition 37 Soyuz Landing Preparation (soyuz_landing, NASA PD)
- `I124` (yr=2014): Wiseman and Gerst in the A/L (gerst_eva27, NASA PD)
- `I126` (yr=2022): iss066e174224 (maurer_eva80, NASA PD)
- `I127` (yr=2022): iss066e173933 (maurer_eva80, NASA PD)
- `I129` (yr=2011): Exterior view of ISS taken with a Fisheye Camera during EVA (ams02, NASA PD)
- `I130` (yr=2011): View of ISS taken during STS-134 Flyaround (ams02, NASA PD)
- `I131` (yr=2023): iss069e030000 (nauka, NASA PD)
- `I134` (yr=2013): KSC-2013-2931 (shuttle_emu, NASA PD)
- `I137` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I138` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I139` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I140` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I141` (yr=2015): At the Gagarin Cosmonaut Training Center in Star City, Russia, Expedition 46-47  (kopra_iss46, NASA PD)
- `I142` (yr=2015): At the Gagarin Cosmonaut Training Center in Star City, Russia, Expedition 46-47  (kopra_iss46, NASA PD)
- `I143` (yr=2015): At the Gagarin Cosmonaut Training Center in Star City, Russia, Expedition 46-47  (kopra_iss46, NASA PD)
- `I144` (yr=2022): iss066e157107 (maurer_iss66, NASA PD)
- `I145` (yr=2022): iss066e137876 (maurer_iss66, NASA PD)
- `I146` (yr=2021): iss066e077810 (maurer_iss66, NASA PD)
- `I148` (yr=2023): ISS EVA Maintenance 4 in NBL (emu_suit, NASA PD)
- `I149` (yr=2013): EVA 25 (emu_suit, NASA PD)
- `I163` (yr=2013): Hopkins checks out his EMU (eva24_dec2013, NASA PD)
- `I164` (yr=2013): EVA 25 (eva24_dec2013, NASA PD)
- `I165` (yr=2013): EVA 25 (eva24_dec2013, NASA PD)
- `I166` (yr=2014): Gerst during EVA 27 (gerst_eva27_2014, NASA PD)
- `I167` (yr=2014): EVA 27 (gerst_eva27_2014, NASA PD)
- `I168` (yr=2014): Wiseman during EVA (gerst_eva27_2014, NASA PD)
- `I169` (yr=2014): Exterior view of ISS during EVA 28 (gerst_eva27_2014, NASA PD)
- `I170` (yr=2019): iss061e037472 (parmitano_ams_2019, NASA PD)
- `I171` (yr=2022): iss066e174286 (maurer_2022, NASA PD)
- `I172` (yr=2022): iss066e174193 (maurer_2022, NASA PD)
- `I173` (yr=2022): iss066e174445 (maurer_2022, NASA PD)
- `I180` (yr=2013): jsc2013e066467 (eva23_more, NASA PD)
- `I181` (yr=2013): jsc2013e076988 (eva23_more, NASA PD)

## EXCLUSIVE UNUSED NASA MIB 2014 DOCS FOR r3_g3
- `D06` (yr=2014, kind=doc): NASA MIB 2014 Report p.2: Board Signature / Chris Hansen Chair, Feb 2014
- `D07` (yr=2014, kind=doc): NASA MIB 2014 Report p.8: Normalization of Deviance finding
- `D08` (yr=2014, kind=doc): NASA MIB 2014 Report p.21: 49 Recommendations summary
- `D11` (yr=2014, kind=doc): NASA MIB 2014 Report p.196: Helmet Absorption Pad & Snorkel mitigation
- `D14` (yr=2014, kind=doc): NASA MIB 2014 Report: Water separator drum blocked holes figure

## EXCLUSIVE UNUSED CLEAN NASA VIDEO SHOTS FOR r3_g3
- `F01` in=506.3 (dur=7.7s, CL=4): nữ phi hành gia tóc bay và đồng đội áo sọc chỉnh bộ đồ vũ trụ trắng | khoang trạm vũ trụ | không rõ
- `F03` in=39.1 (dur=5.5s, CL=4): hai cánh tay robot thao tác thiết bị | bên ngoài trạm vũ trụ | không rõ
- `F09` in=15.8 (dur=7.9s, CL=4): Ảnh cậu bé trên núi chuyển sang người đàn ông mặc áo đen trả lời phỏng vấn | Vùng núi và trường quay | không rõ
- `F09` in=39.6 (dur=7.3s, CL=3): Ảnh thanh niên mặc áo khoác xanh ở quảng trường và ảnh chơi đàn guitar điện | Quảng trường và trong phòng | không rõ
