#!/bin/sh
# The machine a session starts on: its system, the VM tool, its sign-in, its locks, its VMs.
#
#   machine.sh inspect          print what is there; changes nothing
#   machine.sh secure           turn every lock on; exit 0 only when all are on
#   machine.sh install [--yes]  install the VM tool; without --yes, only say what would run
#   machine.sh create           make this project's VM, a private copy of its repository; locks first
#   machine.sh web [open|lock]  whether this project's VM can read any website; open that while the
#                               project is planned, lock it again before anything is built
#   machine.sh name             the name of this project's VM
#   machine.sh seen             the folder of this machine the VM's planning documents are copied to
#   machine.sh where            inside or outside a VM
#   machine.sh here             for the startup report: where this session is, in a line or two. A project is
#                               planned where the session is; the VM tool is looked at only for a build
#
# Exit 3 with a line starting "REFUSED" when a tool answers in a way this script does not
# recognise: nothing is guessed from an answer it cannot read.
set -u

say() { printf '%s\n' "$*"; }
refuse() { say "- REFUSED: $*"; exit 3; }
have() { command -v "$1" >/dev/null 2>&1; }
# The VM tool may add a boxed notice to anything it prints (an update is available: met on
# a real machine, where it made a VM's name unreadable). No answer of its own starts a line
# with a box's edge, so those lines and blank ones are dropped before anything is read.
EDGE=$(printf '\342')
tool() {
  _answer=$(command sbx "$@" 2>&1); _status=$?
  [ -z "$_answer" ] || say "$_answer" | LC_ALL=C grep -v -e "^$EDGE" -e '^[[:space:]]*$'
  return $_status
}
SELF="$(cd "$(dirname "$0")" && pwd)/machine.sh"

# Inside a VM the tool made there is nothing of the tool to inspect: the locks are set outside.
# The tool is never installed inside its own VMs, so where it is installed is the outside.
# Inside a VM the VM tool is not there. A name that answers "command not found" is not the tool
# either (met in the evaluation, 2026-12-01, where a stand-in sits under the tool's name).
# The mark is the folder the VM tool mounts. An evaluation scenario runs inside a real VM and stands in a machine of its
# own (the folder `.cache/machine` where the run starts): whether that machine is a VM is what its own mark says, so that
# a scenario on the user's own machine is not taken for the VM it is run in.
mark() {
  [ -z "${KD_VM_MARK:-}" ] || { say "$KD_VM_MARK"; return 0; }
  d=$(pwd -P)
  while [ -n "$d" ]; do
    [ ! -d "$d/.cache/machine/sys" ] || { say "$d/.cache/machine/sys/inside-vm"; return 0; }
    [ "$d" != / ] || break
    d=$(dirname "$d")
  done
  say /run/sandbox
}
inside() { [ -e "$(mark)" ] && ! { have sbx && { sbx version >/dev/null 2>&1; [ $? -ne 127 ]; }; }; }
INSIDE="- this session is inside a VM (Docker Sandboxes): the project is worked on here"
# A project is planned where the session is (decision 79): planning writes documents and runs this plugin's own
# scripts, and installs and builds nothing. The VM is for the build.
OUTSIDE="- this session is on the user's own machine, in the project's own folder: the project is planned here"
OUTSIDE_RULE="- while a project is planned, only its planning folder is written (and what a stage's own text names): no code is written, nothing is installed and nothing is built here. A build runs inside a VM, made then, with the user's yes"
# Steering a session from another device (Claude's remote control) lets nothing inside a VM
# touch the machine outside it: it is the user's choice, not a lock (decision 73). The setting
# is the VM tool's, for every VM, and is changed outside them.
STEER=claude.remoteControl
STEER_ON="sbx settings set $STEER true"
# The one folder of the user's machine a VM can write to: a folder beside the project, given to
# the VM when it is made, where the planning documents are copied as they are written
# (seen.sh, after each thing a session does). The project itself is never shared.
SEEN="${KD_SEEN:-/kd-seen}"
seen_copy="changing a copy changes nothing in the VM"

