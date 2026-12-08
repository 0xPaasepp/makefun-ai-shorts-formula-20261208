#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

make.fun bounty: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Writes the formula (1-280 characters, the competition's gate) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.

Pure standard library, deterministic, no network, no input files.
"""

import os

ENTRY = "H 0-2s: 6:00 alarm+balance; 'My wallet made money as I slept' - how? C: karaoke Anton low; yellow=$/nums/verbs. R: 02:00 faucet,03:30 swap,05:00 compound; 0:18 re-hook broke -.3; 0:24 1.1; 0:28 'Twice tomorrow?' T: ElevenLabs Adam .45/.75+CapCut S: same map+caps; end-Q=next hook"

assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
