#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
EP=episodes/E012_starliner-iss
SET='{"permissions":{"allow":["Bash","Read","Edit","Write","Glob","Grep"],"deny":["Bash(git push:*)","Bash(git reset --hard:*)"]}}'
for CH in ${@:-ch00 ch06 ch01 ch03 ch10 ch09 ch05 ch08 ch04 ch07}; do
  B=$(.venv/bin/python core/scripts/status.py opus-budget E012 2>&1 | grep -o '[0-9]*/1800' | cut -d/ -f1)
  echo "=== $(date +%T) $CH budget=$B"
  [ "$B" -ge 1700 ] && { echo "STOP budget"; exit 76; }
  .venv/bin/python core/scripts/pack.py E012 --session sua-noi-dung --chapter $CH --allow-small >/dev/null 2>&1
  P=$(sed "s/{CH}/$CH/g" $EP/qa/v5_tools/prompt3.txt)
  claude --model claude-opus-5-5 --effort medium --max-turns 35 --strict-mcp-config --mcp-config '{"mcpServers":{}}' --settings "$SET" -p "$P" > $EP/qa/v5_tools/out3_$CH.log 2>&1
  rc=$?; echo "rc=$rc"
  echo "{\"ts\": \"$(date +%Y-%m-%dT%H:%M:%S)\", \"session\": \"sua-noi-dung\", \"chapters\": \"$CH\", \"model\": \"claude-opus-5-5\", \"max_turns\": 35, \"turns\": 1, \"rc\": $rc, \"note\": \"v5 sau qc-chapter v4, precheck, 1 chương/phiên\"}" >> $EP/qa/opus_turns.jsonl
  ls $EP/qa/fix_v5_$CH.md 2>/dev/null; grep -h 'ĐÃ ÁP\|KHÔNG ÁP' $EP/qa/fix_v5_$CH.md $EP/qa/v5_tools/out3_$CH.log 2>/dev/null | head -2
  ls -t $EP/qa/edl_v4_backups/ | grep pre_v5 | head -1
done
echo DONE
