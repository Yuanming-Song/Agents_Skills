# Agent instructions — constant-pH project (any agent / model)

1. Project root: /share/crsp/lab/chenl72/yuanmis1/constant_pH. /dfs9/tw/yuanmis1/constant_pH is a frozen copy: read-only, never write or delete there.
2. Project knowledge lives in the SQLite knowledge base, not in markdown notes. Start every session with:
       cd /share/crsp/lab/chenl72/yuanmis1/constant_pH/kb && ./kb.py brief
3. Working rules and procedures are the skills in /share/crsp/lab/chenl72/yuanmis1/agent-kit/skills/ (plain markdown; read the matching SKILL.md before acting):
   knowledge-base, user-communication, hpc-job-management, project-plotting, deck-workflow, manuscript-workflow, send-data-local, convergence-checker, lhs-phrex-protocol. Role brief for report decks: agent-kit/agents/deck-builder.md.
4. Edit skills only in agent-kit (tool folders hold symlinks). At session start: cd agent-kit && git pull --ff-only (a Slurm job also pulls every 6 h: pull_loop.sb, logs in .sync_logs/). Commit after each change; push only when the user asks.
