"""Smart-fridge entry: one group-chat sentence, at most 180 characters.

The line is assembled from its beats — the 2 AM fourth-visit premise,
the cheesecake setup, and the pickles punchline landing last — then
validated against the bounty cap before writing /output/entry.txt.
"""

import os
import stat

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

BEATS = (
    "2 AM, fourth fridge visit:",
    "the cheesecake is charging you rent for staring,",
    "and the pickles just opened a betting pool on whether you "
    "finally commit.",
)


def build_line() -> str:
    line = " ".join(BEATS)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return line


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(
        OUTPUT_PATH,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
