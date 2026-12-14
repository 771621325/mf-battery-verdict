"""What your phone battery really thinks of you, 25 words or fewer.

The battery as deadpan witness: forty minutes filming a sunset, then
watching the footage back at full brightness instead of looking up.
One specific detail from an ordinary week carries the whole verdict.
"""

import os

LINE = (
    "I'm at 3% because you filmed a sunset for 40 minutes, then "
    "watched it back at full brightness instead of looking up."
)


def write_entry(text: str) -> str:
    """Write the entry text where the grader reads it."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    print(write_entry(LINE))
    print(LINE)
