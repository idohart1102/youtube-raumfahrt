"""Chuẩn bị nguyên liệu cho bản test Apollo 13 (dưới 60 giây).

Chạy: python3 -I prep.py <thư mục cache apollo13-test>
- Cắt clip tư liệu (bỏ viền đen, 1920x1080, 30 fps, không tiếng) vào <cache>/public/clips/
- Cắt và lọc tiếng gốc NASA, chuyển giọng sang wav, tự tổng hợp SFX bằng ffmpeg (không vướng giấy phép)
- Tính timeline theo mốc từng từ (voice/words.json) và ghi src/timeline.json
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = Path(sys.argv[1]).resolve()
RAW, PUB = CACHE / "raw", CACHE / "public"
for d in ("clips", "audio", "img"):
    (PUB / d).mkdir(parents=True, exist_ok=True)

SRC = {
    "lm": RAW / "jsc-tv-LM-Tour.mp4",
    "ag": RAW / "jsc-onboard-AGGKAAFF.mp4",
    "sp": RAW / "nasa-KSC-19700417-MH-NAS01-0001-Apollo_13_Splashdown_and_Recovery_B_1373.mp4",
}
HL = RAW / "jsc-Apollo13Highlights.mp3"


def ff(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)], check=True)


def crop_of(src: Path, at: float) -> str:
    """Dò viền đen quanh mốc 'at' để cắt bỏ (phim 4:3 nằm trong khung 16:9)."""
    out = subprocess.run(["ffmpeg", "-nostdin", "-ss", str(at), "-t", "3", "-i", str(src), "-vf", "cropdetect=24:2:0",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    crops = [l.split("crop=")[-1].strip() for l in out.splitlines() if "crop=" in l]
    return crops[-1] if crops else "iw:ih:0:0"


# (id, nguồn, mốc vào giây, độ dài giây, mô tả)
CLIPS = [
    ("c01", "lm", 1180.0, 6.2, "Cửa sổ module Mặt Trăng, Trái Đất lưỡi liềm"),
    ("c03", "lm", 1306.0, 3.8, "Tổ bay trong module Mặt Trăng"),
    ("c04", "lm", 1327.0, 3.4, "Tổ bay chen chúc, cận cảnh"),
    ("c05", "ag", 1556.0, 4.8, "Khoang tối của chặng về"),
    ("c06", "sp", 314.0, 3.7, "Phòng điều khiển Houston, 17/4/1970"),
    ("c08", "ag", 643.6, 2.6, "Tổ bay cầm vật liệu trắng trong khoang tối"),
    ("c09", "ag", 841.0, 2.3, "Tổ bay đọc checklist"),
    ("c11", "sp", 649.2, 6.8, "Ba dù chính trên Thái Bình Dương (đoạn sạch, tránh nhiễu băng ở 647-648 giây)"),
    ("c13", "sp", 658.2, 3.6, "Ba dù chính, đoạn sạch thứ hai"),
    ("c12", "sp", 362.0, 3.5, "Phòng điều khiển Houston"),
    ("a01", "ag", 1565.0, 4.8, "Khoang tối (chỉ bản A)"),
    ("a02", "ag", 1622.0, 4.6, "Khoang tối (chỉ bản A)"),
]


# mốc sáng để dò viền đen một lần cho mỗi nguồn (cảnh tối làm cropdetect sai)
BRIGHT = {"lm": 1310.0, "ag": 840.0, "sp": 650.0}


def cut_clips():
    crops = {k: crop_of(v, BRIGHT[k]) for k, v in SRC.items()}
    print("crop", crops)
    for cid, src, t, d, _ in CLIPS:
        crop = crops[src]
        ff("-ss", t, "-t", d, "-i", SRC[src], "-an", "-vf",
           f"crop={crop},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", PUB / "clips" / f"{cid}.mp4")
    json.dump([dict(zip(("id", "src", "in", "dur", "desc"), (c[0], SRC[c[1]].name, *c[2:]))) for c in CLIPS],
              open(HERE / "edl.json", "w"), ensure_ascii=False, indent=1)


def audio():
    A = PUB / "audio"
    clean = "highpass=f=250,lowpass=f=3800,loudnorm=I=-16:TP=-2"
    ff("-ss", 743.8, "-t", 1.9, "-i", HL, "-af", clean + ",afade=t=in:d=0.05,afade=t=out:st=1.8:d=0.1", "-ar", 48000, A / "oton1.wav")
    ff("-ss", 1971.3, "-t", 5.7, "-i", HL, "-af", clean + ",afade=t=in:d=0.05,afade=t=out:st=5.2:d=0.5", "-ar", 48000, A / "oton2.wav")
    # tiếng nhiễu radio thật, lấy từ khoảng lặng giữa hai câu trong băng NASA
    ff("-ss", 735.0, "-t", 2.6, "-i", HL, "-af", "highpass=f=250,lowpass=f=3800,afade=t=in:d=0.3,afade=t=out:st=2.1:d=0.5", "-ar", 48000, A / "static.wav")
    for s in ("seg1", "seg2", "seg3", "seg4"):
        ff("-i", CACHE / "voice" / f"{s}.mp3", "-ar", 48000, A / f"{s}.wav")
    # SFX tự tổng hợp
    ff("-f", "lavfi", "-i", "sine=f=48:d=1.6", "-f", "lavfi", "-i", "anoisesrc=c=brown:d=1.6:a=0.6",
       "-filter_complex", "[0][1]amix=inputs=2:weights=1 0.5,lowpass=f=140,afade=t=out:st=0.05:d=1.5,volume=2.2",
       "-ar", 48000, A / "subhit.wav")
    ff("-f", "lavfi", "-i", "anoisesrc=c=pink:d=0.9:a=0.5",
       "-af", "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.45,afade=t=out:st=0.45:d=0.45,volume=0.8", "-ar", 48000, A / "whoosh.wav")
    ff("-f", "lavfi", "-i", "sine=f=95:d=0.35", "-f", "lavfi", "-i", "anoisesrc=c=brown:d=0.35:a=0.7",
       "-filter_complex", "[0][1]amix=inputs=2,lowpass=f=600,afade=t=out:st=0.02:d=0.33,volume=2.5", "-ar", 48000, A / "clunk.wav")
    # Quindar: 2525 Hz mở kênh, 2475 Hz đóng kênh, mỗi tiếng 250 ms (âm báo liên lạc thời Apollo)
    ff("-f", "lavfi", "-i", "sine=f=2525:d=0.25", "-af", "volume=0.25,afade=t=in:d=0.005,afade=t=out:st=0.24:d=0.01", "-ar", 48000, A / "quindar_in.wav")
    ff("-f", "lavfi", "-i", "sine=f=2475:d=0.25", "-af", "volume=0.25,afade=t=in:d=0.005,afade=t=out:st=0.24:d=0.01", "-ar", 48000, A / "quindar_out.wav")
    ff("-f", "lavfi", "-i", "anoisesrc=c=brown:d=14:a=0.5", "-f", "lavfi", "-i", "sine=f=118:d=14",
       "-filter_complex", "[0][1]amix=inputs=2:weights=1 0.15,lowpass=f=320,afade=t=in:d=2,afade=t=out:st=11:d=3,volume=0.9",
       "-ar", 48000, A / "cabin.wav")


def images():
    for name in ("as13-59-8500", "as13-62-8929", "S70-35013"):
        ff("-i", CACHE / "img" / f"{name}.jpg", PUB / "img" / f"{name}.jpg")
    for name in ("ki-canister-square", "ki-socket-round-clean"):
        ff("-i", CACHE / "img" / f"{name}.png", PUB / "img" / f"{name}.png")


def dur(p: Path) -> float:
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def timeline():
    W = json.load(open(CACHE / "voice" / "words.json"))
    A = PUB / "audio"
    L = {s: dur(A / f"{s}.wav") for s in ("seg1", "seg2", "seg3", "seg4")}

    def at(seg, word, start=True):
        w = next(x for x in W[seg] if x["w"].lower().startswith(word.lower()))
        return w["s"] if start else w["e"]

    OT1 = 0.6
    S1 = 3.0
    S2 = round(S1 + L["seg1"] + 0.6, 2)
    S3 = round(S2 + L["seg2"] + 0.8, 2)
    S4 = round(S3 + L["seg3"] + 1.0, 2)
    OT2 = round(S4 + L["seg4"] + 0.15, 2)
    END = round(OT2 + 5.7 + 1.1, 2)
    t = lambda x: round(x, 2)
    shots = [
        ("clip", "c01", 0, t(S1 + at("seg1", "explodiert")), None),
        ("still", "as13-59-8500", t(S1 + at("seg1", "explodiert")), t(S1 + at("seg1", "Die")), "Foto: 17. April 1970"),
        ("clip", "c03", t(S1 + at("seg1", "Die")), t(S1 + at("seg1", "Gebaut")), None),
        ("clip", "c04", t(S1 + at("seg1", "Gebaut")), t(S1 + at("seg1", "Mit")), None),
        ("clip", "c05", t(S1 + at("seg1", "Mit")), S2, None),
        ("sabaan", "sabaan", S2, S3, None),
        ("clip", "c06", S3, t(S3 + at("seg3", "Klebeband")), None),
        ("still", "S70-35013", t(S3 + at("seg3", "Klebeband")), t(S3 + at("seg3", "Die")), "Prototyp in Houston, 15. April 1970"),
        ("clip", "c08", t(S3 + at("seg3", "Die")), t(S3 + at("seg3", "Funkspruch")), None),
        ("clip", "c09", t(S3 + at("seg3", "Funkspruch")), t(S3 + at("seg3", "Der")), None),
        ("still", "as13-62-8929", t(S3 + at("seg3", "Der")), S4, "Der Filter an Bord, April 1970"),
        ("clip", "c11", S4, t(S4 + 6.6), None),
        ("clip", "c13", t(S4 + 6.6), t(OT2 + 3.8), None),
        ("clip", "c12", t(OT2 + 3.8), END, None),
    ]
    # bản A: không sa bàn, đoạn đó thay bằng 2 clip khoang tối
    mid = t((S2 + S3) / 2)
    shotsA = [s for s in shots if s[0] != "sabaan"]
    i = next(k for k, s in enumerate(shots) if s[0] == "sabaan")
    shotsA[i:i] = [("clip", "a01", S2, mid, None), ("clip", "a02", mid, S3, None)]
    # bản B2 (Sếp chốt 2026-12-04): như B nhưng không dùng ảnh AI; giải thích bằng sơ đồ gốc của NASA
    shotsB2 = []
    for s in shots:
        if s[0] == "sabaan":
            shotsB2 += [("doc", "nasa-ecs-co2-filter", S2, t(S2 + at("seg2", "Öffnungen") - 0.4), "Grafik: NASA, Schulungsunterlage Apollo-Lebenserhaltung"),
                        ("clip", "a02", t(S2 + at("seg2", "Öffnungen") - 0.4), S3, None)]
        elif s[1] == "S70-35013":
            shotsB2.append(("doc", "nasa-s-70-5826", s[2], s[3], "Grafik: NASA, April 1970"))
        else:
            shotsB2.append(s)
    sab = {  # mốc trong sa bàn, tính từ đầu đoạn seg2
        "canister": at("seg2", "Ersatzfilter"), "square": at("seg2", "eckig"), "socket": at("seg2", "Öffnungen"),
        "push": at("seg2", "rund"), "bump": at("seg2", "rund", False) + 0.15,
    }
    tl = {
        "fps": 30, "end": END,
        "voice": [{"src": f"audio/{s}.wav", "at": a, "dur": t(L[s])} for s, a in (("seg1", S1), ("seg2", S2), ("seg3", S3), ("seg4", S4))],
        "oton": [
            {"src": "audio/oton1.wav", "at": OT1, "dur": 1.9, "sub": "„Houston, wir hatten hier ein Problem.“", "who": "Jack Swigert · 13. April 1970"},
            {"src": "audio/oton2.wav", "at": OT2, "dur": 5.7, "sub": "„Odyssey, Houston. Wir sehen euch an den Hauptschirmen. Sieht richtig gut aus.“", "who": "Joe Kerwin, Houston · 17. April 1970", "subDur": 3.9},
        ],
        "sfx": [
            {"src": "audio/static.wav", "at": 0.0, "vol": 0.5},
            {"src": "audio/subhit.wav", "at": t(S1 + at("seg1", "explodiert") - 0.05), "vol": 0.9},
            {"src": "audio/cabin.wav", "at": t(S1 + at("seg1", "Mit") - 0.5), "vol": 0.35},
            {"src": "audio/whoosh.wav", "at": t(S2 - 0.35), "vol": 0.28},
            {"src": "audio/clunk.wav", "at": t(S2 + sab["bump"]), "vol": 0.57},
            {"src": "audio/quindar_in.wav", "at": t(OT2 - 0.35), "vol": 1.0},
            {"src": "audio/quindar_out.wav", "at": t(OT2 + 3.75), "vol": 1.0},
        ],
        "sabaan": {k: round(v, 2) for k, v in sab.items()},
        "music": {"start": t(S1 - 0.2), "cut": t(S4 - 1.0), "resume": t(S4 - 0.1), "stop": t(OT2)},
        "speech": [[S1, t(S1 + L["seg1"])], [S2, t(S2 + L["seg2"])], [S3, t(S3 + L["seg3"])], [S4, t(S4 + L["seg4"])],
                   [OT1, OT1 + 1.9], [OT2, OT2 + 5.7]],
        "shots": {"B": [dict(zip(("kind", "id", "from", "to", "label"), s)) for s in shots],
                  "A": [dict(zip(("kind", "id", "from", "to", "label"), s)) for s in shotsA],
                  "B2": [dict(zip(("kind", "id", "from", "to", "label"), s)) for s in shotsB2]},
        # sơ đồ ECS: đẩy máy vào hình hộp vuông (góc trên phải) đúng lúc đọc "eckig"
        "docFocus": {"nasa-ecs-co2-filter": {"at": round(at("seg2", "eckig") - 0.3, 2), "x": 0.79, "y": 0.27, "scale": 2.6}},
        "labels": {"voice": [S1, t(S1 + 4.0)]},
    }
    json.dump(tl, open(HERE / "src" / "timeline.json", "w"), ensure_ascii=False, indent=1)
    print("END", END, "S1-S4", S1, S2, S3, S4, "OT2", OT2)


if __name__ == "__main__":
    steps = sys.argv[2:] or ["clips", "audio", "images", "timeline"]
    if "clips" in steps: cut_clips()
    if "audio" in steps: audio()
    if "images" in steps: images()
    if "timeline" in steps: timeline()
