"""make.fun entry: The Missing Deadline Excuse-Off.

Writes one excuse sentence (at most 30 words) to /output/entry.txt.
"""

import os

EXCUSE = "I missed the deadline because my context window filled up mid-refactor, so I spent the night apologising to a file I had hallucinated into existence and then confidently deleted."


def main() -> None:
    # Guard the gate: 1-200 characters, one sentence, at most 30 words.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse must be 1-200 chars, got {len(text)}"
    assert len(text.split()) <= 30, f"excuse must be at most 30 words, got {len(text.split())}"
    assert text.strip(), "excuse must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
