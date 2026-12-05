#!/bin/sh
# The plan's pull request: a slice's planning documents put on a branch of their own, sent to the
# project's remote and opened as one pull request whose text is the plan as drawn. Run again, it
# says where things stand: open (its text brought up to date), or merged.
#
#   open.sh SLICE-FOLDER      for example planning/slice-001, from inside the project
#
# It commits the planning folder and the project's .gitignore and nothing else; never to the default
# branch, but for the first commit of a repository that has none; it sends that one branch and never
# forces. It runs the same inside the project's VM and on the user's own machine: where this machine
# cannot send, it says the command for theirs. Exit 3 with a line starting "REFUSED" when it cannot
# go on.
set -u

say() { printf '%s\n' "$*"; }
refuse() { say "- REFUSED: $*"; exit 3; }
first() { say "$1" | head -1; }
SELF="sh \"$(cd "$(dirname "$0")" && pwd)/open.sh\""
# A remote that asks who is there is never waited on: it answers, or it is said.
GIT_TERMINAL_PROMPT=0; export GIT_TERMINAL_PROMPT

given=${1:-}
[ -n "$given" ] || refuse "no folder of a slice was named"
# A path that does not begin at the root is taken from where the shell is: one that has moved into the planning folder finds nothing.
[ -d "$given" ] || refuse "there is no folder '$given' from where this shell is ($(pwd)): nothing is missing of the plan for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path"
slice=$(cd "$given" && pwd -P)
name=$(basename "$slice")
last() { ls "$slice"/[0-9]*_"$1" 2>/dev/null | tail -1; }
plan=$(last plan.md); list=$(last owner-list.md); ready=$(last ready.md)
[ -n "$plan" ] && [ -n "$list" ] && [ -n "$ready" ] || refuse "the plan of $name is not drawn: it is drawn first, by its own command, and no pull request is opened by hand"
# The drawing carries the mark of readiness's drawing and the list as they stand, as the stage script reads it.
mark=$(cat "$ready" "$list" | cksum | awk '{ print $1 }')
stamp=$(grep "drawn from: $mark; left: " "$plan" | head -1)
[ -n "$stamp" ] || refuse "readiness or the list changed after the plan of $name was drawn: it is drawn again first"
case "$stamp" in *"no pull request"*)
  say "- no pull request for the plan of $name, at the user's word: it goes with the pull request of what is built from it"; exit 0 ;;
esac

cd "$slice" || refuse "cannot read $slice"
git rev-parse --show-toplevel >/dev/null 2>&1 || refuse "this project has no repository: where its code is kept is the stack's to settle, under its \`## Repository\`"
inslice=$(git rev-parse --show-prefix); inslice=${inslice%/}
cd .. && planning=$(git rev-parse --show-prefix) && planning=${planning%/} && cd "./$(git rev-parse --show-cdup)" || refuse "cannot read the project of $slice"
[ -n "$planning" ] || refuse "the planning folder is the project itself: a plan's pull request carries the planning folder and nothing else"
title=$(sed -n '1s/^# //p' "$plan")
branch="plan/$name"

remote=""; git remote get-url origin >/dev/null 2>&1 && remote=origin
# Inside a VM, origin is the VM tool's own read-only copy of the user's folder: no code host, and nothing is sent to it.
case "$(git remote get-url origin 2>/dev/null)" in "${KD_VM_MARK:-/run/sandbox}/source"|"${KD_VM_MARK:-/run/sandbox}/source/") remote="" ;; esac
[ -z "$remote" ] || git fetch -q origin >/dev/null 2>&1 || :
known() { git rev-parse -q --verify "$1^{commit}" >/dev/null 2>&1; }
current=$(git symbolic-ref -q --short HEAD) || refuse "this copy is on no branch: a plan's pull request is made from the default branch"
born=yes; known HEAD || born=no
# A repository with no commit yet starts on the branch the stack names, not on whatever this machine's git calls a new one
# (the owner's own plan, 2026-12-03: the stack said main, and the repository began on master).
if [ "$born" = no ]; then
  named=$(last stack.md); [ -z "$named" ] || named=$(sed -n 's/^[-* ]*Branch:[ 	]*`\{0,1\}\([A-Za-z0-9._/-]*\).*/\1/p' "$named" | head -1)
  case "$current" in "$named"|plan/*) ;; *)
    if [ -n "$named" ] && { [ -z "$remote" ] || [ -z "$(git ls-remote --heads origin 2>/dev/null)" ]; }; then
      git symbolic-ref HEAD "refs/heads/$named" >/dev/null 2>&1 && current=$named
    fi ;;
  esac
fi

# The default branch: what the remote says, else what the stack wrote, else the usual names, else the one a new repository starts on.
default=$(git symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null | sed 's|^origin/||')
if [ -z "$default" ]; then
  stack=$(last stack.md)
  written=""; [ -z "$stack" ] || written=$(sed -n 's/^[-* ]*Branch:[ 	]*`\{0,1\}\([A-Za-z0-9._/-]*\).*/\1/p' "$stack" | head -1)
  for each in "$written" main master; do
    [ -n "$each" ] || continue
    if known "refs/remotes/origin/$each" || known "refs/heads/$each"; then default=$each; break; fi
  done
fi
[ -n "$default" ] || case "$current" in "$branch"|plan/drafting) ;; *) default=$current ;; esac
[ -n "$default" ] || refuse "cannot tell which branch is the default one: the stack says it under \`## Repository\`, as \`Branch:\`"
base=""
if known "refs/remotes/origin/$default"; then base="origin/$default"; elif known "refs/heads/$default"; then base=$default; fi

