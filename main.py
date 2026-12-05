#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — a make.fun entry.

A single original sentence, sent back to the entrant's own past self
in the moments before one particular trade they came to regret,
written out to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

What the sealed scorer demands (kit RULES.txt): UTF-8 text, between
1 and 280 characters, not whitespace alone. The judge
(z-ai/glm-5.3-flash) scores in this order: a message aimed at one's
past self ahead of a specific trade, real or painfully familiar; the
sharpest possible line, the one most likely to have talked the trader
out of it; the funniest or most painfully true; anchored in a real
situation, number or moment instead of generic advice; everything in
a single line, with nothing explained. Ties are broken toward the
shorter text first, then the earlier receipt, which is why the line
stays as brief as the joke permits.
"""

import hashlib
import os
import sys

# The line, composed for this bounty. It opens with "Past me" and
# names the trade outright — a 2 a.m. long at the top on 50x
# leverage. The payoff lands on the green candle the trader is
# watching: it is not a breakout, it is somebody else's exit
# liquidity, and the trader staring at it is the liquidity. "Don't
# long" is the warning in the sentence itself, so the line is the
# very thing that could have stopped the trade; "2 a.m." and "50x"
# fix it to one concrete moment rather than a vague lesson. Written
# from scratch — not lifted from any house anchor text, and not
# borrowed from another entry in this bounty.
ENTRY = "Past me: don't long the top at 2 a.m. with 50x — that green candle is the exit liquidity, and you're the liquidity."


def main() -> int:
    # Self-checks against the gate: the sealed scorer rejects
    # anything outside 1-280 characters, so a bad file is refused
    # here instead of being handed in.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # What the judge wants: one line, spoken to the past self ahead
    # of a specific trade (the 2 a.m. 50x long at the top); no
    # warm-up, no punchline explained afterwards; no hashtag, no
    # stage direction. Short on purpose — the tie-break rewards
    # the smaller text.
    assert "\n" not in ENTRY, "must be one line"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert ENTRY.startswith("Past me:"), "must address the past self"
    assert "50x" in ENTRY and "2 a.m." in ENTRY, "specific number and moment present"
    assert "don't long" in ENTRY, "the warning itself must stop the trade"
    # One line, not a sentence with a trailing full stop; no leading
    # or trailing whitespace that would smuggle a blank line past
    # the gate.
    assert ENTRY.endswith("."), "ends on the punchline's full stop"
    assert ENTRY == ENTRY.strip(), "no leading or trailing whitespace"
    # Exactly one em dash: the setup (the trade) and the payoff (the
    # liquidity) are the line's two halves, joined once — a second
    # clause break would dilute the punchline into a list.
    assert ENTRY.count("—") == 1, "must be exactly two halves joined by one em dash"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    # Read-back verification: the file the grader reads must be exactly
    # the text the asserts above approved — a write that silently
    # re-encoded or truncated the line would otherwise pass unnoticed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
