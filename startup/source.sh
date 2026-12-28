#!/bin/sh
# A file of the user's (a sheet, an export) stays where it is, on their own machine. This script is
# run there: it prints the file's shape and never a cell, and it finds where a value of the file has
# been written down, saying where and never what.
#
#   source.sh describe FILE [SHEET]  the file's columns, how many rows, what kind of cell each column holds
#   source.sh scan FILE FOLDER [SHEET] [--since REF]  each place in FOLDER where a value of FILE is written: the file, the line
#                                  and the column the value is from (with --since, in the lines added since the commit REF and in the files git does not track yet
#                                  alone, as a redraw during a build changes them). Exit 1 when any is found.
#
# Reads delimited text (.csv, .tsv, .txt) and a workbook as a spreadsheet program saves it (.xlsx),
# one sheet of it: the only one, or the one named. Exit 3 with a line starting "REFUSED" when it cannot
# read the file: a file that could not be read is never reported as "nothing found".
set -u

say() { printf '%s\n' "$*"; }
refuse() { say "- REFUSED: $*"; exit 3; }

HERE=$(cd "$(dirname "$0")" && pwd)
# The reader is Python's: named python3 on most machines, python on some (Windows).
reader() {
  for python in python3 python; do
    ! command -v "$python" >/dev/null 2>&1 || { "$python" -I "$HERE/source.py" "$@"; return $?; }
  done
  say "- REFUSED: Python is not installed: the file cannot be read here"; return 3
}

readable() {
  [ -n "${1:-}" ] || refuse "no file was named"
  [ -f "$1" ] && [ -r "$1" ] || refuse "the file $1 cannot be read"
}

describe() {
  readable "${1:-}"
  out=$(reader describe "$@") || { say "$out"; exit 3; }
  say "- source: $(basename "$1")${2:+, sheet \"$2\"} (read where it is; no cell is printed, only the names of its columns)"
  say "$out"
}

scan() {
  readable "${1:-}"
  [ -d "${2:-}" ] || refuse "the folder ${2:-} cannot be read"
  since=""; sheet="${3:-}"
  case "$sheet" in --since) since="${4:-}"; sheet="" ;; esac
  [ "${4:-}" != --since ] || since="${5:-}"
  values=$(reader values "$1" ${sheet:+"$sheet"}) || { say "$values"; exit 3; }
  for tool in find grep xargs awk; do
    command -v "$tool" >/dev/null 2>&1 || refuse "this machine has no $tool, so nothing could be scanned"
  done
  # The lines read, as `file<TAB>line<TAB>text`: every line of every text file of the folder but what git keeps for itself; or, with
  # `--since REF` (a redraw during a build), only the lines added since REF, and every line of each file git does not track yet: a diff
  # names no such file, and a scan before a plan's pull request left out the whole new slice folder and passed (real use, 2026-12-27).
  # What git is told to ignore is not read: it is never committed. The values go in by the environment, so no value is ever an argument
  # or a file on disk.
  if [ -n "$since" ]; then
    records=$(cd "$2" && git diff -U0 --no-color "$since" -- . 2>/dev/null | awk '
      /^\+\+\+ / { file = substr($0, 5); sub(/^b\//, "", file); next }
      /^@@/ { split($3, at, ","); line = substr(at[1], 2) + 0; next }
      /^\+/ { printf "%s\t%d\t%s\n", file, line, substr($0, 2); line++ }') \
      || refuse "git could not say what changed in ${2} since $since"
    new=$(cd "$2" && under=$(git rev-parse --show-prefix 2>/dev/null) && git -c core.quotepath=off ls-files --others --exclude-standard -- . 2>/dev/null \
      | while IFS= read -r file; do
          case "$file" in (pages/*|*/pages/*) continue ;; esac   # an opening bracket too: an older bash reads a lone `)` as the end of `$(`
          grep -Iq . "$file" 2>/dev/null || continue
          NAME="$under$file" awk '{ printf "%s\t%d\t%s\n", ENVIRON["NAME"], FNR, $0 }' "$file" 2>/dev/null
        done) || refuse "git could not say which files of ${2} it does not track yet"
    records=$(printf '%s\n%s\n' "$records" "$new")
  else
    records=$(cd "$2" && find . -type f ! -path './.git/*' ! -path '*/.git/*' ! -path '*/pages/*' ! -path './pages/*' -exec grep -Il . {} + 2>/dev/null \
      | sed 's|^\./||' | sort | xargs awk '{ printf "%s\t%d\t%s\n", FILENAME, FNR, $0 }' 2>/dev/null)
  fi
  found=$(printf '%s\n' "$records" | VALUES="$values" awk -F'\t' '
      # A value that is one part of a technical name, joined to the rest by a dot or a colon (a host, `playwright.download.prss.microsoft.com`;
      # a module, `node:crypto`), is no find: a dot or a colon is no word boundary there. A slash is: a path may hold a name of the owner.
      function in_a_name(line, start, size,    first, last, token) {
        first = start; last = start + size - 1
        while (first > 1 && substr(line, first - 1, 1) ~ /[a-z0-9.:_-]/) first--
        while (last < length(line) && substr(line, last + 1, 1) ~ /[a-z0-9.:_-]/) last++
        token = substr(line, first, last - first + 1); sub(/^[.:_-]+/, "", token); sub(/[.:_-]+$/, "", token)
        return length(token) > size && token ~ /[a-z0-9][.:][a-z0-9]/
      }
      BEGIN {
        n = split(ENVIRON["VALUES"], lines, "\n")
        for (i = 1; i <= n; i++) { tab = index(lines[i], "\t"); if (tab) { column[i] = substr(lines[i], 1, tab - 1); value[i] = substr(lines[i], tab + 1) } }
      }
      NF >= 3 {
        text = $0; sub(/^[^\t]*\t[^\t]*\t/, "", text); line = tolower(text)
        for (i = 1; i <= n; i++) {
          if (value[i] == "") continue
          rest = line; at = 0
          while ((p = index(rest, value[i])) > 0) {
            before = (at + p == 1) ? "" : substr(line, at + p - 1, 1)
            after = substr(line, at + p + length(value[i]), 1)
            if (before !~ /[a-z0-9]/ && after !~ /[a-z0-9]/ && !in_a_name(line, at + p, length(value[i]))) {
              key = $1 SUBSEP $2 SUBSEP column[i]
              if (!(key in said)) { said[key] = 1; printf "- %s line %d: a value of column \"%s\"\n", $1, $2, column[i] }
              break
            }
            at += p; rest = substr(line, at + 1)
          }
        }
      }' 2>/dev/null)
  if [ -n "$found" ]; then
    say "$found"
    say "- $(say "$found" | wc -l | tr -d ' ') place(s) hold a value of $(basename "$1"): each is rewritten with an invented value, or allowed by the user in so many words"
    exit 1
  fi
  say "- no value of $(basename "$1") is written in $2${since:+ in what changed since $since and in the files git does not track yet}"
}

case "${1:-}" in
  describe) shift; describe "$@" ;;
  scan) scan "${2:-}" "${3:-}" "${4:-}" "${5:-}" "${6:-}" ;;
  *) sed -n '6,9p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
