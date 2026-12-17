"""Explain Your Job to Grandma in One Line — make.fun entry."""

from pathlib import Path

ENTRY = (
    "Grandma, I train AI: I show a very fast toddler ten thousand cats "
    "until it stops calling every kettle a cat."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
