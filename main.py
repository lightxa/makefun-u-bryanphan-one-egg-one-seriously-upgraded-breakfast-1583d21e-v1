from pathlib import Path

ENTRY = (
    "Crack one egg onto a thin layer of grated Parmesan in a hot pan: "
    "it fries into a golden, shattering cheese lace around a jammy yolk, "
    "a salty, rich breakfast in minutes."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