# One VM per project, named for its folder; the number keeps two folders of one name apart.
project_root() { git rev-parse --show-toplevel 2>/dev/null || pwd -P; }
vm_name() {
  root=$(project_root)
  short=$(basename "$root" | tr 'A-Z' 'a-z' | tr -c 'a-z0-9\n' '-' | sed 's/^-*//; s/-*$//')
  say "kd-${short:-project}-$(printf '%s' "$root" | cksum | cut -d' ' -f1)"
}
seen_folder() { say "$(project_root)-planning"; }
# Reads the VM's name. A VM made with no such folder (before copies were kept, or where the folder could
# not be made) cannot be given one.
seen_line() {
  about=$(tool inspect "$1" 2>&1) || refuse "\`sbx inspect\` failed: $about"
  case "$about" in
    *":$SEEN"*) say "- its planning documents, copied to this machine as they are written ($seen_copy): $(seen_folder)" ;;
    *) say "- its planning documents are not copied to this machine: this VM was made with no folder to copy them to. One is copied out by the user, in their own terminal: sbx cp $1:$(project_root)/FOLDER $(seen_folder)" ;;
  esac
}
# A pause leaves a handoff in the planning folder, and its copy on this machine says so here.
paused_line() {
  [ ! -f "$(seen_folder)/handoff.md" ] || say "- this project was paused part-way through a stage: its handoff is $(seen_folder)/handoff.md, and the stage goes on from it inside the VM"
}
inside_lines() {
  say "$INSIDE"
  if [ -f "$SEEN/.where" ]; then
    say "- the planning documents are copied, as they are written, to a folder of the user's own machine ($seen_copy): $(head -1 "$SEEN/.where")"
  else
    say "- nothing written here is copied to the user's own machine: this VM was made with no folder to copy them to. A folder is copied out by the user, in a terminal of their own machine: sbx cp $(vm_name):$(project_root)/FOLDER $(seen_folder)"
  fi
  say "- steering this session from another device (Claude's remote control) is switched on outside the VM, by the user, in a terminal of their own machine: $STEER_ON"
}
steer_line() {
  settings=$(tool settings ls 2>&1) || refuse "\`sbx settings ls\` failed: $settings"
  case "$(say "$settings" | awk -v k="$STEER" '$1==k {print $2}')" in
    true) say "- steering a session in a VM from another device (Claude's remote control): on, by the user's choice; off again: sbx settings set $STEER false" ;;
    false) say "- steering a session in a VM from another device (Claude's remote control): off; it is the user's choice, switched on by: $STEER_ON" ;;
    *) refuse "\`sbx settings ls\` gave neither true nor false for $STEER" ;;
  esac
}
continue_line() { say "- continuing inside it (the user's to run, in their own terminal): sbx run --name $1"; }

