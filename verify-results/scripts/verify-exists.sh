#!/usr/bin/env bash
# verify-exists.sh <path> [<path>...] - proof that delivered files landed on disk.
# Prints 'VERIFIED: <path> (<bytes> bytes)' per existing file; exits 1 listing MISSING ones.
# Run after writing any delivery or media file, before telling the user it is attached.
if [ "$#" -eq 0 ]; then
  echo "usage: bash verify-exists.sh <path> [<path>...]" >&2
  exit 2
fi
fail=0
for p in "$@"; do
  if [ -f "$p" ]; then
    printf 'VERIFIED: %s (%s bytes)\n' "$p" "$(wc -c < "$p")"
  else
    printf 'MISSING: %s\n' "$p"
    fail=1
  fi
done
exit $fail
