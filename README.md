# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/iosai2035/self-incriminating-bug-lines-20261217/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/iosai2035/self-incriminating-bug-lines-20261217/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One funny line, written as the subject line of a software bug report in
which the reporter is obviously the one at fault, written to
`/output/entry.txt` (UTF-8, 1–200 characters).

## Approach

A curated bank of 30 original candidate subject lines, each tagged by comic
mechanism (reversal, misdirection, understatement, exaggeration,
confession) with turn-strength, blame-clarity and specificity ratings. A
deterministic scoring function weights blame clarity and turn strength
heaviest (×3 each — the judge's first criteria), then specificity (×1.5),
brevity (12–20 words is the sweet spot), and a punch-last bonus that also
rewards a hinge word repeated at the end and penalises trailing
qualifiers. Lines outside the 1–200 character gate, or with a second
sentence, score −∞. The argmax line is written out.

Stock computer jokes are deliberately avoided; every candidate turns on a
recognisable everyday situation a non-technical reader has lived — a
deleted app, an emptied trash, an alarm set for PM instead of AM.

## Why the winning line works

> Bug: App won't open since I deleted it to make room for it

The setup sounds like a genuine fault ("won't open"), the middle confesses
the cause ("I deleted it"), and the last two words — "for it" — turn the
deletion into a perfect circle: the space was freed for the very thing
that was deleted. The hinge word "it" is repeated at the landing, nothing
trails after the punch, the reporter's blunder is unmistakable from the
line alone, and no technical knowledge is needed to laugh. 13 words,
58 characters: one breath.

## How to run

```bash
python3 main.py              # writes /output/entry.txt
python3 main.py /tmp/out.txt # writes to a chosen path
python3 test_entry.py        # runnable checks
```

Standard library only, no network.