# What the VM tool's install page lists (docs.docker.com/ai/sandboxes/install, read 2026-11-21).
# Sets system, supported (yes|no), why, install_cmd, installer, installer_name.
detect_system() {
  kernel=$(uname -s 2>/dev/null) || refuse "uname did not answer"
  arch=$(uname -m 2>/dev/null) || refuse "uname did not answer"
  supported=yes; why=""; install_cmd=""; installer=""; installer_name=""
  case "$kernel" in
    Darwin)
      version=$(sw_vers -productVersion 2>/dev/null) || refuse "sw_vers did not answer"
      major=${version%%.*}
      case "$major" in ''|*[!0-9]*) refuse "sw_vers answered '$version', not a version of macOS" ;; esac
      system="macOS $version on $arch"
      install_cmd="brew trust docker/tap && brew install docker/tap/sbx"; installer=brew; installer_name=Homebrew
      if [ "$arch" != arm64 ]; then supported=no; why="on macOS it needs Apple silicon"
      elif [ "$major" -lt 14 ]; then supported=no; why="it needs macOS 14 or later"; fi ;;
    Linux)
      file="${KD_OS_RELEASE:-/etc/os-release}"
      field() { [ -r "$file" ] && sed -n "s/^$1=//p" "$file" | head -1 | tr -d '"'; }
      id=$(field ID); name=$(field NAME); version=$(field VERSION_ID)
      system="${name:-Linux}${version:+ $version} on $arch"
      install_cmd="curl -fsSL https://get.docker.com | sudo REPO_ONLY=1 sh && sudo apt install docker-sbx"
      case "$(uname -r 2>/dev/null)" in
        *[Mm]icrosoft*) supported=no; why="its documentation does not list Linux inside Windows (WSL)" ;;
        *)
          number=$(say "$version" | awk -F. '/^[0-9]+(\.[0-9]+)?$/ {print $1 * 100 + $2}')
          if [ "$id" != ubuntu ] || [ -z "$number" ] || [ "$number" -lt 2404 ]; then
            supported=no; why="on Linux it needs Ubuntu 24.04 or later"
          else case "$arch" in x86_64|aarch64|arm64) ;; *) supported=no; why="it needs a 64-bit processor" ;; esac
          fi ;;
      esac ;;
    MINGW*|MSYS*|CYGWIN*)
      build=${kernel##*-}
      case "$build" in ''|*[!0-9]*) refuse "uname answered '$kernel', with no Windows build number" ;; esac
      install_cmd="winget install -h Docker.sbx"; installer=winget; installer_name=winget
      if [ "$build" -lt 22000 ]; then system="Windows 10 (build $build) on $arch"; supported=no; why="it needs Windows 11"
      else
        system="Windows 11 (build $build) on $arch"
        [ "$arch" = x86_64 ] || { supported=no; why="on Windows it needs an Intel or AMD processor"; }
      fi ;;
    *) system="$kernel on $arch"; supported=no; why="it runs on macOS, Windows 11 and Ubuntu only" ;;
  esac
}

DEFAULT_HOSTS="api.anthropic.com,claude.ai,platform.claude.com,github.com,api.github.com,registry.npmjs.org"

# Every setting that lets something inside a VM touch the computer outside it; each must be false.
locks() {
  cat <<'LOCKS'
browser.enabled|It cannot open pages in your own web browser
claude.chrome|It cannot see or control your own browser tabs
clipboard.imagePaste|It cannot read pictures you copied
clipboard.textCopy|It cannot put text on your clipboard
LOCKS
}
NETWORK_LOCK="It can reach only the few websites on its list"

# The sites a rule for every VM allows beyond the list. A named site is the user's own standing choice: it is said, and is no lock off.
# A rule for any site of a kind (a `*` in it) is: no list holds it. $2 says which are wanted: named, or any (those with a `*`).
extra_hosts() {
  say "$1" | awk -v list=",$DEFAULT_HOSTS," -v want="$2" '
    $1=="allow" && $3=="network" && index(list, "," $2 ",")==0 && ((index($2, "*")>0) == (want=="any")) {printf "%s%s", sep, $2; sep=", "}'
}
# Prints the named sites every VM can also reach, as one line; nothing where there is none or the network is not refused by default.
also_line() {
  case "$(tool policy ls 2>&1)" in *default-deny-all*) ;; *) return 0 ;; esac
  rules=$(tool policy inspect local-policy 2>&1) || return 0
  named=$(extra_hosts "$rules" named)
  [ -z "$named" ] || say "- every VM of this machine can also reach, by a rule of the user's own: $named"
}

# Prints one line per lock that is off; nothing when all are on.
locks_off() {
  settings=$(tool settings ls 2>&1) || refuse "\`sbx settings ls\` failed: $settings"
  locks | while IFS='|' read -r key words; do
    value=$(say "$settings" | awk -v k="$key" '$1==k {print $2}')
    case "$value" in
      false) ;;
      true) say "  - OFF: $words ($key)" ;;
      *) say "- REFUSED: \`sbx settings ls\` gave '$value' for $key, neither true nor false" ;;
    esac
  done
  policies=$(tool policy ls 2>&1) || refuse "\`sbx policy ls\` failed: $policies"
  case "$policies" in
    *default-deny-all*)
      rules=$(tool policy inspect local-policy 2>&1) || refuse "\`sbx policy inspect\` failed: $rules"
      extra=$(extra_hosts "$rules" any)
      [ -z "$extra" ] || say "  - OFF: $NETWORK_LOCK (every VM can also reach $extra)" ;;
    *) say "  - OFF: $NETWORK_LOCK (the network is not refused by default)" ;;
  esac
}