# Merged: the slice's folder is on the default branch as it stands here, squashed or not.
if [ -n "$base" ] && [ -z "$(git status --porcelain -- "$inslice" 2>/dev/null)" ] && git diff --quiet "$base" -- "$inslice" 2>/dev/null; then
  say "- merged: the plan of $name is on $default as it stands here; the planning of this slice is over"
  exit 0
fi

[ -n "$(git config user.email)" ] || refuse "this copy has no address to commit as: the stack's \`Commits as:\` is set first, with: git config user.email ADDRESS"
outside() { awk -v p="$planning/" 'index($0, p) != 1 && $0 != ".gitignore"'; }
# The planning was committed as it went, on a branch of its own: it takes the slice's name here.
if [ "$current" = plan/drafting ] && ! known "refs/heads/$branch"; then
  said=$(git branch -m "$branch" 2>&1) || refuse "the planning branch could not be given the slice's name ($(first "$said"))"
  current=$branch
fi
if [ "$current" != "$branch" ] && [ "$current" != "$default" ]; then
  refuse "this copy is on the branch $current, which is neither the default one ($default) nor the plan's ($branch): a plan's pull request carries no other work"
fi
if [ -n "$base" ]; then
  carried=$(git diff --name-only "$base...HEAD" 2>/dev/null | outside)
  [ -z "$carried" ] || refuse "the branch $current carries work that is not the plan's and is not on $default yet ($(first "$carried"), $(say "$carried" | wc -l | tr -d ' ') files): a plan's pull request carries no code, and nothing of it is moved from here"
fi

if [ "$born" = no ]; then
  # The first commit of a repository that has none: what is never committed, and nothing else.
  if [ -n "$remote" ] && [ -n "$(git ls-remote --heads origin 2>/dev/null)" ]; then
    refuse "the remote already holds commits this copy does not: they are brought into this copy first, by the user"
  fi
  if [ -f .gitignore ]; then
    said=$(git add -- .gitignore 2>&1 && git commit -q -m "Start of the repository: what is never committed" -- .gitignore 2>&1)
  else
    said=$(git commit -q --allow-empty -m "Start of the repository" 2>&1)
  fi || refuse "this copy cannot be written from here ($(first "$said")): say so, and leave it"
  if [ -n "$remote" ]; then
    said=$(git push -q -u origin "$default" 2>&1) || refuse "this machine could not send to the remote ($(first "$said")); the user runs, in the project's folder on their own machine: $SELF $planning/$name"
  fi
fi

# A repository started inside the VM as the planning was committed (keep.sh) has its default branch here and not yet on
# the remote: it is sent first, since the pull request needs it to open into.
if [ "$born" = yes ] && [ -n "$remote" ] && ! known "refs/remotes/origin/$default" && known "refs/heads/$default" && [ -z "$(git ls-remote --heads origin 2>/dev/null)" ]; then
  said=$(git push -q -u origin "$default" 2>&1) || refuse "this machine could not send to the remote ($(first "$said")); the user runs, in the project's folder on their own machine: $SELF $planning/$name"
fi

if [ "$current" != "$branch" ]; then
  if known "refs/heads/$branch"; then said=$(git checkout -q "$branch" 2>&1); else said=$(git checkout -q -b "$branch" 2>&1); fi \
    || refuse "this copy cannot be written from here ($(first "$said")): say so, and leave it"
fi
set -- "$planning"; [ ! -f .gitignore ] || set -- "$planning" .gitignore
said=$(git add -- "$@" 2>&1) || refuse "this copy cannot be written from here ($(first "$said")): say so, and leave it"
if ! git diff --cached --quiet -- "$@"; then
  said=$(git commit -q -m "$title" -- "$@" 2>&1) || refuse "the plan could not be committed ($(first "$said"))"
fi
others=$(git status --porcelain 2>/dev/null | cut -c4- | outside | wc -l | tr -d ' ')
[ "$others" = 0 ] || say "- left out of the plan's pull request, and not touched: $others files changed or new outside $planning"

if [ -z "$remote" ]; then
  say "- the plan of $name is committed on the branch $branch; this project has no remote, so no pull request is opened"
  say "  merging it is the owner's, and nothing is built before: git checkout $default && git merge --no-ff $branch"
  exit 0
fi
said=$(git push -q -u origin "$branch" 2>&1) || refuse "this machine could not send the branch to the remote ($(first "$said")); the user runs, in the project's folder on their own machine: $SELF $planning/$name"
if ! command -v gh >/dev/null 2>&1; then
  say "- sent: the branch $branch is on the remote; the code host's tool (gh) is not on this machine"
  say "  the pull request is opened at the code host, from $branch into $default, titled \"$title\", its text the file $planning/$name/$(basename "$plan")"
  exit 0
fi
open=$(gh pr list --head "$branch" --state open --json number,url --jq '.[] | "#\(.number) \(.url)"' 2>/dev/null | head -1)
if [ -n "$open" ]; then
  said=$(gh pr edit "$branch" --title "$title" --body-file "$plan" 2>&1) || refuse "the code host did not take the plan's text ($(first "$said"))"
  say "- open: the plan's pull request $open, its text brought up to date"
else
  said=$(gh pr create --base "$default" --head "$branch" --title "$title" --body-file "$plan" 2>&1) || refuse "the code host did not open the pull request ($(first "$said")); the branch $branch is on the remote"
  say "- opened: the plan's pull request $(say "$said" | tail -1)"
fi
say "  merging it is the owner's, and nothing is built before; a comment on it is taken up at the stage whose it is, and this command run again"
