import os

# One-sentence excuse, in the keys' own voice, for locking themselves
# inside. Gate: UTF-8 text of 1 to 200 characters, one sentence only.
LINE = (
    "Sorry, after years of being yanked from your jeans, sat on in the "
    "car, and blamed for every scratch, we took one evening on the "
    "hallway table to feel like we lived here too."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
