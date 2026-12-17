#!/usr/bin/env python3
"""Runnable checks for the self-incriminating bug line entry."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main as entry


def check_output() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "nested", "entry.txt")
        line = entry.main([out])
        assert os.path.exists(out), "output file was not created"
        with open(out, encoding="utf-8") as fh:
            content = fh.read()
        assert content == line + "\n", "file content is not the line + newline"
        assert 1 <= len(line) <= 200, f"line length {len(line)} outside 1-200"
        assert "\n" not in line, "line must be a single line"
        return line


def check_deterministic() -> None:
    first = entry.best_candidate().text
    for _ in range(5):
        assert entry.best_candidate().text == first, "winner is not deterministic"


STOCK_JOKES = ("turn it off", "404", "blue screen", "works on my machine",
               "wifi password", "wi-fi password")


def check_candidates() -> None:
    assert len(entry.CANDIDATES) >= 24, "candidate bank too small"
    texts = [c.text for c in entry.CANDIDATES]
    assert len(set(texts)) == len(texts), "duplicate candidates"
    mechanisms = {c.mechanism for c in entry.CANDIDATES}
    assert mechanisms == {
        "reversal", "misdirection", "understatement",
        "exaggeration", "confession",
    }, f"mechanisms not all covered: {mechanisms}"
    for c in entry.CANDIDATES:
        assert 1 <= len(c.text) <= 200, f"candidate outside gate: {c.text!r}"
        assert "\n" not in c.text, f"candidate is not one line: {c.text!r}"
        assert ". " not in c.text, f"candidate has a second sentence: {c.text!r}"
        lowered = c.text.lower()
        for stock in STOCK_JOKES:
            assert stock not in lowered, f"stock joke in candidate: {c.text!r}"


def check_winner_is_argmax() -> None:
    winner = entry.best_candidate()
    scores = sorted((entry.score(c) for c in entry.CANDIDATES), reverse=True)
    assert entry.score(winner) == scores[0], "winner is not the argmax"
    assert scores[0] > scores[1], "winner must beat the runner-up outright"
    words = len(winner.text.split())
    assert 12 <= words <= 20, f"winner is {words} words, outside 12-20"
    assert winner.blame_clarity >= 9.5, "reporter's blunder must be unmistakable"


def check_cli() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out.txt")
        result = subprocess.run(
            [sys.executable, os.path.join(os.path.dirname(__file__), "main.py"), out],
            capture_output=True, text=True, check=True,
        )
        with open(out, encoding="utf-8") as fh:
            assert fh.read().strip() == result.stdout.strip()


if __name__ == "__main__":
    line = check_output()
    check_deterministic()
    check_candidates()
    check_winner_is_argmax()
    check_cli()
    print(f"OK: {line!r} ({len(line)} chars)")
    print("All checks passed.")
