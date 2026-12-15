#!/usr/bin/env bash
# Link this profile into a clone of the ai-job-search toolkit.
# Each template file in the clone is replaced by a symbolic link to the file here,
# so the personal data is versioned in this repository only.
#
# usage: job-search/link.sh <path-to-ai-job-search-clone>
set -euo pipefail
shopt -s nullglob

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
toolkit="${1:?usage: link.sh <path-to-ai-job-search-clone>}"
toolkit="$(cd "$toolkit" && pwd)"

if [ ! -f "$toolkit/.claude/commands/setup.md" ]; then
  echo "not an ai-job-search clone: $toolkit" >&2
  exit 1
fi

# link <file under this folder> <path inside the toolkit>
link() {
  local source="$here/$1" target="$toolkit/$2"
  mkdir -p "$(dirname "$target")"
  ln -sfn "$source" "$target"
  echo "linked $2"
}

link profile/CLAUDE.md CLAUDE.md
link profile/main_example.tex cv/main_example.tex
for file in "$here"/profile/0*.md; do
  link "profile/$(basename "$file")" ".claude/skills/job-application-assistant/$(basename "$file")"
done
for file in "$here"/search/*.md; do
  link "search/$(basename "$file")" ".claude/skills/job-scraper/$(basename "$file")"
done
