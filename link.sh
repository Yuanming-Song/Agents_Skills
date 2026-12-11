#!/bin/bash
# Create the links each agent tool expects, pointing into this kit. Safe to re-run.
# Usage: ./link.sh [claude|agents-md|all]   (default: all)
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"
PROJ=/share/crsp/lab/chenl72/yuanmis1/constant_pH
link() {  # link SRC DEST : replace DEST with a symlink to SRC (moves a real file/dir aside first)
  local src=$1 dst=$2
  mkdir -p "$(dirname "$dst")"
  if [ -L "$dst" ]; then rm "$dst"; elif [ -e "$dst" ]; then mv "$dst" "$dst.pre-agent-kit.$(date +%s)"; fi
  ln -s "$src" "$dst"; echo "linked $dst -> $src"
}
claude() {
  for d in "$KIT"/skills/*/; do n=$(basename "$d"); link "$KIT/skills/$n" "$HOME/.claude/skills/$n"; done
  for f in "$KIT"/agents/*.md; do link "$f" "$HOME/.claude/agents/$(basename "$f")"; done
  # session-start index for the constant-pH project (Claude Code project memory)
  for p in "$HOME/.claude/projects/-dfs9-tw-yuanmis1-constant-pH" "$HOME/.claude/projects/-share-crsp-lab-chenl72-yuanmis1-constant-pH"; do
    [ -d "$p" ] && link "$KIT/context/constant_pH/INDEX.md" "$p/memory/MEMORY.md"
  done
}
agents_md() {  # tools that read AGENTS.md in the project root
  [ -d "$PROJ" ] && link "$KIT/context/constant_pH/AGENTS.md" "$PROJ/AGENTS.md"
}
case "${1:-all}" in claude) claude;; agents-md) agents_md;; all) claude; agents_md;; esac
