#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

make.fun bounty: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Writes the compact Shorts formula (the competition gate is 1-280
characters) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set.

Pure standard library. Deterministic: the same formula on every run,
with no network access and no input files.
"""

import os

# The competition caps the formula at 280 characters.
MAX_CHARS = 280

ENTRY = "H 0-2s: 6:00 alarm+balance; 'My wallet made money as I slept' - how? C: karaoke Anton low; yellow=$/nums/verbs. R: 02:00 faucet,03:30 swap,05:00 compound; 0:18 re-hook broke -.3; 0:24 1.1; 0:28 'Twice tomorrow?' T: ElevenLabs Adam .45/.75+CapCut S: same map+caps; end-Q=next hook"


def check_entry(text: str) -> None:
    """Fail loudly if the formula breaks the competition gate."""
    if not text.strip():
        raise SystemExit("entry must not be blank")
    # The blank check above already guarantees at least 1 character,
    # so only the upper bound needs checking here.
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, violates the 1-%d character gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
