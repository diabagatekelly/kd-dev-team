#!/bin/sh
# Keeping the planning as it goes: the planning folder committed inside the project's VM, and a pause.
#
#   keep.sh commit     commit what changed in the planning folder, on the planning branch; says nothing
#                      and does nothing where there is nothing to commit. Run by a hook at the end of
#                      every turn, so each finished stage, and a handoff, is a commit.
#   keep.sh pause      after the session wrote the handoff: add how to stop the VM and how to come back,
#                      commit, and print both commands for the user
#   keep.sh state      one line for the startup report: whether there is an address to commit as, and
#                      a handoff left by a pause
#
# Commits only inside the project's VM, a private copy where a branch can be taken without anyone's
# work being moved: there it commits the planning folder and the project's .gitignore and nothing
# else, never to the default branch but for the first commit of a repository that has none, and
# sends nothing anywhere. On the user's own machine the documents are files of their own folder and
# their branch is theirs: nothing is committed as it goes (decision 79). Either way the plan's own
# command later puts the planning on a branch of the slice's name and opens its pull request.
set -u

say() { printf '%s\n' "$*"; }
HERE=$(cd "$(dirname "$0")" && pwd)
# A session's own shell has no data folder named (only a hook has): the startup hook keeps its path.
[ -n "${CLAUDE_PLUGIN_DATA:-}" ] || { [ -s "$HOME/.kd-dev-team/data-folder" ] && CLAUDE_PLUGIN_DATA=$(cat "$HOME/.kd-dev-team/data-folder") && export CLAUDE_PLUGIN_DATA; }
PAUSE="sh \"$HERE/keep.sh\" pause"
[ -z "${CLAUDE_PLUGIN_DATA:-}" ] || PAUSE="CLAUDE_PLUGIN_DATA=\"$CLAUDE_PLUGIN_DATA\" $PAUSE"
DRAFT=plan/drafting
HANDOFF=handoff.md

where=$(sh "$HERE/machine.sh" where)
[ "$where" = inside ] || [ "${1:-}" != commit ] || exit 0
dir=$(sh "$HERE/stage.sh" folder 2>/dev/null)
[ -n "$dir" ] && [ -d "$dir" ] || { [ "${1:-}" = commit ] && exit 0; say "- nothing to keep yet: the planning folder is not chosen"; exit 0; }
cd "$dir" && git rev-parse --show-toplevel >/dev/null 2>&1 || exit 0
planning=$(git rev-parse --show-prefix); planning=${planning%/}
cd "./$(git rev-parse --show-cdup)" || exit 0
[ -n "$planning" ] || exit 0
vm=$(sh "$HERE/machine.sh" name)

address() { [ -n "$(git config user.email)" ]; }
ASK="ask the user once for the address their commits carry (it is the stack's \`Commits as:\` too), then: git config user.email ADDRESS. Offer no address of theirs that they did not give here; where their code is on GitHub, say that it refuses a push carrying an address they keep private, and that its private address for them (NUMBER+NAME@users.noreply.github.com, on their GitHub email settings) avoids that"

