#!/bin/sh
# Which planning stage comes next, by the documents that exist in the project's planning folder.
#
#   stage.sh report            print the folder, the documents found and the next stage; changes nothing
#   stage.sh folder            print the planning folder's full path, or nothing where none is chosen
#   stage.sh remember FOLDER   record FOLDER, inside the project, as its planning folder (asked once per
#                              project); the folder is made if it is not there
#
# The folder is remembered outside the project, in the plugin's own data folder, keyed by the
# project's root. Exit 3 with a line starting "REFUSED" when it cannot go on.
set -u

say() { printf '%s\n' "$*"; }
refuse() { say "- REFUSED: $*"; exit 3; }

root=$(git rev-parse --show-toplevel 2>/dev/null) || root=$(pwd -P)
# A session runs the commands this script prints in a shell of its own, which is not told where the
# plugin keeps its data: each printed command carries it.
SELF="sh \"$(cd "$(dirname "$0")" && pwd)/stage.sh\""
[ -z "${CLAUDE_PLUGIN_DATA:-}" ] || SELF="CLAUDE_PLUGIN_DATA=\"$CLAUDE_PLUGIN_DATA\" $SELF"
# The page reader is in the plugin's research folder, beside this script's own.
PAGE="python3 \"$(cd "$(dirname "$0")" && pwd)/../research/page.py\""
# And the one that checks a slice's core and draws it, where this plugin has the core's text beside it (`skills/core`): a slice whose questions
# are not drawn yet goes there first. A copy of these scripts with no such text, as an earlier stage's tests run them, goes on to the questions as before.
CORE="python3 \"$(cd "$(dirname "$0")" && pwd)/../core/core.py\""
[ -f "$(dirname "$0")/../skills/core/SKILL.md" ] && [ -f "$(dirname "$0")/../core/core.py" ] || CORE=""
# The script that draws a slice's questions is beside it.
QUESTIONS="python3 \"$(cd "$(dirname "$0")" && pwd)/../questions/questions.py\""
# And the one that says which questions no answer settles yet, and draws the answers.
ANSWERS="python3 \"$(cd "$(dirname "$0")" && pwd)/../answers/answers.py\""
# And the one that sorts the tests the answers leave, runs one and keeps what it printed, and draws them.
OPEN="python3 \"$(cd "$(dirname "$0")" && pwd)/../openfacts/openfacts.py\""
[ -z "${CLAUDE_PLUGIN_DATA:-}" ] || OPEN="CLAUDE_PLUGIN_DATA=\"$CLAUDE_PLUGIN_DATA\" $OPEN"
# And the one that says what has no home in the design yet, refuses what does not hold, and draws it.
DESIGN="python3 \"$(cd "$(dirname "$0")" && pwd)/../designing/design.py\""
# And the one that says what no state of a screen shows yet, reads each page as written, and draws the screens.
SCREENS="python3 \"$(cd "$(dirname "$0")" && pwd)/../screens/screens.py\""
# And the one that serves the pages of the plan, so that the user opens them by a link in their own browser.
SHOW="python3 \"$(cd "$(dirname "$0")" && pwd)/../screens/show.py\""
# And the one that says what the slice forces that has no pick yet, refuses what does not hold, and draws the stack and the repository.
STACK="python3 \"$(cd "$(dirname "$0")" && pwd)/../stack/stack.py\""
# And the one that reads every stage's drawing together, says what does not hold across them, and draws whether the plan is ready.
READY="python3 \"$(cd "$(dirname "$0")" && pwd)/../readiness/readiness.py\""
# And the one that gathers what the plan leaves open, checks the story against the slice's own words, and draws the text of the plan's pull request.
PLAN="python3 \"$(cd "$(dirname "$0")" && pwd)/../plan/plan.py\""
# And the one that puts the plan on a branch of its own, sends it and opens its pull request, or says where that stands.
OPENPLAN="sh \"$(cd "$(dirname "$0")" && pwd)/../plan/open.sh\""
# And the one that steers the build of a slice whose plan is merged, where this plugin has the build's text beside it (`skills/conduct`).
BUILD="$(cd "$(dirname "$0")" && pwd)/../build/steer.py"
[ -f "$(dirname "$0")/../skills/conduct/SKILL.md" ] && [ -f "$BUILD" ] || BUILD=""
# And the one a slice's builder runs, where this plugin has the builder's text beside it (`skills/build`): a planned slice goes there (0.2.0).
BUILDER="$(cd "$(dirname "$0")" && pwd)/../build/build.py"
[ -f "$(dirname "$0")/../skills/build/SKILL.md" ] && [ -f "$BUILDER" ] || BUILDER=""
# And the page every planning stage holds to, in the plugin's shared folder beside the three the build's script names.
PLANNING_PAGE="$(cd "$(dirname "$0")" && pwd)/../shared/how-we-plan.md"
# And the note a planning session leaves for whoever improves this plugin, kept in the plugin's data folder and shown to the owner by no stage.
LEARN="$(cd "$(dirname "$0")" && pwd)/../learn/learn.py"
# A hook is told where the plugin keeps its data and a session's own shell is not: a folder remembered by one is
# found by the other (met in the owner's own session, 2026-12-03: the plugin was installed in a running session, the
# folder was remembered under the home folder, and every hook looked in the data folder and did nothing). The data
# folder the startup hook kept the path of is used where the shell names none; both places are read.
[ -n "${CLAUDE_PLUGIN_DATA:-}" ] || { [ -s "$HOME/.kd-dev-team/data-folder" ] && CLAUDE_PLUGIN_DATA=$(cat "$HOME/.kd-dev-team/data-folder") && export CLAUDE_PLUGIN_DATA; } 2>/dev/null
store="${CLAUDE_PLUGIN_DATA:-$HOME/.kd-dev-team}/planning-folders"
other="$HOME/.kd-dev-team/planning-folders"

inside() { case "$1" in /*|[A-Za-z]:*) say "$1" ;; *) say "$root/$1" ;; esac; }

remember() {
  [ -n "${1:-}" ] || refuse "no folder was named"
  # Given by its full path: the folder inside the project. Both paths are read the way this shell
  # writes them, since a full path on Windows may come as C:/... where the shell says /c/...
  case "$1" in /*|[A-Za-z]:*)
    above=$(cd "$(dirname "$1")" 2>/dev/null && pwd -P) && here=$(cd "$root" 2>/dev/null && pwd -P) || above=""
    case "${above:+$above/$(basename "$1")}" in "$here"/?*) full="$above/$(basename "$1")"; set -- "${full#"$here"/}" ;; esac ;;
  esac
  case "$1" in /*|[A-Za-z]:*|..|../*|*/..|*/../*) refuse "the planning folder is a folder inside the project: $1 is not" ;; esac
  mkdir -p "$(inside "$1")" || refuse "cannot make the folder $1 in $root"
  mkdir -p "$(dirname "$store")" || refuse "cannot write to $(dirname "$store")"
  [ -f "$store" ] || : > "$store"
  awk -F'\t' -v r="$root" '$1 != r' "$store" > "$store.new" && printf '%s\t%s\n' "$root" "$1" >> "$store.new" \
    && mv "$store.new" "$store" || refuse "cannot write to $store"
  say "- planning folder: $1 (recorded for $root)"
}

# One line per stage, in pipeline order (decision 36): its name, then the document that shows it
# was done. A document is found by its name; the number before it is its place in the order the
# folder's documents were made. The slice stage has two: the set of slices, then the chosen
# slice's own, in the folder of that slice's number in the set. Every stage after it is read there.
stages() {
  cat <<'STAGES'
problem|problem.md
scope map|scope-map*.md
requirements|requirements.md
the set of slices|slices*.md
slice|SLICE/slice.md
approach|SLICE/approach.md
research|SLICE/research/
core|SLICE/core.md
questions|SLICE/questions/
security|SLICE/security.md
answers|SLICE/answers.md
tests of open facts|SLICE/open-facts.md
design|SLICE/design.md
screens|SLICE/screens.md
stack and repository|SLICE/stack.md
readiness|SLICE/readiness.md
the stack proven|SLICE/proven.md
the owner's list|SLICE/owner-list.md
STAGES
}

# A research document as the questions were drawn from it: what the answers had looked up and what
# a test showed are added under headings of their own, and do not make the questions stale.
ADDED_LATER='^## (Looked up for the answers|Shown by a test)'
before_the_answers() {
  # Only a number is taken from awk, and the lines are then copied as they are: awk on Windows
  # rewrites the ends of lines, and the mark must be of the document's own bytes.
  keep=$(awk -v added="$ADDED_LATER" '$0 ~ added { found = 1; exit } $0 !~ /^[ \t\r]*$/ { last = NR } END { print (found ? last + 0 : -1) }' "$1")
  if [ "$keep" = -1 ]; then cat "$1"; elif [ "$keep" != 0 ]; then head -n "$keep" "$1"; fi
}

# What the answers leave for the stage after them: "@tests N" answers still a test, "@waiting N"
# decisions for the owner not yet taken.
LEFT='
function close_block() { if (kind == "test") tests++; if (kind == "owner" && !decided) waiting++; kind = ""; decided = 0 }
/^## A[0-9]+/ { close_block(); next }
/^Kind:/ { kind = tolower($0); sub(/^kind:[ \t]*/, "", kind); sub(/[ \t\r]+$/, "", kind); next }
/^Decided:[ \t]*[^ \t\r]/ { decided = 1 }
END { close_block(); print "@tests " tests + 0; print "@waiting " waiting + 0 }'

