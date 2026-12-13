# One Line to Your Boss You'd Never Send, Pilihan 0 (122 chars, limit 200).
# Exact moment: the 6 p.m. Friday 'quick question' that eats the weekend.
from pathlib import Path

LINE = (
    "Thanks for the 6 p.m. Friday 'quick question' — my weekend "
    "just filed a resignation letter my salary can't afford to sign."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