# Prints nothing when it commits or has nothing to commit; one line when it cannot.
commit() {
  [ -n "$(git status --porcelain -- "$planning" 2>/dev/null)" ] || return 0
  address || { say "- not committed: this copy has no address to commit as: $ASK"; return 1; }
  [ -n "$(git config user.name)" ] || git config user.name "$(git config user.email | sed 's/@.*//')"
  current=$(git symbolic-ref -q --short HEAD) || { say "- not committed: this copy is on no branch"; return 1; }
  if ! git rev-parse -q --verify "HEAD^{commit}" >/dev/null 2>&1; then
    # The first commit of a repository that has none, on its default branch: what is never committed, and nothing else.
    if [ -f .gitignore ]; then git add -- .gitignore && git commit -q -m "Start of the repository: what is never committed" -- .gitignore
    else git commit -q --allow-empty -m "Start of the repository"; fi >/dev/null 2>&1 \
      || { say "- not committed: this copy cannot be written from here"; return 1; }
  fi
  case "$current" in
    plan/*) ;;
    *)
      # Only from the default branch: a branch of other work is never left by this script.
      default=$(git symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null | sed 's|^origin/||')
      others=$(git for-each-ref --format='%(refname:short)' refs/heads | grep -v -e "^$current\$" -e '^plan/' | head -1)
      case "$current" in "$default"|main|master) ;; *)
        [ -z "$others" ] || { say "- not committed: this copy is on the branch $current, which is not the default one: the planning is committed from the default branch or its own"; return 1; } ;;
      esac
      if git rev-parse -q --verify "refs/heads/$DRAFT" >/dev/null 2>&1; then git checkout -q "$DRAFT"; else git checkout -q -b "$DRAFT"; fi >/dev/null 2>&1 \
        || { say "- not committed: the planning branch ($DRAFT) could not be taken"; return 1; } ;;
  esac
  changed=$(git status --porcelain -uall -- "$planning" | cut -c4- | sed "s|^$planning/||" | awk -F/ '{ print (NF > 1 ? $1 "/" : $1) }' | sort -u | head -6 | tr '\n' ' ' | sed 's/ $//; s/ /, /g')
  git add -- "$planning" >/dev/null 2>&1 && git commit -q -m "Planning as it stands: $changed" -- "$planning" >/dev/null 2>&1 \
    || { say "- not committed: the planning folder could not be committed"; return 1; }
}

back() {
  [ "$where" = inside ] || { say "Coming back: a session started in this project's folder, then /kd-dev-team:start"; return 0; }
  say "Stopping the VM, in a terminal of the user's own machine (everything in it is kept): sbx stop $vm"
  say "Coming back, in a terminal of the user's own machine: sbx run --name $vm"
  say "Then, in the session that opens: /kd-dev-team:start"
}

case "${1:-}" in
  commit) commit; exit 0 ;;
  pause)
    [ -f "$planning/$HANDOFF" ] || { say "- REFUSED: there is no $planning/$HANDOFF: the handoff is written first (the stage in hand, each thing decided in it so far, what is still to ask)"; exit 3; }
    grep -q "^## Coming back" "$planning/$HANDOFF" || { printf '\n## Coming back\n\n'; back | sed 's/^/- /'; } >> "$planning/$HANDOFF"
    if [ "$where" != inside ]; then say "- paused: $planning/$HANDOFF holds the stage in hand, in the project's own folder; nothing else is needed to stop"
    elif said=$(commit); then say "- paused: $planning/$HANDOFF holds the stage in hand and is committed with the rest of the planning"
    else say "$said"; say "- paused, and not committed: $planning/$HANDOFF holds the stage in hand and is still in the VM, which keeps it when stopped"; fi
    back | sed 's/^/- /' ;;
  state)
    if [ "$where" != inside ]; then say "- the planning documents are files of the project's own folder, on the user's machine: nothing is committed as they are written, and no address is asked for now; the plan's own command commits them, on a branch of the slice's name, when its pull request is opened"
    elif address; then say "- the planning is committed as it goes, on a branch of its own in this VM ($DRAFT until the plan names it)"
    else say "- the planning is not committed yet: this copy has no address to commit as: $ASK"; fi
    say "- told to stop or pause: write $planning/$HANDOFF (the stage in hand; each thing decided in it so far, in the user's words; what is still to ask), then: $PAUSE"
    # The handoff is shown whole, here: a session trusts the report and opens no file of the project to check it.
    [ ! -f "$planning/$HANDOFF" ] || {
      say "- a handoff is here from a pause ($planning/$HANDOFF): the stage in hand goes on from it, asking again nothing it settles; it is deleted once that stage's document is written. It says:"
      sed -e '/^## Coming back/,$d' -e '/^[[:space:]]*$/d' -e 's/^/    | /' "$planning/$HANDOFF" | head -80
    } ;;
  *) sed -n '4,10p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
