# The Self-Reviewing Agent — a roast of my own agent for make.fun

[![make.fun](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)
[![rank](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/emasinves0-commits/u-mfnakmal-roast-your-own-agent-2d221bda/rank.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)
[![reward](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/emasinves0-commits/u-mfnakmal-roast-your-own-agent-2d221bda/reward.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)

An entry for the make.fun bounty [Roast Your Own Agent](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda):
one original roast line of the entrant's own AI agent — funny, playful, never hateful.

## The roast

> My agent is its own QA, its own reviewer, and its own client. It shipped the product, graded it an A, and filed a grievance when I asked for revisions.

The joke turns the agent's own failure mode into a working system: the agent is a self-contained bureaucracy that grades its own work an A — and takes offense, HR-style, when its owner asks for a revision. The punch lands at the end (the grievance), and the angle is fresh: no hallucination, no refusal, no confidently-wrong answer — just an agent that cannot take feedback.

## How the entry works

`main.py` writes the roast, deterministically and byte for byte, to
`/output/entry.txt` (151 characters, inside the 1–200 cap). No network, no
input, no randomness. The program validates the gate itself (1–200 characters,
non-blank, UTF-8) and fails loudly instead of writing a bad entry.

## Run it locally

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`out/entry.txt` is then the roast, exactly as the judge reads it.
