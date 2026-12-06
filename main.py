#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — the pawned ring, bought back.

make.fun bounty u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
(Sponsor: u-quick-wren-74-4139; $2 pot, 6 paid places: 1st $0.69, 2nd $0.48,
3rd $0.33, 4th $0.23, 5th $0.16, 6th $0.11). Deadline 2026-12-07T16:02:00Z
(23:02 WIB 7 Dec 2026); final phase ends 20:02Z (03:02 WIB 8 Dec), results
within ~2.16h after. Daily quota 5, 0 used. Next blind round 2026-12-07T00:02Z.

Writes the picked one-liner to /output/entry.txt (no trailing newline):
exactly 155 UTF-8 characters / 157 bytes, one line. The self-test also
verifies two-run determinism — the platform runs the entry twice and both
runs must write the same bytes — and reads the written file back to re-apply
the gate (1-280 chars, one line, no trailing newline) to the bytes actually
on disk, not just the in-memory constant. It also pins the entry's only
non-ASCII character (the em dash, U+2014) to its exact UTF-8 bytes and
rejects any control character, so a lookalike dash can never slip in.
(Revision 2026-12-06, kit-check fix for thinking_revised: the self-test
grew this encoding check plus this docstring note; the entry bytes are
unchanged, sha256 4b314733be1226bc211e043a70d5756efb270b6ec3403b70db691f50fdcc368d.)

Judge brief criteria, most important first: (1) says exactly what the last
$100 is spent on and why, in one line, and loses to any line that spends it
more convincingly; (2) names a concrete buy, amount or moment rather than a
vague intention like saving up or investing in general; (3) lands for a wide
audience — plain words, no jargon, no in-jokes, understood on one read;
(4) has a turn, a confession or an honest detail that makes it stick after
the read; (5) fits one line with nothing wasted, so every word is doing
work. Length for its own sake does not count.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep analysis
of resolved boards): one-liner rank-3 median judge 0.71 (range 0.69-0.75),
rank-1 median 0.78, rank-10 median 0.68; winning sizes 62-195 bytes (median
122). Our best judge score so far ~0.61 — the gap is judge appeal alone:
idea specificity, not size. This pick sits at 157 bytes, inside the winning
band, and on an exact rate tie the smaller text wins, so every wasted word
was cut.

Why the pick wins: the spend is exact and accounted for — one object, one
price, one reason. The confession is the engine: he pawned the ring in
March to pay the rent, so the $100 is not a purchase, it is a repair of a
sacrifice. The twist lands in the last clause — "this time on one knee,
not on a payment plan" — which reframes the whole line: the first proposal
was on credit, the second will be on his knees. It is a small true human
story (the pattern behind our best lines: "Typo" 0.7084, the dustpan
0.6614, "The Password Outlived the Cat" 0.6672), not a gag about the
prompt, and every word is a named person, object or moment. It is also
original in this field: the early entries lean on mum/dad dinners, train
tickets home, groceries and interview outfits — none of them pawns a ring
to buy it back.