# What the questions are drawn from in a research document: the states whole, and of a thing committed to only
# its open points and what it says of our documents (lines "- O1" and "- S1"). A fact added afterwards changes none.
drawn_from() {
  case "$1" in */states.md|states.md) cat "$1" ;; *) before_the_answers "$1" | grep -E '^[[:space:]]*[-*] [OS][0-9]+' | tr -d '\r' ;; esac   # grep on Windows drops the ends of its lines, elsewhere it keeps them
}

# Whether a folder is on the default branch as it stands here: the plan's pull request merged, squashed or not. The default branch is what
# the remote says, else what the stack wrote ($2), else the usual names; the remote's copy of it where there is one.
merged() {
  ( cd "$1" 2>/dev/null || exit 1
    [ -n "$(git rev-parse --show-prefix 2>/dev/null)" ] || exit 1
    base=$(git symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null)
    if [ -z "$base" ]; then
      for each in "${2:-}" main master; do
        [ -n "$each" ] || continue
        for ref in "origin/$each" "$each"; do
          if git rev-parse -q --verify "$ref^{commit}" >/dev/null 2>&1; then base=$ref; break 2; fi
        done
      done
    fi
    [ -n "$base" ] || exit 1
    [ -z "$(git status --porcelain -- . 2>/dev/null)" ] && git diff --quiet "$base" -- . 2>/dev/null )
}

# The worktree made at the stack's proof is never left behind unsaid: where the proof's drawing says proven, it is named (0.1.34).
kept_worktree() {
  [ -n "$pdone" ] && [ "$pdone" != before ] && grep -q "; proven: yes -->" "$dir/$pdone" 2>/dev/null || return 0
  say "- the build's worktree the stack was proven in, $root-builds/$slice, is kept for the build, which goes on in it once the plan is merged"
}

# What a drawing sends back to earlier stages: the lines under its "Goes back", as it wrote them.
sent_back() { awk '/^## / { inside = tolower($0) ~ /^## goes back/; next } inside && /^[-*] / { sub(/\r$/, ""); print "  " $0 }' "$1" 2>/dev/null; }

# The latest numbered entry of that name in a folder, or nothing.
numbered() { (cd "$1" 2>/dev/null && ls -d [0-9][0-9][0-9]_$2 2>/dev/null | sort | tail -1) | sed 's|/$||'; }

# The number the next document takes: one past the highest in the folder and its slices.
next_number() {
  (cd "$dir" && ls -d [0-9][0-9][0-9]_* slice-[0-9]*/[0-9][0-9][0-9]_* 2>/dev/null) \
    | sed 's|.*/||' | awk '{n = substr($0, 1, 3) + 0; if (n >= max) max = n + 1} END {printf "%03d\n", max}'
}

# What the chosen slice's own document says it needs from outside: "none" where the first line
# under that heading is the word alone, "some" for anything else, nothing where it has no such heading.
NEEDS='
/^#+[ \t]/ { inside = tolower($0) ~ /needs? from outside/; next }
inside && !said { line = $0; gsub(/[`*_ \t\r]/, "", line); if (line == "") next; said = 1; print (tolower(line) ~ /^none\.?$/ ? "none" : "some") }'

# What the requirements list says of outside systems and lasting things: "none" where the first
# line under that heading is the word alone, "some" for anything else, nothing where it does not say.
INVENTORY='
/^#+[ \t]/ { inside = tolower($0) ~ /outside systems and lasting things/; next }
inside && !said { line = $0; gsub(/[`*_ \t\r]/, "", line); if (line == "") next; said = 1; print (tolower(line) ~ /^none\.?$/ ? "none" : "some") }'

