#!/bin/bash
cd "/Users/admin/orca/workspaces/8. niche Raumfahrt/e012-starliner-iss"
EP=episodes/E012_starliner-iss
SET='{"permissions":{"allow":["Bash","Read","Edit","Write","Glob","Grep"],"deny":["Bash(git push:*)","Bash(git reset --hard:*)"]}}'
for spec in "ch04,ch07|s313, s312, s314, s178a|ch04-ch07" "ch01,ch08|s307, s122b, s310|ch01-ch08"; do
  IFS='|' read CH IDS TAG <<< "$spec"
  echo "=== $(date +%T) $CH"
  P=$(sed "s/{CH}/$CH/g; s/{IDS}/$IDS/g; s/{TAG}/$TAG/g" $EP/qa/v5_tools/prompt_sheet.txt)
  claude --model claude-opus-5-5 --effort medium --max-turns 25 --strict-mcp-config --mcp-config '{"mcpServers":{}}' --settings "$SET" -p "$P" > $EP/qa/v5_tools/outs_$TAG.log 2>&1
  rc=$?; echo "rc=$rc"
  echo "{\"ts\": \"$(date +%Y-%m-%dT%H:%M:%S)\", \"session\": \"sua-noi-dung\", \"chapters\": \"$CH\", \"model\": \"claude-opus-5-5\", \"max_turns\": 25, \"turns\": 1, \"rc\": $rc, \"note\": \"v5 sửa theo phiếu sheet GPT, precheck\"}" >> $EP/qa/opus_turns.jsonl
  grep -h 'apply' $EP/qa/fix_v5_sheet_$TAG.md 2>/dev/null | head -2
done
echo DONE
