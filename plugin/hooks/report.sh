#!/bin/sh
# The startup report of this machine and project, then what to do with it.
# Run by the hook, and again by the start skill from a session's own shell, which is told neither
# where the plugin is nor where it keeps things: the first is read from this file's place, the
# second is kept by the hook where the shell can find it.
# A second reader is a session a stage's script starts, not the user's: it is given no report.
[ -z "${KD_READER_SESSION:-}" ] || exit 0
root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
# Kept for this copy of the plugin, named by the copy's own folder as `startup/allow.py` kept_for names it: two copies keep their data apart,
# and one file for the machine was moved by whichever session started last. The file of the whole machine is still written, for a shell
# that names the folder another way.
kept="$HOME/.kd-dev-team/data-folder"
own="$HOME/.kd-dev-team/data-folders/$(cd "$root" && pwd -P | LC_ALL=C sed 's/[^A-Za-z0-9]/-/g')"
if [ -n "${CLAUDE_PLUGIN_DATA:-}" ]; then
  { mkdir -p "$HOME/.kd-dev-team/data-folders" && printf '%s
' "$CLAUDE_PLUGIN_DATA" > "$own" && printf '%s
' "$CLAUDE_PLUGIN_DATA" > "$kept"; } 2>/dev/null || :
elif [ -s "$own" ]; then
  CLAUDE_PLUGIN_DATA=$(cat "$own"); export CLAUDE_PLUGIN_DATA
elif [ -f "$kept" ]; then
  CLAUDE_PLUGIN_DATA=$(cat "$kept"); export CLAUDE_PLUGIN_DATA
fi
# At startup the two are hooks of their own (`report`, then `table`): one hook's output over 10,000 characters
# reaches a session as a 2 KB preview and a file (met in the owner's own session: 11.1 KB, and the table never read).
[ "${1:-}" = table ] || sh "$root/startup/report.sh"
[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"
