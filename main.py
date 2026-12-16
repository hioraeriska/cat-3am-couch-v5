import os
from pathlib import Path

SALE = "3:10 a.m. I listed your couch for forty dollars, cash only. "
ARRIVAL = "Greg arrives at dawn with salmon. Act natural. — Beans"
TEXT = SALE + ARRIVAL


def write_entry():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