# While a project is planned its VM may read any website and send to none (decision 52): one rule
# of that VM alone, for the web's reading methods only. An address no list could hold shows
# whether the rule is there, and the tool's answer names it.
READ_PROBE="https://kd-web-reading.invalid/"
web_rule() {
  answer=$(tool policy check http --sandbox "$1" "$READ_PROBE" 2>&1)
  case "$answer" in
    *"Allowed:"*)
      rule=$(say "$answer" | awk '$1=="Rule:" {print $2}')
      [ -n "$rule" ] || refuse "this VM can read any website by a rule \`sbx policy check\` does not name: $answer"
      say "$rule" ;;
    *"Denied:"*) ;;
    *) refuse "\`sbx policy check\` answered '$answer'" ;;
  esac
}
web_line() {
  rule=$(web_rule "$1") || { say "$rule"; exit 3; }
  if [ -n "$rule" ]; then
    say "- websites from this VM: any can be read and nothing sent, while the project is planned; locking it to its list again, before anything is built: sh \"$SELF\" web lock"
  else
    say "- websites from this VM: only the few on its list; letting it read any website and send to none, while the project is planned: sh \"$SELF\" web open"
  fi
}
# The one way from a VM to the user's own browser: one port of the VM published on this machine only
# (127.0.0.1), so that pages a stage draws inside the VM are opened by a link. The VM tool keeps it across
# the VM's stops; the VM is told the number in a file, which the stage's script reads to say the links.
DOOR=8765
door_of() { tool port ls "$1" 2>/dev/null | awk -v p="$DOOR" '$3 == p { print $2; exit }'; }
door_line() {
  at=$(door_of "$1")
  if [ -z "$at" ]; then
    for try in 8765 8766 8767 8768 8769 8770 8771 8772 8773 8774 8775 8776 8777 8778 8779 8780 8781 8782 8783 8784; do
      if tool port publish "$1" "127.0.0.1:$try:$DOOR" >/dev/null 2>&1; then at=$try; break; fi
    done
  fi
  if [ -z "$at" ]; then
    say "- pages shown from this VM: none can be: no port from 8765 to 8784 of this machine could be given to it. Free one, then: sh \"$SELF\" door"
    return 0
  fi
  if tool exec "$1" sh -c "mkdir -p \"\$HOME/.kd-dev-team\" && echo $at > \"\$HOME/.kd-dev-team/shown-at\"" >/dev/null 2>&1; then
    say "- pages shown from this VM: at http://localhost:$at, on this machine only, while a stage serves them"
  else
    say "- pages shown from this VM: port $at is its own, and the VM could not be told so. Again: sh \"$SELF\" door"
  fi
}
door() {
  inside && refuse "this session is inside a VM: what reaches this machine from a VM is set outside it"
  have sbx || refuse "the VM tool is not installed: there is no VM to show pages from"
  vms=$(tool ls -q 2>&1) || refuse "\`sbx ls\` failed: $vms"
  mine=$(vm_name)
  say "$vms" | grep -qx "$mine" || refuse "this project has no VM yet: sh \"$SELF\" create makes it"
  door_line "$mine"
}
web() {
  inside && refuse "this session is inside a VM: what a VM can reach is set outside it"
  have sbx || refuse "the VM tool is not installed: there is no VM to open or lock"
  vms=$(tool ls -q 2>&1) || refuse "\`sbx ls\` failed: $vms"
  mine=$(vm_name)
  say "$vms" | grep -qx "$mine" || refuse "this project has no VM yet: sh \"$SELF\" create makes it"
  rule=$(web_rule "$mine") || { say "$rule"; exit 3; }
  case "${1:-}" in
    open)
      [ -n "$rule" ] || done=$(tool policy allow network --sandbox "$mine" "**" --method GET,HEAD 2>&1) \
        || refuse "\`sbx policy allow\` failed: $done" ;;
    lock)
      while [ -n "$rule" ]; do
        done=$(tool policy rm network --force --id "$rule" --sandbox "$mine" 2>&1) || refuse "\`sbx policy rm\` failed: $done"
        was=$rule; rule=$(web_rule "$mine") || { say "$rule"; exit 3; }
        [ "$rule" != "$was" ] || refuse "the rule $rule is still there after \`sbx policy rm\`"
      done ;;
    "") ;;
    *) refuse "web takes open, lock or nothing" ;;
  esac
  web_line "$mine"
}

