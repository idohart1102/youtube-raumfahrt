"""Số dòng sổ lỗi (docs/error-log.md) dùng chung giữa các nhánh: lấy số mới và bắt trùng số.

Mỗi tập chạy trên nhánh riêng (luật cứng 16), nên hai nhánh có thể cùng ghi dòng 88 cho hai lỗi khác nhau (E005: nhánh
ep/E005-apollo11-landung 32cccf1 ghi 88 "cache sau giao kho" trong khi main d150fc4 đã có 88 "bản nguồn Eyles").

  .venv/bin/python core/scripts/errlog.py next      # số còn trống, tính trên main + mọi nhánh ep/* + mọi worktree
  .venv/bin/python core/scripts/errlog.py check     # thoát 1 khi một số được dùng cho hai lỗi khác nhau ở hai nơi

Hai dòng cùng số là "cùng lỗi" khi trùng cột 3 (Tập/nguồn), vì cột trạng thái và cách sửa được cập nhật sau. Lỗi trùng số
đã được đánh số lại (cột 3 có ở một số khác chỉ mang riêng lỗi đó) thì coi như đã giải, không báo. ledger_main.py tự đánh số lại khi
đưa dòng của tập lên main; doctor.py gọi check.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import rz

REL = 'docs/error-log.md'
NUM = re.compile(r'^\|\s*(\d+)([a-z]?)\s*\|')
BRANCH = re.compile(r'(^|/)ep[/-][Ee]\d{3}')


def rows(text: str) -> dict:
    """{số: [(hậu tố, cột 3, dòng)]} của bảng sổ lỗi."""
    out: dict = {}
    for line in (text or '').splitlines():
        m = NUM.match(line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        out.setdefault(int(m.group(1)), []).append((m.group(2), cells[2] if len(cells) > 2 else '|'.join(cells[1:]), line))
    return out


def key(where: str) -> str:
    return re.sub(r'\s+', ' ', where or '').strip().lower()[:120]


def _git(root: Path, *args) -> str:
    r = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def sources(root: Path | None = None) -> dict:
    """{tên nơi: nội dung sổ lỗi}: origin/main, mọi nhánh ep/* (cục bộ và origin), bản đang sửa ở mọi worktree."""
    root = Path(root or rz.ROOT)
    out = {}
    main = _git(root, 'show', f'origin/main:{REL}')
    if main:
        out['origin/main'] = main
    for ref in _git(root, 'for-each-ref', '--format=%(refname:short)', 'refs/heads', 'refs/remotes').split():
        if BRANCH.search(ref):
            t = _git(root, 'show', f'{ref}:{REL}')
            if t:
                out[ref] = t
    for line in _git(root, 'worktree', 'list', '--porcelain').splitlines():
        if line.startswith('worktree '):
            p = Path(line[9:]) / REL
            if p.exists():
                out[f'worktree {p.parents[1].name}'] = p.read_text(encoding='utf-8')
    if not out and (root / REL).exists():
        out['worktree'] = (root / REL).read_text(encoding='utf-8')
    return out


def clashes(src: dict) -> list:
    """[(số, {cột 3: [nơi]})] cho số được dùng cho hơn một lỗi. Lỗi đã được đánh số lại (cùng cột 3 có ở một số khác mà số đó chỉ
    mang đúng lỗi này, ở main hay ở nhánh sắp đưa lên main) thì coi như đã giải ở số cũ."""
    by: dict = {}
    for where, text in src.items():
        for n, rs in rows(text).items():
            for suf, w, _ in rs:
                by.setdefault(f'{n}{suf}', {}).setdefault(key(w), set()).add(where)
    home = {}  # cột 3 → các số chỉ mang riêng lỗi đó
    for num, ks in by.items():
        if len(ks) == 1:
            home.setdefault(next(iter(ks)), set()).add(num)
    out = []
    for num, ks in sorted(by.items(), key=lambda x: (int(re.match(r'\d+', x[0]).group()), x[0])):
        live = {k: sorted(v) for k, v in ks.items() if not (home.get(k, set()) - {num})}
        if len(ks) > 1 and len(live) > 1:
            out.append((num, live))
    return out


def next_num(src: dict) -> int:
    return 1 + max((n for t in src.values() for n in rows(t)), default=0)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    src = sources()
    if cmd == 'next':
        print(next_num(src))
        return 0
    cl = clashes(src)
    for num, ks in cl:
        print(f'sổ lỗi số {num} dùng cho {len(ks)} lỗi khác nhau:')
        for k, where in ks.items():
            print(f'  - "{k[:90]}" ở {", ".join(where)}')
    if cl:
        print(f'đánh số lại dòng của nhánh tập khi đưa lên main (ledger_main.py tự làm); số trống tiếp theo: {next_num(src)}')
        return 1
    print(f'sổ lỗi: không trùng số ({len(src)} nơi); số trống tiếp theo: {next_num(src)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