# The approach, counted (its condition 19). Lines that start with "@" are for this script: how many
# needs still wait for the user, how many decisions commit to something, how many things "Committed
# to" lists. The rest is the list research starts from: a line a thing, with the document it gets.
APPROACH='
function trim(s) { gsub(/^[ \t\r]+|[ \t\r.]+$/, "", s); return s }
/^#+[ \t]/ { inside = tolower($0) ~ /committed to/; next }
{ line = $0; gsub(/[`*]/, "", line); line = trim(line) }
tolower(line) ~ /^decision:/ {
  sub(/^[^:]*:[ \t]*/, "", line); low = tolower(line)
  if (low ~ /^waiting/) waiting++; else if (low ~ /^(committed|fixed by a limit)/) commits++
  next
}
inside && $0 ~ /^[ \t]*[-*][ \t]/ {
  sub(/^[-*][ \t]+/, "", line); if (tolower(line) ~ /^(none|nothing)$/) next
  name = line; address = "no address given"; need = ""
  if (match(line, /https?:\/\/[^ \t,)>]+/)) address = substr(line, RSTART, RLENGTH)
  if (match(line, /:[ \t]/)) name = substr(line, 1, RSTART - 1)
  if (match(line, /,? for /)) need = trim(substr(line, RSTART + RLENGTH))
  file = tolower(name); gsub(/[^a-z0-9]+/, "-", file); gsub(/^-|-$/, "", file)
  listed++; printf "  - %s%s (its documentation: %s; its document: @RESEARCH@%s.md)\n", name, (need == "" ? "" : ", for " need), address, file
}
END { print "@waiting " waiting + 0; print "@commits " commits + 0; print "@listed " listed + 0 }'

# The requirements as a list to check off (decision 23): how many items, how many checked, and
# any item the acceptance criteria could not point to. An item is a line "- [ ] **its-name**: ...".
count() {
  awk -v title="$2" '
    /^[ \t]*[-*] \[[ xX]\]/ {
      items++; line = $0; sub(/^[ \t]*[-*] \[/, "", line)
      if (substr(line, 1, 1) != " ") checked++
      rest = substr(line, 3); sub(/^[ \t]*/, "", rest); name = ""
      if (substr(rest, 1, 2) == "**") { rest = substr(rest, 3); end = index(rest, "**"); if (end > 1) name = substr(rest, 1, end - 1) }
      sub(/:$/, "", name)
      if (name !~ /^[a-z0-9]+(-[a-z0-9]+)*$/) nameless = nameless (nameless == "" ? "" : ", ") "line " NR
      else if (++seen[name] == 2) twice = twice (twice == "" ? "" : ", ") name
    }
    END {
      printf "- requirements (%s): %d items, %d checked\n", title, items, checked
      if (nameless != "") print "- a requirement with no short name of its own: " nameless
      if (twice != "") print "- a requirement\047s name used more than once: " twice
    }' "$1"
}

# The set of slices, counted (the slice stage's condition 22), and whether a coming-back is due
# (its conditions 14 and 15). Read, in this order: the requirements; every earlier version of the
# set; the set; each slice's own document; what the tracker says of merged work and open issues.
# Lines that start with "@" are for this script; the rest are the report's.
LEDGER='
function trim(s) { gsub(/^[ \t\r]+|[ \t\r]+$/, "", s); return s }
function plain(s) { gsub(/[`*]/, "", s); return trim(s) }
function slug(s) { s = plain(s); return match(s, /^[a-z0-9]+(-[a-z0-9]+)*/) ? substr(s, 1, RLENGTH) : "" }
function criterion(s) { s = plain(s); sub(/:$/, "", s); gsub(/[ \t]*\/[ \t]*/, " / ", s); return trim(s) }
function add(list, more, sep) { return list (list == "" ? "" : sep) more }
function due_line(text) { due = due "  - " text "\n" }
kind == "requirements" {
  # A question still open under "Not yet confirmed": a line of a list that starts at the margin.
  if ($0 ~ /^#+[ \t]/) { unconfirmed = tolower($0) ~ /not yet confirmed/; next }
  if (unconfirmed && $0 ~ /^([-*]|[0-9]+[.)])[ \t]/) questions++
  if ($0 !~ /^[ \t]*[-*] \[[ xX]\]/) next
  line = $0; sub(/^[ \t]*[-*] \[/, "", line); done = substr(line, 1, 1) != " "
  name = slug(substr(line, 3))
  if (name != "" && !(name in item)) { item[name] = 1; checked[name] = done; items[++items_n] = name }
  next
}
kind == "earlier" || kind == "set" {
  line = $0; settext = settext $0 "\n"
  while (match(line, /#[0-9]+/)) { placed[substr(line, RSTART + 1, RLENGTH - 1) + 0] = 1; line = substr(line, RSTART + RLENGTH) }
  if (kind == "earlier" || $0 !~ /^[ \t]*\|/) next
  n = split($0, cell, "|")
  for (i = 1; i <= n; i++) cell[i] = plain(cell[i])
  if (!table) {
    c_number = c_items = c_state = 0
    for (i = 2; i <= n; i++) {
      low = tolower(cell[i])
      if (low == "#") c_number = i; else if (low ~ /^items?$/) c_items = i; else if (low ~ /^state$/) c_state = i
    }
    if (c_number && c_items && c_state) table = 1
    next
  }
  if (cell[c_number] !~ /^[0-9]+$/) next
  s = cell[c_number] + 0; rows[++rows_n] = s; low = tolower(cell[c_state])
  if (low ~ /^built/) { state[s] = "built"; built_n++ }
  else if (low ~ /^chosen/) { state[s] = "chosen"; chosen_n++; chosen_all = add(chosen_all, "slice " s, ", "); if (!chosen) chosen = s }
  else if (low ~ /^open/) { state[s] = "open"; open_n++ }
  else { state[s] = "?"; unknown = add(unknown, "slice " s, ", ") }
  m = split(cell[c_items], each, ",")
  for (i = 1; i <= m; i++) {
    name = slug(each[i]); if (name == "") continue
    covers[name] = add(covers[name], s, " ")
    if (!(name in item)) stray = add(stray, name " (slice " s ")", ", ")
  }
  next
}
kind == "slice" {
  if ($0 ~ /^#+[ \t]/) { criteria = tolower($0) ~ /criteri/; next }
  if (!criteria || $0 !~ /^[ \t]*[-*] (\[[ xX]\] )?\*\*/) next
  line = $0; sub(/^[^*]*\*\*/, "", line); id = criterion(substr(line, 1, index(line, "**") - 1))
  number += 0; holds[number, id] = 1; held[number] = add(held[number], id, "\t"); held_n[number]++
  name = id; sub(/ \/ .*$/, "", name)
  if (!(name in item)) nameless[number] = add(nameless[number], "line " FNR, ", ")
  next
}
kind == "work" {
  n = split($0, field, "\t")
  if (field[1] == "issue") { issues[++issues_n] = field[2] + 0; title[field[2] + 0] = field[3]; next }
  # What the answers of a slice placed for a later slice (0.1.31): due until the set holds its name (`slice-001 A2`).
  if (field[1] == "placed") { if (index(settext, field[2]) == 0) later = add(later, field[2] " (" field[3] ": " field[4] ")", ", "); next }
  if (field[1] != "merged") next
  names = trim(field[3]); s = chosen
  if (match(tolower(names), /^slice[ \t]*[0-9]+[ \t]*:/)) {
    s = substr(names, 1, RLENGTH); gsub(/[^0-9]/, "", s); s += 0; names = substr(names, RLENGTH + 1)
  }
  m = split(names, each, ",")
  for (i = 1; i <= m; i++) {
    id = criterion(each[i]); if (id == "") continue
    if (id !~ / \/ /) { if (id in item) outright[id] = add(outright[id], "#" field[2], ", "); else lost = add(lost, id " (#" field[2] ")", ", "); continue }
    if (s != "" && (s, id) in holds) { named[s, id] = 1; if (index(", " by[s] ",", ", #" field[2] ",") == 0) by[s] = add(by[s], "#" field[2], ", ") }
    else lost = add(lost, id (s == "" ? "" : " of slice " s) " (#" field[2] ")", ", ")
  }
  next
}
END {
  if (!table) {
    print "- the set of slices (" set ") has no table this script can read: its columns are # | Slice | Items | Builds on | State"
    print "@table 0"; exit
  }
  printf "- slices (%s): %d %s, %d built, %d chosen, %d open\n", set, rows_n, (rows_n == 1 ? "slice" : "slices"), built_n, chosen_n, open_n
  if (unknown != "") print "- a slice whose state is not built, chosen or open: " unknown
  if (chosen_n > 1) print "- more than one slice is chosen: " chosen_all " (the first is read)"
  for (i = 1; i <= items_n; i++) if (!(items[i] in covers)) homeless = add(homeless, items[i], ", ")
  if (homeless != "") print "- a requirement in no slice: " homeless
  if (stray != "") print "- a slice names an item the requirements do not hold: " stray
  if (chosen && held_n[chosen]) {
    printf "- slice %d (%s): %d %s\n", chosen, document, held_n[chosen], (held_n[chosen] == 1 ? "criterion" : "criteria")
    if (nameless[chosen] != "") print "- a criterion that names no item of the requirements: " nameless[chosen]
  }
  # What merged work builds: a slice, when every criterion of its document is named.
  for (r = 1; r <= rows_n; r++) {
    s = rows[r]; now[s] = state[s]; if (state[s] == "built" || !held_n[s]) continue
    n = split(held[s], each, "\t"); got = 0; missing = ""
    for (i = 1; i <= n; i++) if ((s, each[i]) in named) got++; else missing = add(missing, each[i], ", ")
    if (got == n) { now[s] = "built"; any_built = 1; due_line("slice " s " is built by merged work (" sorted(by[s]) "): mark it built in " folder "/" set) }
    else if (got) print "- merged work (" sorted(by[s]) ") names " got " of the " n " criteria of slice " s ": not built yet, so nothing is marked or checked for it; still to come: " missing
  }
  if (lost != "") print "- merged work names what no slice\047s document holds: " lost
  all_built = rows_n > 0; all_marked = rows_n > 0
  for (r = 1; r <= rows_n; r++) { if (now[rows[r]] != "built") all_built = 0; if (state[rows[r]] != "built") all_marked = 0; else any_built = 1 }
  all_checked = 1; were_checked = 1
  for (i = 1; i <= items_n; i++) {
    name = items[i]; if (checked[name]) continue
    were_checked = 0
    n = split(covers[name], each, " "); whole = n > 0
    for (j = 1; j <= n; j++) if (now[each[j]] != "built") whole = 0
    if (whole) due_line("every slice of " name " is built: check its box in " folder "/" list)
    else if (name in outright) due_line("merged work names " name " as complete (" outright[name] "): check its box in " folder "/" list)
    else all_checked = 0
  }
  for (i = 1; i <= issues_n; i++) if (!(issues[i] in placed)) waiting = add(waiting, "#" issues[i] " \"" title[issues[i]] "\"", ", ")
  other = due
  if (waiting != "") due_line("open issues not placed yet (each is placed, by its number, in " folder "/" set "): " waiting)
  if (later != "") due_line("answers placed for later, each written in " folder "/" set " on the line of the slice that takes it, or as a new row, with its name: " later)
  if (due != "") {
    if (all_built && all_checked && !(all_marked && were_checked)) {
      if (questions) due_line("with those, every slice cut so far is built, and " questions (questions == 1 ? " question" : " questions") " of the list " (questions == 1 ? "is" : "are") " not yet confirmed: the activity is not done, and the requirements stage takes them next")
      else due_line("with those, every slice is built and every requirement checked: the activity is done")
    }
    printf "- a coming-back to the slices is due:\n%s", due
  }
  print "@table 1"; print "@chosen " chosen; print "@open " open_n + 0; print "@due " (due != "")
  # Whether the open issues not placed yet are all that is due: those wait for a slice that is planned and merged to be built (0.2.0).
  print "@issuesonly " (waiting != "" && other == "" && later == "")
  print "@built " any_built + 0; print "@done " (all_marked && were_checked && items_n > 0); print "@unchecked " unchecked(); print "@questions " questions + 0
}
function unchecked(    i, n) { for (i = 1; i <= items_n; i++) if (!checked[items[i]]) n++; return n + 0 }
# "#13, #12" as "#12, #13": the pull requests in the order they were opened.
function sorted(list,    n, each, i, j, t) {
  n = split(list, each, ", ")
  for (i = 2; i <= n; i++) for (j = i; j > 1 && substr(each[j], 2) + 0 < substr(each[j - 1], 2) + 0; j--) { t = each[j]; each[j] = each[j - 1]; each[j - 1] = t }
  list = ""; for (i = 1; i <= n; i++) list = add(list, each[i], ", ")
  return list
}'

# What the ledger says of one thing this script needs, from its "@" lines.
told() { printf '%s\n' "$ledger" | awk -v key="@$1" '$1 == key { print $2 }'; }

# Sets folder to the planning folder recorded for this project, or to nothing.
recorded() {
  folder=""
  # A project's root is spelled by git once it has a repository and by the shell before: on Windows the two differ (C:/... and /c/...), and a folder
  # remembered before the repository was made is still this project's.
  spelled=$(cd "$root" 2>/dev/null && pwd -P)
  for each in "$store" "$other"; do
    [ -z "$folder" ] && [ -f "$each" ] && folder=$(awk -F'\t' -v r="$root" -v s="$spelled" '$1 == r || $1 == s {print $2}' "$each" | tail -1)
  done
  return 0
}

# The stage that comes next, and before it, where that is a planning stage, the page every planning stage holds to: said here alone, so that each
# stage's session is told of it once. A slice planned goes to the build, whose own script names the pages its sessions read.
next_stage() {
  case "$1" in none*) ;; *) [ ! -f "$LEARN" ] || say "- where a script or a rule of this plugin gets in the way, or the work needs what it does not offer, say so in a line: python3 -I \"$LEARN\" note in-the-way|missing \"WHAT\" \"WHY\""
    [ ! -f "$PLANNING_PAGE" ] || say "- every planning stage holds to this page, read before the stage's own text: $PLANNING_PAGE" ;; esac
  say "- next stage by the documents: $1"
}

report() {
  recorded
  if [ -z "$folder" ]; then
    say "- planning folder: not chosen yet for this project"
    say "- to record the folder the user names (it is made if it is not there): $SELF remember FOLDER"
    say "  then read the documents again: $SELF report"
    return 0
  fi
  dir=$(inside "$folder")
  if [ ! -d "$dir" ]; then
    say "- planning folder: $folder (chosen earlier for this project) no longer exists"
    say "- to record the folder the user names (it is made if it is not there): $SELF remember FOLDER"
    say "  then read the documents again: $SELF report"
    return 0
  fi
  say "- planning folder: $folder (chosen earlier for this project)"
  number=$(next_number)
  list=$(numbered "$dir" "requirements.md")
  set=$(numbered "$dir" "slices*.md")
  ledger=""; chosen=""; slice=""
  if [ -n "$set" ]; then
    # The tracker is asked only once there is a set: nothing is checked off or placed before it.
    work=$(sh "$(dirname "$0")/tracker.sh" work 2>/dev/null) && unread="" || unread=yes
    [ -z "$unread" ] || work=""
    # What each slice's answers placed for later (`## Placed for later, by slice` of its drawing), for the coming-back to write in the set (0.1.31).
    for each in $(cd "$dir" && ls -d slice-[0-9]* 2>/dev/null | sort); do
      drawn=$(numbered "$dir/$each" "answered.md")
      [ -z "$drawn" ] || work=$(printf '%s\n%s' "$work" "$(awk -v s="$each" '/^## / { inside = ($0 ~ /^## Placed for later/); next }
        inside && /^- / && match($0, /: A[0-9]+: /) { name = substr($0, RSTART + 2, RLENGTH - 4); rest = substr($0, RSTART + RLENGTH); sub(/ \(usable without it:.*$/, "", rest)
                                                      printf "placed\t%s %s\t%s\t%s\n", s, name, substr($0, 3, RSTART - 3), rest }' "$dir/$each/$drawn")")
    done
    set -- kind=requirements
    [ -z "$list" ] || set -- "$@" "$dir/$list"
    set -- "$@" kind=earlier
    for earlier in $(cd "$dir" && ls -d [0-9][0-9][0-9]_slices*.md 2>/dev/null | sort); do
      [ "$earlier" = "$set" ] || set -- "$@" "$dir/$earlier"
    done
    set -- "$@" kind=set "$dir/$set" kind=slice
    for each in $(cd "$dir" && ls -d slice-[0-9]* 2>/dev/null | sort); do
      own=$(numbered "$dir/$each" "slice.md")
      [ -z "$own" ] || set -- "$@" "number=${each#slice-}" "$dir/$each/$own"
    done
    # The chosen slice is known only once the set is read: its document is named afterwards.
    ledger=$(printf '%s\n' "$work" | awk -v set="$set" -v list="$list" -v folder="$folder" -v document="@DOCUMENT@" "$LEDGER" "$@" kind=work -) \
      && [ -n "$ledger" ] || refuse "the set of slices ($folder/$set) could not be read by this script"
    chosen=$(told chosen)
    [ -z "$chosen" ] || slice=$(printf 'slice-%03d' "$chosen")
  else
    slice=$(cd "$dir" && ls -d slice-[0-9]* 2>/dev/null | sort | tail -1)
    slice=${slice:-slice-001}
  fi
  found=""; missing=""; next=""; disorder=""; needs=""; approach=""; counted=""; skipped=""; research=""
  rfolder=""; stale=""; qfolder=""; qstate=""; adone=""; odone=""; obrought=""; ddone=""; dbrought=""; sdone=""; sbrought=""; kdone=""; kbrought=""; sentby=""; sentin=""; rdone=""; pdone=""
  own=""; [ -z "$slice" ] || own=$(numbered "$dir/$slice" "slice.md")
  [ -z "$own" ] || needs=$(awk "$NEEDS" "$dir/$slice/$own")
  while IFS='|' read -r name document; do
    case "$document" in
      SLICE/*) [ -n "$slice" ] || continue; under="$slice/"; document=${document#SLICE/} ;;
      *) under="" ;;
    esac
    is=$(numbered "$dir/$under" "${document%/}")
    case "$document" in
      */) [ -n "$is" ] && [ -n "$(ls "$dir/$under$is" 2>/dev/null)" ] && there=yes || there=no; is="$is/" ;;
      *) [ -n "$is" ] && there=yes || there=no ;;
    esac
    case "$name" in
      approach)
        if [ "$there" = yes ]; then
          approach="$under$is"
          counted=$(awk "$APPROACH" "$dir/$approach")
          # A need the user has not decided keeps the approach as the next stage, in the same document.
          if [ "$(say "$counted" | awk '$1 == "@waiting" { print $2 }')" != 0 ]; then
            missing="${missing:+$missing, }$name"
            [ -n "$next" ] || next="approach (its document: $folder/$approach, corrected in place: $(say "$counted" | awk '$1 == "@waiting" { print $2 }') of its needs still waiting for the user's decision)"
            continue
          fi
        elif [ "$needs" = none ]; then
          # Nothing to compare and nothing to commit to: the stage is not done and not missing.
          skipped="- approach: not needed, slice ${chosen:-${slice#slice-}} needs nothing from outside ($under$own)"
          continue
        fi ;;
      research)
        # Research, counted (its condition 17): a document a thing committed to, under the name the
        # approach's list gives it, and the states of the lasting things unless the requirements name none.
        # The folder is the one already there, written in or not; research is written from once it holds something.
        [ -z "${is%/}" ] || rfolder="$under${is%/}"
        [ "$there" = yes ] && research="$under$is"
        wanted=$(say "$counted" | grep -v '^@' | sed 's|.*@RESEARCH@\(.*\))$|\1|')
        inventory=""; [ -z "$list" ] || inventory=$(awk "$INVENTORY" "$dir/$list")
        [ "$inventory" = none ] || wanted="$wanted states.md"
        owed=""
        for file in $wanted; do
          [ -n "$rfolder" ] && [ -f "$dir/$rfolder/$file" ] || owed="${owed:+$owed, }$file"
        done
        if [ -n "$rfolder" ]; then
          for file in $(cd "$dir/$rfolder" && ls *.md 2>/dev/null); do
            case " $(say $wanted) " in *" $file "*) ;; *) [ "$file" = states.md ] || stale="$stale $file" ;; esac
          done
        fi
        if [ -z "$(say $wanted)" ]; then
          skipped="${skipped:+$skipped
}- research: not needed, nothing is committed to and the requirements name no lasting thing ($list)"
          continue
        elif [ -n "$owed" ]; then
          missing="${missing:+$missing, }$name"
          if [ -n "$research" ]; then
            [ -n "$next" ] || next="research (its document: $folder/$rfolder/, still to write there: $owed)"
          elif [ -n "$rfolder" ]; then
            [ -n "$next" ] || next="research (its document: $folder/$rfolder/, to write there: $owed)"
          else
            [ -n "$next" ] || next="research (its document: $folder/$under${number}_research/, to write there: $owed)"
          fi
          continue
        fi
        there=yes ;;
      core)
        # The core, counted as the screens are: core.md and the prototype's pages in the folder of its name are the session's, and cored.md is
        # drawn from them by script. Done while that drawing carries the mark of the core and every page as they stand. A slice whose questions
        # were drawn before this stage was asked has no core, and goes on as before: it is never sent back to it, nor said to be out of order.
        [ -n "$CORE" ] || continue
        asked=$(numbered "$dir/$under" questions)
        drawnq=no; [ -n "$asked" ] && [ -f "$dir/$under$asked/questions.md" ] && drawnq=yes
        if [ "$there" = no ]; then
          [ "$drawnq" = no ] || continue
          missing="${missing:+$missing, }$name"
          [ -n "$next" ] || next="core (its document: $folder/$under${number}_core.md, the prototype's pages in $folder/$under${number}_core/)"
          continue
        fi
        cored="$under${is%_core.md}_cored.md"; pages="$under${is%.md}"
        cmark=$( (cat "$dir/$under$is"; for file in $(cd "$dir/$pages" 2>/dev/null && LC_ALL=C ls *.html 2>/dev/null); do cat "$dir/$pages/$file"; done) 2>/dev/null | cksum | awk '{ print $1 }')
        if grep -q "drawn from: $cmark " "$dir/$cored" 2>/dev/null; then
          found="${found:+$found, }$name ($under$is)"
          continue
        fi
        [ "$drawnq" = yes ] || missing="${missing:+$missing, }$name"
        [ -f "$dir/$cored" ] && owes="to draw again: the core or a page of its prototype changed after $cored was drawn" \
          || owes="written in, and not yet drawn: what the draw command names is still to put right"
        [ -n "$next" ] || next="core (its document: $folder/$under$is, the prototype's pages in $folder/$pages/, $owes)"
        continue ;;
      questions)
        # The questions, counted: kept.md is the session's (or skipped.md, the user's word), and
        # questions.md is drawn from it by script. They are done only while the drawing carries the
        # mark of the documents as they stand: the slice, the approach, research, and kept.md.
        [ -z "${is%/}" ] || qfolder="$under${is%/}"
        qstate=none; sstate=none; basis=kept.md
        [ -z "$qfolder" ] || [ -f "$dir/$qfolder/kept.md" ] || basis=skipped.md
        if [ -n "$qfolder" ] && [ -f "$dir/$qfolder/$basis" ]; then
          qstate=kept
          if [ -f "$dir/$qfolder/questions.md" ]; then
            # The security pass writes security.md beside it, and the questions are drawn again with
            # it: the mark is then of that file too, after the others.
            marked() { (cd "$dir" && { cat "$slice/$own"; [ -z "$approach" ] || cat "$approach"
                      [ -z "$rfolder" ] || for file in $(cd "$rfolder" && LC_ALL=C ls *.md 2>/dev/null); do drawn_from "$rfolder/$file"; done
                      cat "$qfolder/$basis"; [ -z "$1" ] || cat "$qfolder/security.md"; }) 2>/dev/null | cksum | awk '{ print $1 }'; }
            qstate=stale
            if grep -q "drawn from: $(marked "") " "$dir/$qfolder/questions.md"; then
              qstate=drawn; [ ! -f "$dir/$qfolder/security.md" ] || sstate=written
            elif [ -f "$dir/$qfolder/security.md" ] && grep -q "drawn from: $(marked with) " "$dir/$qfolder/questions.md"; then
              qstate=drawn; sstate=drawn
            fi
          fi
        fi
        if [ "$qstate" = drawn ]; then
          there=yes
          [ "$basis" = kept.md ] || skipped="${skipped:+$skipped
}- questions: skipped at the user's word ($qfolder/skipped.md); what needs no judgement is drawn, and the skipping is for the owner's list"
        else
          missing="${missing:+$missing, }$name"
          at="$folder/${qfolder:-$under${number}_questions}/"
          case "$qstate" in
            none) owes="to write there: kept.md; questions.md is then drawn from it" ;;
            kept) owes="$basis is written there; questions.md is still to be drawn from it" ;;
            *) owes="to draw again: a document of the slice, or $basis, changed after questions.md was drawn; kept.md is looked at again only for what the change brings or removes" ;;
          esac
          [ -n "$next" ] || next="questions (its document: $at, $owes)"
          continue
        fi ;;
      security)
        # The security pass, counted: security.md beside kept.md, and the questions drawn again
        # with it. Nothing is said of it before the questions are drawn.
        if [ "${qstate:-none}" = drawn ] && [ "$sstate" = drawn ]; then
          found="${found:+$found, }security ($qfolder/security.md)"
          ! grep -qi "^skipped at the user's word" "$dir/$qfolder/security.md" || skipped="${skipped:+$skipped
}- security: skipped at the user's word ($qfolder/security.md); every fixed question is drawn, and the skipping is for the owner's list"
        else
          missing="${missing:+$missing, }$name"
          if [ "${qstate:-none}" = drawn ] && [ -z "$next" ]; then
            [ "$sstate" = written ] && owes="security.md is written there; the questions are still to be drawn again with it" \
              || owes="to write there: security.md; the questions are then drawn again with it"
            next="security (its document: $folder/$qfolder/security.md, $owes)"
          fi
        fi
        continue ;;
      answers)
        # The answers, counted: answers.md is the session's, and answered.md is drawn from it by
        # script once every question is settled. They are done only while that drawing carries the
        # mark of the questions and the answers as they stand.
        if [ "$there" = yes ]; then
          answered="$under${is%_answers.md}_answered.md"
          if [ -f "$dir/$answered" ] && grep -q "drawn from: $( (cat "$dir/$qfolder/questions.md" "$dir/$under$is") 2>/dev/null | cksum | awk '{ print $1 }') " "$dir/$answered"; then
            # Drawn, and something in it goes back to the slice (criteria the slice was not cut to hold): the
            # answers are not done until the slice has taken each in or cut it out, and they are drawn again.
            if [ -n "$(sent_back "$dir/$answered")" ]; then
              goes=$(sent_back "$dir/$answered" | grep -v 'slice: "Taken in"' | grep -c .)
              missing="${missing:+$missing, }$name"
              [ -n "$next" ] || { next="answers (its document: $folder/$under$is, drawn; $goes things the answers found go back to the slice: each is said to the user now, with its size, and the answers are drawn again once the slice has taken it in or cut it out)"
                                  sentby="the answers"; sentin="$answered"; }
              continue
            fi
            found="${found:+$found, }answers ($under$is)"
            adone="$under$is"
            continue
          fi
          [ -f "$dir/$answered" ] && owes="to draw again: the questions or the answers changed after $answered was drawn; only what the change brings is answered" \
            || owes="written in, and not yet drawn: the questions no answer settles are still to answer"
          missing="${missing:+$missing, }$name"
          [ -n "$next" ] || next="answers (its document: $folder/$under$is, $owes)"
          continue
        fi ;;
      "tests of open facts")
        # The tests of open facts, counted: open-facts.md is the session's, and tested.md is drawn from
        # it and the answers by script. The stage is done while that drawing carries their mark and no
        # decision waits for the owner: their list is brought to them once, here, before the design
        # (decision 53). Answers that leave nothing to test and nothing to decide need no such stage.
        if [ "$there" = yes ] && [ -n "$adone" ]; then
          tested="$under${is%_open-facts.md}_tested.md"
          stamp=$(grep "drawn from: $( (cat "$dir/$adone" "$dir/$under$is") 2>/dev/null | cksum | awk '{ print $1 }'); waiting: " "$dir/$tested" 2>/dev/null | sed 's/.*waiting: \([0-9]*\).*/\1/' | head -1)
          odone="$under$is"
          if [ "$stamp" = 0 ]; then
            found="${found:+$found, }$name ($under$is)"
            continue
          fi
          missing="${missing:+$missing, }$name"
          if [ -n "$stamp" ]; then
            obrought=$stamp
            owes="drawn; $stamp decisions wait for the owner: their list is brought to them now, once, the gravest first, and each decision they take is recorded"
          elif [ -f "$dir/$tested" ]; then
            owes="to draw again: the answers or the open facts changed after $tested was drawn"
          else
            owes="written in, and not yet drawn: the tests with no block and the decisions not read are still to do"
          fi
          [ -n "$next" ] || next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          # Written, and the answers are being changed or drawn again: they come first, and say so themselves.
          missing="${missing:+$missing, }$name"
          continue
        elif [ -n "$adone" ] && [ "$(awk "$LEFT" "$dir/$adone" | tr '\n' ' ')" = "@tests 0 @waiting 0 " ]; then
          skipped="${skipped:+$skipped
}- tests of open facts: not needed, the answers leave nothing to test and nothing for the owner to decide ($adone)"
          continue
        fi ;;
      design)
        # The design, counted: design.md is the session's, and designed.md is drawn from it by script once
        # everything settled before has its home. The stage is done while that drawing carries the mark of
        # the answers' drawing, the open facts' and the design as they stand, no decision of the design
        # waits for the owner and nothing goes back to an earlier stage.
        if [ "$there" = yes ] && [ -n "$adone" ] && [ -z "$next" ]; then
          designed="$under${is%_design.md}_designed.md"
          stamp=$(grep "drawn from: $( (cat "$dir/${adone%_answers.md}_answered.md"; [ -z "$odone" ] || cat "$dir/${odone%_open-facts.md}_tested.md"
                                        cat "$dir/$under$is") 2>/dev/null | cksum | awk '{ print $1 }'); waiting: " "$dir/$designed" 2>/dev/null | head -1)
          waits=$(say "$stamp" | sed -n 's/.*waiting: \([0-9]*\).*/\1/p'); goes=$(say "$stamp" | sed -n 's/.*back: \([0-9]*\).*/\1/p')
          ddone="$under$is"
          if [ "$waits" = 0 ] && [ "$goes" = 0 ]; then
            found="${found:+$found, }$name ($under$is)"
            continue
          fi
          missing="${missing:+$missing, }$name"
          if [ -n "$stamp" ] && [ "$goes" != 0 ]; then
            owes="drawn; $goes things the design found go back to an earlier stage: each is said to the user now, with the stage whose it is, and the design is taken up again once that stage has changed its document"
            sentby="the design"; sentin="$designed"
          elif [ -n "$stamp" ]; then
            dbrought=$waits
            owes="drawn; $waits decisions of the design wait for the owner: they are brought to them now, once, the gravest first, and each decision they take is recorded"
          elif [ -f "$dir/$designed" ]; then
            owes="to draw again: the answers, the open facts or the design changed after $designed was drawn; only what the change brings is given its home"
          else
            owes="written in, and not yet drawn: what has no home yet is still to place"
          fi
          next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          # Written, and an earlier stage is being changed or drawn again: it comes first, and says so itself.
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
      screens)
        # The screens, counted as the design is: screens.md and its pages are the session's, and screened.md is
        # drawn from them by script. Done while that drawing carries the mark of the design's drawing, the
        # screens, the project's design system and every page as they stand, with nothing waiting or going back.
        if [ "$there" = yes ] && [ -n "$ddone" ] && [ -z "$next" ]; then
          screened="$under${is%_screens.md}_screened.md"
          stamp=$(grep "drawn from: $( (cat "$dir/${ddone%_design.md}_designed.md" "$dir/$under$is"; cat "$dir/design-system.md" "$dir/design-system.html"
                                        for file in $(cd "$dir/$under${is%.md}" 2>/dev/null && LC_ALL=C ls *.html 2>/dev/null); do cat "$dir/$under${is%.md}/$file"; done
                                       ) 2>/dev/null | cksum | awk '{ print $1 }'); waiting: " "$dir/$screened" 2>/dev/null | head -1)
          waits=$(say "$stamp" | sed -n 's/.*waiting: \([0-9]*\).*/\1/p'); goes=$(say "$stamp" | sed -n 's/.*back: \([0-9]*\).*/\1/p')
          sdone="$under$is"
          if [ "$waits" = 0 ] && [ "$goes" = 0 ]; then
            found="${found:+$found, }$name ($under$is)"
            continue
          fi
          missing="${missing:+$missing, }$name"
          if [ -n "$stamp" ] && [ "$goes" != 0 ]; then
            owes="drawn; $goes things the screens found go back to an earlier stage: each is said to the user now, with the stage whose it is, and the screens are taken up again once that stage has changed its document"
            sentby="the screens"; sentin="$screened"
          elif [ -n "$stamp" ]; then
            sbrought=$waits
            owes="drawn; $waits decisions of the screens wait for the owner: they are brought to them now, once, the gravest first, and each decision they take is recorded"
          elif [ -f "$dir/$screened" ]; then
            owes="to draw again: the design, the design system, the screens or a page changed after $screened was drawn"
          else
            owes="written in, and not yet drawn: what no state shows yet is still to draw"
          fi
          next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
      "stack and repository")
        # The stack, counted as the screens are: stack.md is the session's, and stacked.md is drawn from it by script. Done
        # while that drawing carries the mark of the design's drawing, the screens' and the stack as they stand, with
        # nothing waiting for the owner and nothing going back.
        if [ "$there" = yes ] && [ -n "$ddone" ] && [ -n "$sdone" ] && [ -z "$next" ]; then
          stacked="$under${is%_stack.md}_stacked.md"
          stamp=$(grep "drawn from: $( (cat "$dir/${ddone%_design.md}_designed.md" "$dir/${sdone%_screens.md}_screened.md" "$dir/$under$is") 2>/dev/null | cksum | awk '{ print $1 }'); waiting: " "$dir/$stacked" 2>/dev/null | head -1)
          waits=$(say "$stamp" | sed -n 's/.*waiting: \([0-9]*\).*/\1/p'); goes=$(say "$stamp" | sed -n 's/.*back: \([0-9]*\).*/\1/p')
          kdone="$under$is"
          if [ "$waits" = 0 ] && [ "$goes" = 0 ]; then
            found="${found:+$found, }$name ($under$is)"
            continue
          fi
          missing="${missing:+$missing, }$name"
          if [ -n "$stamp" ] && [ "$goes" != 0 ]; then
            owes="drawn; $goes things the stack found go back to an earlier stage: each is said to the user now, with the stage whose it is, and the stack is taken up again once that stage has changed its document"
            sentby="the stack"; sentin="$stacked"
          elif [ -n "$stamp" ]; then
            kbrought=$waits
            owes="drawn; $waits decisions of the stack wait for the owner: they are brought to them now, once, the gravest first, and each decision they take is recorded"
          elif [ -f "$dir/$stacked" ]; then
            owes="to draw again: the design, the screens or the stack changed after $stacked was drawn"
          else
            owes="written in, and not yet drawn: what the slice forces and has no pick yet is still to pick"
          fi
          next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
      readiness)
        # Readiness, counted as the stack is: readiness.md is the session's, and ready.md is drawn by script from it and from every
        # stage's drawing. Done while that drawing carries the mark of the questions' drawing, the answers', the open facts', the
        # design's, the screens', the stack's and the readiness as they stand, with nothing going back.
        if [ "$there" = yes ] && [ -n "$kdone" ] && [ -z "$next" ]; then
          ready="$under${is%_readiness.md}_ready.md"
          stamp=$(grep "drawn from: $( (cat "$dir/$qfolder/questions.md" "$dir/${adone%_answers.md}_answered.md"; [ -z "$odone" ] || cat "$dir/${odone%_open-facts.md}_tested.md"
                                        cat "$dir/${ddone%_design.md}_designed.md" "$dir/${sdone%_screens.md}_screened.md" "$dir/${kdone%_stack.md}_stacked.md" "$dir/$under$is"
                                       ) 2>/dev/null | cksum | awk '{ print $1 }'); back: " "$dir/$ready" 2>/dev/null | head -1)
          goes=$(say "$stamp" | sed -n 's/.*back: \([0-9]*\).*/\1/p')
          if [ "$goes" = 0 ]; then
            found="${found:+$found, }$name ($under$is)"; rdone="$ready"
            continue
          fi
          missing="${missing:+$missing, }$name"
          if [ -n "$stamp" ]; then
            owes="drawn, and not ready; $goes things do not hold and go back to an earlier stage: each is said to the user now, with the stage whose it is, and nothing is built from the plan until each is changed at its stage and readiness drawn again"
            sentby="readiness"; sentin="$ready"
          elif [ -f "$dir/$ready" ]; then
            owes="to draw again: a drawing of an earlier stage, or the readiness, changed after $ready was drawn; only what the change touches is held again"
          else
            owes="written in, and not yet drawn: the picks not yet held against what was settled before them are still to hold"
          fi
          next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
      "the stack proven")
        # Step 0 of the build run in its worktree as the last thing of planning, before the plan's pull request (0.1.34): proven.md is drawn by the
        # build's script alone. Done while it carries the mark of the stack's drawing as it stands and says proven, or says not proven (the owner's word). A plan drawn before this stage was asked has none, and goes on as before.
        if [ -n "$rdone" ] && [ -z "$next" ] && [ -z "$BUILD" ]; then
          pdone=before; continue        # no build beside these scripts: nothing here proves a stack, and the plan's stage comes next
        elif [ -n "$rdone" ] && [ -z "$next" ]; then
          kmark=$(cksum < "$dir/${kdone%_stack.md}_stacked.md" 2>/dev/null | awk '{ print $1 }')
          if [ "$there" = yes ] && { grep -q "; proven: no -->" "$dir/$under$is" 2>/dev/null || grep -q "drawn from: $kmark; proven: yes -->" "$dir/$under$is" 2>/dev/null; }; then
            found="${found:+$found, }$name ($under$is)"; pdone="$under$is"
            continue
          fi
          if [ "$there" = no ] && [ -n "$(numbered "$dir/$under" owner-list.md)" ]; then
            pdone=before; continue
          fi
          missing="${missing:+$missing, }$name"
          if [ "$there" = yes ]; then owes="to prove again: the stack's drawing changed after $under$is was drawn"
          else owes="not yet: step 0 of the build, run in the build's worktree before the plan's pull request, so that a fault of the stack is mended at its stage before anything is merged"; fi
          next="$name (its document: $folder/$under${is:-${number}_proven.md}, drawn by the build's script, never by hand; $owes)"
          continue
        elif [ "$there" = yes ]; then
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
      "the owner's list")
        # The plan, counted as readiness is: owner-list.md is the session's, and plan.md is drawn by script from it and from readiness's drawing. Done
        # while that drawing carries the mark of both as they stand, and the slice's folder is on the default branch as it stands here (the plan's
        # pull request merged) or the user wanted no pull request for it.
        if [ "$there" = yes ] && [ -n "$rdone" ] && [ -z "$next" ]; then
          plan="$under${is%_owner-list.md}_plan.md"
          stamp=$(grep "drawn from: $(cat "$dir/$rdone" "$dir/$under$is" 2>/dev/null | cksum | awk '{ print $1 }'); left: " "$dir/$plan" 2>/dev/null | head -1)
          if [ -n "$stamp" ]; then
            case "$stamp" in *"no pull request"*) found="${found:+$found, }$name ($under$is)"; continue ;; esac
            if merged "$dir/$slice" "$(sed -n 's/^[-* ]*Branch:[ 	]*`\{0,1\}\([A-Za-z0-9._/-]*\).*/\1/p' "$dir/$kdone" 2>/dev/null | head -1)"; then
              found="${found:+$found, }$name ($under$is)"
              continue
            fi
            owes="drawn; its pull request is opened, brought up to date or found merged with the command below, never by hand, and nothing is built until its owner has merged it"
          elif [ -f "$dir/$plan" ]; then
            owes="to draw again: readiness, or the list, changed after $plan was drawn"
          else
            owes="written in, and not yet drawn: the story, and what happens if each thing left open is left, are still to hold"
          fi
          missing="${missing:+$missing, }$name"
          next="$name (its document: $folder/$under$is, $owes)"
          continue
        elif [ "$there" = yes ]; then
          missing="${missing:+$missing, }$name"
          continue
        fi ;;
    esac
    if [ "$there" = yes ]; then
      found="${found:+$found, }$name ($under$is)"
      [ -z "$missing" ] || disorder="${disorder}- out of order: $name ($under$is) exists but nothing was found for: $missing
