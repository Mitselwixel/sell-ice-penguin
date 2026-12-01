#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line entry for the make.fun $2 bounty.

Writes one line that sells ice to a penguin to /output/entry.txt,
deterministically. Python 3.13, standard library only, no randomness,
no network, no time.

The line: the pitch reframes the absurdity — the ice under the
penguin's feet is only the free sample. The real product is
single-origin glacier ice, aged 10,000 years, hand-chipped by a
walrus, and the emperor penguins already ordered a second iceberg.
It closes with the classic dealer line: first cube's free.
"""

import os

LINE = (
    "You're standing on the free sample. This is the good stuff: "
    "single-origin glacier ice, aged 10,000 years, hand-chipped by "
    "a walrus. The emperors already ordered a second iceberg. "
    "First cube's free."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: the file must stay
    # readable (mode 0644). A silent chmod failure would leave a 0600
    # file the grader cannot collect, so fail loudly instead of
    # swallowing the error.
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check against the scorer's gate: UTF-8 text, 1 to 199
    # characters, not only whitespace, a single line, no trailing
    # newline. Fail loudly instead of shipping a bad entry. Also
    # verify the round-trip: the bytes on disk must be exactly the
    # line we meant to ship.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    if text != LINE:
        raise SystemExit("entry.txt round-trip mismatch: disk content "
                         "differs from the entry line")
    body = text.strip()
    if not body or "\n" in body or not 1 <= len(body) <= 199:
        raise SystemExit("entry.txt failed the 1-line, 1-199 char gate")
    if text != text.rstrip("\n") or text.endswith("\n"):
        raise SystemExit("entry.txt must not end with a trailing newline")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
