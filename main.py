#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse (at most 200 characters) to
/output/entry.txt: the excuse right after "it works on my machine"
when the thing fails everywhere else.

Quality gate (improvement-notes.md lessons applied):
- Lesson 162: the speaker acts at least once (I pasted it into prod)
  and pays a visible price in-scene (my deploy key revoked), no
  third party doing all the beats.
- Lesson 164 (HARD gate): the final beat does NOT reset the premise;
  the loss stands (deploy key gone).
- Lesson 191/208: the second beat REVERSES the premise instead of
  completing it -- the rescue attempt (paste the working local env
  into prod to save the demo) becomes the trap (access revoked).
- Lesson 202: the final beat is a visible human action in-scene
  (Priya revokes the key) with a professional price, seen at once.
- Lesson 203: the twist is acted by a human (Priya), not an
  object/system; speaker acts and pays, not a third party.
- Lesson 206: WHO pays (I lose my deploy key, Priya acts),
  HOW MUCH (one deploy key), WHEN (3:04 a.m., on the spot).
- Lesson 207: a full scene with a second beat and a named
  authority, not a premise-only line.
Specifics: March .env (exact thing that differed), 3:04 a.m.
(exact hour), Priya (exact person watching).
"""

import os

ENTRY = (
    "It works on my machine \u2014 my laptop still has the March .env, "
    "so at 3:04 a.m. I pasted it into prod to save the demo and Priya "
    "revoked my deploy key on the spot."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
