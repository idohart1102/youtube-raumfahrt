#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
for b in ch00,ch01 ch03,ch04 ch05,ch06 ch07,ch08 ch09,ch10; do
  echo "=== $(date +%T) render $b"; .venv/bin/python core/scripts/render.py E012 --chapter $b --jobs 2 2>&1 | grep -v 'h264\|repeated' | tail -3
  echo "--- frame_check $b"; .venv/bin/python core/scripts/frame_check.py E012 --chapter $b --jobs 2 2>&1 | tail -2
done
echo DONE
