#!/bin/sh
set -eu
root=$(CDPATH='' cd "$(dirname "$0")" && pwd -P)
case "${1:-}" in
  ""|--skills-only) ;;
  *) echo "Usage: ./install.sh [--skills-only]" >&2; exit 2 ;;
esac
claude_dir=${CLAUDE_CONFIG_DIR:-"$HOME/.claude"}
codex_dir=${CODEX_HOME:-"$HOME/.codex"}
names='sw-eng be-eng fe-eng'
for name in $names; do
  test -r "$root/$name/SKILL.md" || { echo "Missing $name/SKILL.md" >&2; exit 1; }
done
for phase in check link; do
  for dir in "$HOME/.agents/skills" "$claude_dir/skills"; do
    for name in $names; do
      dest="$dir/$name"
      if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$root/$name" ]; then
        continue
      fi
      if [ -e "$dest" ] || [ -L "$dest" ]; then
        echo "Existing skill at $dest, leaving it unchanged" >&2
        exit 1
      fi
      if [ "$phase" = link ]; then
        mkdir -p "$dir"
        ln -s "$root/$name" "$dest"
        echo "Linked $dest"
      fi
    done
  done
done

# Only retire links created by the old installer from this checkout.
for dir in "$HOME/.agents/skills" "$claude_dir/skills"; do
  for old in engineering-orchestrator engineering-backend engineering-frontend; do
    dest="$dir/$old"
    if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$root/$old" ]; then
      unlink "$dest"
      echo "Retired $dest"
    fi
  done
done

if [ "${1:-}" = --skills-only ]; then exit 0; fi

# Keep existing user instructions intact and avoid duplicate routing rules.
codex_file="$codex_dir/AGENTS.md"
if [ -s "$codex_dir/AGENTS.override.md" ]; then
  codex_file="$codex_dir/AGENTS.override.md"
fi
for file in "$codex_file" "$claude_dir/CLAUDE.md"; do
  mkdir -p "$(dirname "$file")"
  if [ -f "$file" ] && grep -Fqx '<!-- engineering-skills:start -->' "$file"; then
    continue
  fi
  cat >> "$file" <<'RULE'

<!-- engineering-skills:start -->
For software implementation requests, including small features, fixes, tests, refactors and configuration changes, start with the sw-eng skill before editing. Follow its routing to read and apply be-eng, fe-eng or both as needed. Honor explicit skill choices. Skip this routing for non-software tasks.
<!-- engineering-skills:end -->
RULE
  echo "Added sw-eng routing to $file"
done
