#!/usr/bin/env bash
# Scaffold a new replication from template/.
#
#   ./scripts/new_replication.sh 2001-acemoglu-colonial-origins
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SLUG="${1:-}"

if [[ -z "$SLUG" ]]; then
  echo "usage: $(basename "$0") <year>-<first-author>-<short-title>" >&2
  echo "example: $(basename "$0") 2001-acemoglu-colonial-origins" >&2
  exit 1
fi

if [[ ! "$SLUG" =~ ^[0-9]{4}-[a-z0-9]+-[a-z0-9-]+$ ]]; then
  echo "error: '$SLUG' does not match <year>-<first-author>-<short-title>" >&2
  echo "       lowercase, hyphenated, e.g. 2017-vaswani-attention" >&2
  exit 1
fi

DEST="$REPO_ROOT/projects/$SLUG"
if [[ -e "$DEST" ]]; then
  echo "error: $DEST already exists" >&2
  exit 1
fi

cp -R "$REPO_ROOT/template" "$DEST"

YEAR="${SLUG%%-*}"
REST="${SLUG#*-}"
AUTHOR="${REST%%-*}"
TITLE="${REST#*-}"
# 2001-acemoglu-colonial-origins -> "Acemoglu et al. (2001) — Colonial Origins"
PRETTY_AUTHOR="$(tr '[:lower:]' '[:upper:]' <<< "${AUTHOR:0:1}")${AUTHOR:1}"
PRETTY_TITLE="$(echo "$TITLE" | tr '-' ' ' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2)}1')"
PROJECT_TITLE="$PRETTY_AUTHOR et al. ($YEAR) — $PRETTY_TITLE"

# Substitute placeholders. Portable across BSD/GNU sed via a temp file.
subst() {
  local file="$1"
  sed -e "s|{{PROJECT_TITLE}}|$PROJECT_TITLE|g" \
      -e "s|{{PROJECT_SLUG}}|$SLUG|g" \
      -e "s|{{YEAR}}|$YEAR|g" \
      -e "s|{{AUTHORS}}|$PRETTY_AUTHOR et al.|g" \
      -e "s|{{PAPER_SHORT}}|$PROJECT_TITLE|g" \
      "$file" > "$file.tmp" && mv "$file.tmp" "$file"
}
subst "$DEST/README.md"
subst "$DEST/pyproject.toml"

echo "Created projects/$SLUG"
echo
echo "Next:"
echo "  1. Fill in the paper details at the top of projects/$SLUG/README.md"
echo "  2. Document the data source in projects/$SLUG/data/raw/README.md"
echo "  3. cd projects/$SLUG && uv sync"
echo "  4. Add a row to the index table in the root README.md"
