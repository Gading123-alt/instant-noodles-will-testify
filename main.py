import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Third boil this week, 2:47 a.m.: Kevin rescued my "
    "sachet from the bin, ate me from a measuring jug, and called it meal "
    "prep. I arrived as dinner; I leave as evidence, and I will testify."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
