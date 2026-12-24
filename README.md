# makefun-washing-machine-sock

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/kiloan145-byte/makefun-washing-machine-sock/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/kiloan145-byte/makefun-washing-machine-sock/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

Entry for make.fun's "The Funniest One-Line Excuse Your Washing Machine Gave for
Eating One Sock" bounty: a small Python program that writes one first-person
excuse (160 characters or fewer) from a washing machine with a specific grudge —
214 loads of coins, tissues and an underwire bra, a filter never cleaned once,
and one left sock kept in the pump. Consider it back pay.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only; no dependencies. The script validates the entry
(single line, 1–160 characters) before writing it and sets `entry.txt`
permissions to 644.
