#!/usr/bin/env python3
"""Check transcripts (t.json) before or after reviewing them.

    python3 check_books.py <folder>

`folder` is a folder of scans with t.json in it, or a folder that holds such folders.
Prints "N books, M records, K doubt marks OK", or one line per problem and exits 1. It
checks each transcript against the Genealogical Document Spec (validate.py, beside this
file) and that every scan a record names is an image in the transcript's folder.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import all_records, count_marks, validate_book  # noqa: E402

IMAGES = {".jpeg", ".jpg", ".png", ".webp", ".gif"}


def find_books(root: Path) -> list[Path]:
    if (root / "t.json").is_file():
        return [root]
    return sorted(p.parent for p in root.rglob("t.json")
                  if p.is_file() and not any(part.startswith(".") for part in p.relative_to(root).parts))


def check(folder: Path) -> tuple[list[str], int, int]:
    """Return (problems, record count, doubt marks) for the transcript in `folder`."""
    try:
        book = json.loads((folder / "t.json").read_text(encoding="utf-8"))
    except ValueError as error:
        return [f"not valid JSON: {error}"], 0, 0
    if isinstance(book, dict) and "parts" not in book:
        return ["written before spec 1.0: upgrade it with migrate.py"], 0, 0
    problems = validate_book(book)
    if problems:
        return problems, 0, 0
    images = {p.stem for p in folder.iterdir() if p.suffix.lower() in IMAGES and p.is_file()}
    marks = 0
    for part in book["parts"]:
        for number, record in enumerate(part["records"], 1):
            for scan in record["scans"]:
                if scan not in images:
                    problems.append(f"part {part['id']!r}, record {number}: scan {scan!r} is not an image "
                                    f"in this folder")
            texts = [record.get("no", ""), record.get("date", ""), *record["fields"].values()]
            marks += sum(count_marks(text) for text in texts)
    return problems, len(all_records(book)), marks


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1])
    books = find_books(root)
    if not books:
        print(f"no t.json under {root}")
        return 1
    failed, records, marks = False, 0, 0
    for folder in books:
        problems, count, found = check(folder)
        records += count
        marks += found
        for problem in problems:
            failed = True
            print(f"{folder.name}: {problem}")
    if failed:
        return 1
    print(f"{len(books)} books, {records} records, {marks} doubt marks OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
