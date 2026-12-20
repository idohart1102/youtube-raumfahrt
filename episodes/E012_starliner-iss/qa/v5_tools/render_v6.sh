#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
echo "=== $(date +%T) timeline+plan_lint"; .venv/bin/python core/scripts/timeline.py E012 2>&1 | tail -1; .venv/bin/python core/scripts/plan_lint.py E012 2>&1 | grep -m2 "Kết luận\|tư liệu thật"
echo "=== $(date +%T) prep_assets"; .venv/bin/python core/scripts/prep_assets.py E012 2>&1 | tail -3
for b in ch01,ch03 ch04,ch05 ch09,ch10; do
  echo "=== $(date +%T) render $b"; .venv/bin/python core/scripts/render.py E012 --chapter $b --jobs 2 2>&1 | grep -v 'h264\|repeated' | tail -3
  echo "--- frame_check $b"; .venv/bin/python core/scripts/frame_check.py E012 --chapter $b --jobs 2 2>&1 | tail -2
done
echo DONE
