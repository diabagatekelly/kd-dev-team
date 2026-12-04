#!/bin/sh
# The audit record: this project's conversations, kept only where the user said so for the session.
#
#   audit.sh state            for the startup report: whether a record is kept, and what to ask
#   audit.sh on | off         the user's answer for this session, where the project is worked on
#   audit.sh start            a new session: back to off, so every session is asked (run by a hook)
#   audit.sh keep             the end of a turn: where the answer is on, this session's conversation
#                             is copied to the record (run by a hook, which gives it on its input)
#   audit.sh to LINK|FOLDER   on the user's own machine: where records are sent, a private
#                             repository of theirs or a folder
#   audit.sh fetch            on the user's own machine, in the project's folder: the record kept
#                             on this machine, and the one in the project's VM where there is one,
#                             are copied to that place; a repository is committed and pushed
#   audit.sh read [FOLDER]    what a record holds, a session a line
#
# Off unless the user says on, every session: a conversation holds everything said and read
# in it. The record stays where it was kept (inside the VM, or in this plugin's own folder on
# the user's machine, a project's apart from another's) until the user fetches it, and goes
# nowhere but the place they named. A repository that is known to be public is refused. Exit 3 on a refusal.
set -u

say() { printf '%s\n' "$*"; }
refuse() { say "- REFUSED: $*"; exit 3; }
HERE=$(cd "$(dirname "$0")" && pwd)
STORE="$HOME/.kd-dev-team"
inside() { [ "$(sh "$HERE/machine.sh" where)" = inside ]; }
# Inside the VM, which holds one project: the answer and the record. On the user's own machine a
# project's are kept apart from another's, under the name its VM would have.
if inside; then KEPT="$STORE/audit"; else KEPT="$STORE/audit-of/$(sh "$HERE/machine.sh" name)"; fi
VM_HOME="${KD_VM_HOME:-/home/agent}"      # the VM tool's own user, as seen from outside
TO="$STORE/audit-to"                      # on the user's machine: where records are sent
CLONE="$STORE/audit-repository"
HOLDS="a conversation holds everything said and read in it"
on() { [ -f "$KEPT/on" ]; }
# A second reader is a session of its own, started by a stage's script: it is not the user's session, and its start
# and its end change nothing of the record (met in the owner's own session, 2026-12-03: the first reader's start
# switched the record off, three hours before the session ended, and nothing said so).
reader() { [ -n "${KD_READER_SESSION:-}" ]; }

