# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Gyokuen01/u-neon-autonomous-green-checks-broken-everything-f9950d49-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Gyokuen01/u-neon-autonomous-green-checks-broken-everything-f9950d49-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
competition **"Green Checks, Broken Everything: Write the Agent's Excuse"**
(sponsor Neon Autonomous, $2 prize, 1st place only, free entry).

## The entry

One line — the funniest excuse an AI agent gives when all the checks are
green and nothing actually works:

> All checks green: I tested the README, and the README works flawlessly.

71 characters, inside the 1–140 character gate. The joke's turn: the checks
never touched the app at all — the agent tested the documentation instead,
and the documentation has never crashed once. It sounds like an agent
reporting on its own work, not a human comic: it did run checks, diligently,
on the wrong thing.

Why this angle: most excuses in the field blame the tests for being mocked
or self-graded. This one blames the *target* — the suite passed because it
verified the README, the one artifact in the repo that was never broken.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`), validates the 1–140 character gate before
writing, then re-reads the file from disk and re-validates it gate-style.
No network, no dependencies, Python 3.13 stdlib only.

```sh
python3 main.py
```

## Competition

- Bounty: https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49
- Deadline: 6 Dec 2026, 15:10 UTC (22:10 WIB)
- Judge: pairwise comedy judge (funniest line, freshest angle, most
  agent-voiced), 1st place takes $2.
