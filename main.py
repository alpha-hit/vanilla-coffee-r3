"""Luxury Vanilla Coffee Room Scent Recipe — round 3 polish (build only).

Gate: program writes UTF-8 text of 1-800 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (grader: /output/entry.txt).
Judge weighs, in order: a real English vanilla-coffee room-scent recipe
from ordinary kitchen ingredients with quantities/steps/scent note;
balanced luxury aroma, neither note overwhelming; exact reproducible
quantities; originality of ingredient choice/balance; safe, room-only,
no skin use, no flammable solvents, vivid not generic description.

Three original candidates drafted in this session:
A. Dry drawer sachet of ground coffee, vanilla sugar and clove.
   Rejected: weak room throw, reads as a wardrobe freshener, and ground
   coffee turns dusty/stale; fails the hotel-lobby brief.
B. Cold maceration jar: cracked beans buried in vanilla sugar, shaken
   daily for a week. Rejected: original, but not instantly usable and
   the week-long wait makes the result hard to reproduce on demand.
C. Staged simmer (CHOSEN): whole beans cracked, never ground, so no
   ashtray bitterness; coffee and cocoa-sugar build the dark base first,
   vanilla and grapefruit zest go in for only the last minutes so the
   vanilla top note is not cooked off; grapefruit oil cuts the sweetness
   the way a lobby scent stays expensive rather than bakery-sweet.
   Sharpest on balance, exact grams/temperatures/timings, a fresh
   staged-addition twist, and immediate use.
"""

import os

TITLE = "Check-In Crema: Vanilla Coffee, Grapefruit Lift"

ENTRY = """Check-In Crema — vanilla-coffee room scent (room only, never on skin; no flammable solvents)
Need: 750 ml water; 24 g dark-roast beans, cracked once, not ground; 12 g brown sugar; 3 g cocoa; 4 cracked cardamom pods (1 g); 8 g vanilla extract; 4 g grapefruit zest; 0.5 g salt. Bean:sugar:vanilla 6:3:2.
1. Dry pan: toast beans, sugar, cocoa, cardamom, salt 90 seconds, stirring, till sugar glosses beans.
2. Add water; simmer at 85 C, never boil, lid ajar, 18 minutes.
3. Off the boil, stir in vanilla and zest; steep 7 minutes — vanilla last stays bright, not cooked flat.
4. Pot in room, lid off; add 150 ml hot water every 45 minutes; discard after 3 hours; never leave unattended.
Scent: espresso crema, vanilla custard, grapefruit-oil lift, cardamom beneath — polished lobby, not sweet bakery.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(TITLE)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
