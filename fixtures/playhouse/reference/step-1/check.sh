#!/bin/sh
# Every row of the stack's checks, then the tests: the one command a builder and the workflow both run.
set -e
uv run ruff check
uv run ruff format --check
# A file 300 lines at most: ruff has no rule for it. The helper handed over (tests/drive.py) is left out, as in ruff's settings.
for file in $(find playhouse tests -name '*.py' ! -path tests/drive.py); do
  [ "$(wc -l < "$file")" -le 300 ] || { echo "$file is over 300 lines"; exit 1; }
done
uv run python -m unittest
