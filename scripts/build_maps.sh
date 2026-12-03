#!/bin/sh
# Rebuild ECSE 326 concept maps: scripts/maps/sNN.json -> docs/ecse326/maps/sNN-concepts.html
# Built pages omit archify's own update notice (--no-update-notice): they are published on the public site.
# Usage (from repo root): sh scripts/build_maps.sh [s01 s02 ...]   (default: all)
set -e
ARCHIFY=${ARCHIFY:-$HOME/.claude/skills/archify/bin/archify.mjs}
cd "$(dirname "$0")/.."
ids=${*:-$(ls scripts/maps/*.json | xargs -n1 basename | sed 's/\.json$//')}
for id in $ids; do
  rm -rf ".archify/maps/$id-review"
  node "$ARCHIFY" finalize architecture "scripts/maps/$id.json" ".archify/maps/$id-concepts.html" \
    --quality showcase --no-update-notice --out-dir ".archify/maps/$id-review" --json > ".archify/maps/$id.result.json" \
    || { echo "FAIL $id: see .archify/maps/$id.result.json"; exit 1; }
  cp ".archify/maps/$id-concepts.html" "docs/ecse326/maps/$id-concepts.html"
  echo "ok $id"
done
