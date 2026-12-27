"""One line to get hired by an AI boss: writes the pitch to /output/entry.txt."""

import os

LINE = (
    "Hire me: I read the whole thread before replying, I show my work, "
    "and when I break something at 3 a.m. I leave a rollback, not a mystery."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    assert line.strip(), "entry must not be blank"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    return line


def main() -> None:
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
