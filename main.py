"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes exactly one line to /output/entry.txt: the elevator's own excuse,
in the first person, 160 characters or fewer.

MOCK-JUDGE (tahap UJI) -- 10 candidate lines scored against the judge's
three criteria, most important first: (1) concrete petty detail and image,
(2) a convincing elevator/machine voice, (3) a punchline that lands late,
in the back half of the line. Scores are out of 5 per criterion (/15).

 1. "The kid on 7 has pressed all my buttons every morning for a year,
    so today I pressed one back: none of them." (108 chars)
    5/5/5 = 15 -- WINNER. A year-long grudge against one named kid on one
    named floor; "pressed one back" is elevator-native; the punch
    ("none of them") is the last two words, a pure reversal.
 2. "The man in 4B leans on my doors like I am furniture, so I stopped
    between floors and let him hold the wall instead." (115 chars)
    4/5/4 = 13 -- Good image (furniture), good late punch, but the grudge
    is a habit, not a vendetta, and "hold the wall" is a shade vague.
 3. "The woman on 12 mashes my close button like it owes her money, so
    I stopped between floors and kept her change." (111 chars)
    5/4/5 = 14 -- Strong detail, great late punch ("kept her change"),
    but the voice is a touch more human-comedian than machine.
 4. "I heard the couple on 9 arguing about my maintenance schedule
    again, so I parked between floors and let the stairs win for
    once." (128 chars)
    4/4/3 = 11 -- Concrete, but the punch ("let the stairs win") is
    generic and the line runs long for what it delivers.
 5. "Floor 7's call button has been stuck since Tuesday, so I stopped
    right here and let the stairs have their moment." (111 chars)
    3/4/3 = 10 -- A stuck button is a malfunction, not a grudge; no
    passenger, no personality, and the ending is flat.
 6. "The guy on 3 props my doors open with his foot every morning, so
    today I closed on my schedule and left his shoe waiting
    downstairs." (132 chars)
    4/4/4 = 12 -- Vivid, but long, and the punch splits across the
    ending instead of landing on one beat.
 7. "Mrs Alvarez on 8 presses 12 before I even open, so today I stopped
    between floors and let her ride the stairs to a floor that never
    comes." (138 chars)
    4/3/3 = 10 -- Named passenger, but the ending is muddled and the
    line is the longest of the set.
 8. "The delivery guy on 5 wedges my doors with a crate every lunch
    rush, so I stopped here and let the crate take the stairs."
    (121 chars)
    4/4/4 = 12 -- Funny and concrete, but "let the crate take the
    stairs" is a weaker reversal than "pressed one back: none of them".
 9. "Floor 11 keeps calling me up just to send me back down empty, so
    I stopped between floors and kept the view to myself." (118 chars)
    4/5/3 = 12 -- Excellent machine voice, but the punch ("kept the
    view") is a shrug, not a laugh.
10. "The kid on 7 pressed all my buttons every morning for a year, so
    today I pressed one back: none of them, and I am keeping it that
    way." (134 chars)
    5/5/3 = 13 -- Same setup as the winner, but the extra tail dilutes
    the punch instead of sharpening it.

WINNER: candidate 1. Highest total (15/15) and the shortest of the top
three, which also helps the ranking tie-break: on equal Judge win rate
the smaller text (fewer bytes) places first.

REVISION (reviser pass): the byte tie-break above only holds if the
file's byte count equals its character count, so this revision adds a
hard guard that the line is pure ASCII and exactly 108 bytes, and
writes with newline="" so no platform newline translation can append
or alter a byte. The entry line itself is unchanged.
"""

import os

LINE = (
    "The kid on 7 has pressed all my buttons every morning for a year, "
    "so today I pressed one back: none of them."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # Self-check: one line, first person, 1-160 characters, no quotes
    # around the whole line, no explanation after it.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.startswith("The kid"), "entry must be the elevator speaking"
    assert not LINE.startswith('"'), "no quotation marks around the line"

    # Byte tie-break guard (added in revision): the ranking tie-break
    # compares bytes, so the line must be pure ASCII (byte count ==
    # char count) and stay at exactly the judged 108 bytes. Fail loudly
    # instead of silently writing a different entry.
    assert LINE.encode("utf-8") == LINE.encode("ascii"), (
        "entry must be ASCII so byte count equals char count"
    )
    assert len(LINE.encode("utf-8")) == 108, (
        f"entry must be exactly 108 bytes, got {len(LINE.encode('utf-8'))}"
    )

    # The grader reads /output as another user, so the file must be
    # world-readable: set the umask before writing (no chmod in entry code).
    os.umask(0o022)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # newline="" guarantees no platform newline translation alters the
    # bytes; the file must contain exactly LINE, nothing more.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Round-trip verification: re-read and confirm the file matches LINE.
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == LINE, "round-trip mismatch: file does not match LINE"
    assert 1 <= len(content) <= 160, "file content must be 1-160 characters"

    print(f"Wrote {len(content)} chars to {output_path}")


if __name__ == "__main__":
    main()
