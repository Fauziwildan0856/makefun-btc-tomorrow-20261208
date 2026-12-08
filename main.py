"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a two-sentence BTC call for tomorrow to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic, no network.

Thesis (retrace of the completed bounce leg, not a retest of the high):
the $40,833 -> $48,767 leg ran +19% in 48 hours and has already pulled back
$1,467 from its high; the 38.2% retracement of that leg is $45,736, a named
measured level rather than a round number. With the Fed decision due
tomorrow, traders de-risk a vertical bounce into the announcement instead
of chasing it, so the retrace completes before the decision. The call is
dead on an hourly close above $48,767, the 7 December high, which would
reopen the leg instead of completing its retrace.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin retraces to $45,736 tomorrow, the 38.2% retracement of the "
    "$40,833-to-$48,767 leg, up 19% in 48 hours, after 7 December's close "
    "of $47,185 sat $1,582 under the high and with the Fed decision due "
    "tomorrow, traders de-risk into the announcement instead of chasing "
    "the bounce. Dead on an hourly close above $48,767, the 7 December "
    "high, which reopens the leg instead of completing its retrace."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 400):
        raise SystemExit(f"entry length {len(text)} outside 1-400 characters")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    # Read back what was written and re-check the gate on the file itself,
    # so a truncated or mis-encoded write fails loudly instead of silently.
    written = (out_dir / "entry.txt").read_text(encoding="utf-8")
    if written != text or not (1 <= len(written) <= 400):
        raise SystemExit("entry.txt failed read-back gate check")
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
