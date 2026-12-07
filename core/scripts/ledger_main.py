"""Đưa sổ chung của một tập lên main ngay sau giao kho (tổng kết E001-E005, A7).

Mỗi tập chạy trên nhánh riêng (luật cứng 16), nên sổ chung ghi ở nhánh tập (docs/kho.md, docs/footage-used.tsv,
docs/music-used.tsv, research/so-dong-goi.md, dòng mới của docs/error-log.md) không tới main cho tới khi có người gộp tay;
tập sau mở từ main thì thiếu dòng (máy lọc trùng tư liệu, xoay vòng tiêu đề/thumbnail đọc sai). Script này mở một worktree
tạm từ origin/main, chép đúng các dòng của tập (không gộp cả nhánh, không đụng core/), commit và push main.

  .venv/bin/python core/scripts/ledger_main.py E006            # chạy thử: in các dòng sẽ đổi
  .venv/bin/python core/scripts/ledger_main.py E006 --push     # commit + push main (MrBeast cho push main Raumfahrt)
  --src <thư mục repo>  lấy sổ từ worktree khác (mặc định: worktree hiện tại)

Dòng sổ lỗi trùng số nhưng khác nội dung ở main thì không ghi đè: in xung đột, người gộp đánh số lại.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import rz

TSV = ['docs/footage-used.tsv', 'docs/music-used.tsv']
TABLE = ['docs/kho.md', 'research/so-dong-goi.md']
ERRLOG = 'docs/error-log.md'


def git(*args, cwd=None, check=True):
    r = subprocess.run(['git', *args], cwd=cwd or rz.ROOT, capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f'git {" ".join(args)} lỗi: {r.stderr[-400:]}')
    return r


def merge_tsv(src: str, dst: str, code: str) -> str:
    s, d = src.splitlines(), dst.splitlines()
    if not s:
        return dst
    head = d[0] if d else s[0]
    keep = [l for l in d[1:] if l.split('\t', 1)[0] != code]
    mine = [l for l in s[1:] if l.split('\t', 1)[0] == code]
    nl = '\r\n' if '\r\n' in (dst or src) else '\n'  # footage-used.tsv do csv ghi, xuống dòng CRLF
    return nl.join([head, *keep, *mine]) + nl


def merge_table(src: str, dst: str, code: str) -> str:
    """Thay các dòng bảng bắt đầu bằng `| <mã> |` ở main bằng dòng của tập; chưa có thì chèn sau dòng `| E…` cuối của bảng đầu."""
    pat = re.compile(rf'^\|\s*{re.escape(code)}\s*\|')
    mine = [l for l in src.splitlines() if pat.match(l)]
    if not mine:
        return dst
    d = dst.splitlines()
    idx = [i for i, l in enumerate(d) if pat.match(l)]
    if idx:
        d = d[:idx[0]] + mine + [l for i, l in enumerate(d[idx[0]:], idx[0]) if i not in idx]
    else:
        rows = [i for i, l in enumerate(d) if re.match(r'^\|\s*E\d{3}\s*\|', l)]
        at = rows[-1] + 1 if rows else len(d)
        d = d[:at] + mine + d[at:]
    return '\n'.join(d) + '\n'


def merge_errlog(src: str, dst: str, code: str = '') -> tuple[str, list[str]]:
    """Thêm dòng sổ lỗi số mới. Trùng số khác nội dung chỉ báo khi dòng nhắc tập này (dòng của tập khác: main là bản mới hơn)."""
    num = re.compile(r'^\|\s*(\d+[a-z]?)\s*\|')
    have = {m.group(1): l for l in dst.splitlines() if (m := num.match(l))}
    new, clash = [], []
    for l in src.splitlines():
        m = num.match(l)
        if not m:
            continue
        if m.group(1) not in have:
            new.append(l)
        elif have[m.group(1)] != l and (not code or code in l) and m.group(1) not in {x.split('|')[1].strip() for x in clash}:
            clash.append(l)
    if not new:
        return dst, clash
    d = dst.splitlines()
    last = max(i for i, l in enumerate(d) if num.match(l))
    return '\n'.join(d[:last + 1] + new + d[last + 1:]) + '\n', clash


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('episode')
    ap.add_argument('--push', action='store_true')
    ap.add_argument('--src', default='')
    a = ap.parse_args()
    code = a.episode.split('_')[0].upper()
    src_root = Path(a.src).resolve() if a.src else rz.ROOT
    git('fetch', 'origin', 'main')
    tmp = Path(tempfile.mkdtemp(prefix='rz-ledger-'))
    wt = tmp / 'main'
    git('worktree', 'add', '--detach', str(wt), 'origin/main')
    try:
        changed, clashes = [], []
        for rel in TSV + TABLE + [ERRLOG]:
            sp, dp = src_root / rel, wt / rel
            if not sp.exists():
                continue
            s, d = sp.read_bytes().decode('utf-8'), dp.read_bytes().decode('utf-8') if dp.exists() else ''  # giữ CRLF
            if rel in TSV:
                out = merge_tsv(s, d, code)
            elif rel in TABLE:
                out = merge_table(s, d, code)
            else:
                out, c = merge_errlog(s, d, code)
                clashes += c
            if out != d:
                dp.write_bytes(out.encode('utf-8'))
                changed.append(rel)
        if clashes:
            print('sổ lỗi: dòng trùng số nhưng khác nội dung ở main (không ghi đè, đánh số lại tay):')
            for l in clashes:
                print('  ' + l[:160])
        if not changed:
            print(f'{code}: sổ chung trên main đã đủ, không có gì đổi')
            return
        print(git('diff', '--stat', cwd=wt).stdout)
        if not a.push:
            print(git('diff', '-U0', cwd=wt).stdout[:6000])
            print('chạy thử: chưa commit. Thêm --push để commit và push main')
            return
        git('add', *changed, cwd=wt)
        git('commit', '-m', f'Sổ chung {code} lên main sau giao kho: {", ".join(changed)}\n\n'
                             f'Chép đúng dòng của {code} (ledger_main.py, tổng kết E001-E005 A7).', cwd=wt)
        for _ in range(3):
            if git('push', 'origin', 'HEAD:main', cwd=wt, check=False).returncode == 0:
                print(f'đã push main: {", ".join(changed)}')
                for ep in (src_root / 'episodes').glob(f'{code}_*'):  # ghi nhật ký tập ở worktree nguồn, chỉ khi tập có log.md
                    if (ep / 'log.md').exists():
                        rz.log(ep, f'ledger_main: sổ chung lên main ({", ".join(changed)})')
                return
            git('pull', '--rebase', 'origin', 'main', cwd=wt)
        sys.exit('push main lỗi 3 lần: báo MrBeast')
    finally:
        git('worktree', 'remove', '--force', str(wt), check=False)
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