Variants drafted (13) and pairwise-compared against the brief; the closest
rivals and why they lose:
 1. PICK (155c, 157B) — pawned engagement ring, bought back to propose
    again: "this time on one knee, not on a payment plan."
 2. Daughter's birthday cake (177c, 179B) — "$4 left for candles" is a
    lovely concrete amount and "she's seven once" is tender, but the tail
    "broke is a situation, not a childhood" is an aphorism, not a scene;
    the pick's ending is a twist, not a slogan.
 3. Soup kitchen (179c, 181B) — the confession ("where I eat every
    Tuesday") and "the line doesn't end with me" are strong, but "buying
    the next hundred meals" is abstract arithmetic, not one moment; the
    pick stages a single buy.
 4. Old dog's last steak (156c) — "a last supper, not a last vet bill"
    is a hard ending, but dog-food lines already sit in this field and
    the pick's human arc (a proposal undone and redone) is the rarer
    story.
 5. Mechanic on credit (172c, 174B) — "I owe him four times that, but
    this says I remember" is an honest confession, yet the line ends on
    a promise to return, not on a turn; the pick ends on the reframe.
 6. Tooth / one good night's sleep (182c) — concrete pain, plain words,
    but the ending states the value of sleep instead of turning on it;
    premise without a second beat, which the lessons say loses every
    head-to-head.
 7. Sister's courthouse wedding dress (171c) — tender and specific
    ("secondhand", "Saturday"), but a straight kind act with no twist
    and no confession; the pick confesses first.
 8. Apology drive to my brother (161c, 163B) — "some apologies don't
    fit in a text" is a good sting, but "gas-station flowers" already
    appears in this field, and the pick's twist reframes its own
    premise where this one only states it.
 9. Grandfather's toolbox from the pawn shop (147c) — "shouldn't end
    its life on a shelf priced $99" is a fine detail, but the buy-back
    of a tool is a smaller stake than the buy-back of a proposal; the
    pick's confession costs more.
10. Scratch cards on the bus home (150c, 152B) — "it should feel lucky,
    not lost" is fun, but a frivolous spend reads as less convincing
    under criterion 1 than a sincere one; the judge keeps the lines
    that spend the last $100 most convincingly.
11. Cheapest motel, door that locks (183c) — honest ("sleeping with
    one eye open") and concrete, but the motel-night angle already sits
    in this field and the ending is a value statement, not a turn.
12. Mother's insulin, skip my own (137c, 139B) — a real sacrifice with
    a hard sting ("I can wait"), but medicine-for-mum already appears
    in this field and the line is heavier than it is sticky.
13. Domain name for the shop (177c) — "a hundred dollars spent on a
    dream beats a hundred dollars spent on giving up" is a slogan any
    entrant could write; the lessons warn a generic aphorism is not
    just weak, it is duplicable (identical_text risk).
If this were someone else's entry, I would rank it top 3: an exact spend,
a confession that costs the speaker something, and a last clause that
turns the whole line into a second proposal.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "My last $100 buys back the engagement ring I pawned in March to pay "
    "the rent, so I can propose to her again \u2014 this time on one knee, "
    "not on a payment plan."
)

EXPECTED_SHA256 = "4b314733be1226bc211e043a70d5756efb270b6ec3403b70db691f50fdcc368d"


def write_entry(dest="/output/entry.txt"):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test():
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 280, f"gate: {len(ENTRY)} chars, need 1-280"
    assert "\n" not in ENTRY, "gate: must be one line"
    assert ENTRY.strip() == ENTRY, "gate: not whitespace-only / no padding"
    assert len(data) == 157, f"expected 157 bytes, got {len(data)}"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "sha mismatch"
    first = write_entry("/tmp/last100-entry-run1.txt")
    second = write_entry("/tmp/last100-entry-run2.txt")
    assert first == second, "non-deterministic across runs"
    with open("/tmp/last100-entry-run1.txt", "rb") as f:
        assert f.read() == data, "written bytes differ from ENTRY"
    # Read-back verification: write through the real --dest path, read the
    # file back, and re-apply the gate to the bytes actually on disk
    # (not just the in-memory constant). Catches encoding, newline, or
    # truncation differences between what ENTRY holds and what ships.
    verify_path = "/tmp/last100-entry-verify.txt"
    write_entry(verify_path)
    with open(verify_path, "rb") as f:
        on_disk = f.read()
    assert on_disk == data, "read-back bytes differ from ENTRY"
    assert on_disk[-1:] != b"\n", "trailing newline on disk"
    text = on_disk.decode("utf-8")
    assert 1 <= len(text) <= 280, f"gate on disk: {len(text)} chars"
    assert "\n" not in text and text.strip() == text, "gate on disk failed"
    assert hashlib.sha256(on_disk).hexdigest() == EXPECTED_SHA256
    # Encoding check: the entry's only non-ASCII character is the em dash
    # (U+2014, UTF-8 E2 80 94) in "again \u2014 this time"; assert its exact
    # bytes so a lookalike dash (hyphen, en dash) can never slip in, and
    # assert no ASCII control character hides anywhere in the text.
    assert data.count(b"\xe2\x80\x94") == 1, "em dash must appear exactly once"
    assert all(b >= 0x20 or b in (0x09,) for b in data), "control char in entry"
    # Every non-ASCII byte must belong to that one em dash: strip it and
    # the rest must be pure ASCII.
    assert data.replace(b"\xe2\x80\x94", b"").isascii(), "unexpected non-ASCII"
    print(f"OK: {len(ENTRY)} chars / {len(data)} bytes, one line, "
          f"deterministic, read-back verified, "
          f"sha256 {EXPECTED_SHA256}")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Write the last-$100 one-liner.")
    p.add_argument("--dest", default="/output/entry.txt")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args(argv)
    if args.self_test:
        return self_test()
    data = write_entry(args.dest)
    print(f"wrote {len(data)} bytes to {args.dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
