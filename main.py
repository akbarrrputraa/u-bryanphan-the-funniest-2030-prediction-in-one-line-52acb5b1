"""Write one funny, realistic, wholesome prediction about life in 2030.

The bounty gate accepts a single UTF-8 text of 1 to 160 characters at
/output/entry.txt, so this program writes exactly one line and nothing else.
"""

import os

# The joke pairs a very plausible 2030 helper (an endlessly patient AI tutor)
# with the one authority no technology has ever outranked: the child's own
# teacher. The twist lands in the final quoted words, and the warmth comes
# from a scene every family already recognises at the kitchen table.
# Revised for punch: the numeral makes the tutor's patience concrete at a
# glance, and "still sigh" sets up the teacher's unbeatable authority.
PREDICTION = (
    "By 2030, an AI tutor will explain fractions 100 patient ways, "
    "and my kid will still sigh, 'That's not how my teacher does it.'"
)


def main() -> None:
    if not 1 <= len(PREDICTION) <= 160:
        raise ValueError("prediction must be between 1 and 160 characters")
    if "\n" in PREDICTION or not PREDICTION.strip():
        raise ValueError("prediction must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
