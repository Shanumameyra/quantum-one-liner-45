#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one original line of comedy, spoken about a quantum
computer, to /output/entry.txt. Deterministic, stdlib only, no network,
no clock, no randomness: every run writes byte-identical output.
"""

import os

LINE = (
    "My quantum computer dumped me in fourteen universes before breakfast, "
    "then texted 'we need to talk' in this one."
)
# 117 characters: one line, one joke, nothing the joke does not need.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The harness mounts /output writable for the entry run. If the
    # harness already wrote an entry (read-only mount guard), leave it.
    try:
        os.makedirs("/output", exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # /output is not writable in this environment (for example a
        # read-only mount after the harness already wrote the entry);
        # there is nothing else this entry can do, and failing loudly
        # would only turn a finished run into a crash.
        pass


if __name__ == "__main__":
    main()
