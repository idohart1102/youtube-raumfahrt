"""Mở tập mới sau khi Sếp chọn đề (và kênh đích, tức bộ áo): cấp mã E###, chép khung file, ghi dòng "đang làm" vào docs/kho.md.

  .venv/bin/python core/scripts/new_episode.py --slug apollo13-filter --topic "Apollo 13: der eckige Filter" --skin raumzeugen [--angle "..."]
In ra thư mục tập. Mã tập lấy số lớn nhất trong episodes/ và docs/kho.md cộng 1.
"""
import argparse
import re
import shutil
import sys

import rz


def next_code() -> str:
    nums = [int(m.group(1)) for p in rz.EPISODES.glob('E*') if (m := re.match(r'E(\d{3})', p.name))]
    kho = (rz.ROOT / 'docs' / 'kho.md').read_text(encoding='utf-8')
    nums += [int(n) for n in re.findall(r'^\|\s*E(\d{3})\s*\|', kho, re.M)]
    return f'E{(max(nums) if nums else 0) + 1:03d}'


def kho_add(code: str, topic: str, angle: str, skin: str, length_group: str = '') -> None:
    p = rz.ROOT / 'docs' / 'kho.md'
    txt = p.read_text(encoding='utf-8')
    row = f'| {code} | {topic} | {angle} | {skin} | {length_group} |  |  | đang làm |  |  |'  # sổ lỗi 30: ghi nhóm độ dài
    lines = txt.splitlines()
    idx = max(i for i, l in enumerate(lines) if l.startswith('|'))
    lines.insert(idx + 1, row)
    p.write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--slug', required=True, help='chữ thường, gạch nối, không dấu')
    ap.add_argument('--topic', required=True)
    ap.add_argument('--angle', default='')
    ap.add_argument('--length-group', default='', choices=['', '15-20', '22-26', '27-30'], help='nhóm độ dài từ phiếu đề xuất (hiến pháp Điều 7)')
    ap.add_argument('--title-approved', default='', help='tiêu đề tiếng Đức Sếp đã duyệt cùng đề ở phiếu lô (bộ máy bản 5)')
    ap.add_argument('--title-by', default='', help='ai duyệt, ngày, nguồn phiếu (vd "Sếp, 2026-12-08, research/phieu-de-2026-12-08.md")')
    ap.add_argument('--skin', default='raumzeugen', help='bộ áo = kênh đích (docs/bo-ao.md); Sếp chỉ định khi chọn đề')
    ap.add_argument('--allow-dirty-core', action='store_true', help='chỉ cho tập giả E9xx khi thử core/')
    a = ap.parse_args()
    if not re.fullmatch(r'[a-z0-9-]+', a.slug):
        sys.exit('slug chỉ gồm a-z, 0-9, gạch nối')
    import subprocess  # noqa: PLC0415  luồng v3 (luật cứng 16): không mở tập khi core/ có thay đổi chưa commit
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', 'core'], cwd=rz.ROOT, capture_output=True, text=True).stdout.strip()
    dirty = [l for l in dirty.splitlines() if not any(x in l for x in rz.DATA_SHARED)]
    if dirty and not a.allow_dirty_core:
        sys.exit('core/ có thay đổi chưa commit (luật cứng 16: một tập chạy trên một bản core/ đã commit):\n' + '\n'.join(dirty[:10]))
    code = next_code()
    ep = rz.EPISODES / f'{code}_{a.slug}'
    shutil.copytree(rz.CORE / 'templates' / 'episode', ep)
    for d in ('voice', 'media/raw', 'media/img', 'media/ref', 'media/oton', 'qa', 'render', 'goi-dang/thumb'):
        (ep / d).mkdir(parents=True, exist_ok=True)
    for f in ep.rglob('*'):
        if f.is_file() and f.suffix in ('.md', '.yaml', '.json'):
            t = f.read_text(encoding='utf-8')
            t = t.replace('{CODE}', code).replace('{SLUG}', a.slug).replace('{TOPIC}', a.topic).replace('{DATE}', rz.now()[:10])
            f.write_text(t, encoding='utf-8')
    rz.set_status(ep, angle=a.angle, skin=a.skin, length_group=a.length_group, step='2-tu-lieu', core_ver=rz.core_ver(),
                  **({'title_approved': a.title_approved, 'title_approved_by': a.title_by} if a.title_approved else {}))
    kho_add(code, a.topic, a.angle, a.skin, a.length_group)
    rz.log(ep, f'mở tập {code} ({a.topic}); Sếp chọn đề')
    print(ep)


if __name__ == '__main__':
    main()
