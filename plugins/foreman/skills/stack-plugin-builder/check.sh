#!/usr/bin/env bash
# Checks a stack plugin folder for the files and the justfile recipes the line calls.
#   check.sh plugins/<name>
# It reads files only. It runs no recipe. Needs just and jq.
set -uo pipefail
dir=${1:?usage: check.sh <plugin folder>}; bad=0
say() { printf '%-5s %s\n' "$1" "$2"; [ "$1" = FAIL ] && bad=1; }
meta="$dir/.claude-plugin/plugin.json"
if jq -e '.name and .description and .version' "$meta" >/dev/null 2>&1; then say ok "plugin.json: $(jq -r '.name + " " + .version' "$meta")"
else say FAIL "$meta is missing or lacks name, description or version"; fi
for skill in "$dir"/skills/*/; do
  role=$(basename "$skill")
  if [ -f "$skill/SKILL.md" ]; then say ok "skill $role: $(sed -n 's/^name: //p' "$skill/SKILL.md")"
  else say note "skills/$role has no SKILL.md"; fi
done
for f in guards tests; do [ -f "$dir/$f" ] && say ok "$f file"; done
jf=$(find "$dir/skills" -name justfile -path '*scaffold*' 2>/dev/null | head -1)
[ -n "$jf" ] || { say note "no scaffold justfile: a language plugin, or the scaffold lives elsewhere"; exit $bad; }
say ok "justfile: ${jf#"$dir"/}"
json=$(just --justfile "$jf" --dump --dump-format json 2>&1) || { say FAIL "just cannot parse it: $json"; exit 1; }
imports=$(grep -E '^import' "$jf" | paste -sd' ' -)
check() { # recipe, required|optional, args wanted
  local n; n=$(jq -r --arg r "$1" '.recipes[$r].parameters // empty | length' <<<"$json")
  if [ -z "$n" ]; then
    if [ -n "$imports" ]; then say note "$1: not in this file; it may come from: $imports"
    elif [ "$2" = required ]; then say FAIL "$1: missing"
    else say note "$1: missing ($2)"; fi
  elif [ "$3" = dir ] && [ "$n" -eq 0 ]; then say FAIL "$1: takes no argument, but the line passes it a folder"
  else say ok "$1"; fi
}
check copy-setup required none; check run required dir; check certify required dir
check demo "needed for journeys" dir; check copy-teardown optional none
check copy-build optional none; check latch optional none
exit $bad
