---
name: knowledge-base
description: How to read and write the constant-pH project knowledge base (SQLite, kb/kb.py) - session start brief, search, categories, confidence levels, adding/updating facts, tasks, runs, subagent findings. Use at the start of every session, before re-deriving or asking anything about the project, after reading code or finishing a run, and before briefing a subagent.
---

# Project knowledge base (constant-pH)

Project knowledge lives in a SQLite DB, not in markdown (user 2026-08-04). Never create .md notes files.
DB: `/share/crsp/lab/chenl72/yuanmis1/constant_pH/kb/kb.sqlite`; CLI: `kb.py` in the same dir.
`/dfs9/tw/yuanmis1/constant_pH/kb` is a frozen old copy: never read facts from it or write to it.

## Warnings first
- Always run kb.py from the kb dir with an absolute `cd` in the same command. The shell cwd resets between
  calls; sqlite silently creates an empty DB in the wrong directory. (Env var `CPH_KB` overrides the DB path.)
- Do not query the DB while several agents run: file-system contention makes it slow.
- Subagents never write facts. They use `finding add`; the main agent promotes.

## Session start (every session)
    cd /share/crsp/lab/chenl72/yuanmis1/constant_pH/kb && ./kb.py brief
`brief` prints: DO NOT (antipatterns), DECISIONS (settled, do not relitigate), OPEN RISKS, SUPERSEDED
(disproven), NEXT ACTIONS, BLOCKED, RECENTLY UPDATED. Read it before asking the user anything.

## Read
    ./kb.py get SLUG                 # one fact in full, with links
    ./kb.py find "lambda sign"       # FTS5 full-text search (slug/title/body/category); --limit N (default 8)
    ./kb.py cat CATEGORY             # all facts of one category
    ./kb.py task list [--phase P]    # plan incl. done/dropped
    ./kb.py run list [--limit 30]    # simulations already run, with result_json
    ./kb.py finding list [--all]     # subagent findings not yet promoted (--all incl. promoted)
    ./kb.py sql "select ..."         # read-only escape hatch (select/with/pragma only)
FTS tip: hyphens and some punctuation break MATCH; quote phrases or use `sql "... like '%x%'"`.

## Categories (fact.category)
hpc3 (cluster, queues, benchmarks) | env (software envs) | physics (results, mechanisms) | code (paths,
lines, versions, wiring) | iface (driver/i-PI interfaces) | decision (settled; shown in brief) |
risk (open; shown in brief) | antipattern (failures, dead ends; shown as DO NOT) | reference
(papers, repos, deck/data locations) | admin (project admin, user directives).

## Confidence (--conf)
verified (checked against files/output) | reported (default; stated by someone, not checked) |
assumed | disproven (known wrong; listed under SUPERSEDED).

## Write
    ./kb.py add --slug kebab-slug --cat CAT --title "one line" --body "..." \
                --source "file:line / command / user YYYY-MM-DD" --conf verified [--tag T]...
- `add` on an existing slug REPLACES category, title, body, source and confidence (upsert). To update,
  `get` the fact first and re-send the old body plus the appended update ("UPDATE YYYY-MM-DD: ...").
- Wrong belief: set `--conf disproven` and append the correction to the body. Never delete: the trail matters.
- Failures and dead ends: `--cat antipattern` so they are never repeated.
- Links: `./kb.py link SRC DST REL` (REL: depends_on, contradicts, refines, implements, blocks).
- Tasks: `./kb.py task add --slug S --phase P --title "..." [--detail --owner --status todo --blocked-by a,b]`;
  `./kb.py task set --slug S --status todo|in_progress|blocked|done|dropped`.
- Runs: `./kb.py run add --label L --system SYS --method M --job JOBID --partition P --workdir DIR
  --params '{json}' [--status queued]` (prints run id); `./kb.py run set --id N --status done
  --result '{"pKa":...}' --notes "..."`. Status: queued|running|done|failed|preempted|cancelled.
- Findings (subagents): `./kb.py finding add --agent NAME --topic "..." --body "..." --evidence "file:line"`.
  Main agent: read `finding list`, fold the content into a fact with `add`, then
  `./kb.py finding promote --id N`.

## What to record, and when
- Code facts at first read (user 2026-11-10, after slow rereads and a wrong "we do not have commit c8a503a3"):
  file paths, line numbers, versions/commits, what calls what, what we changed. Run `find` first; if absent,
  read once, answer, then `add` before the turn ends. Check "we don't have X" claims against files first.
- Settled numbers: quote the KB value and its protocol script (e.g. SM14 r2SCAN-3c solute-only dpKa 5.56
  walled / 5.62 unwalled, report/gen/sm14_ti.py). Never re-derive an old number with a new estimator
  (user 2026-11-25 "I don't know why you keep quoting me different numbers"). Reuse existing gen/ scripts.
- User directives about the project (decisions, deck URLs, paths, accounts) -> decision/admin facts.
  How-to-work preferences -> skills (user-communication, project-plotting, hpc-job-management, ...).
- Every run: `run add` at submit, `run set` with result at the end.
- Silent fixes: correct the KB record; do not narrate the correction to the user.

## Briefing subagents
Tell each subagent: KB path, `get`/`find` for context, `finding add` only, no DB reads while many agents run,
and the session-job rule (analysis via sbatch, skill hpc-job-management).
