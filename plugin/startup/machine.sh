#!/bin/sh
# Where a session works, for the startup report.
#
#   machine.sh here             the startup report's lines: the project is planned here, and where it is built
#
# A project is planned where the session is (decision 79): planning writes documents and runs this plugin's
# own scripts, and installs and builds nothing. A build runs in a git worktree of the project, beside it.
set -u

say() { printf '%s\n' "$*"; }

case "${1:-}" in
  here)
    say "- this session is on the user's own machine, in the project's own folder: the project is planned here"
    say "- while a project is planned, only its planning folder is written (and what a stage's own text names): no code is written, nothing is installed and nothing is built here. A build runs in a git worktree of the project, beside it, made then with the user's yes" ;;
  *) sed -n '4p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
