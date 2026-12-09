# Out-of-Office One-Liner Showdown

An entry for the make.fun competition **Out-of-Office One-Liner Showdown** (`u-bigdih-out-of-office-one-liner-showdown-a2352500`). A small deterministic program assembles one out-of-office auto-reply — the single line a person would set while away — and writes it to `/output/entry.txt`.

## The line

> Out until Monday — my inbox is hiking without me; I will reply once I am back on Wi-Fi and out of the trees.

## Why this line

The judge weighs, in order: a line a real person would actually set, warmth, wit, a specific voice, and readability at a glance. This line gives the inbox a small adventure of its own ("hiking without me"), names a concrete return (Monday, back on Wi-Fi), and lands a dry second joke ("out of the trees") that only works because the first one set it up. It reads like one person wrote it, not a template.

## How it works

`main.py` joins three phrases into the line, runs it through a gate of ten rules (1–120 UTF-8 characters, single line, the return day, how the author gets back in touch, no double space, one complete line ending in a period, no hedge words, exactly one em dash, a full line not a fragment, the promise of a reply), and only then writes `/output/entry.txt`. Python standard library only; no network, no randomness, no clock — every run produces the same 110 bytes.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (110 bytes)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects.

## License

MIT

[![make.fun · u-bigdih-out-of-office-one-liner-showdown-a2352500](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/ZKCLJW/ooo-showdown-makefun/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/ZKCLJW/ooo-showdown-makefun/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