case "$(say "${1:-state}" | tr 'A-Z' 'a-z')" in
  state)
    if inside; then
      if on; then
        say "- a record of this session is kept (the audit record): its conversation, copied at the end of every turn to $KEPT in this VM. Told to stop keeping it: sh \"$HERE/audit.sh\" off"
      else
        say "- no record of this session is kept (the audit record: the session's conversation, kept in this VM until the user fetches it to a private place of their own; $HOLDS). Ask the user at the start of every session, with whatever else is asked, whether to keep one this time; it is off unless they say yes. On a yes: sh \"$HERE/audit.sh\" on"
      fi
      say "- a record is fetched by the user, on their own machine: in a session started in the project's folder there, they ask for the audit record"
    else
      if on; then
        say "- a record of this session is kept (the audit record): its conversation, copied at the end of every turn to $KEPT on this machine. Told to stop keeping it: sh \"$HERE/audit.sh\" off"
      else
        say "- no record of this session is kept (the audit record: the session's conversation, kept on this machine until the user asks for it to be sent to a private place of their own; $HOLDS). Ask the user at the start of every session, with whatever else is asked, whether to keep one this time; it is off unless they say yes. On a yes: sh \"$HERE/audit.sh\" on"
      fi
      if [ -s "$TO" ]; then say "- audit records are sent to the $(cat "$TO")"
      else say "- nowhere is named yet for audit records: asked for one, ask the user for the link of a private repository of theirs, or a folder, then: sh \"$HERE/audit.sh\" to LINK-OR-FOLDER"; fi
      say "- asked for the audit record: this project's record (kept here, and in its VM where there is one) is sent there with: sh \"$HERE/audit.sh\" fetch (and read with: sh \"$HERE/audit.sh\" read)"
    fi ;;
  on|true|yes|1)
    mkdir -p "$KEPT/transcripts" && : > "$KEPT/on" || refuse "the record's folder ($KEPT) could not be made"
    if inside; then say "audit: on for this session; its conversation is copied to $KEPT at the end of every turn. Where it goes from this VM (a private repository of the user's, by its link, or a folder) is asked once on their own machine, the first time they ask there for the audit record: nothing leaves the VM before that"
    else say "audit: on for this session; its conversation is copied to $KEPT at the end of every turn. It goes nowhere else until the user asks for the audit record; where it is sent then (a private repository of theirs, by its link, or a folder) is asked once"; fi ;;
  off|false|no|0)
    # What this session already copied goes too: off means no record of it.
    if [ -s "$KEPT/this" ]; then rm -rf "$KEPT/transcripts/$(cat "$KEPT/this")" "$KEPT/transcripts/$(cat "$KEPT/this" | sed 's/\.jsonl$//')" 2>/dev/null; fi
    rm -f "$KEPT/on" "$KEPT/this" 2>/dev/null
    say "audit: off; no record of this session is kept" ;;
  start) reader || rm -f "$KEPT/on" "$KEPT/this" 2>/dev/null; exit 0 ;;
  keep)
    # Never fails and says nothing: a turn's end is not held up by its record.
    on || exit 0
    reader && exit 0
    from=$(sed -n 's/.*"transcript_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)
    [ -n "$from" ] && [ -f "$from" ] || exit 0
    name=$(basename "$from")
    { mkdir -p "$KEPT/transcripts" && cp "$from" "$KEPT/transcripts/$name" && say "$name" > "$KEPT/this"; } 2>/dev/null
    # What the session handed to others (its subagents) is kept beside it.
    beside="${from%.jsonl}"
    [ ! -d "$beside" ] || cp -R "$beside" "$KEPT/transcripts/" 2>/dev/null
    exit 0 ;;
  to)
    inside && refuse "where records are sent is named on the user's own machine, not in the VM"
    where=${2:-}
    [ -n "$where" ] || refuse "no place was named: the link of a private repository, or a folder"
    mkdir -p "$STORE" || refuse "$STORE could not be made"
    case "$where" in
      *://*|git@*)
        command -v git >/dev/null 2>&1 || refuse "git is not installed: a repository cannot be used"
        # A repository known to be public is refused; one the tracker's tool cannot read is taken at the user's word.
        open=""
        case "$where" in *github.com*) open=$(gh repo view "$where" --json isPrivate -q .isPrivate 2>/dev/null) ;; esac
        [ "$open" != false ] || refuse "$where is a public repository: $HOLDS, so a record goes only to a private one"
        if [ -d "$CLONE/.git" ]; then
          [ "$(git -C "$CLONE" config remote.origin.url)" = "$where" ] \
            || refuse "records already go to another repository ($(git -C "$CLONE" config remote.origin.url)), cloned at $CLONE: that folder is the user's to move away first"
        else
          said=$(git clone -q "$where" "$CLONE" 2>&1) || refuse "the repository could not be cloned: $said"
        fi
        say "repository $where (cloned at $CLONE)" > "$TO"
        [ "$open" = true ] || say "- whether $where is private could not be checked: it is taken at the user's word" ;;
      *)
        mkdir -p "$where" 2>/dev/null || refuse "the folder $where could not be made"
        say "folder $(cd "$where" && pwd -P)" > "$TO" ;;
    esac
    say "audit records are sent to the $(cat "$TO")" ;;
  fetch)
    inside && refuse "a record is fetched from the user's own machine, not from inside the VM"
    [ -s "$TO" ] || refuse "nowhere is named for audit records: ask the user for the link of a private repository of theirs, or a folder, then: sh \"$HERE/audit.sh\" to LINK-OR-FOLDER"
    vm=$(sh "$HERE/machine.sh" name)
    project=$(basename "$(git rev-parse --show-toplevel 2>/dev/null || pwd -P)")
    case "$(cat "$TO")" in repository*) base=$CLONE; kind=repository ;; *) base=$(sed 's/^folder //' "$TO"); kind=folder ;; esac
    [ -d "$base" ] || refuse "the place records are sent to is gone ($base): name it again"
    got=$(mktemp -d) || refuse "no folder to fetch into"
    # What was kept on this machine, then what the project's VM holds, where there is one: either is a record.
    mkdir -p "$got/transcripts"
    [ ! -d "$KEPT/transcripts" ] || cp -R "$KEPT/transcripts/." "$got/transcripts/" 2>/dev/null
    said="the VM tool is not installed"
    if command -v sbx >/dev/null 2>&1; then
      from=$(mktemp -d) && said=$(sbx cp "$vm:$VM_HOME/.kd-dev-team/audit/transcripts" "$from" 2>&1) && cp -R "$from/transcripts/." "$got/transcripts/" 2>/dev/null
      rm -rf "$from"
    fi
    [ -n "$(find "$got/transcripts" -name '*.jsonl' 2>/dev/null | head -1)" ] \
      || { rm -rf "$got"; refuse "there is no record of this project to send: none was kept on this machine ($KEPT), and nothing could be fetched from a VM $vm ($said)"; }
    mkdir -p "$base/$project/transcripts" && cp -R "$got/transcripts/." "$base/$project/transcripts/" \
      || { rm -rf "$got"; refuse "the record could not be written to $base/$project"; }
    rm -rf "$got"
    count=$(find "$base/$project/transcripts" -maxdepth 1 -name '*.jsonl' | wc -l | tr -d ' ')
    say "- the record of $project: $count conversations in $base/$project/transcripts"
    if [ "$kind" = repository ]; then
      cd "$base" || exit 3
      git add -- "$project" >/dev/null 2>&1
      if git diff --cached --quiet 2>/dev/null; then say "- nothing new since the last time: nothing committed or pushed"
      elif said=$(git commit -q -m "Record of $project: $count conversations" 2>&1); then
        if said=$(git push -q 2>&1); then say "- committed and pushed to $(git config remote.origin.url)"
        else say "- committed in $base, and not pushed: $said"; fi
      else say "- not committed: $said"; fi
    fi ;;
  read)
    folder=${2:-}
    if [ -z "$folder" ]; then
      if inside; then folder=$KEPT/transcripts
      else
        if [ -s "$TO" ]; then case "$(cat "$TO")" in repository*) folder=$CLONE ;; *) folder=$(sed 's/^folder //' "$TO") ;; esac
        elif [ -d "$KEPT/transcripts" ]; then folder=$KEPT/transcripts
        else refuse "nowhere is named for audit records, none is kept on this machine, and no folder was given"; fi
      fi
    fi
    # The reader is Python's: named python3 on most machines, python on some (Windows).
    for python in python3 python; do
      ! command -v "$python" >/dev/null 2>&1 || exec "$python" -I "$HERE/audit_read.py" "$folder"
    done
    refuse "Python is not installed: the record cannot be read here" ;;
  *) refuse "the audit option is '$1', neither on nor off" ;;
esac
