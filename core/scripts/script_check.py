"""Kiểm kịch bản tiếng Đức trước TTS (sổ tay A.1, A.9, A.11; hiến pháp Điều 3 mục 8, 9).

  .venv/bin/python core/scripts/script_check.py E001
Ghi qa/script_check.md và một dòng cổng 'script-machine' vào qa/gates.jsonl.
LỖI chặn (phải sửa trước khi gửi Neon High): khuôn câu đối thủ, câu sáo cấm, xưng "Sie", đơn vị Mỹ, thiếu câu nói rõ
câu báo AI (E001: thiếu câu nói rõ giọng tổng hợp/ảnh AI trong 90 giây đầu; từ E002: CÓ câu báo AI trong lời), xin đăng ký trong 2 phút đầu, mở bằng lời chào, [O-TON] chưa khai, độ dài lệch nhóm.
Số đo (độ dài câu, câu hỏi, từ rẽ) chỉ để soát, không chấm điểm.
"""
import argparse
import re

import rz
import sigs

RIVAL = [  # A.1 mục 7 + title-thumbnail-rules 2.1 mục 9
    r'damit h[äa]tte die geschichte enden k[öo]nnen',
    r'und damit sind wir wieder bei der szene vom anfang',
    r'\bund ganz ehrlich\b',
    r'\bist nicht hier,? weil\b.*\bist hier,? weil\b',
    r'ein name,? den in deutschland kaum jemand kennt',
    r'die eigentliche frage war also nicht mehr\b.*\bsondern\b',
    r'ergab keinen sinn', r'hier ist der haken', r'hier ist der grund', r'die gespenstischen letzten bilder',
    r'gebaut f[üu]r \d+ jahre', r'geplant f[üu]r \d+ jahre', r'echte aufnahmen',
]
CLICHE = [  # A.1 mục 8
    r'doch dann geschah etwas unglaubliches', r'was dann passierte,? ist unfassbar',
    r'die antwort wird euch schockieren', r'bleibt bis zum ende dran',
]
US_UNITS = r'\b(Meilen?|Fu[ßs]|Zoll|Fahrenheit|Pfund)\b'
SIE = r'(?<![.!?„"]\s)(?<!^)\b(Sie|Ihnen|Ihr(e[mnrs]?)?)\b'
SUBSCRIBE = r'\b(abonnier|Abo\b|Glocke|liked?\b|Daumen hoch|Kanal abonnieren)'
GREETING = r'^(hallo|willkommen|herzlich willkommen|hi\b|servus|grüß)'
DISCLOSE_VOICE = r'(synthetisch|künstlich erzeugt|KI-Stimme|computergeneriert|von einer KI gesprochen)'
DISCLOSE_AI = r'(KI-Bild|KI-Illustration|mit KI erzeugt|KI-generiert|künstliche Intelligenz|KI erstellt)'
TURN = r'\b(doch|aber|allerdings|jedoch|sondern)\b'
GROUPS = {'15-20': (15, 20), '22-26': (22, 26), '27-30': (27, 30)}  # hiến pháp Điều 7


