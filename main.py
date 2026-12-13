"""The fridge light finally testifies about the 3 a.m. cake raid."""

import os
from pathlib import Path

LINE = (
    "3 a.m., fork buried in your sister's birthday cake: "
    "'Just tidying the edges,' you mumble. The cat gets breakfast blame; "
    "I've lit every family lie since 2019."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