"
    else
      missing="${missing:+$missing, }$name"
      [ -z "$next" ] || continue
      case "$name" in
        "the set of slices")
          next="slice (its document: $folder/${number}_slices.md, the set of slices; once the user has chosen one, its own document: $folder/slice-NNN/$(say "$number" | awk '{ printf "%03d", $1 + 1 }')_slice.md, NNN the slice's number in the set)" ;;
        slice) next="slice (its document: $folder/$under${number}_slice.md${chosen:+, the criteria of slice $chosen})" ;;
        *) next="$name (its document: $folder/$under${number}_$(say "$document" | sed 's/\*//'))" ;;
      esac
    fi
  done <<STAGES
$(stages)
STAGES
  say "- after a stage is finished, read the documents again: $SELF report"
  say "  and go straight on, in the same turn, with the stage it names, a line or two said of the one finished; stop only where something is"
  say "  the user's: a question a stage's text asks them, a cut of the slice, a refusal you cannot put right, a site to allow, the plan's pull request to merge"
  source="sh \"$(cd "$(dirname "$0")" && pwd)/source.sh\""
  say "- a file of the user's (a sheet, an export, a screenshot) that they point to is read where it is, as any file is, and never copied into"
  say "  the project. Nothing real of it is written in a document: an example is invented, and said to be. It is listed in $folder/sources.md"
  say "  (what it is, its full path, the date). Before the plan's pull request is opened, each file listed is checked for, and what is found"
  say "  (the place, never the value) is rewritten or shown to the user: $source scan FILE $folder"
  say "  a plan drawn again after it was committed is scanned in the lines it changed alone: $source scan FILE $folder --since HEAD"
  say "- found: ${found:-no planning document}"
  # Open issues not placed yet never stand before a slice that is planned and merged: it is built first, and they are placed after (0.2.0).
  after=""; { [ "$(told issuesonly)" = 1 ] && [ -z "$next" ] && [ -z "$missing" ] && [ -n "$chosen" ]; } && after=yes
  [ -z "$list" ] || count "$dir/$list" "$list"
  if [ -n "$ledger" ]; then
    own=""; [ -z "$slice" ] || own=$(numbered "$dir/$slice" "slice.md")
    printf '%s\n' "$ledger" | grep -v '^@' | sed "s|@DOCUMENT@|$slice/$own|" | { [ -z "$after" ] && cat || sed 's|^- a coming-back to the slices is due:$|- a coming-back to the slices is due after the build, not before it:|'; }
    [ -z "$unread" ] || say "- whether a coming-back to the slices is due is not known: the tracker could not be read"
    if [ "$(told table)" = 1 ]; then
      if [ "$(told built)" = 1 ]; then
        versions=$(cd "$dir" && ls -d [0-9][0-9][0-9]_slices*.md 2>/dev/null | wc -l)
        say "- a changed set is a new document, the earlier one left as it is: $folder/${number}_slices-v$(printf '%03d' $((versions + 1))).md"
      else
        say "- a changed set is corrected in place ($folder/$set): no slice is built from it yet"
      fi
    fi
  fi
  [ -z "$disorder" ] || printf '%s' "$disorder"
  if [ -n "$ledger" ] && [ -z "$missing" ] || { [ -n "$ledger" ] && [ -z "$chosen" ]; } || [ "$(told due)" = 1 ]; then
    # Past the set, what comes next is the set's to say before the documents'.
    if [ "$(told table)" = 0 ]; then
      next_stage "slice (the set is to be written as that table, in $folder/$set)"; return 0
    elif [ "$(told due)" = 1 ] && [ -z "$after" ]; then
      next_stage "slice, the coming-back (before anything else is planned)"; return 0
    elif [ "$(told done)" = 1 ] && [ "$(told questions)" != 0 ]; then
      next_stage "requirements (every slice cut so far is built, and $(told questions) questions of $folder/$list are not yet confirmed: their answers may add to the list, and the activity is not done before them)"; return 0
    elif [ "$(told done)" = 1 ]; then
      next_stage "none: every slice of this activity is built and every requirement checked; which row of the scope map is the next \"now\" is the user's to say"; return 0
    elif [ -z "$chosen" ] && [ "$(told open)" != 0 ]; then
      next_stage "slice (the user chooses where to start; the chosen slice's own document: $folder/slice-NNN/${number}_slice.md, NNN its number in the set)"; return 0
    elif [ -z "$chosen" ]; then
      next_stage "slice (every slice of the set is built and $(told unchecked) of the requirements are not checked: the set does not cover the list)"; return 0
    fi
  fi
  [ -z "$skipped" ] || say "$skipped"
  if [ -n "$approach" ]; then
    commits=$(say "$counted" | awk '$1 == "@commits" { print $2 }'); listed=$(say "$counted" | awk '$1 == "@listed" { print $2 }')
    [ "$commits" = "$listed" ] || say "- the decisions of $approach commit to $commits and its \"Committed to\" lists $listed: research starts from that list, so the two must agree"
    if [ -n "$research" ]; then
      say "- a changed approach is a new document, the earlier one left as it is: $folder/$slice/${number}_approach.md"
      for file in $stale; do
        say "- no longer stands, its thing is not committed to in $approach: $folder/$rfolder/$file (it is left as it is, but for a first line to be added that says so)"
      done
    else
      say "- a changed approach is corrected in place ($folder/$approach): no research is written from it yet"
    fi
  fi
  case "$next" in
    research*)
      if [ -n "$approach" ] && [ "$listed" != 0 ]; then
        say "- to research, committed to in $folder/$approach:"
        say "$counted" | grep -v '^@' | sed "s|@RESEARCH@|$folder/${rfolder:-$slice/${number}_research}/|"
      elif [ -n "$approach" ]; then
        say "- nothing is committed to in $folder/$approach: no outside system is researched"
      fi ;;
  esac
  # The page reader, from the approach through the plan: a page may still have to be read at any stage of a slice (a lead the user
  # passes on late, a site they allow late, a version the stack needs), and a session given no command read it some other way.
  case "$next" in
    approach*|research*|core*|questions*|security*|answers*|"tests of open facts"*|design*|screens*|"stack and repository"*|readiness*|"the owner's list"*)
      say "- a page of documentation is read with: $PAGE fetch URL --to $folder/$slice/pages"
      say "  and every quote written from one is then looked for in its saved page: $PAGE check $folder/$slice/pages DOCUMENT"
      kept=$(ls "$dir/$slice/pages"/*.txt 2>/dev/null | wc -l | tr -d ' ')
      [ "$kept" = 0 ] || say "- $kept pages are already kept in $folder/$slice/pages, read from their copies: $PAGE kept $folder/$slice/pages" ;;
  esac
  case "$next" in
    core*)
      say "- the core is checked and drawn by script, never written by hand: $CORE draw $folder/$slice"
      say "- the prototype is shown to the user by a link, never by a path: $SHOW start $folder/$slice serves its pages and prints the links to give them; $SHOW stop ends it"
      say "  where they would look on their phone: $SHOW start $folder/$slice --reach serves them on this machine's network too, to anyone there who has the link, until stopped" ;;
    security*)
      say "- what kept.md lists and the documents name: $QUESTIONS things $folder/$slice"
      say "  the questions are drawn again with security.md by script, never written by hand: $QUESTIONS draw $folder/$slice" ;;
    answers*)
      say "- the questions no answer settles yet, sixty at a time: $ANSWERS next $folder/$slice"
      say "  what the answers still need looked up in the research, together: $ANSWERS lookups $folder/$slice"
      say "  the answers are checked and drawn by script once none is left: $ANSWERS draw $folder/$slice" ;;
    questions*)
      say "- what a question may apply to, and the library's kinds: $QUESTIONS things $folder/$slice"
      say "  the questions of a kind, every kind read, four or five at a time: $QUESTIONS library KIND KIND ..."
      say "  the questions are drawn from kept.md by script, never written by hand: $QUESTIONS draw $folder/$slice" ;;
    "tests of open facts"*)
      say "- the tests the answers leave, the gravest first, and the decisions for the owner not read yet: $OPEN next $folder/$slice"
      say "  a test is run, and what it printed kept, only by: $OPEN run $folder/$slice T1"
      say "  a key of a test environment is typed by the user at a hidden prompt, in a terminal of their own in the project's folder, never in the conversation: $OPEN key NAME"
      say "  what a page would say is looked up as the answers' look-ups are: $ANSWERS lookups $folder/$slice"
      say "  each answer that speaks of a thing committed to is read against the words it quotes by a second reader, which costs a little: $OPEN read $folder/$slice"
      say "  the answers and the open facts are checked and drawn together by script: $OPEN draw $folder/$slice"
      if [ -n "$obrought" ]; then say "- a decision the owner takes on their list is recorded in $folder/$adone, and one they leave is recorded there too (\`Decided: left: <what happens then> (the user, DATE: \"their words\")\`); both are then drawn again: $OPEN draw $folder/$slice"
      else say "- a decision the owner takes on their list is recorded in $folder/$adone, and the answers drawn again: $ANSWERS draw $folder/$slice"; fi ;;
    design*)
      say "- what the earlier stages settled that has no home in the design yet, sixty at a time, and what does not hold as written: $DESIGN next $folder/$slice"
      say "  the design is checked and drawn by script, never written by hand: $DESIGN draw $folder/$slice"
      [ -z "$dbrought" ] || say "- a decision the owner takes on the design's list is recorded on that decision in $folder/$ddone (\`Decided: <the choice> (the user, DATE: \"their words\")\`), and the design drawn again: $DESIGN draw $folder/$slice"
      if [ -n "$odone" ]; then say "- a decision the owner takes on an answer is recorded in $folder/$adone, and the answers and the open facts drawn again: $OPEN draw $folder/$slice"
      elif [ -n "$adone" ]; then say "- a decision the owner takes on an answer is recorded in $folder/$adone, and the answers drawn again: $ANSWERS draw $folder/$slice"; fi ;;
    screens*)
      say "- what a person is shown that no state of a screen shows yet, and what does not hold as written (the design system, a state, a page): $SCREENS next $folder/$slice"
      say "  the project's design system is $folder/design-system.md, written once and approved by the user; a state's page is a file of HTML in the folder beside the screens' document, of the same name without its ending"
      say "  the screens are checked, each page opened in this machine's browser and measured, and drawn by script, never written by hand: $SCREENS draw $folder/$slice"
      say "- a page is shown to the user by a link, never by a path (the project's files are not on their machine): $SHOW start $folder/$slice [PAGE ...] serves the pages and prints the links to give them; $SHOW stop ends it"
      [ -z "$sbrought" ] || say "- a decision the owner takes on the screens' list is recorded on that decision in $folder/$sdone (\`Decided: <the choice> (the user, DATE: \"their words\")\`), and the screens drawn again: $SCREENS draw $folder/$slice"
      [ -z "$ddone" ] || say "- the design is changed only in $folder/$ddone, and drawn again by script: $DESIGN draw $folder/$slice" ;;
    "stack and repository"*)
      say "- what the slice forces to be picked and has no pick yet, and what does not hold as written (a pick, the checks, the repository): $STACK next $folder/$slice"
      say "  a version, and what a boundary needs of a pick, are read from a page kept with the page command above, never remembered"
      say "  each download address asked for its headers alone from this machine, nothing downloaded or run, before drawing: $STACK try $folder/$slice"
      say "  the stack is checked and drawn by script, never written by hand: $STACK draw $folder/$slice"
      say "- a remote the project lacks is made here at the user's word, with the code host's tool, which sends nothing yet; nothing else is sent while a project is planned"
      # A file the stack downloads is built for one processor: a plan named the Intel files for a machine that is ARM.
      case "$(uname -m 2>/dev/null)" in arm64|aarch64) cpu=arm64 ;; x86_64|amd64) cpu=x64 ;; *) cpu=$(uname -m 2>/dev/null) ;; esac
      say "- a build runs on this machine, $(uname -s 2>/dev/null) on $cpu: a file the stack downloads for it is the one built for $cpu; CI's, on its own runners, is named apart"
      [ -z "$kbrought" ] || say "- a decision the owner takes on the stack's list is recorded on that decision in $folder/$kdone (\`Decided: <the choice> (the user, DATE: \"their words\")\`), and the stack drawn again: $STACK draw $folder/$slice"
      [ -z "$ddone" ] || say "- the design is changed only in $folder/$ddone, and drawn again by script: $DESIGN draw $folder/$slice"
      [ -z "$sdone" ] || say "- the screens are changed only in $folder/$sdone and their pages, and drawn again by script: $SCREENS draw $folder/$slice"
      if [ -n "$odone" ]; then say "- a decision the owner takes on their list is recorded in $folder/$adone, and the answers and the open facts drawn again: $OPEN draw $folder/$slice"
      elif [ -n "$adone" ]; then say "- a decision the owner takes on their list is recorded in $folder/$adone, and the answers drawn again: $ANSWERS draw $folder/$slice"; fi ;;
    *)
      # The answers stay the place a decision of the owner's is recorded, whatever stage is next.
      [ -z "$ddone" ] || say "- the design is changed only in $folder/$ddone, and drawn again by script: $DESIGN draw $folder/$slice"
      [ -z "$sdone" ] || say "- the screens are changed only in $folder/$sdone and their pages, and drawn again by script: $SCREENS draw $folder/$slice"
      if [ -n "$kdone" ]; then
        say "- the stack is changed only in $folder/$kdone, and drawn again by script: $STACK draw $folder/$slice"
        say "  a package, a tool, a framework or a language the user asks for is the stack's to take, with its text; its own page is read with: $PAGE fetch URL --to $folder/$slice/pages"
      fi
      if [ -n "$odone" ]; then say "- a decision the owner takes on their list is recorded in $folder/$adone, and the answers and the open facts drawn again: $OPEN draw $folder/$slice"
      elif [ -n "$adone" ]; then say "- a decision the owner takes on their list is recorded in $folder/$adone, and the answers drawn again: $ANSWERS draw $folder/$slice"; fi ;;
  esac
  case "$next" in
    readiness*)
      say "- what does not hold across the plan, each with the stage whose it is, and what each pick of the stack is still to be held against: $READY next $folder/$slice"
      say "  the plan is checked as a whole and drawn by script, never written by hand: $READY draw $folder/$slice"
      say "  readiness changes no document of an earlier stage: what does not hold there goes back to its stage, by the drawing" ;;
    "the stack proven"*)
      if [ -n "$BUILD" ]; then
        b="python3 -I \"$BUILD\""; s="$folder/$slice"
        say "- the stack's proof is the build's own step 0, steered by the build's text: $b preflight $s --proof says what it needs and makes, and asks nothing;"
        say "  on the user's one yes (the build's too), $b yes $s, then $b prove $s takes it one thing at a time ($b prove $s --do does each)"
        say "  where the user says no or not now: $b prove $s --not \"WHY\", and the build's first step proves it after the merge"
      else
        say "- the stack's proof is the build's: where this plugin has no build here, it is not proven, and the plan's stage comes next"
      fi ;;
    "the owner's list"*)
      kept_worktree
      say "- what the plan leaves open with no word yet on what happens if it is left, and what does not hold in the list as written: $PLAN next $folder/$slice"
      say "  the plan is drawn by script, never written by hand, and its drawing is the text of its pull request: $PLAN draw $folder/$slice"
      say "  the pull request is opened, brought up to date or found merged by one command, never by hand: $OPENPLAN $folder/$slice"
      say "  nothing of the plan is changed from here: what the user wants changed is changed at the stage whose it is, and every stage after it drawn again" ;;
  esac
  if [ -n "$sentby" ]; then
    say "- sent back by $sentby ($folder/$sentin), each to the stage whose it is:"
    sent_back "$dir/$sentin"
    say "- each is said to the user, then taken up at once, unasked: each is taken up at its stage, the earliest stage first, with that stage's text: only what was sent back is changed, in that stage's own document, which is then drawn again by its own command"
    say "  a thing sent back that its stage's own document already settles changes nothing there: say which of its words settle it; it is then for $sentby to take up again, not the earlier stage"
    say "  every stage after a changed one is then drawn again in its order: read the documents again after each"
  fi
  if [ -n "$next" ]; then next_stage "$next"; return 0; fi
  # A slice fully planned goes to the build; it is built when merged work names its criteria.
  kept_worktree
  say "- every planning document of slice ${chosen:-${slice#slice-}} exists"
  next_stage "none, slice ${chosen:-${slice#slice-}} is planned and ready to build"
  [ -z "$after" ] || say "  the open issues not placed yet do not stand before it: they are placed in the set after the build, at the coming-back"
  if [ -n "$BUILDER" ]; then
    b="python3 -I \"$BUILDER\""; s="$folder/$slice"
    say "  the build: its text is the build skill; $b begin $s checks this machine and says what the user's one yes covers, changing nothing; on their yes, $b begin $s --yes makes the worktree and says what to read"
  elif [ -n "$BUILD" ]; then
    b="python3 -I \"$BUILD\""; s="$folder/$slice"
    say "  the build: $b preflight $s says what it needs and asks nothing; on the user's yes, $b yes $s, then $b next $s takes it one thing at a time"
  else
    say "  the build is a stage like any other: where it has no text of its own here it is not built yet, and the slice is not built another way"
  fi
}

case "${1:-}" in
  report) report ;;
  folder) recorded; [ -z "$folder" ] || [ ! -d "$(inside "$folder")" ] || inside "$folder" ;;
  remember) remember "${2:-}" ;;
  *) sed -n '4,7p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