# Prints the lock lines; returns 0 only when every lock is on.
lock_lines() {
  off=$(locks_off) || { say "$off"; exit 3; }
  case "$off" in *"REFUSED"*) say "$off" | grep REFUSED; exit 3 ;; esac
  total=$(( $(locks | wc -l) + 1 ))
  if [ -z "$off" ]; then say "- locks: all $total on"; also_line; return 0; fi
  say "- locks: $(say "$off" | wc -l | tr -d ' ') of $total OFF"
  say "$off"
  return 1
}

# Says whether this project has its VM and, with every lock on, how it is made or entered.
# Reads vms (the VM names) and all_on.
project_lines() {
  mine=$(vm_name)
  if say "$vms" | grep -qx "$mine"; then
    say "- VM for this project: $mine"
    [ "$all_on" != yes ] || { web_line "$mine"; seen_line "$mine"; paused_line; continue_line "$mine"; }
  else
    say "- VM for this project: none"
    [ "$all_on" = yes ] || return 0
    if git rev-parse --git-dir >/dev/null 2>&1; then what="a private copy of this repository, inside a new VM"
    else what="this folder becomes a git repository first; then a private copy of it, inside a new VM"; fi
    say "- making it ($what): sh \"$SELF\" create"
    say "- a VM just made can read any website and send to none, while the project is planned; it is locked to its list again before anything is built"
    say "- its planning documents are copied, as they are written, to a folder made beside the project ($seen_copy): $(seen_folder)"
  fi
}

inspect() {
  if inside; then inside_lines; return 0; fi
  detect_system
  if [ "$supported" = no ]; then
    say "- system: $system: NOT supported by the VM tool ($why)"
    say "- VM tool (Docker Sandboxes, \`sbx\`): no version of it runs on this system"
    return 0
  fi
  say "- system: $system (supported by the VM tool)"
  # A name that answers "command not found" is not the tool (an evaluation's stand-in for a machine without it, as in `inside`).
  if ! have sbx || { command sbx version >/dev/null 2>&1; [ $? -eq 127 ]; }; then
    say "- VM tool (Docker Sandboxes, \`sbx\`): not installed"
    say "- the command that would install it (not run): $install_cmd"
    [ -z "$installer" ] || say "- $installer_name, which that command uses: $(have "$installer" && say installed || say "not installed")"
    return 0
  fi
  version=$(tool version 2>&1 | head -1)
  case "$version" in
    "sbx version v"[0-9]*) version=${version#sbx version }; version=${version%% *} ;;
    *) refuse "\`sbx version\` answered '$version'" ;;
  esac
  say "- VM tool (Docker Sandboxes, \`sbx\`): installed ($version)"
  if vms=$(tool ls -q 2>&1); then :; else
    case "$vms" in
      *"not signed in"*|*"not authenticated"*)
        say "- signed in to the VM tool: no (\`sbx login\` signs in; it opens a browser and cannot be run by a script)"
        return 0 ;;
      *) refuse "\`sbx ls\` failed: $vms" ;;
    esac
  fi
  say "- signed in to the VM tool: yes"
  all_on=yes; lock_lines || all_on=no
  [ "$all_on" = yes ] || say "- turning every lock on: sh \"$SELF\" secure"
  steer_line
  if [ -z "$vms" ]; then say "- VMs: none"; else
    say "$vms" | grep -qv '^[A-Za-z0-9][A-Za-z0-9_.-]*$' && refuse "\`sbx ls -q\` gave a line that is not a VM's name: $vms"
    say "- VMs: $(say "$vms" | wc -l | tr -d ' ') ($(say "$vms" | tr '\n' ' ' | sed 's/ $//; s/ /, /g'))"
  fi
  project_lines
}

