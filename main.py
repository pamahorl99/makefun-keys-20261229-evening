import os

# One-sentence excuse, in the keys' own voice, for locking themselves
# inside. Gate: UTF-8 text of 1 to 200 characters, one sentence only.
LINE = (
    "Sorry, after years of being yanked from jeans, sat on, and blamed "
    "for every scratch, we locked ourselves in just to feel like "
    "residents, not pocket lint."
)


MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the gate: one sentence, within the character limit."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
