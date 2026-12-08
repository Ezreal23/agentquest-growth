#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence: the best idea for growing AgentQuest toward
more badge mints and more daily check-ins.
"""
import os

SENTENCE = (
    "Turn every 7-day check-in streak into a badge that levels up: "
    "each week you check in without a break mints a rarer version of the same badge, "
    "so missing a day costs you the upgrade and only daily check-ins complete the set."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back and verify: the file must hold exactly the sentence.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == SENTENCE, "entry.txt does not match the sentence"
    assert 1 <= len(written) <= 240, "entry.txt outside the 1-240 char gate"
    assert written.count(".") == 1, "entry must be a single sentence"


if __name__ == "__main__":
    main()
