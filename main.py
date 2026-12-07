"""Jakarta at Dawn: One Line.

Writes one vivid line about Jakarta at first light to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The line is a single fixed sentence: a boy skipping a stone across the
kali at dawn, where the river holds the kampung rooftops upside down,
so the stone crosses two Jakartas at once.
"""

import os

LINE = (
    "At first light the kali reflects the kampung rooftops upside down, "
    "and a boy in a sarong skips a stone across both Jakartas \u2014 the "
    "real one wakes up, the upside-down one keeps sleeping, and his "
    "little brother pays 500 rupiah to see it again."
)


def validate(text: str) -> str:
    """Enforce the competition gate: 1-280 characters, not blank."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
