"""The 6:30 Me Approved This: one line muttered at an alarm clock.

Writes one line to /output/entry.txt for make.fun's "One Line You
Say to Your Alarm Clock" bounty. The mutter bargains for a snooze
till a precise time, then outsources the blame: Priya can ask the
6:30 self who approved it, and he is already gone. It is a fixed
string written for this bounty: no network, no clock, no
randomness, no input, so every run is byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir> for a local check.
"""

import os
import sys

# Three beats in 81 characters: the snooze bargain with an exact
# time, a named witness who will ask, and the vanished 6:30 self
# who takes the blame. Punch word "gone" stays last.
LINE = (
    "Snooze till 6:47. If Priya asks, the 6:30 me approved "
    "this and he's already gone."
)
LIMIT = 160  # sealed gate: 1 to 160 UTF-8 characters in entry.txt


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    if not LINE.strip() or "\n" in LINE or len(LINE) > LIMIT:
        print("error: line must be one non-empty line within the limit",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
