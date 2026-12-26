#!/bin/sh
set -eu
root=$(CDPATH='' cd "$(dirname "$0")" && pwd -P)
names='sw-eng be-eng fe-eng'
for name in $names; do
  test -r "$root/$name/SKILL.md" || { echo "Missing $name/SKILL.md" >&2; exit 1; }
done
for phase in check link; do
  for dir in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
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
for dir in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  for old in engineering-orchestrator engineering-backend engineering-frontend; do
    dest="$dir/$old"
    if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$root/$old" ]; then
      unlink "$dest"
      echo "Retired $dest"
    fi
  done
done
