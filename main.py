"""The Houseplant's Long Memory — make.fun entry.

Writes a single line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.
"""

from pathlib import Path

# The note itself: polite on the surface, cutting underneath, one concrete
# detail of plant life (drooping leaves in bone-dry soil), no explanation.
NOTE = (
    "No rush at all \u2014 I\u2019ll just be over here, drooping quietly "
    "in my bone-dry soil, whenever you remember I exist."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_output(path: Path) -> str:
    """Re-read the written file and enforce the competition gate.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 200 characters, not only white space, and the judge reads a
    single line with no setup and no explanation. Fail loudly here
    rather than shipping a file the gate would refuse.
    """
    text = path.read_text(encoding="utf-8")
    stripped = text.strip()
    if not stripped:
        raise SystemExit("validation failed: entry is empty or only whitespace")
    if len(stripped) > 200:
        raise SystemExit(
            f"validation failed: entry is {len(stripped)} characters, over the 200 limit"
        )
    if "\n" in stripped:
        raise SystemExit("validation failed: entry spans more than one line")
    return stripped


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(NOTE + "\n", encoding="utf-8")
    checked = validate_output(OUTPUT_PATH)
    print(f"Wrote {len(checked)} characters to {OUTPUT_PATH} (validated)")


if __name__ == "__main__":
    main()
