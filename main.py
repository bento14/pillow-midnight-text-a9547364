"""Your Pillow Texts You at Midnight (make.fun).

Writes one short funny line, the midnight text from the thing
you sleep on, to /output/entry.txt. Gate: UTF-8 text of 1 to
140 characters, not only white space, ending with a period.

Chosen from 25 candidates in CANDIDATES.md (copywriter: the
winners hide in 15-25) through a sliced gate per judge
criterion (eval-frameworks): pillow midnight-text subject,
funny first, pillow-only voice, fast twist, fresh observation.
The memory-foam dent inverted into a flinch beat the drool,
password and crime-scene lines head-to-head.
"""

import os

# Second editing pass (thinking_revised): read aloud, the draft's
# semicolon stalled the last beat and "it's midnight" spent words
# the 12:00 AM timestamp gives for free. Contraction for texting
# voice, full stop before the reveal, power verb "flinching" as
# the final word so the closing period snaps. 73 characters.
LINE = (
    "12:00 AM: That dent isn't memory foam remembering you. "
    "It's me flinching."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