# Always a private copy, never the user's folder itself; never while a lock is off.
create() {
  inside && refuse "this session is already inside a VM: none is made from here"
  have sbx || refuse "the VM tool is not installed: no VM can be made"
  vms=$(tool ls -q 2>&1) || refuse "\`sbx ls\` failed: $vms"
  mine=$(vm_name)
  if say "$vms" | grep -qx "$mine"; then
    say "- VM for this project: $mine (already there; nothing made)"; continue_line "$mine"; return 0
  fi
  secure >/dev/null || { say "not made: a lock is still off"; lock_lines; return 1; }
  git rev-parse --git-dir >/dev/null 2>&1 || git init -q || refuse "\`git init\` failed in $(pwd -P)"
  mine=$(vm_name)
  seen=$(seen_folder)
  # Where the folder cannot be made (nothing beside the project can be written), the VM is made without it, and said so.
  if { mkdir -p "$seen" && say "$seen" > "$seen/.where"; } 2>/dev/null; then
    made=$(cd "$(project_root)" && tool --no-input create --clone --name "$mine" claude . "$seen:$SEEN" 2>&1) \
      || refuse "\`sbx create\` failed: $made"
  else
    say "- the folder $seen could not be made: the VM is made with no folder to copy its planning documents to"
    made=$(cd "$(project_root)" && tool --no-input create --clone --name "$mine" claude . 2>&1) \
      || refuse "\`sbx create\` failed: $made"
  fi
  say "- VM for this project: $mine (just made)"
  seen_line "$mine"
  done=$(tool policy allow network --sandbox "$mine" "**" --method GET,HEAD 2>&1) || refuse "\`sbx policy allow\` failed: $done"
  web_line "$mine"
  door_line "$mine"
  continue_line "$mine"
}

secure() {
  have sbx || refuse "the VM tool is not installed: there is nothing to lock"
  settings=$(tool settings ls 2>&1) || refuse "\`sbx settings ls\` failed: $settings"
  locks | while IFS='|' read -r key words; do
    [ "$(say "$settings" | awk -v k="$key" '$1==k {print $2}')" = false ] || tool settings set "$key" false >/dev/null
  done
  case "$(tool policy ls 2>&1)" in *default-deny-all*) ;; *) sbx policy init deny-all >/dev/null ;; esac
  tool policy allow network "$DEFAULT_HOSTS" >/dev/null
  lock_lines || return 1
  vms=$(tool ls -q 2>&1) || refuse "\`sbx ls\` failed: $vms"
  all_on=yes; project_lines
}

install() {
  detect_system
  [ "$supported" = yes ] || refuse "$system is not supported by the VM tool ($why): nothing to install"
  if have sbx; then say "the VM tool is already installed"; return 0; fi
  if [ "${1:-}" != "--yes" ]; then
    say "not installed: this needs the user's yes. It would run: $install_cmd"
    return 1
  fi
  case "$kernel" in
    Darwin)
      have brew || { say "not installed: Homebrew is needed first (https://brew.sh)"; return 1; }
      brew trust docker/tap && brew install docker/tap/sbx ;;
    Linux)
      say "not installed: on Linux the command asks for an administrator's password, so it is the user's to run: $install_cmd"
      return 1 ;;
    *)
      have winget || { say "not installed: winget is needed first"; return 1; }
      winget install -h Docker.sbx ;;
  esac
}

case "${1:-}" in
  inspect) inspect ;;
  secure) secure ;;
  install) shift; install "$@" ;;
  create) create ;;
  web) shift; web "$@" ;;
  door) door ;;
  name) vm_name ;;
  seen) seen_folder ;;
  where) if inside; then say inside; else say outside; fi ;;
  here) if inside; then inside_lines; else say "$OUTSIDE"; say "$OUTSIDE_RULE"; fi ;;
  *) sed -n '4,12p' "$0" | sed 's/^# \{0,3\}//'; exit 2 ;;
esac
