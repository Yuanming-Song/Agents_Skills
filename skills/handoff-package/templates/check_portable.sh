#!/bin/bash
# Portability check of a handoff package tree (TI or pH-REX).  Usage: check_portable.sh PKG_DIR
# Exit 0 = clean.  Lists: site-specific strings, `module load` outside cluster.conf, missing required files, junk files.
set -u
P=${1:?usage: check_portable.sh PKG_DIR}; cd "$P" || exit 2; bad=0
PAT='/share/crsp|/pub/|/dfs[0-9]|/data/homezvol|/tmp/yuanmis1|yuanmis1|chenl72|hpc3|free-gpu|gpu32|standard-?partition|_lab_gpu'
echo "== site strings (text files)"
hit() { [ -n "$1" ] && { echo "$1" | head -40; bad=1; }; }
hit "$(grep -rInE "$PAT" . --exclude-dir=.git --exclude-dir=vendor --exclude=cluster.conf 2>/dev/null)"
hit "$(sed 's/#.*//' cluster.conf 2>/dev/null | grep -nE "$PAT")"     # cluster.conf: examples in comments are fine
echo "== module load outside cluster.conf"
hit "$(grep -rInE '^[^#]*\bmodule +(load|purge) ' . --exclude=cluster.conf --exclude='*.md' --exclude-dir=vendor 2>/dev/null)"
echo "== required files"
for f in README.md cluster.conf env/environment.yml env/requirements_check.py bench/submit_bench.sh; do
  [ -e "$f" ] || { echo "missing $f"; bad=1; }; done
ls ./*run >/dev/null 2>&1 || ls ./*phrex >/dev/null 2>&1 || { echo "missing launcher (*run / *phrex)"; bad=1; }
grep -q '^SCHEDULER=' cluster.conf 2>/dev/null || { echo "cluster.conf has no SCHEDULER (local mode)"; bad=1; }
echo "== junk that must not ship"
hit "$(find . \( -name __pycache__ -o -name '*.pyc' -o -name 'cupy*cache*' -o -name 'jax*cache*' -o -path './bench/results/*' \
  -o -path './logs/?*' -o -name 'core.*' \) -print)"
echo "== agent skills (README opens with the AI-agent section; agent_skills/<name>/SKILL.md with a header)"
grep -q '^## If you are an AI agent' README.md || { echo "README has no '## If you are an AI agent' section"; bad=1; }
[ "$(grep -n '^## ' README.md | head -1 | cut -d: -f2-)" = "## If you are an AI agent" ] || { echo "AI-agent section is not the first section"; bad=1; }
n=$(ls agent_skills/*/SKILL.md 2>/dev/null | wc -l); [ "$n" -ge 3 ] || { echo "agent_skills/ has $n skills (need run, analyse, house-rules)"; bad=1; }
for k in agent_skills/*/SKILL.md; do [ -e "$k" ] || continue; head -1 "$k" | grep -q '^---$' && grep -q '^name:' "$k" && grep -q '^description:' "$k" || { echo "$k: no name/description header"; bad=1; }
  grep -q "$(basename $(dirname $k))" README.md || { echo "README does not list $k"; bad=1; }; done
grep -q '^## What this run is' README.md || { echo "README has no '## What this run is' section"; bad=1; }
echo "== README checks"
head -3 README.md | grep -qE '^# ' || { echo "README line 1 is not a title"; bad=1; }
hit "$(grep -niE 'not tested|untested|what (this|it) is not|isn.t meant|limitation|^## (Changes|Changelog)' README.md)"
grep -nE '^## ' README.md
echo "== size / files: $(du -sh . | cut -f1), $(find . -type f | wc -l) files"
[ $bad = 0 ] && echo "CLEAN" || echo "FIX THE ITEMS ABOVE"; exit $bad
