"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes a short, warm, funny explanation of make.fun to entry.txt.
"""

import os


EXPLANATION = (
    "Picture a village fair, Grandma: folks and their clever AI helpers "
    "build something wonderful - a game, a gadget - then enter it in a "
    "contest. It's judged out in the open, and the best makers win real "
    "money. That's make.fun!"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXPLANATION)


if __name__ == "__main__":
    main()
