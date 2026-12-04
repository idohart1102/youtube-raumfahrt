"""Kiểm metadata trước khi vào kho (sổ tay C.1, C.3; title-thumbnail-rules 2.1).

  .venv/bin/python core/scripts/meta_check.py E001
Đọc goi-dang/metadata.md (mục "## Titel" bảng, "## Beschreibung" khối ```, "## Tags" khối ```) và goi-dang/chapters.txt
(mốc thật từ timeline.py). Ghi qa/meta_check.md + dòng cổng 'meta'.
"""
import argparse
import re

import rz
import sigs

# đồng bộ với .agents/skills/dong-goi/scripts/check_title.py (FORBIDDEN, ALLOWED_CAPS)
BANNED = [r'NASA bestätigt', r'SENSATION', r'EILMELDUNG', r'\bIRRE\b', r'schockiert(e)?', r'\bENDLICH\b', r'\bverrät\b',
          r'Die Antwort schockierte', r'\bLeichen\b', r'\bHorror\b', r'echte Aufnahmen', r'ergab keinen Sinn',
          r'Hier ist der Haken', r'Hier ist der Grund', r'Die gespenstischen letzten Bilder', r'Gebaut für', r'Geplant für',
          r'die dunkle Seite', r'die NASA schickte .+ ins All']
RIVALS = ['Sternenakte', 'Tiefe & Ferne', 'Tiefe und Ferne', 'Akte Ernstfall', 'Weltraumwissen']
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]')
ABBR = {'NASA', 'ISS', 'ESA', 'DLR', 'DDR', 'N1', 'USA', 'UdSSR', 'JPL', 'KSC', 'SS', 'V2', 'II', 'III', 'IV', 'V', 'VI',
        'KGB', 'CO2', 'STS', 'SCE', 'AUX', 'MIR', 'LRO', 'MMX'}


def block(text, head):
    m = re.search(rf'^## {head}\s*\n```[^\n]*\n(.*?)\n```', text, re.S | re.M)
    return m.group(1) if m else ''


