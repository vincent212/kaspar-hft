#!/bin/sh
# Check every code-font repository path in the given chapters against tag book-1.0.
for f in "$@"; do
  grep -oE '`[A-Za-z0-9_./-]+\.(md|hpp|cpp|h|rs|ini|csv|sh|py)`' "$f" | tr -d '`' | sort -u | while read -r p; do
    git -C "$HOME/kaspar-hft" cat-file -e "book-1.0:$p" 2>/dev/null || echo "$f: missing at book-1.0: $p"
  done
done
