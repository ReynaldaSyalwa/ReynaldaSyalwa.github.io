#!/bin/bash
# Bersihkan bundle lama di root yang sudah tidak dirujuk HTML mana pun.
# Tiga entry: index.html, teknikal-admin.html, digital-marketing.html
set -e
cd /home/sya/ReynaldaSyalwa.github.io
for f in assets/*; do
  b=$(basename "$f")
  used=0
  for page in index.html teknikal-admin.html digital-marketing.html; do
    if [ -f "$page" ] && grep -q "$b" "$page"; then used=1; fi
  done
  if [ "$used" -eq 0 ]; then
    rm -f "$f"
    echo "removed $b"
  fi
done
echo "--- sisa assets ---"
ls assets/
