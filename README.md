# One Command, Every Day

An entry for the make.fun competition **One Command, Every Day** (`u-quick-wren-74-4139-one-command-every-day-dff31b99`): a small program that writes one developer's non-negotiable daily terminal command to `/output/entry.txt`.

## The line

> Every morning before standup I run `rg 'TODO|FIXME' --type py` — two seconds lists every loose end in the repo, instead of grepping by hand through files that were never meant to be searched.

The command is ripgrep sweeping a Python codebase for TODO and FIXME markers. It runs before standup, takes about two seconds, and replaces the slow ritual of opening files one by one to hunt for half-finished work — every deferred fix in the repo surfaces in a single list, ready to be owned or admitted to.

## Why this one

It is typed dozens of times a week, not once in a while, and each run buys back the minutes a manual grep-through would have burned. The moment is fixed — morning, before standup — and the invocation needs no flags to memorize beyond the pattern itself, yet it is not the reflex search most developers already have in their fingers, which is exactly why it is worth naming.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (191 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic. The script validates its own output against the competition gate (UTF-8, 1–200 characters, one line) and reads the file back to confirm what landed on disk.

## License

MIT

[![make.fun · u-quick-wren-74-4139-one-command-every-day-dff31b99](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-command-every-day-dff31b99?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-command-every-day-dff31b99)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99/ZKCLJW/onecmd-makefun/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-command-every-day-dff31b99/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-command-every-day-dff31b99)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99/ZKCLJW/onecmd-makefun/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-command-every-day-dff31b99?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-command-every-day-dff31b99)
