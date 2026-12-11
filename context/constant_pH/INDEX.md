Project knowledge is NOT in markdown. It is in a SQLite DB (kb/kb.sqlite). Do not create .md notes files.

PROJECT LOCATION (since 2026-10-16): /share/crsp/lab/chenl72/yuanmis1/constant_pH
All work, new runs and KB writes go there. /dfs9/tw/yuanmis1/constant_pH is a frozen old copy:
strictly read-only, never write or delete there (user instruction).

START EVERY SESSION WITH:
    cd /share/crsp/lab/chenl72/yuanmis1/constant_pH/kb && ./kb.py brief

AGENT-KIT (since 2026-12-10): skills, role briefs and this index live in the git repo
/share/crsp/lab/chenl72/yuanmis1/agent-kit (tool-neutral; ~/.claude/skills/*, ~/.claude/agents/*, this MEMORY.md and
constant_pH/AGENTS.md are symlinks into it). At session start run `cd /share/crsp/lab/chenl72/yuanmis1/agent-kit && git pull --ff-only` (also pulled every 6 h by pull_loop.sb). Edit there only; run ./link.sh after adding a skill; commit after each
change; push only when the user asks. Never edit plugin/marketplace skill copies.

Skills (agent-kit/skills, linked into ~/.claude/skills); load the matching one before acting:
- knowledge-base — read/write the KB: commands, categories, updates, disproven trail, subagent findings
- user-communication — before every reply that reports results or explains a method
- hpc-job-management — before any Slurm job, GPU request, benchmark or paid run (CPU no ask; GPU ask)
- project-plotting — before any plot or deck figure
- deck-workflow — when a result is finished or a deck/slide is asked for; briefing the deck-builder agent
- manuscript-workflow — any manuscript / paper / Overleaf request (push rules, length, story)
- send-data-local — export processed data to the user's workstation inbox (~/hpc3_inbox) after each analysis
- convergence-checker — before any equilibration / convergence / error-bar claim
- lhs-phrex-protocol — Latin-square TI -> cubic bias -> pH-REX on a new molecule or Hamiltonian
