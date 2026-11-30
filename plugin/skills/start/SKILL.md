---
name: start
description: Start or continue planning in this project. Use when the user types this skill by name, or asks how to start, where things stand or what is next.
---

# Start

The way in for a user who does not know what to type. It decides
nothing itself: the startup report does.

Run this as one command and read all it prints:

```
sh "${CLAUDE_SKILL_DIR}/../../hooks/report.sh"
```

It reads this machine and this project afresh, and then says what to
do with what it read. Follow it exactly as if the session had just
begun with it: say what you found in plain words, and take the one
thing it names as next. The user has not seen the report.

If the command cannot be run or prints nothing, say so and stop:
nothing is started on a guess.
