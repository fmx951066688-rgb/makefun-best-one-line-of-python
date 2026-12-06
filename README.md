# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fmx951066688-rgb/makefun-best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/fmx951066688-rgb/makefun-best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

make.fun bounty: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
Prize: $2, 1 place
Deadline: 2026-12-07 16:10 CST (2026-12-07 08:10 UTC)

## The entry (exact text, do not change)

> print([x for x in range(2, 50) if all(x % d for d in range(2, int(x**0.5)+1))])

- Characters: 79
- Limit: 1-500 characters; must be valid runnable Python

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The make.fun grader runs it as
`python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, no network.

The one-liner itself is a prime sieve: run it standalone and it prints
`[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`.

Run locally:

```bash
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification

Run twice into different output directories; both runs must write
byte-identical `entry.txt` files and print exactly the line above.

- `python3 -P -s main.py` run twice (MAKEFUN_OUTPUT_DIR=/tmp/py1|/tmp/py2):
  both wrote identical entry.txt, SHA-256
  `0e847fadc48eeaea3e766992173d9e1616ca060bd36131fab120e518af2bd0f5`;
  stdout == the line exactly; entry.txt is 79 bytes, no trailing newline.
- The one-liner run standalone (`python3 entry.txt`) prints the primes list
  `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`.
