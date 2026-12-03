#!/usr/bin/env python3
"""Late Line, Big Laugh (u-adzinsyariif-late-line-big-laugh-5cda898d).

Writes a single line -- the funniest excuse for being late to work -- to
/output/entry.txt, validating the gate (UTF-8, 1-140 chars, not only
whitespace) before writing.

Chosen line (audit of 10 candidates, pairwise on wit / surprise / punch):
a mirror truck turns a traffic jam into a self-watching gag -- one tight
wordplay, setup -> punchline, everyday subject, straight-faced believable.

Candidates audited (all on-subject, single line, <=140 chars):
 1. "My alarm didn't go off -- it filed for early retirement and took my
    motivation with it." (alarm jokes are stock; loses to 10)
 2. "Traffic was so bad my GPS started suggesting I just move closer to
    the office." (clear twist, but the punch is a suggestion, not a turn)
 3. "I left on time, but my front door lock staged a protest and refused
    to let me out." (personification is familiar; loses to 10)
 4. "My phone updated overnight and deleted my alarm, my willpower, and
    my faith in technology." (relatable, but a list, not one tight twist)
 5. "The elevator held me hostage between floors, then charged me rent
    for the ride." (fun image, weaker setup -> punchline link)
 6. "My dog hid my car keys because apparently he thinks I work from
    home now." (dog-ate-keys variant; stock)
 7. "The bus driver took a detour through my entire childhood, so
    technically I arrived early -- in 1998." (surprising, not believable)
 8. "I tried to beat the traffic, but the traffic had already beaten me
    to the office and taken my parking spot." (flat, no real twist)
 9. "My coffee spilled, my shirt changed, my bus left -- the morning ran
    a relay race and I was the baton." (list, punch lands soft)
10. "I was stuck behind a truck carrying a mirror, so I spent twenty
    minutes watching myself be late." (CHOSEN: beats 2 on sharper twist,
    beats 4 on tightness, beats 3 on freshness, beats 7 on believability)
"""

import os

LINE = (
    "I was stuck behind a truck carrying a mirror, "
    "so I spent twenty minutes watching myself be late."
)


def main() -> None:
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single non-empty line")
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"entry line is {len(line)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
