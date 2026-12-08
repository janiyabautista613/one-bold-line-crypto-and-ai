"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt). Stdlib only.
"""

import os

LINE = (
    "In 2027, an AI agent will buy, hold, and rebalance $1 billion of tokenized "
    "US Treasuries entirely on-chain \u2014 and no human will sign or approve a single trade."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