def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?…])\s+(?=[A-ZÄÖÜ„"0-9])', text) if s.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    src = (ep / 'script.de.md').read_text(encoding='utf-8')
    sc = rz.parse_script(src)
    oton = rz.load_yaml(ep / 'oton.yaml')
    wpm = rz.CFG['voice']['words_per_min']
    errs, warns, rows = [], [], []

    # thời gian ước theo số chữ (trước khi có giọng)
    t, first90, first120 = 0.0, [], []
    allsent, chap_words = [], {}
    for ch in sc['chapters']:
        for it in ch['items']:
            if it['type'] == 'seg':
                for line in it['lines']:
                    s = rz.spoken(line)
                    n = len(s.split())
                    if t < 90:
                        first90.append(s)
                    if t < 120:
                        first120.append(s)
                    t += n / wpm * 60
                    allsent += sentences(s)
                    chap_words[ch['id']] = chap_words.get(ch['id'], 0) + n
            elif it['type'] == 'oton':
                if it['id'] not in oton:
                    errs.append(f"[O-TON {it['id']}] chưa khai trong oton.yaml")
                else:
                    t += float(oton[it['id']].get('dur', 0))
            else:
                t += it['sec']
    minutes = t / 60
    full = ' '.join(allsent)
    low = full.lower()

    for pat in RIVAL:
        for m in re.finditer(pat, low):
            errs.append(f'khuôn câu đối thủ (A.1 mục 7): "{full[m.start():m.end()]}"')
    for pat in CLICHE:
        for m in re.finditer(pat, low):
            errs.append(f'câu sáo cấm (A.1 mục 8): "{full[m.start():m.end()]}"')
    for s in allsent:
        if re.search(US_UNITS, s):
            errs.append(f'đơn vị Mỹ, đổi sang hệ mét: "{s[:90]}"')
        if re.search(SIE, s) and not re.search(r'„[^“]*\b(Sie|Ihnen)\b[^“]*“', s):
            warns.append(f'nghi xưng "Sie" (A.1 mục 2), xem lại nếu không phải đại từ "họ/cô ấy": "{s[:90]}"')
    head = ' '.join(first90)
    if rz.ai_label_legacy(ep):  # E001: luật cũ, phải nói rõ trong 90 giây đầu
        if not re.search(DISCLOSE_VOICE, head, re.I):
            errs.append('thiếu câu nói rõ giọng tổng hợp trong khoảng 90 giây đầu (hiến pháp Điều 3 mục 9, luật E001)')
        if not re.search(DISCLOSE_AI, head, re.I) and rz.load_yaml(ep / 'images.yaml'):
            errs.append('tập có ảnh AI nhưng 90 giây đầu chưa nói rõ có dùng ảnh AI (luật E001)')
    else:  # từ E002: không câu nào báo AI trong lời đọc (hiến pháp 4.8 Điều 3 mục 9)
        for s in allsent:
            if re.search(DISCLOSE_VOICE, s, re.I) or re.search(DISCLOSE_AI, s, re.I):
                errs.append(f'lời đọc có câu báo AI, từ E002 chỉ ghi ở mô tả (hiến pháp 4.8 Điều 3 mục 9): "{s[:90]}"')
    if re.search(SUBSCRIBE, ' '.join(first120), re.I):
        errs.append('xin đăng ký/like trong 2 phút đầu (A.1 mục 1)')
    if allsent and re.search(GREETING, allsent[0], re.I):
        errs.append(f'câu đầu là lời chào (A.1 mục 6): "{allsent[0][:60]}"')
    ihr = len(re.findall(r'\b(ihr|euch|euer|eure[mnrs]?)\b', low))
    if ihr > 6:
        warns.append(f'gọi "ihr/euch" {ihr} lần; sổ tay khuyên 1-3 lần mỗi tập ')

    st = rz.status(ep)
    grp = st.get('length_group') or ''
    if grp in GROUPS:
        lo, hi = GROUPS[grp]
        if not (lo - 0.5 <= minutes <= hi + 0.5):
            errs.append(f'độ dài ước {minutes:.1f} phút lệch nhóm {grp} (đo theo {wpm} chữ/phút)')
    elif minutes < 15 or minutes > 30:
        errs.append(f'độ dài ước {minutes:.1f} phút ngoài khung 15-30 phút (hiến pháp Điều 7)')
    if len([c for c in sc['chapters'] if c['num'] > 0]) < 3:
        errs.append('ít hơn 3 chương [KAPITEL: …] (YouTube cần từ 3 chương)')

    lens = [len(s.split()) for s in allsent] or [0]
    q = full.count('?')
    turns = len(re.findall(TURN, low)) + src.count('[RẼ]')
    rows += [
        f'| Độ dài ước | {minutes:.1f} phút ({sum(lens)} chữ, {wpm} chữ/phút) |',
        f'| Số câu | {len(lens)}; trung bình {sum(lens) / len(lens):.1f} chữ; ≤5 chữ {sum(1 for x in lens if x <= 5) / len(lens):.0%}; ≥20 chữ {sum(1 for x in lens if x >= 20)} |',
        f'| Câu hỏi | {q} ({q / max(minutes, 1):.1f}/phút) |',
        f'| Từ rẽ + [RẼ] | {turns} ({turns / max(minutes, 1):.1f}/phút) |',
        f'| Gọi ihr/euch | {ihr} |',
        '| Chương | ' + ', '.join(f'{c["id"]} {c["title"] or "(mở đầu)"}: {chap_words.get(c["id"], 0)} chữ' for c in sc['chapters']) + ' |',
    ]
    out = ep / 'qa' / 'script_check.md'
    out.write_text('# Kiểm kịch bản bằng máy (A.9)\n\n'
                   f'Kết luận: **{"ĐẠT" if not errs else "KHÔNG ĐẠT"}** ({len(errs)} lỗi chặn, {len(warns)} cảnh báo)\n\n'
                   '## Lỗi chặn\n' + ''.join(f'- {e}\n' for e in errs) +
                   '\n## Cảnh báo\n' + ''.join(f'- {w}\n' for w in warns) +
                   '\n## Số đo (để soát)\n| Mục | Giá trị |\n|---|---|\n' + '\n'.join(rows) + '\n'
                   '\nMáy không kiểm: lặp chương, lời hứa trả trước 75%, tôn trọng người chết, phê phán khi dính Quốc xã, '
                   'điều mới so với video cùng đề. Neon High chấm các mục này ở cổng kịch bản.\n', encoding='utf-8')
    rz.gate_log(ep, 'script-machine', 'ĐẠT' if not errs else 'KHÔNG ĐẠT', 'script_check.py', out, note=f'{len(errs)} lỗi',
                in_sha=sigs.current(ep, 'script-machine'))
    rz.set_status(ep, est_minutes=round(minutes, 1))
    print(out.read_text(encoding='utf-8'))
    raise SystemExit(0 if not errs else 1)


if __name__ == '__main__':
    main()
