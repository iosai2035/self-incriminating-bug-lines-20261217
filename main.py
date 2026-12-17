#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes ONE funny line to the output file: the subject line of a software
bug report in which the reporter is obviously the one at fault.

Craft applied (one-liner research): the setup builds an expectation, the
punchline breaks it; the funniest word goes last with nothing after it;
every word must serve the turn; a hinge word is reinterpreted by the
ending; 12-20 words is the sweet spot; a specific, recognisable detail
beats a vague one; no trailing qualifiers, no second sentence.

A curated bank of original candidate subject lines is scored
deterministically and the best one is written out. Standard library only,
no network.
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    text: str
    mechanism: str  # reversal | misdirection | understatement | exaggeration | confession
    turn_strength: float  # 0-10: how hard the ending reframes the setup
    blame_clarity: float  # 0-10: how unmistakably the reporter caused it
    specificity: float  # 0-10: concrete, recognisable detail vs. vague


# Each line: a bug-report subject, reporter plainly to blame, turn on the
# last few words, situation funny to a non-technical reader.
CANDIDATES = [
    Candidate(
        "Bug: App won't open since I deleted it to make room for it",
        "reversal", 9.8, 10.0, 9.0,
    ),
    Candidate(
        "Bug: Draft vanished when I closed it without saving to test autosave",
        "confession", 8.6, 9.6, 8.4,
    ),
    Candidate(
        "Bug: Alarm never woke me at 7 AM because I set it for 7 PM",
        "misdirection", 8.2, 9.8, 8.8,
    ),
    Candidate(
        "Bug: Photos disappeared after I emptied the trash I had put them in",
        "reversal", 8.8, 9.7, 8.6,
    ),
    Candidate(
        "Bug: It logged me out of the account I personally deleted",
        "reversal", 8.4, 9.5, 7.8,
    ),
    Candidate(
        "Bug: Search can't find the file I renamed to asdfghjkl",
        "confession", 8.0, 9.2, 9.2,
    ),
    Candidate(
        "Bug: Meeting missing from my calendar after I declined the invitation",
        "understatement", 7.6, 9.0, 7.6,
    ),
    Candidate(
        "Bug: Screen went black the moment I set brightness to zero",
        "confession", 7.8, 9.9, 8.2,
    ),
    Candidate(
        "Bug: App keeps asking for the password I changed and forgot",
        "understatement", 7.2, 8.8, 7.4,
    ),
    Candidate(
        "Bug: My reminder never arrived because I snoozed it into next week",
        "misdirection", 7.9, 9.1, 8.0,
    ),
    Candidate(
        "Bug: Printer ignored my document after I unplugged it to save power",
        "reversal", 8.3, 9.7, 8.5,
    ),
    Candidate(
        "Bug: All my notes are gone since I cleared the app's storage",
        "confession", 7.4, 9.4, 7.2,
    ),
    Candidate(
        "Bug: It won't send my message while airplane mode is on",
        "understatement", 7.0, 8.6, 8.8,
    ),
    Candidate(
        "Bug: The map lost my location after I denied it location access",
        "reversal", 8.1, 9.6, 8.4,
    ),
    Candidate(
        "Bug: My playlist is empty since I selected all and pressed delete",
        "confession", 8.5, 9.8, 8.6,
    ),
    Candidate(
        "Bug: It stopped charging after I used the cable to tie a plant",
        "misdirection", 8.7, 9.3, 9.4,
    ),
    Candidate(
        "Bug: Undo button failed to undo the forty things I deleted",
        "exaggeration", 7.7, 9.0, 8.0,
    ),
    Candidate(
        "Bug: My shopping list vanished when I cleared it to start fresh",
        "reversal", 7.5, 9.5, 7.8,
    ),
    Candidate(
        "Bug: Camera takes blurry photos through the sticker I left on it",
        "misdirection", 8.4, 9.1, 9.0,
    ),
    Candidate(
        "Bug: It keeps muting calls whenever I press the mute button",
        "understatement", 7.9, 9.9, 7.6,
    ),
    Candidate(
        "Bug: My files are missing from the folder I renamed to misc2",
        "confession", 7.8, 9.0, 9.0,
    ),
    Candidate(
        "Bug: The torch app is useless since I taped over the flash",
        "misdirection", 8.0, 9.2, 8.8,
    ),
    Candidate(
        "Bug: It deleted my backup when I told it to free up space",
        "reversal", 8.2, 9.4, 7.6,
    ),
    Candidate(
        "Bug: Nobody can hear me since I covered the microphone hole",
        "understatement", 7.6, 9.3, 8.6,
    ),
    Candidate(
        "Bug: My step counter missed the walk I left my phone home for",
        "misdirection", 8.5, 9.1, 9.0,
    ),
    Candidate(
        "Bug: The oven timer stayed silent in the drawer I shut it in",
        "misdirection", 8.3, 9.0, 9.2,
    ),
    Candidate(
        "Bug: It marked every email read when I pressed mark all read",
        "understatement", 8.1, 9.9, 8.2,
    ),
    Candidate(
        "Bug: My voice note is silent because I whispered into the speaker",
        "confession", 8.6, 9.4, 9.0,
    ),
    Candidate(
        "Bug: The game erased my save after I chose erase saved game",
        "exaggeration", 8.0, 9.8, 8.4,
    ),
    Candidate(
        "Bug: It won't recognise my face in the sunglasses and scarf",
        "misdirection", 7.7, 8.9, 9.2,
    ),
]


_TRAILING_QUALIFIERS = {"yesterday", "today", "again", "somehow", "please", "thanks"}


def punch_last_bonus(text: str) -> float:
    """Reward a line whose final word carries the turn, nothing trailing.

    Also rewards a hinge: a word from the setup repeated at the very end
    ("deleted it ... room for it"), so the last word reinterprets the
    first half. Penalises trailing qualifiers that soften the landing.
    """
    stripped = text.rstrip(".!? ")
    words = [w.strip(",;:").lower() for w in stripped.split()]
    if not words:
        return 0.0
    last = words[-1]
    bonus = 0.0
    if len(last) <= 5:
        bonus += 0.6
    if text.rstrip()[-1] not in ".!?":
        bonus += 0.4  # no trailing punctuation softening the landing
    if last in words[:-1]:
        bonus += 1.2  # hinge word: the ending echoes and reframes the setup
    if last in _TRAILING_QUALIFIERS:
        bonus -= 1.5
    return bonus


def score(candidate: Candidate) -> float:
    """Deterministic score; returns -inf outside the 1-200 char gate."""
    text = candidate.text
    if not (1 <= len(text) <= 200):
        return float("-inf")
    if "\n" in text:
        return float("-inf")
    if text.count(".") > 1 or ". " in text:
        return float("-inf")  # one breath: no second sentence
    words = len(text.split())
    # Brevity: ideal 12-20 words; gentle penalty outside that band.
    if 12 <= words <= 20:
        brevity = 2.0
    else:
        brevity = max(0.0, 2.0 - 0.25 * min(abs(words - 12), abs(words - 20)))
    return (
        candidate.blame_clarity * 3.0
        + candidate.turn_strength * 3.0
        + candidate.specificity * 1.5
        + brevity
        + punch_last_bonus(text)
    )


def best_candidate() -> Candidate:
    return max(CANDIDATES, key=lambda c: (score(c), c.text))


def main(argv=None) -> str:
    argv = sys.argv[1:] if argv is None else argv
    out_path = argv[0] if argv else "/output/entry.txt"
    line = best_candidate().text
    assert 1 <= len(line) <= 200
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(main())
