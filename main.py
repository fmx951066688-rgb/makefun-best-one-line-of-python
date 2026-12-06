"""Best One Line of Python entry writer.

Writes the one-line prime sieve to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline, and prints the same line to stdout. Standard library
only, no network, fully deterministic: two runs write identical bytes.
The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR=/output.
The line itself is valid runnable Python: run it and it prints the primes
below 50.
"""

import os
from pathlib import Path

LINE = "print([x for x in range(2, 50) if all(x % d for d in range(2, int(x**0.5)+1))])"

OUTPUT_NAME = "entry.txt"


def entry_path() -> Path:
    # An explicitly empty MAKEFUN_OUTPUT_DIR means "use the default".
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_dir = Path(raw)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_NAME


def write_entry() -> Path:
    target = entry_path()
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
