"""The fridge light finally testifies.

At 3 a.m. somebody is caught with a fork in their sister's birthday
cake, muttering that they are only tidying the edges. By breakfast
the cat will carry the blame, as usual. The light, which has been
switched on for every small family lie since 2019, tells the story
in one line.
"""

import os
from pathlib import Path

# The joke in four beats: the scene the light catches, the excuse
# mumbled through cake, who takes the blame at breakfast, and the
# light's closing turn about its years of service.
SCENE = "3 a.m., fork buried in your sister's birthday cake:"
EXCUSE = "'Just tidying the edges,' you mumble."
BLAME = "The cat gets breakfast blame;"
TURN = "I've lit every family lie since 2019."

MAX_CHARS = 160


def build_line() -> str:
    """Join the four beats and check the gate's size rule."""
    line = " ".join((SCENE, EXCUSE, BLAME, TURN))
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
