#!/usr/bin/env bash
# Copy one skill from a GitHub repo into .claude/skills at a pinned commit.
# Read the skill's SKILL.md before running this. Vendored skills never change mid-event.
# Usage: scripts/vendor-skill.sh <owner/repo> <path/in/repo> <commit> [name]
set -euo pipefail
repo="$1"; path="$2"; commit="$3"; name="${4:-$(basename "$path")}"
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
git -C "$tmp" init -q
git -C "$tmp" remote add origin "https://github.com/$repo"
git -C "$tmp" fetch -q --depth 1 origin "$commit"
git -C "$tmp" checkout -q FETCH_HEAD
rm -rf "$root/.claude/skills/$name"
cp -r "$tmp/$path" "$root/.claude/skills/$name"
echo "Vendored $repo/$path@$commit into .claude/skills/$name. Record it in kit/skills.md."
