#!/bin/sh
# The startup report of this machine and project, then what to do with it.
# Run by the hook, and again by the start skill from a session's own shell, which is told neither
# where the plugin is nor where it keeps things: the first is read from this file's place, the
# second is kept by the hook where the shell can find it.
# A second reader is a session a stage's script starts, not the user's: it is given no report.
[ -z "${KD_READER_SESSION:-}" ] || exit 0
root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
kept="$HOME/.kd-dev-team/data-folder"
if [ -n "${CLAUDE_PLUGIN_DATA:-}" ]; then
  { mkdir -p "$HOME/.kd-dev-team" && printf '%s
' "$CLAUDE_PLUGIN_DATA" > "$kept"; } 2>/dev/null || :
elif [ -f "$kept" ]; then
  CLAUDE_PLUGIN_DATA=$(cat "$kept"); export CLAUDE_PLUGIN_DATA
fi
# At startup the two are hooks of their own (`report`, then `table`): one hook's output over 10,000 characters
# reaches a session as a 2 KB preview and a file (met in the owner's own session: 11.1 KB, and the table never read).
[ "${1:-}" = table ] || sh "$root/startup/report.sh"
[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"