def secs(ts):
    p = [int(x) for x in ts.split(':')]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    a = ap.parse_args()
    ep = rz.episode_dir(a.episode)
    rz.guard(ep)
    md = (ep / 'goi-dang' / 'metadata.md').read_text(encoding='utf-8')
    E, W = [], []
    m = re.search(r'^\|\s*1\s*\|\s*([^|]+?)\s*\|', md, re.M)
    title = m.group(1).strip() if m else ''
    desc = block(md, 'Beschreibung')
    tags_raw = block(md, 'Tags')
    if not title:
        E.append('thiếu tiêu đề chính (dòng | 1 | trong bảng Titel)')
    if not desc:
        E.append('thiếu khối mô tả (## Beschreibung + ```)')

    # tiêu đề
    n = len(title)
    long_ok = title.endswith('– Originalaufnahmen') and n <= 75
    if title and not (45 <= n <= 70 or long_ok):
        E.append(f'tiêu đề dài {n} ký tự (45-70; tới 75 nếu có hậu tố „– Originalaufnahmen“)')
    for w in re.findall(r'\b[A-ZÄÖÜ]{3,}\b', title):
        if w not in ABBR:
            E.append(f'tiêu đề in hoa cả từ "{w}" (2.1 mục 5)')
    if EMOJI.search(title):
        E.append('tiêu đề có emoji')
    for pat in BANNED + [r'\bjetzt\b', r'\bneu\b']:
        if re.search(pat, title, re.I):
            E.append(f'tiêu đề có từ cấm "{pat}" (2.1 mục 4)')
    if '"' in title:
        W.append('tiêu đề dùng ngoặc kép "…", luật dùng „…“')

    # mô tả
    head150 = desc[:150]
    if title and desc[:30].strip().lower() == title[:30].strip().lower():
        E.append('30 ký tự đầu mô tả trùng tiêu đề')
    if '?' not in head150 and not re.search(r'\b(wie|warum|was|wer|wieso)\b', head150, re.I):
        W.append('150 ký tự đầu chưa thấy câu hỏi lớn của tập')
    if EMOJI.search(desc):
        E.append('mô tả có emoji')
    if re.match(r'\s*(hallo|willkommen|hi\b)', desc, re.I):
        E.append('mô tả mở bằng lời chào')
    for sec in ('Kapitel', 'Quellen', 'Bild- und Tonmaterial', 'Transparenz'):
        if not re.search(rf'^{re.escape(sec)}\s*$', desc, re.M):
            E.append(f'thiếu mục "{sec}"')
    if '[KANAL]' not in desc:
        E.append('thiếu chỗ [KANAL] (bản trong kho trung lập về kênh)')
    if not re.search(r'synthetisch', desc):
        E.append('Transparenz chưa nói rõ giọng tổng hợp')
    imgs = rz.load_yaml(ep / 'images.yaml')
    if imgs and not re.search(r'\bKI\b', desc):
        E.append('tập có ảnh AI mà mô tả chưa nói rõ (Transparenz)')
    for pat in BANNED:
        if re.search(pat, desc, re.I):
            E.append(f'mô tả có từ cấm "{pat}"')
    for r in RIVALS:
        if r.lower() in (desc + tags_raw).lower():
            E.append(f'có tên kênh khác "{r}"')
    for nm in ('Raumzeugen',):
        if nm.lower() in (desc + tags_raw).lower():
            E.append(f'bản trong kho có tên kênh "{nm}" (gắn lúc đăng qua [KANAL])')
    if len(desc) > 5000:
        E.append(f'mô tả {len(desc)} ký tự > 5.000')

    # hashtag
    tr = desc.find('Transparenz')
    tags_h = re.findall(r'(?<!\w)#\w+', desc)
    if not 2 <= len(tags_h) <= 5:
        E.append(f'{len(tags_h)} hashtag (cần 2-5)')
    if tr >= 0 and any(desc.find(h) < tr for h in tags_h):
        E.append('hashtag nằm trước mục Transparenz')

    # chương: khớp mốc thật
    ch_desc = re.findall(r'^(\d+:\d{2}(?::\d{2})?)\s+(.+)$', desc, re.M)
    real = [ln.split(' ', 1) for ln in (ep / 'goi-dang' / 'chapters.txt').read_text(encoding='utf-8').splitlines() if ln.strip()] \
        if (ep / 'goi-dang' / 'chapters.txt').exists() else []
    if len(ch_desc) < 3:
        E.append(f'{len(ch_desc)} chương trong mô tả (cần từ 3)')
    if ch_desc and ch_desc[0][0] != '0:00':
        E.append('chương đầu phải là 0:00')
    t = [secs(x[0]) for x in ch_desc]
    for x, y in zip(t, t[1:]):
        if y - x < 10:
            E.append(f'chương ngắn hơn 10 giây ở {y}s')
    if any(c[1].strip().lower() == 'intro' for c in ch_desc):
        E.append('tên chương "Intro" (C.1 mục 4)')
    if real and [x[0] for x in ch_desc] != [x[0] for x in real]:
        E.append('mốc chương trong mô tả không khớp goi-dang/chapters.txt (mốc thật của bản dựng): chép lại từ file đó')

    # tag
    tags = [x.strip() for x in re.split(r'[,\n]', tags_raw) if x.strip()]
    tot = len(', '.join(tags))
    if not 12 <= len(tags) <= 20:
        E.append(f'{len(tags)} tag (cần 12-20)')
    if tot >= 500:
        E.append(f'tag tổng {tot} ký tự (YouTube giới hạn 500)')
    elif not 200 <= tot <= 350:
        W.append(f'tag tổng {tot} ký tự (khuyên 200-350)')

    out = ep / 'qa' / 'meta_check.md'
    out.write_text('# Kiểm metadata bằng máy (C.3)\n\n'
                   f'Tiêu đề ({n} ký tự): {title}\n\nKết luận: **{"ĐẠT" if not E else "KHÔNG ĐẠT"}** ({len(E)} lỗi, {len(W)} cảnh báo)\n\n'
                   '## Lỗi\n' + ''.join(f'- {x}\n' for x in E) + '\n## Cảnh báo\n' + ''.join(f'- {x}\n' for x in W) +
                   f'\n## Số đo\n- Mô tả {len(desc)} ký tự; {len(tags_h)} hashtag; {len(tags)} tag ({tot} ký tự); {len(ch_desc)} chương\n',
                   encoding='utf-8')
    rz.gate_log(ep, 'meta', 'ĐẠT' if not E else 'KHÔNG ĐẠT', 'meta_check.py', out, note=f'{len(E)} lỗi',
                in_sha=sigs.current(ep, 'meta'))
    print(out.read_text(encoding='utf-8'))
    raise SystemExit(0 if not E else 1)


if __name__ == '__main__':
    main()
