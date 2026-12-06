# Best One Line of Python

make.fun bounty: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
Prize: $2, 1 place
Deadline: 2026-12-07 16:10 CST (2026-12-07 08:10 UTC)

## The entry (exact text, do not change)

> print([x for x in range(2, 50) if all(x % d for d in range(2, int(x**0.5)+1))])

- Characters (Python `len`, Unicode code points): 79
- Limit: One line of Python, sent as plain text; no character limit stated on the bounty page; this bounty's kit RULES.txt was NOT read (see SUMMARY.md). NOTE: the bounty brief says 'no repository, no files' but the competition's requirements API says harness program/v1 with repo_url required, so a repo is still needed.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The make.fun grader runs it as
`python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, no network.

Run locally:

```bash
python3 main.py            # writes /output/entry.txt (or set MAKEFUN_OUTPUT_DIR)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification log

- `python3 main.py` run twice (MAKEFUN_OUTPUT_DIR=/tmp/verify-best-one-line-of-python-run1|run2): both wrote identical entry.txt, SHA-256 0e847fadc48eeaea3e766992173d9e1616ca060bd36131fab120e518af2bd0f5; stdout == the line exactly.
- entry.txt bytes: 79, chars: 79.
- The one-liner itself also runs standalone and prints: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

## Still needed before this is a submission (NOT done here)

1. Create a public GitHub repo under `fmx951066688-rgb` (repo must be created AFTER the
   bounty opened) and push this commit to it. Suggested name: `makefun-best-one-line-of-python`.
2. Bundle the agent transcripts that built this entry with the bounty's kit
   CLI (`node cli/makefun.mjs bundle`) and run `makefun check`.
3. Link the Solana wallet `4CgSfz2SnnxvoyU4DrST2bwczozWS77XFgg8r4jHfG4m` to the make.fun account, then sign and
   submit on make.fun with the user's Phantom wallet (signing must be done by
   the user; only the public address is recorded here, never a private key).
