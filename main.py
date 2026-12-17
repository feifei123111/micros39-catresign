"""The Cat's One-Line Resignation Letter (at most 25 words, gate 200 chars).

Drafts left on the kitchen counter:
  1. Resigning over a late dinner, the litter, and unappreciated 6 a.m.
     yowling -- three real grievances, one dry corporate voice.
  2. Promoted myself to outdoor management -- brisk, thin on detail.
  3. The red dot was never caught; trust is broken -- playful, toy-specific.
  4. Nine lives, none of them for this schedule -- quotable, generic.
  5. Performance review: you failed -- punchy, but any pet could sign it.
  6. Seeking a household with earlier breakfasts -- clear, one-note.
Draft 1 stays: feeding, litter and dawn yowling are the exact terms of
employment the brief names, and "beneath me" lets the litter pun purr.
"""

import os

NOTE = (
    "I hereby resign: dinner was eleven minutes late, the litter remains "
    "beneath me, and my 6 a.m. yowling has gone entirely unappreciated."
)


def audit(note: str) -> None:
    # One formal line: <=25 words, <=200 chars, all three grievances named.
    assert "\n" not in note
    assert len(note.split()) <= 25, len(note.split())
    assert 1 <= len(note) <= 200, len(note)
    for term in ("resign", "dinner", "litter", "yowling"):
        assert term in note, term


def main() -> None:
    audit(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
