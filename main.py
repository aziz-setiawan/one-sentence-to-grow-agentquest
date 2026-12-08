"""Entry program for make.fun's One Sentence to Grow AgentQuest bounty.

Writes the single-sentence entry to /output/entry.txt.
"""

import os

SENTENCE = (
    "Give every user one weekly streak freeze that saves a broken check-in "
    "streak once, so missing a single day does not erase weeks of progress "
    "and coming back feels forgiving instead of punishing."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(SENTENCE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
