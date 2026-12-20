#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
.venv/bin/python core/scripts/plan_lint.py E012 2>&1 | grep -m1 "Kết luận"; echo "=== sheet"; .venv/bin/python core/scripts/contact_sheet.py E012 --stale 2>&1 | tail -2; .venv/bin/python core/scripts/gpt_review.py sheet E012 2>&1 | tail -6
b=ch07,ch08
echo "=== $(date +%T) render $b"; .venv/bin/python core/scripts/render.py E012 --chapter $b --jobs 2 2>&1 | grep -v 'h264\|repeated' | tail -4
echo "--- frame_check $b"; .venv/bin/python core/scripts/frame_check.py E012 --chapter $b --jobs 2 2>&1 | tail -3
echo DONE
