#!/bin/sh
# Rebuild concept maps with archify.
#   ECSE 326 (default): scripts/maps/sNN.json         -> docs/ecse326/maps/sNN-concepts.html
#   ECSE 316:           scripts/maps/ecse316/ID.json  -> docs/ecse316/maps/ID-concepts.html
# Built pages omit archify's own update notice (--no-update-notice): they are published on the public site.
# Usage (from repo root): [COURSE=ecse316] sh scripts/build_maps.sh [id ...]   (default: all of that course)
set -e
ARCHIFY=${ARCHIFY:-$HOME/.claude/skills/archify/bin/archify.mjs}
COURSE=${COURSE:-ecse326}
cd "$(dirname "$0")/.."
if [ "$COURSE" = ecse326 ]; then SRC=scripts/maps; WORK=.archify/maps; else SRC=scripts/maps/$COURSE; WORK=.archify/maps/$COURSE; fi
DEST=docs/$COURSE/maps
mkdir -p "$WORK" "$DEST"
ids=${*:-$(ls "$SRC"/*.json | xargs -n1 basename | sed 's/\.json$//')}
for id in $ids; do
  rm -rf "$WORK/$id-review"
  node "$ARCHIFY" finalize architecture "$SRC/$id.json" "$WORK/$id-concepts.html" \
    --quality showcase --no-update-notice --out-dir "$WORK/$id-review" --json > "$WORK/$id.result.json" \
    || { echo "FAIL $id: see $WORK/$id.result.json"; exit 1; }
  cp "$WORK/$id-concepts.html" "$DEST/$id-concepts.html"
  echo "ok $COURSE/$id"
done
