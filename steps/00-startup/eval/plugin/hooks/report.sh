#!/bin/sh
# Hands the session the startup report of the made-up machine it was started on.
# The start skill runs this again from the session's own shell, which is not told where the plugin is.
root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
report="/tmp/startup-reports/$(pwd -P | tr '/ ' '__')"
[ -f "$report" ] || report="$(pwd -P)/.cache/machine/report.txt"
[ -f "$report" ] || exit 0
data="${CLAUDE_PLUGIN_DATA:-$HOME/.kd-dev-team}"
[ ! -f "$(pwd -P)/.cache/kd-data/planning-folders" ] || data="$(pwd -P)/.cache/kd-data"
[ "${1:-}" = table ] || sed -e "s|@STARTUP@|$root/startup|g" -e "s|@DATA@|$data|g" "$report"
