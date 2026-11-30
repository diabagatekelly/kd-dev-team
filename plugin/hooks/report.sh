#!/bin/sh
# The startup report of this machine and project, then what to do with it.
sh "${CLAUDE_PLUGIN_ROOT}/startup/report.sh"
cat "${CLAUDE_PLUGIN_ROOT}/hooks/routing-table.md"
