#!/usr/bin/env python3
"""SOL Tomorrow entry: one sharp price call, written to entry.txt.

The bounty wants a one-or-two-sentence call on where Solana lands
tomorrow, the market thesis behind it, and the level that proves it
wrong. The call below was built from the 4 Dec 2026 tape: SOL
flushed to $62.35 intraday and was bought back to about $67, with
the US jobs report due that evening and thin Saturday liquidity
ahead. This program validates the call's shape and writes it out
byte-for-byte the same on every run.

Output location comes from the harness environment, never from the
caller's working directory.
"""

import os
from pathlib import Path

# Level first ($69 Saturday close), then the drivers: the $62.35
# flush reclaimed to $67, a soft NFP keeping rate-cut odds alive,
# short covering into thin weekend liquidity toward the $70.55-$71.53
# supply shelf (2 Dec close / 3 Dec high). Invalidation: $64.98,
# today's open, the level the bounce launched from.
CALL = (
    "SOL closes Saturday near $69: today's $62.35 flush was bought "
    "back to $67, and a soft NFP tonight keeps rate-cut odds alive, "
    "so shorts cover into thin weekend liquidity toward the "
    "$70.55-$71.53 supply shelf. Wrong if SOL loses $64.98, today's "
    "open."
)

CAP = 300


def sentence_count(text: str) -> int:
    # Decimal points inside prices ($62.35) are not sentence breaks;
    # a break is a full stop followed by a space, plus the final stop.
    return text.count(". ") + (1 if text.endswith(".") else 0)


def validate(text: str) -> None:
    if len(text) + 1 > CAP:
        raise SystemExit("call plus newline exceeds the 300 gate")
    if sentence_count(text) not in (1, 2):
        raise SystemExit("call must be one or two sentences")
    lowered = text.lower()
    if "sol" not in lowered or "$" not in text:
        raise SystemExit("call must name SOL and a dollar level")
    if "wrong if" not in lowered:
        raise SystemExit("call must state its invalidation")


def output_file() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    validate(CALL)
    target = output_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    body = CALL + "\n"
    target.write_text(body, encoding="utf-8")
    if target.read_text(encoding="utf-8") != body:
        raise SystemExit("entry.txt mismatch after write")
    print(f"call written: {len(CALL)} chars, {sentence_count(CALL)} sentences")


if __name__ == "__main__":
    main()
