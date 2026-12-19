"""Write the cat's out-of-office auto-reply."""

import os
from pathlib import Path


TEXT = (
    "My human is on vacation and will reply when they return. "
    "I've stopped scratching the sofa. "
    "Without an audience, it's cardio."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
