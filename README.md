# agent-kit

Tool-neutral working rules for AI agents on the lab's constant-pH (and related) projects.

- skills/<name>/SKILL.md (+ references/, scripts/): procedures and user rules, plain markdown with a short header.
- agents/: role briefs (e.g. deck-builder.md).
- context/<project>/: session-start index (INDEX.md) and AGENTS.md for tools that read it.
- Remote: git@github.com:Yuanming-Song/Agents_Skills.git (https://github.com/Yuanming-Song/Agents_Skills). New machine: git clone it, then ./link.sh claude (or agents-md).
- link.sh: creates the links each tool expects (Claude Code: ~/.claude/skills/<name>, ~/.claude/agents/, project memory MEMORY.md; AGENTS.md in the project root). Re-run after adding a skill. Other tools: add a function to link.sh.

Sync: GitHub is the shared copy. pull_loop.sb (Slurm, standard CPU) runs `git pull --ff-only` + ./link.sh every 6 h and resubmits itself; it skips if there are uncommitted local changes and never auto-merges. Agents also pull at session start.

Rules for every agent:
1. Edit skills here only; tool folders contain symlinks to this repo.
2. Commit after each change (`git add -A && git commit -m "..."`); push only when the user asks.
3. Do not edit marketplace/plugin skill copies (managed by their tools).
4. Project facts go into the project knowledge base (constant_pH/kb/kb.py), not into these files.
