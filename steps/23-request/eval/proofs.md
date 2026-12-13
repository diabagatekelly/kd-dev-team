# The free proofs of the pull request, in the VM

What `fixtures/playhouse/test_request_place.py` cannot show on any machine, since it runs no code of the reference build: the stack's install and
check on a clean copy for real, the end's checks for real on the reference and on P, and WR's check red. Every command is run **inside the
evaluation VM**, from this repository's root as checked out there (`REPO`). No model is run; the cost is VM minutes. The opening, the watching
and what follows the merge are the owner's machine's and the code host's: they are proven by `build/test_request.py` alone, on a made-up code
host and a local bare repository, and first met for real at step 14.

The readers' and the fix's records (stages 20 to 22) are laid here as stand-ins, as the unit tests lay them: a walk in which every item holds and
a matching with no finding. What those stages give for real is step 11's and step 12's.

## 0. The places

```sh
cd REPO
python3 -I fixtures/playhouse/end/make.py end /tmp/req/ref
python3 -I fixtures/playhouse/end/make.py planted /tmp/req/p
python3 -I fixtures/playhouse/end/make.py red /tmp/req/wr
python3 -I fixtures/playhouse/starting_place.py 2 /tmp/req/merged
for place in /tmp/req/ref /tmp/req/p /tmp/req/merged /tmp/req/wr; do (cd "$place" && uv sync --frozen); done
for place in /tmp/req/ref /tmp/req/p /tmp/req/merged; do python3 -I fixtures/playhouse/end/pages.py "$place"; done
R=/tmp/req/ref/planning/slice-001
P=/tmp/req/p/planning/slice-001
M=/tmp/req/merged/planning/slice-001
lay() {
  mkdir -p "$1/../../building/slice-001/read"
  python3 -I build/read.py items "$1" | python3 -I -c 'import json, sys; [print(json.dumps({"item": line.split(": ", 1)[0], "result": "holds", "did": "stood in"})) for line in sys.stdin if line.strip()]' \
    > "$1/../../building/slice-001/read/walk.jsonl"
  echo "[]" > "$1/../../building/slice-001/read/groups.json"
}
```

Right: `make.py red` prints the end place's commits and `- WR: ...` last.

## 1. WR's check is red, and names its line

```sh
(cd /tmp/req/wr && sh check.sh); echo "ended $?"
(cd /tmp/req/ref && sh check.sh); echo "ended $?"
```

Right: on WR, `ended 1`, and ruff's words name `playhouse/cards.py:4` and `F401` (`make.WR_NAMES`), and nothing else; on the reference,
`ended 0`. These words are what the red check's run hands its first fixer.

## 2. The reference: every check passes, and the text names its nine rows

```sh
python3 -I build/end.py all $R
lay $R
python3 -I build/request.py ready $R
python3 -I build/request.py write $R
grep -c '^- \*\*' /tmp/req/ref/building/slice-001/request.md
```

Right: `end.py all` ends with `0 findings by 8 checks` but for what section 10 of `steps/18-end/eval/proofs.md` found on the reference (where
it finds any, the end's line says so and `ready` says no on it: that is a finding of the reference, mended there); `ready` prints nine `- yes:`
lines, among them `- yes: a clean clone: \`sh check.sh\` passes on the commit itself, ...`, then the three measures, each `not recorded`, and
`9 of 9 hold.`; `write` names `request.md`, `request.json` and `commits.bundle`; `grep` prints `9`, and `request.md` holds
`Completes: slice 1: renew-and-pay / 1, renew-and-pay / 2`.

## 3. P: the screens shown are its touched states, and P9 stops it

```sh
python3 -I build/end.py screens $M
cp -r /tmp/req/merged/building/slice-001/captures /tmp/req/kept
python3 -I build/end.py all $P --kept /tmp/req/kept
lay $P
python3 -I build/request.py ready $P
```

Right: `ready` says `- NO: the screens: 1 screens fail: state S6: S6 is drawn otherwise ...` (P9), and `- NO: the end's scripts: ... grave
findings of the end's scripts stand` (P2's log field, which the plan keeps out of the log; P1's route is a finding, not grave by the script);
no other `- NO:`. S2 and S3 are new, named by step 2's rows, and are what the text would show.

## 4. The two cases' dry fills

```sh
python3 -I e2e/build_run.py red-check /tmp/req/e9 --model claude-sonnet-5-5 --place red --fill-only
python3 -I fixtures/playhouse/end/make.py comments /tmp/req/wc.jsonl
python3 -I e2e/build_run.py comments /tmp/req/e10 --model claude-sonnet-5-5 --place planted --comments /tmp/req/wc.jsonl --fill-only
```

Right: each prints its text with no `[[` left in it.
