import os

ENTRY = (
    "Family, it is 2 AM and someone opened me for the fourth time "
    "just to stare at the leftovers like they might have levelled up since 1:58."
)


def main() -> None:
    assert ENTRY.strip(), "entry must be non-blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
