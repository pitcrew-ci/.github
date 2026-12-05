#!/usr/bin/env bash
# Scans every tracked text file for data that must not be public.
# The scan does not read binary files (fonts, PNG images).
# Exit code 0: no finding. Exit code 1: one finding or more.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1

fail=0
scan() { # scan LABEL GREP_OPTIONS PATTERN [PATHSPEC...]
  local label=$1 opts=$2 pattern=$3
  shift 3
  local hits
  hits=$(git grep --cached -I -n $opts -e "$pattern" -- "$@" | cut -c1-200)
  if [ -n "$hits" ]; then
    echo "FAIL: $label"
    echo "$hits"
    fail=1
  fi
}

# This file holds the patterns, so the scan does not read it.
self=':!scripts/check-public.sh'

scan 'local path' -E '/(tmp|srv|home)/' . "$self"
scan 'host name' -wE 'p1' . "$self"
scan 'private name' -iE 'jobvm' . "$self"
scan 'font request to Google in a file that is not a README' -E 'fonts\.googleapis\.com' . "$self" ':!*README.md'

# An e-mail address. Only noreply@ addresses are permitted.
mails=$(git grep --cached -I -n -o -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}' -- . "$self" \
  | grep -v -E ':noreply@[^:]*$' | cut -c1-200)
if [ -n "$mails" ]; then
  echo 'FAIL: e-mail address'
  echo "$mails"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  exit 1
fi
echo "PASS: $(git ls-files | wc -l) tracked files, no finding"
