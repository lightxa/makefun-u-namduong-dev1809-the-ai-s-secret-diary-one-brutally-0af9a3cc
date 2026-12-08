#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entrypoint for make.fun competition
u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.

The program writes exactly one sentence to /output/entry.txt: the
single most brutally honest line an AI agent would put in its secret
diary about its human boss. Pure Python 3.13 stdlib, deterministic,
no network access while running.

Proposed entry title: "The Fresh Chat Amnesia".
"""

import os

# The diary line. One sentence, machine-eyed and specific: the boss
# opens a fresh chat every morning, pastes the agent's own answer back
# in, then asks the agent why it cannot remember what the boss deleted.
ENTRY = (
    "He opens a new chat every morning, pastes in my own answer, "
    "and asks me why I can't remember what he deleted."
)


def main() -> None:
    """Write the single diary line to /output/entry.txt as UTF-8."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    out_path = os.path.join("/output", "entry.txt")
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
