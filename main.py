#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun entry.

Writes a single concrete growth idea for AgentQuest to /output/entry.txt:
a monthly "streak freeze" that protects a badge holder's daily check-in
streak when life gets in the way for one day.

Python standard library only. No network, no secrets, no arguments.
"""

import os

SENTENCE = (
    "Give every AgentQuest badge holder one free streak freeze a month that "
    "automatically saves their daily check-in streak after a missed day, so "
    "a single slip no longer wipes weeks of progress and holders keep "
    "coming back to check in."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert "\n" not in SENTENCE and SENTENCE.strip() == SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
