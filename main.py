"""Pitch a Game in One Line — entry program.

Writes a single-line game pitch (at most 140 characters) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

PITCH = (
    "LOWTIDE: you are a lighthouse keeper who rewinds each shipwreck "
    "to save its crew, but every life you rescue erases someone you love."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 characters, one line, not blank."""
    if not text.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"pitch is {len(text)} characters, must be 1-140")


def main() -> None:
    validate(PITCH)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
