#!/usr/bin/env bash
# Scans every tracked text file for data that must not be public.
# The scan does not read binary files (fonts, PNG images).
# Exit code 0: no finding. Exit code 1: one finding or more.
#
#   scripts/check-public.sh              scan the files in the git index
#   scripts/check-public.sh --self-test  prove that each rule finds a bad sample
set -u
script=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")

if [ "${1:-}" = --self-test ]; then
  # Each sample must make the scan fail. The samples are made here, at run time.
  tok=$(printf 'A%.0s' 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24)
  bad=(
    'see /tm''p/x' 'see /sr''v/x' 'see /hom''e/x' 'see /User''s/x' 'see C:\User''s\x' 'see /roo''t/x'
    'see /mn''t/x' 'see /va''r/lib/x' 'see ~''/notes' 'cd ~''/work'
    'host p''1 here' 'host P''1 here' 'the Job''VM name'
    'ip 10.''0.0.5' 'ip 172.''16.4.1' 'ip 172.''31.255.9' 'ip 192.''168.1.20'
    "gh""p_$tok" "gh""o_$tok" "gh""s_$tok" "github""_pat_$tok"
    'mail someone@example.org' '@import url(https://fonts.googleapis.com/css)'
  )
  good=(
    'mail noreply@github.com' 'ip 172.15.0.1 and 11.0.0.1 and 192.169.0.1' 'uses: pitcrew-ci/action@v0'
    'the group1 and the map1 names' 'a/~/b' 'path d="M10.5 3.2L172.2 16.5"'
  )
  tmp=$(mktemp -d) || exit 1
  trap 'rm -rf "$tmp"' EXIT
  err=0
  for s in "${bad[@]}"; do
    printf '%s\n' "$s" > "$tmp/sample.txt"
    if CHECK_PUBLIC_DIR=$tmp "$script" > /dev/null; then echo "SELF-TEST FAIL: not found: $s"; err=1; fi
  done
  for s in "${good[@]}"; do
    printf '%s\n' "$s" > "$tmp/sample.txt"
    if ! CHECK_PUBLIC_DIR=$tmp "$script" > /dev/null; then echo "SELF-TEST FAIL: false finding: $s"; err=1; fi
  done
  [ "$err" -eq 0 ] || exit 1
  echo "SELF-TEST PASS: ${#bad[@]} bad samples found, ${#good[@]} good samples clean"
  exit 0
fi

if [ -n "${CHECK_PUBLIC_DIR:-}" ]; then
  cd "$CHECK_PUBLIC_DIR" || exit 1
  grep_files=(git grep --no-index -I)     # the self-test scans a folder that is not a repository
  count() { ls | wc -l; }
else
  cd "$(git rev-parse --show-toplevel)" || exit 1
  grep_files=(git grep --cached -I)
  count() { git ls-files | wc -l; }
fi

fail=0
scan() { # scan LABEL GREP_OPTIONS PATTERN [PATHSPEC...]
  local label=$1 opts=$2 pattern=$3
  shift 3
  local hits
  hits=$("${grep_files[@]}" -n $opts -e "$pattern" -- "$@" | cut -c1-200)
  if [ -n "$hits" ]; then
    echo "FAIL: $label"
    echo "$hits"
    fail=1
  fi
}

# This file holds the patterns, so the scan does not read it.
self=':!scripts/check-public.sh'

scan 'local path' -E '/(tmp|srv|home|Users|root|mnt)/|/var/lib/|[A-Za-z]:\\Users' . "$self"
scan 'path in a home folder' -E '(^|[^A-Za-z0-9_.~/-])~/' . "$self"
scan 'host name' -wiE 'p1' . "$self"
scan 'private name' -iE 'jobvm' . "$self"
scan 'private IPv4 address' -E '(^|[^0-9.])(10\.[0-9]{1,3}|172\.(1[6-9]|2[0-9]|3[01])|192\.168)\.[0-9]{1,3}\.[0-9]{1,3}([^0-9.]|$)' . "$self"
scan 'access token' -E '(gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}' . "$self"
scan 'font request to Google in a file that is not a README' -E 'fonts\.googleapis\.com' . "$self" ':!*README.md'

# An e-mail address. Only noreply@ addresses are permitted.
mails=$("${grep_files[@]}" -n -o -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}' -- . "$self" \
  | grep -v -E ':noreply@[^:]*$' | cut -c1-200)
if [ -n "$mails" ]; then
  echo 'FAIL: e-mail address'
  echo "$mails"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  exit 1
fi
echo "PASS: $(count) tracked files, no finding"
