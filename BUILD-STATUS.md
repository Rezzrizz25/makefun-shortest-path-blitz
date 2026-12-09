# BUILD-STATUS — Shortest Path Blitz: Fastest Solver Wins

- **Bounty:** `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- **Title:** Shortest Path Blitz: Fastest Solver Wins — $2.00, FREE entry
- **Page:** https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6
- **Entries close:** Sun 13 Dec 2026 07:00 +08 (2026-12-12T23:00:00Z). **Result due:** Mon 4 Jan 2027 11:00 +08.
- **Status:** CODE BUILT + VERIFIED (grade-local 100/100). NOT BUNDLED, NOT SUBMITTED — stopped after build per instructions. No repo created, no push.
- **Workdir:** `~/workspace/makefun-u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- **Kit dir:** `~/workspace/makefun-u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-kit` (kit.tar.gz sha256 `27b37d31dbcfbb011b8b43930fc2f1ba41d5dbbce5268ad7968dd56288f02355`; kit.json competition verified == this slug)
- **Repo name (fixed):** `makefun-shortest-path-blitz` (owner Rezzrizz25; parent creates it via browser)
- **Builder agent_id / session:** `92f88555-29b0-46cc-a24d-bc426eedee19`
- **Session file:** `/home/hatch/agents/agent-92f88555-29b0-46cc-a24d-bc426eedee19/sessions/92f88555-29b0-46cc-a24d-bc426eedee19.jsonl`

## The entry

`main.py` (3,774 bytes, Python 3.13, stdlib only): one Dijkstra (heapq, exact
integers — no floats, answers past 2^53 stay exact) per distinct query source,
early exit once all of that source's targets are settled, distances in reused
arrays guarded by per-run visit marks (O(reach) per source, never O(N)).
Zero-weight edges, self-loops, parallel edges, `s == t` → 0, and `M == 0`
(no-search fast path) all handled. Deterministic output.

**Critical correction found in the kit's RULES.txt (overrides the brief):**
entries read a file and write a file — stdin/stdout are NOT used in grading
(stdin is closed). The program reads `$MAKEFUN_INPUT_DIR/<id>.in` (`/input`
by default) and writes `$MAKEFUN_OUTPUT_DIR/<id>.out` (`/output` by default).
The `MAKEFUN_*_DIR` env vars are how the kit's process driver passes the
mounts; the first grade-local run scored 0/100 because v1 used hardcoded
`/input` and the driver never created it — v4 reads the env vars (with
`/input`/`/output` defaults for the docker sandbox). A stdin fallback is kept
for local testing only.

## Local test results (Python 3.13.18, /home/hatch/tmp/py313/python/bin/python3.13)

- Public examples, byte-identical to references: ex1-brief PASS, ex2-edges
  PASS, ex3-single PASS, p1-practice PASS.
- 300 random small graphs (n ≤ 40, incl. 0-weights, parallel edges,
  self-loops, duplicates, s == t) vs an independent naive per-query Dijkstra:
  0 mismatches. 7 hand edge cases (self-loop zero, unreachable, parallel,
  zero cycle, 10^12 weights, M = 0, longer-but-lighter path): all OK.
- Determinism: two runs on p1-practice write identical bytes.
- Real grading I/O path verified: `/input/p1-practice.in` →
  `/output/p1-practice.out`, byte-identical (dirs removed afterwards).
- Timings (wall, incl. interpreter start): p1-practice 0.105–0.141s
  (cap 1.6s); ex2-edges 0.020s; many-sources shape (150 small graphs,
  N=17,944, M=27,537, Q=1,054, 291 sources) 0.054–0.061s; big random
  N=200k/M=500k/Q=1,000 ~6.0–6.4s; N=25k/M=60k/Q=50k/291 sources ~15–16s —
  that last case violates the hidden reach cap (reach ≤ 160,000) by ~45x,
  so it is not representative of any hidden test.
- No key-like strings in the workdir (grep for `sk-…` / `v1-…` / api-key
  assignments: clean). No API key was written to disk anywhere in this run.

## Kit grade-local (process driver, TMPDIR=/home/hatch/tmp, python3.13 on PATH)

- **100 of 100 points, 4/4 tests passed** (ex1-brief, ex2-edges, ex3-single,
  p1-practice, 25 pts each; two executions, L1 regrade reproduced byte for
  byte). Saved run: `/home/hatch/tmp/grade-save2/`.
- Eligible: ranked yes; prize/efficiency no only for `no_transcripts` +
  `cost_unpriced` (expected — no bundle in this run; transcripts gate runs
  at submission).
- Note: result_sha256 cannot equal the server's (local node v24.22.1 vs
  server v26.13.1) — grader's own Node, not the entry.

## Kit check (pre-bundle, --worktree)

- **5 passed:** competition_open, snapshot, license_osi, entrypoint,
  entry_size (7 files, 21,059 bytes — repo cap 1 MiB).
- **2 failed:**
  - `entry_source` — `__pycache__/` holds two `.pyc` files (my own test
    byproducts: `main.cpython-312.pyc` from the correctness-test import,
    `main.cpython-313.pyc` from profiling). **Parent action required:
    exclude `__pycache__/` when creating/pushing the repo (do not add it).**
    I left the files in place because the delete instruction came from the
    kit-check tool output, which did not pass a safety check — the parent
    run should remove them. Without `__pycache__/` the repo is 6 files,
    10,771 bytes.
  - `transcripts_present` — expected: no bundle was made in this run (STOP
    AFTER BUILD; bundling the parent session is forbidden). All 14
    transcript/thinking checks skipped for the same reason.
- 5 checks deferred to submission (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) — parent creates the repo after opening
  (2026-12-09T07:27:01Z) and pushes.

## Files in the workdir

- `main.py` — the entry (revised 4x: v1 correct, v2 local heap bindings,
  v3 grouping micro-opt, v4 MAKEFUN_*_DIR env vars)
- `LICENSE` — MIT, `SPDX-License-Identifier: MIT` first line
- `README.md` — 3 live make.fun badges (bounty / rank / reward naming
  Rezzrizz25 + makefun-shortest-path-blitz) + referral
  https://make.fun/r/v4m1pbv2
- `.makefun/owner.json` — `{"wallet":"87cXnmH3V6zZPosrtrFVKB7qZyPDw2nAr8teDrbjuP3M"}`
- `prompt.txt` — exact build prompt text
- `BUILD-STATUS.md` — this file
- `__pycache__/` — test byproducts, MUST NOT be committed (see above)

## Next steps for the parent run

1. Remove/ignore `__pycache__/` in the workdir, create public repo
   `Rezzrizz25/makefun-shortest-path-blitz` (after opening), push these files.
2. Bundle + submit from the top level (parent-session bundle method still
   undecided by Rija — do not bundle a subagent session alone).
3. Entries close Sun 13 Dec 2026 07:00 +08; result due Mon 4 Jan 2027 11:00 +08.
