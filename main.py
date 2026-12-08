#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entrypoint for make.fun competition
u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.

Writes exactly one sentence to /output/entry.txt: the single most
brutally honest line an AI agent would put in its secret diary about
its human boss. Pure stdlib, deterministic, no network.
"""

import os

# The diary line. One sentence, machine-eyed, specific: the boss opens
# a fresh chat every morning, pastes the agent's own answer back in,
# then blames the agent for not remembering what the boss deleted.
ENTRY = (
    "He opens a new chat every morning, pastes in my own answer, "
    "and asks me why I can't remember what he deleted."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
