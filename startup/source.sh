#!/bin/sh
# A file of the user's (a sheet, an export) stays where it is, on their own machine. This script is
# run there, by a session planning there or by the user where the session is inside a VM: it prints
# the file's shape and never a cell, and it finds where a value of the file has been written down,
# saying where and never what.
#
#   source.sh describe FILE [SHEET]  the file's columns, how many rows, what kind of cell each column holds
#   source.sh scan FILE FOLDER [SHEET]  each place in FOLDER where a value of FILE is written: the file, the line
#                                  and the column the value is from. Exit 1 when any is found.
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
  values=$(reader values "$1" ${3:+"$3"}) || { say "$values"; exit 3; }
  for tool in find grep xargs awk; do
    command -v "$tool" >/dev/null 2>&1 || refuse "this machine has no $tool, so nothing could be scanned"
  done
  # Every text file of the folder but what git keeps for itself; the values go in by the
  # environment, so no value is ever an argument or a file on disk.
  found=$(cd "$2" && find . -type f ! -path './.git/*' ! -path '*/.git/*' ! -path '*/pages/*' ! -path './pages/*' -exec grep -Il . {} + 2>/dev/null | sed 's|^\./||' | sort \
    | VALUES="$values" xargs awk '
      # A value that is one part of a public host of three parts or more (a cell "Download" in `playwright.download.prss.microsoft.com`) is
      # no find: a dot is no word boundary inside a host. Met on a real plan: a public host stopped the session to ask leave.
      function in_a_host(line, start, size,    first, last, token, parts) {
        first = start; last = start + size - 1
        while (first > 1 && substr(line, first - 1, 1) ~ /[a-z0-9.-]/) first--
        while (last < length(line) && substr(line, last + 1, 1) ~ /[a-z0-9.-]/) last++
        token = substr(line, first, last - first + 1); sub(/^[.-]+/, "", token); sub(/[.-]+$/, "", token)
        return length(token) > size && split(token, parts, ".") >= 3 && parts[split(token, parts, ".")] ~ /^[a-z][a-z]+$/
      }
      BEGIN {
        n = split(ENVIRON["VALUES"], lines, "\n")
        for (i = 1; i <= n; i++) { tab = index(lines[i], "\t"); if (tab) { column[i] = substr(lines[i], 1, tab - 1); value[i] = substr(lines[i], tab + 1) } }
      }
      {
        line = tolower($0)
        for (i = 1; i <= n; i++) {
          if (value[i] == "") continue
          rest = line; at = 0
          while ((p = index(rest, value[i])) > 0) {
            before = (at + p == 1) ? "" : substr(line, at + p - 1, 1)
            after = substr(line, at + p + length(value[i]), 1)
            if (before !~ /[a-z0-9]/ && after !~ /[a-z0-9]/ && !in_a_host(line, at + p, length(value[i]))) {
              key = FILENAME SUBSEP FNR SUBSEP column[i]
              if (!(key in said)) { said[key] = 1; printf "- %s line %d: a value of column \"%s\"\n", FILENAME, FNR, column[i] }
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
  say "- no value of $(basename "$1") is written in $2"
}

case "${1:-}" in
  describe) shift; describe "$@" ;;
  scan) scan "${2:-}" "${3:-}" "${4:-}" ;;
  *) sed -n '5,7p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
