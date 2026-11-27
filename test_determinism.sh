#!/bin/sh
# Wire-level determinism check for the emoji entry.
# Runs main.py twice into two different output dirs and requires
# byte-identical entry.txt. The program only copies one fixed emoji,
# so any difference would mean clock/randomness dependence.
set -e
HERE=$(dirname "$0")
TMP1=$(mktemp -d)
TMP2=$(mktemp -d)
MAKEFUN_OUTPUT_DIR="$TMP1" python3 "$HERE/main.py"
MAKEFUN_OUTPUT_DIR="$TMP2" python3 "$HERE/main.py"
cmp "$TMP1/entry.txt" "$TMP2/entry.txt"
cmp "$TMP1/entry.txt" "$HERE/entry.txt"
rm -rf "$TMP1" "$TMP2"
echo PASS
