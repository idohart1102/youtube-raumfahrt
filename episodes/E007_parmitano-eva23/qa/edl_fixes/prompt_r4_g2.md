You are Opus 5.5 High doing the FINAL Round 4 polish for 33 remaining failed scenes in E007 (r4_g2).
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

## FAILED SCENES IN r4_g2 (33 scenes)
[
  {
    "id": "s087",
    "ch": "ch07",
    "current": {
      "id": "s087",
      "at": "ch07_1:Damals",
      "kind": "still",
      "src": "I48",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.3
      },
      "why": "JSC2013E002347 (NASA PD); kein verifiziertes Bild von Parmitano in der Schleuse nach EVA-22"
    },
    "gpt_issue": "[major] Ảnh cho thấy bộ đồ cạnh bể huấn luyện, không phải Parmitano cúi người trong khoang khí; không khai hình đứng thay.",
    "gpt_fix": "Dùng tư liệu khoang khí đúng sự kiện hoặc sơ đồ minh họa rõ tư thế cúi và vị trí túi nước."
  },
  {
    "id": "s404",
    "ch": "ch07",
    "current": {
      "id": "s404",
      "at": "ch07_2:Juli",
      "kind": "still",
      "src": "I172",
      "year": 2022,
      "why": "Parmitano im Interview (F09@31.7); passend zur Erzählung über die Juli-Ereignisse",
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh ISS năm 2022 nằm dưới lời kể về Parmitano uống cạn túi trong EVA-23 ngày 16/7/2013; trường năm sự kiện cũng ghi sai là 2022.",
    "gpt_fix": "Sửa năm sự kiện thành 2013 và dùng tư liệu EVA-23 đúng ngày hoặc sơ đồ minh họa túi nước."
  },
  {
    "id": "s118",
    "ch": "ch07",
    "current": {
      "id": "s118",
      "at": "ch07_3",
      "kind": "still",
      "src": "I77",
      "year": 2013,
      "motion": "auto",
      "why": "Aufnahme 1400032 (NASA PD); kein verifiziertes Bild der Maßnahmen nach EVA-22"
    },
    "gpt_issue": "[major] Ảnh buổi thuyết trình không khớp với diễn biến cụ thể sau ngày 9/7: không điều tra chính thức, không phân tích nước và thay túi.",
    "gpt_fix": "Thay bằng trang báo cáo ghi lại cách xử lý sau EVA-22; làm nổi đoạn xác nhận việc thay túi."
  },
  {
    "id": "s119",
    "ch": "ch07",
    "current": {
      "id": "s119",
      "at": "ch07_3$",
      "kind": "still",
      "src": "I78",
      "year": 2013,
      "motion": "auto",
      "why": "Aufnahme 1400019 (NASA PD); kein verifiziertes Bild des Mishap-Berichts"
    },
    "gpt_issue": "[major] Khung sân khấu không cho thấy báo cáo điều tra ở đoạn nêu kết luận then chốt rằng sự cố có thể đã được ngăn chặn.",
    "gpt_fix": "Thay bằng trang báo cáo điều tra gốc và làm nổi đúng câu đang được đọc."
  },
  {
    "id": "s303",
    "ch": "ch08",
    "current": {
      "id": "s303",
      "at": "ch08_1",
      "kind": "still",
      "src": "I134",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung toàn thân bộ EMU nhìn từ trước không cho thấy cụm Fan-Pump-Separator mà lời đang giới thiệu trong ba lô.",
    "gpt_fix": "Dùng ảnh cụm FPS trong báo cáo điều tra hoặc sơ đồ NASA chỉ rõ vị trí FPS trong ba lô EMU."
  },
  {
    "id": "s335",
    "ch": "ch08",
    "current": {
      "id": "s335",
      "ch": "ch08",
      "at": "ch08_1:Eine",
      "kind": "still",
      "src": "I148",
      "year": 2023,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      },
      "infocard": {
        "type": "craft",
        "text": "FPS · 19.000 U/min · 1 Welle",
        "at": 0.3,
        "dur": 3.6
      }
    },
    "gpt_issue": "[major] Khung tư liệu năm 2023 cho thấy người mặc bộ đồ, không phải trục của FPS; thẻ 19.000 vòng/phút đặt trên hình không đúng chủ thể.",
    "gpt_fix": "Thay bằng ảnh hoặc sơ đồ kỹ thuật của FPS, chỉ rõ trục duy nhất rồi đặt thông số cạnh trục."
  },
  {
    "id": "s405",
    "ch": "ch08",
    "current": {
      "id": "s405",
      "at": "ch08_3:Im",
      "kind": "still",
      "src": "I12",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung Karen Nyberg trên ISS không khớp với phát hiện then chốt trong phòng thí nghiệm: cả tám lỗ đều bị tắc.",
    "gpt_fix": "Dùng ảnh kiểm tra cụm FPS trong báo cáo hoặc sơ đồ thể hiện đủ tám lỗ và vị trí cặn bít."
  },
  {
    "id": "s126",
    "ch": "ch08",
    "current": {
      "id": "s126",
      "at": "ch08_3:Und#2",
      "kind": "still",
      "src": "I16",
      "year": 2012,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung là chân dung Karen Nyberg năm 2012, không cho thấy đường nước bị luồng khí đẩy qua ống sau gáy vào mũ trong sự cố năm 2013.",
    "gpt_fix": "Dùng sơ đồ EMU đúng cấu tạo, đánh dấu đường nước theo luồng khí từ ống sau gáy vào mũ."
  },
  {
    "id": "s142",
    "ch": "ch08",
    "current": {
      "id": "s142",
      "at": "ch08_4:Er",
      "kind": "still",
      "src": "I149",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung EVA ngoài ISS cho thấy bộ đồ đang được sử dụng, không cho thấy bộ lọc hay đường cấp nước cho bộ đồ trong khoang khóa khí.",
    "gpt_fix": "Dùng ảnh kỹ thuật đúng cụm lọc hoặc sơ đồ đường nước từ bộ lọc đến bộ đồ trong khoang khóa khí."
  },
  {
    "id": "s138",
    "ch": "ch08",
    "current": {
      "id": "s138",
      "at": "ch08_4:Bei",
      "kind": "still",
      "src": "I143",
      "year": 2015,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung năm 2015 cho thấy phi hành gia mặc đồ Sokol ký sổ, không phải khâu chuẩn bị bộ lọc dưới mặt đất mà lời kể đang nói tới.",
    "gpt_fix": "Thay bằng tư liệu chuẩn bị bộ lọc liên quan đến sự cố EMU 3011 hoặc trích đoạn báo cáo mô tả khâu này."
  },
  {
    "id": "s357",
    "ch": "ch08",
    "current": {
      "id": "s357",
      "at": "ch08_5:Und",
      "kind": "still",
      "src": "I80",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung Chris Cassidy nghe điện thoại sau khi hạ cánh dễ bị hiểu là hình ghi lại lần báo dấu hiệu bất thường một tuần trước sự cố.",
    "gpt_fix": "Thay bằng trích đoạn báo cáo NASA ghi nhận nước trong mũ sau EVA ngày 9/7/2013; làm nổi ngày để phân biệt với sự cố chính."
  },
  {
    "id": "ch08_s02",
    "ch": "ch09",
    "current": {
      "id": "ch08_s02",
      "at": "ch09_1:Die#2",
      "kind": "still",
      "src": "I140",
      "year": 2020,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Lời giới thiệu Chris Hansen, nhưng khung là ảnh đón tiếp năm 2020; không nhận ra Hansen trong ảnh. Cách dựng dễ khiến người xem nhầm người cầm hoa là ông.",
    "gpt_fix": "Dùng ảnh Chris Hansen đã xác minh hoặc cận trang báo cáo ghi tên và vai trò của ông."
  },
  {
    "id": "s094",
    "ch": "ch09",
    "current": {
      "id": "s094",
      "at": "ch09_1:Dezember",
      "kind": "still",
      "src": "I139",
      "year": 2020,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Ảnh tập thể năm 2020 không phải cảnh ủy ban ký báo cáo ngày 20.12.2013 hay tư liệu công bố ngày 26.02.2014.",
    "gpt_fix": "Thay bằng trang ký và trang bìa hoặc thông báo công bố của NASA; hiện hai mốc đúng theo lời kể."
  },
  {
    "id": "s368",
    "ch": "ch09",
    "current": {
      "id": "s368",
      "at": "ch09_2:Beim",
      "kind": "still",
      "src": "I137",
      "year": 2020,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.0
      }
    },
    "gpt_issue": "[major] Cận cảnh phi hành gia năm 2020 không minh họa việc sai lệch dần bị coi là bình thường; ảnh tư liệu khác thời điểm cũng không được khai đứng thay.",
    "gpt_fix": "Thay bằng cận đoạn báo cáo về việc bình thường hóa sai lệch, hoặc dùng đồ họa đèn cảnh báo lặp lại theo ví dụ trong lời."
  },
  {
    "id": "s356",
    "ch": "ch09",
    "current": {
      "id": "s356",
      "at": "ch09_3:Und",
      "kind": "still",
      "src": "I138",
      "year": 2020,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Ảnh nghi lễ năm 2020 không cho thấy dấu hiệu cảnh báo sớm trong chuyến EVA ngày 16.07.2013.",
    "gpt_fix": "Dùng tư liệu đúng chuyến EVA nếu có đoạn phù hợp, hoặc trích nhật ký liên lạc hay báo cáo ghi dấu hiệu đầu tiên trong ngày đó."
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
            "x": 730,
            "y": 620,
            "r": 55,
            "at": "ch09_5:Polster",
            "dur": 0.8,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "text",
            "x": 420,
            "y": 620,
            "text": "Saugpolster",
            "size": 44,
            "font": "sans",
            "anchor": "end",
            "at": "ch09_5:HAP",
            "dur": 0.8,
            "color": "white"
          },
          {
            "tag": "path",
            "d": "M760,690 C750,670 740,650 732,625",
            "at": "ch09_5:Wasser",
            "dur": 1.4,
            "color": "ice",
            "width": 3,
            "dashed": true,
            "grow": true
          },
          {
            "tag": "circle",
            "x": 760,
            "y": 690,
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
      "reason": "ch09_5.s2 (~8,5 s): đệm sau gáy sáng lên đúng chữ Polster, nhãn Saugpolster ngoài mũ bên trái ở HAP, đường nước bò về đệm ở Wasser; camera dịch về gáy. Vòng HAP đã dời về sau gáy (730,620,r55), nhãn ra ngoài mũ (420,620)."
    },
    "gpt_issue": "[minor] Hai khung cuối đặt vòng chỉ «Saugpolster» lên vùng sau tai của mũ vải, không trúng miếng đệm sáng ở gáy.",
    "gpt_fix": "Dời vòng chỉ và đầu đường dẫn vào miếng đệm thấm ở sau đầu."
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
            "d": "M1041,771 C1060,740 1090,680 1140,610",
            "at": "ch09_5:Schlauch",
            "dur": 1.4,
            "color": "ice",
            "width": 6,
            "grow": true
          },
          {
            "tag": "text",
            "x": 1140,
            "y": 610,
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
            "d": "M1027,886 L1041,771 M1135,615 L1140,610 L1145,605",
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
      "reason": "ch09_5.s3-s4 (~11,7 s): ống thở vẽ dần ở Schlauch, nhãn Schnorchel trỏ đúng ống gân trước miệng (1140,610), mực nước trong mũ ở Läuft, mũi tên khí từ thân áo lên miệng ở Luft; camera chuyển từ gáy sang trước miệng."
    },
    "gpt_issue": "[minor] Hai khung cuối có đường chỉ «Schnorchel» chạy qua má nhưng không chạm đầu ống trước miệng.",
    "gpt_fix": "Neo đầu đường chỉ vào miệng ống và làm nổi đoạn ống đi từ thân áo lên."
  },
  {
    "id": "s391",
    "ch": "ch09",
    "current": {
      "id": "s391",
      "ch": "ch09",
      "at": "ch09_6",
      "kind": "still",
      "src": "I163",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Ảnh cho thấy khâu chuẩn bị bộ đồ bên trong ISS, trong khi lời đang kể lần đầu hai thiết bị được mang ra ngoài trạm vào tháng 12/2013.",
    "gpt_fix": "Thay bằng tư liệu đúng chuyến EVA tháng 12/2013; nếu giữ ảnh này, chuyển sang câu mô tả khâu chuẩn bị trong trạm."
  },
  {
    "id": "s394",
    "ch": "ch09",
    "current": {
      "id": "s394",
      "ch": "ch09",
      "at": "ch09_7:steigt",
      "kind": "still",
      "src": "I167",
      "year": 2014,
      "motion": "auto"
    },
    "gpt_issue": "[major] Vật thể sát ống kính che phần lớn vùng trung tâm; không nhận ra Gerst khi lời chuyển sang giới thiệu người ra ngoài trạm.",
    "gpt_fix": "Đổi sang góc khác của EVA ngày 7/10/2014 thấy rõ Gerst, hoặc kéo dài ảnh s393 qua hết câu và bỏ điểm cắt."
  },
  {
    "id": "s328",
    "ch": "ch09",
    "current": {
      "id": "s328",
      "ch": "ch09",
      "at": "ch09_7:Fünf",
      "kind": "still",
      "src": "I114",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung trực thăng năm 2013 không khớp với lời kể hai phi hành gia cùng bắt đầu ở Köln năm 2009, cũng không minh họa được đoạn nhắc Reid Wiseman.",
    "gpt_fix": "Dùng ảnh đúng nhóm ESA tại Köln năm 2009, rồi cắt sang tư liệu Gerst và Wiseman của EVA tháng 10.2014 khi lời chuyển ý."
  },
  {
    "id": "s396",
    "ch": "ch09",
    "current": {
      "id": "s396",
      "at": "ch09_7:Er#2",
      "kind": "still",
      "src": "I168",
      "year": 2014,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Người nổi bật trong khung mặc bộ đồ sọc đỏ của Reid Wiseman, trong khi lời đang nói Alexander Gerst là phi hành gia ESA đầu tiên trở lại bên ngoài ISS kể từ 16.07.2013.",
    "gpt_fix": "Dùng khung đã xác minh cho thấy Gerst trong bộ đồ không sọc đỏ ở EVA ngày 07.10.2014."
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
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung ISS047 cho thấy Tim Kopra thao tác với bộ đồ EMU bên trong ISS, không phải EVA ngày 15.01.2016 cùng Tim Peake.",
    "gpt_fix": "Chuyển sang tư liệu đúng EVA ngày 15.01.2016 khi lời nêu ngày và tên hai phi hành gia."
  },
  {
    "id": "s358",
    "ch": "ch10",
    "current": {
      "id": "s358",
      "at": "ch10_1:In",
      "kind": "still",
      "src": "I88",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Ảnh Trái Đất năm 2013 không minh họa được sự cố nước trong mũ Kopra. Năm sự kiện ở hàng này cũng sai: vụ Kopra xảy ra năm 2016.",
    "gpt_fix": "Sửa năm thành 2016; dùng tư liệu đúng vụ Kopra hoặc sơ đồ mặt cắt mũ EMU chỉ vị trí bọt nước và đệm ẩm."
  },
  {
    "id": "s137",
    "ch": "ch10",
    "current": {
      "id": "s137",
      "at": "ch10_1:Houston",
      "kind": "still",
      "src": "I92",
      "year": 2013,
      "motion": "auto"
    },
    "gpt_issue": "[major] Ảnh quan sát Trái Đất năm 2013 không cho thấy Kopra hay bộ đồ 3011. EVA của Kopra kết thúc sau 4 giờ 43 phút là ngày 15/01/2016, không phải năm 2013.",
    "gpt_fix": "Sửa mốc thành 15/01/2016 và thay bằng tư liệu đúng EVA của Kopra hoặc tài liệu NASA ghi thời lượng và số bộ đồ."
  },
  {
    "id": "s120",
    "ch": "ch10",
    "current": {
      "id": "s120",
      "at": "ch10_2:Doch",
      "kind": "still",
      "src": "I153",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      },
      "stand_in": "Quest airlock (NASA 2002)"
    },
    "gpt_issue": "[major] Mốc 2013 ghi sai cho đợt NASA tạm dừng EVA khoảng bảy tháng sau sự cố Maurer năm 2022. Ảnh khoang Quest năm 2002 đã khai đứng thay, không phải tư liệu của đợt tạm dừng.",
    "gpt_fix": "Sửa mốc sự kiện thành 2022; dùng tư liệu NASA về đợt tạm dừng hoặc dựng dòng thời gian của đợt này."
  },
  {
    "id": "s331",
    "ch": "ch10",
    "current": {
      "id": "s331",
      "at": "ch10_3",
      "kind": "still",
      "src": "I129",
      "year": 2011,
      "motion": "auto"
    },
    "gpt_issue": "[major] Khung toàn cảnh ISS làm nổi bật thiết bị ngoài trạm, không cho thấy bộ đồ EMU mà lời đang giải thích.",
    "gpt_fix": "Thay bằng ảnh NASA thấy rõ bộ đồ EMU thời Space Shuttle hoặc sơ đồ cấu tạo EMU."
  },
  {
    "id": "s398",
    "ch": "ch10",
    "current": {
      "id": "s398",
      "at": "ch10_3:Der#2",
      "kind": "doc",
      "src": "D11",
      "year": 2014,
      "focus": {
        "at": "ch10_3:Der#2",
        "x": 0.5,
        "y": 0.45,
        "scale": 2.5
      }
    },
    "gpt_issue": "[minor] Khung là một trang bảng chữ nhỏ, không cho thấy ống thở dự phòng hay cách nó giúp phi hành gia lấy hơi khi nước vào mũ.",
    "gpt_fix": "Cắt sang đúng trang hoặc chi tiết ống thở trong tài liệu kỹ thuật; nếu không có, dùng sơ đồ vị trí ống trong mũ."
  },
  {
    "id": "s400",
    "ch": "ch10",
    "current": {
      "id": "s400",
      "at": "ch10_4:Auch",
      "kind": "still",
      "src": "I170",
      "year": 2019,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung sinh hoạt bên trong ISS không cho thấy mô-đun bị trì hoãn hay công việc đi cáp bên ngoài mà lời đang nhắc tới.",
    "gpt_fix": "Dùng tư liệu về Nauka trong giai đoạn chuẩn bị hoặc sơ đồ tuyến cáp dự kiến bên ngoài ISS."
  },
  {
    "id": "s296",
    "ch": "ch10",
    "current": {
      "id": "s296",
      "at": "ch10_4:Nauka-0.3",
      "kind": "still",
      "src": "I131",
      "year": 2023,
      "motion": "auto"
    },
    "gpt_issue": "[major] Lời nêu vụ phóng Nauka ngày 21/07/2021, nhưng khung nguồn năm 2023 cho thấy cụm mô-đun trên quỹ đạo, không phải lúc phóng.",
    "gpt_fix": "Đổi sang tư liệu vụ phóng ngày 21/07/2021 và sửa trường năm sự kiện thành 2021."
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
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung cho thấy hai phi hành gia trong ISS, không thấy Luca Parmitano thực hiện chuyến đi bộ sửa AMS-02 như lời kể.",
    "gpt_fix": "Dùng ảnh hoặc video đã xác minh có Parmitano thao tác bên ngoài ISS trong một trong bốn chuyến EVA sửa AMS-02 năm 2019."
  },
  {
    "id": "s131",
    "ch": "ch10",
    "current": {
      "id": "s131",
      "at": "ch10_6",
      "kind": "still",
      "src": "I89",
      "year": 2013,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.25
      }
    },
    "gpt_issue": "[major] Khung duy nhất là ảnh địa hình Trái Đất, không khớp với đoạn chuyển về sự cố EVA tháng 7/2013 của Luca Parmitano.",
    "gpt_fix": "Đổi sang tư liệu xác minh thuộc buổi EVA ngày 16/7/2013; nếu không có, dùng sơ đồ sự cố với tuyến di chuyển về cửa khoang khí."
  },
  {
    "id": "s330",
    "ch": "ch10",
    "current": {
      "id": "s330",
      "at": "ch10_6:Griff",
      "kind": "still",
      "src": "I124",
      "year": 2014,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Ảnh tổ bay tạo dáng bên các bộ đồ EVA năm 2014 không khớp với câu nối về Parmitano lần từng tay vịn về khoang khí trong sự cố tháng 7/2013.",
    "gpt_fix": "Nối tiếp tư liệu EVA ngày 16/7/2013 hoặc dùng sơ đồ chỉ đường về khoang khí."
  },
  {
    "id": "s333",
    "ch": "ch10",
    "current": {
      "id": "s333",
      "at": "ch10_6:Sein",
      "kind": "still",
      "src": "I146",
      "year": 2021,
      "motion": "auto",
      "anchor": {
        "x": 0.5,
        "y": 0.2
      }
    },
    "gpt_issue": "[major] Khung phi hành gia trong ISS năm 2021 không gắn với bản tường thuật của Parmitano sau sự cố năm 2013, dễ khiến người xem nhầm người trong ảnh là tác giả.",
    "gpt_fix": "Dùng bản tường thuật gốc có chuyển động máy nhẹ hoặc ảnh Parmitano đã xác minh từ Expedition 36 năm 2013."
  }
]

## EXCLUSIVE UNUSED NASA PD PHOTOS FOR r4_g2
- `I18` (yr=2016): ISS047-E-048133: Tim Kopra EMU Cooling Loop Maintenance 2016
- `I21` (yr=2019): ISS061-E-045472: Luca Parmitano AMS-02 Spacewalk November 2019
- `I88` (yr=2013): ISS036E019209: Earth observation taken during Expedition 36 mission
- `I92` (yr=2013): ISS036E019108: Earth observation taken during Expedition 36 mission
- `I94` (yr=2013): ISS036E022303: Earth Observation
- `I98` (yr=2013): ISS036E007461: Earth Observation
- `I100` (yr=2013): ISS036E016230: Earth Observation
- `I104` (yr=2013): ISS036E011757: Earth Observation
- `I79` (yr=2013): ISS039E005387: ISS Cupola Earth
- `I110` (yr=2011): Overall view of International Space Station exterior truss and cooling modules (NASA PD)
- `I114` (yr=2013): Expedition 37 Soyuz Landing Preparation (soyuz_landing, NASA PD)
- `I118` (yr=2013): Cassidy in Airlock (eva22, NASA PD)
- `I122` (yr=2008): Kimbrough and Boe on aft FD (kimbrough, NASA PD)
- `I124` (yr=2014): Wiseman and Gerst in the A/L (gerst_eva27, NASA PD)
- `I129` (yr=2011): Exterior view of ISS taken with a Fisheye Camera during EVA (ams02, NASA PD)
- `I131` (yr=2023): iss069e030000 (nauka, NASA PD)
- `I136` (yr=2001): MS Reilly in airlock at the end of the third EVA (quest_airlock, NASA PD)
- `I137` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I138` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I139` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I140` (yr=2020): Expedition 61 Soyuz Landing (parmitano_exp61, NASA PD)
- `I142` (yr=2015): At the Gagarin Cosmonaut Training Center in Star City, Russia, Expedition 46-47  (kopra_iss46, NASA PD)
- `I143` (yr=2015): At the Gagarin Cosmonaut Training Center in Star City, Russia, Expedition 46-47  (kopra_iss46, NASA PD)
- `I145` (yr=2022): iss066e137876 (maurer_iss66, NASA PD)
- `I146` (yr=2021): iss066e077810 (maurer_iss66, NASA PD)
- `I149` (yr=2013): EVA 25 (emu_suit, NASA PD)
- `I163` (yr=2013): Hopkins checks out his EMU (eva24_dec2013, NASA PD)
- `I167` (yr=2014): EVA 27 (gerst_eva27_2014, NASA PD)
- `I168` (yr=2014): Wiseman during EVA (gerst_eva27_2014, NASA PD)
- `I170` (yr=2019): iss061e037472 (parmitano_ams_2019, NASA PD)
- `I171` (yr=2022): iss066e174286 (maurer_2022, NASA PD)
- `I172` (yr=2022): iss066e174193 (maurer_2022, NASA PD)
- `I187` (yr=2014): Gerst during EVA 27 (gerst_blue_dot, NASA PD)
- `I188` (yr=2014): Gerst during EVA 27 (gerst_blue_dot, NASA PD)
- `I189` (yr=2014): Gerst during EVA (gerst_blue_dot, NASA PD)
- `I190` (yr=2014): Wiseman during EVA (gerst_blue_dot, NASA PD)

## EXCLUSIVE UNUSED NASA MIB 2014 DOCS FOR r4_g2

