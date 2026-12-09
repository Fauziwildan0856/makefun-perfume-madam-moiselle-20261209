"""Madam Moiselle perfume — DIY inspired-by recipe entry.

Writes one short recipe (1-280 chars, per the kit gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies the
kit's character limit before exiting.
"""

import os
import sys

ENTRY = (
    "Madam Moiselle No.7: 30ml alcohol. "
    "Top 3:2:2:1 orange mandarin bergamot orange blossom. "
    "Heart 2:2:1:1 Turkish rose jasmine ylang ylang mimosa. "
    "Base 2:1:1:1:1:1 patchouli white musk vanilla vetiver tonka opoponax. "
    "Shake, rest 4wk, filter. Patch-test. "
    "First spray silenced the room."
)

MIN_CHARS = 1
MAX_CHARS = 280

# All 14 public notes from the kit; the recipe must name every one of them
# (judge criterion 2: fidelity to the scent profile).
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)


def main() -> int:
    missing = [note for note in NOTES if note not in ENTRY]
    if missing:
        print(f"missing public notes: {', '.join(missing)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(back) <= MAX_CHARS):
        print(f"length {len(back)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not back.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    print(f"entry.txt written: {len(back)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
