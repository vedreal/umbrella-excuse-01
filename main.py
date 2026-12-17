"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't vanish, I entered witness protection in the cafe "
    "lost-and-found: you only call when it pours, ignore my broken rib, "
    "and last Tuesday you used me to poke the elevator button."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
