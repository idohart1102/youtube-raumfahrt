"""Quyền người chạy máy theo bước (luồng v5; core/runner_perms.yaml; research/model-roles-v5.md 4.2, 4.4, mục 10 điểm 5).

  .venv/bin/python core/scripts/runner.py settings dung --for agy        # JSON cho `agy --settings` (Gemini worker, chỉ đọc git)
  .venv/bin/python core/scripts/runner.py settings dung --for claude     # JSON permissions cho Sonnet 5.5 (Bash(...:*))
  .venv/bin/python core/scripts/runner.py codex tu_lieu                  # cờ codex exec khi phải lui: ghi .git + mạng
  .venv/bin/python core/scripts/runner.py cmd giong --ep E006 [--skip 1] -- "<lời giao việc>"   # lệnh đầy đủ cho người chạy máy của bước
  .venv/bin/python core/scripts/runner.py check                           # mọi script trong danh sách có thật, mọi bước roles_v5 có danh sách

Người chạy máy theo `roles.runner(<bước>, skip)`: Gemini → `agy --model <id> --settings <allow-list> --mode accept-edits`; Codex
(`gpt-6.2-sol`, Medium) → `codex exec -s workspace-write`, mạng bật, thêm thư mục .git chung (để commit trên nhánh tập) bằng --add-dir;
Sonnet 5.5 (Medium) → settings `permissions.allow` cho Claude Code (worker Orca; mức đặt ở cấu hình worker). Lệnh ngoài danh sách bị chặn ở agy/Claude; việc đổi chữ kịch
bản, nguồn, nghĩa cảnh không có lệnh ở đây (về Opus, 4.4).
"""
from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

import roles
import rz

P = rz.load_yaml(rz.CORE / 'runner_perms.yaml') or {}


def prefixes(step: str) -> list[str]:
    steps = P.get('steps') or {}
    if step not in steps:
        sys.exit(f'bước "{step}" không có trong core/runner_perms.yaml ({", ".join(steps)})')
    py = P.get('py', '.venv/bin/python core/scripts/')
    out = list(P.get('read') or []) + (list(P.get('media') or []) if step in (P.get('media_steps') or []) else []) + list(steps[step])
    return [x.replace('{py}', py) for x in out]


def agy_settings(step: str) -> dict:
    return {'permissions': {'allow': [f'command({p} *)' for p in prefixes(step)] + [f'command({p})' for p in prefixes(step)]}}


def claude_settings(step: str) -> dict:
    return {'permissions': {'allow': [f'Bash({p}:*)' for p in prefixes(step)], 'deny': ['Bash(git push:*)', 'Bash(git reset --hard:*)']}}


def git_common() -> str:
    try:
        return subprocess.run(['git', '-C', str(rz.ROOT), 'rev-parse', '--path-format=absolute', '--git-common-dir'],
                              capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return str(rz.ROOT / '.git')


def codex_args(step: str) -> list[str]:
    mr = (rz.CFG.get('roles_v5') or {}).get('machine_runner') or {}
    cx = mr.get('codex') or {}
    base = os.environ.get('NINEROUTER_BASE_URL', 'http://localhost:20128/v1').rstrip('/')
    return ['codex', 'exec', '-m', cx.get('model', rz.CFG['models']['gpt_review']),
            '-c', 'model_provider=ninerouter', '-c', 'model_providers.ninerouter.name=9router',
            '-c', f'model_providers.ninerouter.base_url={base}', '-c', 'model_providers.ninerouter.env_key=NINEROUTER_API_KEY',
            '-c', f"model_reasoning_effort={cx.get('effort', 'medium')}",
            '-s', 'workspace-write', '-c', 'sandbox_workspace_write.network_access=true', '--add-dir', git_common(),
            '--skip-git-repo-check', '-C', str(rz.ROOT)]


def cmd(step: str, skip: int, prompt: str) -> list[str]:
    r = roles.runner(step, skip)
    m = r['model']
    if m.startswith('gemini-'):
        return ['agy', '--model', m, '--settings', json.dumps(agy_settings(step), ensure_ascii=False), '--mode', 'accept-edits', '-p', prompt]
    if m == rz.CFG['models']['gpt_review']:
        return codex_args(step) + [prompt]
    return ['claude', '--model', m, '--settings', json.dumps(claude_settings(step), ensure_ascii=False), '-p', prompt]


def check() -> list[str]:
    P_ = []
    py = P.get('py', '.venv/bin/python core/scripts/')
    for st, lst in (P.get('steps') or {}).items():
        for x in lst:
            x = x.replace('{py}', py)
            if x.startswith(py):
                f = rz.ROOT / x[len('.venv/bin/python '):].split()[0]
                if not f.exists():
                    P_.append(f'{st}: {x} (không có file)')
            elif x.startswith(('python3 .agents', 'uv run')):
                f = rz.ROOT / next(w for w in x.split() if w.startswith('.agents'))
                if not f.exists():
                    P_.append(f'{st}: {x} (không có file)')
            for bad in ('override', 'resume', 'signoff', 'upgrade-core', 'floor', 'git push', 'git commit'):
                if bad in x:
                    P_.append(f'{st}: {x} (người chạy máy không được: {bad})')
    for st in ((rz.CFG.get('roles_v5') or {}).get('steps') or {}):
        if st not in (P.get('steps') or {}):
            P_.append(f'roles_v5.steps.{st}: chưa có danh sách quyền trong core/runner_perms.yaml')
    return P_


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('action', choices=['settings', 'codex', 'cmd', 'check'])
    ap.add_argument('step', nargs='?')
    ap.add_argument('--for', dest='who', choices=['agy', 'claude'], default='agy')
    ap.add_argument('--ep', default='')
    ap.add_argument('--skip', type=int, default=0)
    ap.add_argument('prompt', nargs='*')
    a = ap.parse_args()
    if a.action == 'check':
        p = check()
        print('\n'.join(p) or 'runner_perms: không có vấn đề')
        sys.exit(1 if p else 0)
    if not a.step:
        sys.exit('cần tên bước (roles_v5.steps / runner_perms.steps)')
    if a.action == 'settings':
        print(json.dumps(agy_settings(a.step) if a.who == 'agy' else claude_settings(a.step), ensure_ascii=False, indent=1))
    elif a.action == 'codex':
        print(shlex.join(codex_args(a.step)))
    else:
        prompt = ' '.join(a.prompt) or f'Bước {a.step} của tập {a.ep}: đọc HANDOFF.md và skill của bước, chỉ làm việc máy (4.4).'
        print(shlex.join(cmd(a.step, a.skip, prompt)))


if __name__ == '__main__':
    main()
