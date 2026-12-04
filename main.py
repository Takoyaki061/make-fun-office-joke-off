#!/usr/bin/env python3
"""Write one original one-sentence joke about office life.

Writes the joke to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
The line is exactly one sentence, under 200 characters.
"""
import os

JOKE = (
    "The office plant died, so we held a retrospective, assigned an owner, "
    "and watered the action items instead."
)


def main() -> None:
    # Enforce the competition gate before writing: 1-199 chars of UTF-8
    # text, not only whitespace, exactly one sentence.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars, must be 1-199"
    assert JOKE.strip(), "joke must not be only whitespace"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
