#!/bin/sh
# A pause part-way through a stage, and what the startup report says of it.
#
#   keep.sh pause      after the session wrote the handoff: add how to come back, and print it for the user
#   keep.sh state      lines for the startup report: how the planning is kept, and a handoff left by a pause
#
# The documents are files of the project's own folder and the user's branch is theirs: nothing is committed as
# it goes (decision 79). The plan's own command later puts the planning on a branch of the slice's name and
# opens its pull request.
set -u

say() { printf '%s\n' "$*"; }
HERE=$(cd "$(dirname "$0")" && pwd)
# A session's own shell has no data folder named (only a hook has): the startup hook keeps its path.
# The path is kept for each copy of the plugin, named by the copy's own folder as `startup/allow.py` kept_for names it, and for the whole machine.
for kept in "$HOME/.kd-dev-team/data-folders/$(cd "$(dirname "$0")/.." && pwd -P | LC_ALL=C sed 's/[^A-Za-z0-9]/-/g')" "$HOME/.kd-dev-team/data-folder"; do
  [ -n "${CLAUDE_PLUGIN_DATA:-}" ] || { [ -s "$kept" ] && CLAUDE_PLUGIN_DATA=$(cat "$kept") && export CLAUDE_PLUGIN_DATA; } 2>/dev/null
done
PAUSE="sh \"$HERE/keep.sh\" pause"
[ -z "${CLAUDE_PLUGIN_DATA:-}" ] || PAUSE="CLAUDE_PLUGIN_DATA=\"$CLAUDE_PLUGIN_DATA\" $PAUSE"
HANDOFF=handoff.md

dir=$(sh "$HERE/stage.sh" folder 2>/dev/null)
[ -n "$dir" ] && [ -d "$dir" ] || { say "- nothing to keep yet: the planning folder is not chosen"; exit 0; }
cd "$dir" && git rev-parse --show-toplevel >/dev/null 2>&1 || exit 0
planning=$(git rev-parse --show-prefix); planning=${planning%/}
cd "./$(git rev-parse --show-cdup)" || exit 0
[ -n "$planning" ] || exit 0

back() { say "Coming back: a session started in this project's folder, then /kd-dev-team:start"; }

case "${1:-}" in
  pause)
    [ -f "$planning/$HANDOFF" ] || { say "- REFUSED: there is no $planning/$HANDOFF: the handoff is written first (the stage in hand, each thing decided in it so far, what is still to ask)"; exit 3; }
    grep -q "^## Coming back" "$planning/$HANDOFF" || { printf '\n## Coming back\n\n'; back | sed 's/^/- /'; } >> "$planning/$HANDOFF"
    say "- paused: $planning/$HANDOFF holds the stage in hand, in the project's own folder; nothing else is needed to stop"
    back | sed 's/^/- /' ;;
  state)
    say "- the planning documents are files of the project's own folder, on the user's machine: nothing is committed as they are written, and no address is asked for now; the plan's own command commits them, on a branch of the slice's name, when its pull request is opened"
    say "- told to stop or pause: write $planning/$HANDOFF (the stage in hand; each thing decided in it so far, in the user's words; what is still to ask), then: $PAUSE"
    # The handoff is shown whole, here: a session trusts the report and opens no file of the project to check it.
    [ ! -f "$planning/$HANDOFF" ] || {
      say "- a handoff is here from a pause ($planning/$HANDOFF): the stage in hand goes on from it, asking again nothing it settles; it is deleted once that stage's document is written. It says:"
      sed -e '/^## Coming back/,$d' -e '/^[[:space:]]*$/d' -e 's/^/    | /' "$planning/$HANDOFF" | head -80
    } ;;
  *) sed -n '4,5p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
