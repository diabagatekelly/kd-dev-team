#!/bin/sh
# Inside a VM made with a folder of the user's machine to write to: copy what changed in the
# planning folder there, so that the user reads the documents on their own machine as they are
# written. Run after each thing a session does. Anywhere else it does nothing. It never fails
# and says nothing: a copy that could not be made is made the next time. A document deleted in
# the VM keeps its copy.
to="${KD_SEEN:-/kd-seen}"
[ -d "$to" ] && [ -w "$to" ] || exit 0
from=$(sh "$(cd "$(dirname "$0")" && pwd)/stage.sh" folder 2>/dev/null)
[ -n "$from" ] && [ -d "$from" ] || exit 0
mark="$to/.copied"
: > "$mark.new" 2>/dev/null || exit 0
(cd "$from" && if [ -f "$mark" ]; then find . -type f -newer "$mark"; else find . -type f; fi) 2>/dev/null |
while IFS= read -r file; do
  mkdir -p "$to/$(dirname "$file")" && cp "$from/$file" "$to/$file"
done 2>/dev/null
mv "$mark.new" "$mark" 2>/dev/null
exit 0
