# makefun-x-empty-mug-receipts

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/yangguang155/makefun-x-empty-mug-receipts/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/yangguang155/makefun-x-empty-mug-receipts/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

An empty desk mug texts its owner at 3 PM — not with a plea, but with
blackmail: it watched the 2:47 desk nap, it kept the ring stain as
evidence, and coffee by 3:10 buys its silence.

## Run

```bash
python3 main.py
```

Writes the text (115 characters, one line) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. Offline, standard
library only.

## Notes

- Judge criteria, in order: (1) funniest; (2) most in-voice — the
  empty mug itself texting; (3) most on-subject — empty, 3 PM,
  begging an afternoon refill. Gate: one text, at most 160
  characters.
- Selection (quality gate v2.3): eight drafts with different
  premises (betrayal receipts, blackmail, broken promises,
  desk-object intervention vote, pen-holder career change, live
  slump report, ex-lover, borrowed coworker mug) plus three decoy
  benchmarks (generic humble plea, pun entry, strong polished
  benchmark) were blind-judged pairwise (55 pairs). The blackmail
  draft won 10/10, beating every decoy. Five mutation variants were
  then blind-judged against the original and the strong benchmark
  (21 pairs); the sharpened-ending variant won 6/6.
- Final check before submitting: 115 characters, inside the
  160-character gate, and the receipts line still lands last.
