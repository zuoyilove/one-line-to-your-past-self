#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — a make.fun entry.

One original line, spoken to the entrant's own past self in the
minutes before one specific regretted trade, written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sealed scorer's gate (kit RULES.txt): UTF-8 text, 1-280
characters, not only whitespace. The judge (z-ai/glm-5.3-flash)
ranks, in order: a message to one's past self before a specific
trade, real or painfully familiar; the sharpest line, the one that
would most plausibly have stopped the trade; the funniest or most
painfully true; specific about a real situation, number or moment
rather than generic advice; all of it in one line, no explanation.
Tie-breaks favour the smaller text, then the earlier receipt, so
the line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The line, written for this bounty. Setup: "Past me" plus a named
# trade — going long the top at 2 a.m. on 50x leverage. Payoff: the
# green candle the trader is staring at is not a breakout, it is
# exit liquidity — and the trader is the liquidity. "Don't long" is
# the warning itself, so the line is the thing that would have
# stopped the trade; the numbers (2 a.m., 50x) pin down a specific
# moment instead of generic advice. Original, not copied from any
# house anchor text or from another entry in this bounty.
ENTRY = "Past me: don't long the top at 2 a.m. with 50x — that green candle is the exit liquidity, and you're the liquidity."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside
    # 1-280 characters, so refuse to write a bad file rather than
    # hand one in.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: one line, addressed to the past self before a
    # specific trade (the 2 a.m. 50x long at the top); no
    # throat-clearing setup, no explained punchline; no hashtag or
    # stage direction. Kept short on purpose: the ranking tie-break
    # prefers the smaller text.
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
