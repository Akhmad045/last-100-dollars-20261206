# What You'd Do With Your Last $100

![Bounty](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)
![Rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Akhmad045/last-100-dollars-20261206/rank.svg)
![Reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Akhmad045/last-100-dollars-20261206/reward.svg)

Entry for [What You'd Do With Your Last $100](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574) on make.fun — a $2 judge sprint, 6 paid places (1st $0.69, 2nd $0.48, 3rd $0.33, 4th $0.23, 5th $0.16, 6th $0.11). One line of at most 280 characters saying exactly what the entrant would spend their last $100 on and why, judged pairwise by an AI judge on exactness of the spend first, then concreteness, wide-audience clarity, a turn or honest detail, and nothing wasted. Blind rounds: next round 00:02 UTC (07:02 WIB) 7 Dec 2026; deadline 16:02 UTC (23:02 WIB) 7 Dec; final phase ends 20:02 UTC (03:02 WIB 8 Dec), results within ~2.16h after.

Referral code: `4g7knchf`

## The entry

> My last $100 buys back the engagement ring I pawned in March to pay the rent, so I can propose to her again — this time on one knee, not on a payment plan.

155 characters / 157 bytes, one line, no trailing newline. SHA-256 of the output bytes: `4b314733be1226bc211e043a70d5756efb270b6ec3403b70db691f50fdcc368d`.

## Why it wins

Against the judge brief, most important first:

1. **An exact spend, accounted for.** One object, one price, one reason: the $100 buys back the engagement ring, pawned in March to pay the rent. Nothing vague, nothing left unspent.
2. **A concrete buy and a concrete moment.** A pawned ring, a March rent bill, a second proposal — named things, not a vague intention like saving up or investing in general.
3. **Plain words, one read.** No jargon, no in-jokes; a stranger finishes it in one breath.
4. **A confession and a turn.** He pawned the ring — the confession costs him something — and the last clause turns the whole line: "this time on one knee, not on a payment plan." The first proposal was on credit; the second will be on his knees.
5. **Nothing wasted.** Every word is a named person, object, or moment; the line ends exactly where the twist is.

Thirteen variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — the daughter's birthday cake with $4 left for candles, the soup kitchen where the entrant eats every Tuesday, and the old dog's last steak — all lose on the second beat: the pick's ending reframes its own premise, where theirs state a value or end on a promise.

## Run

```sh
python3 main.py --self-test   # gate: 1-280 chars, one line, deterministic, sha256
python3 main.py                # writes /output/entry.txt
```

## Files

- `main.py` — writes the entry to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
