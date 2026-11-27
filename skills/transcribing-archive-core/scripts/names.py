#!/usr/bin/env python3
"""Names from reviewed records, for a place's glossary.

    python3 names.py "<book folder>" ["<book folder>" ...] [--all]

Reads t.json of each folder and prints the surnames, given names and patronymics of the
records the reviewer ticked as done (.done.json, written by the review tool). With --all
every record counts: use it for a book that was reviewed before the tick existed. Values
that still carry a doubt mark or a correction in brackets are skipped.
"""
import json
import re
import sys
from pathlib import Path

PERSON_FIELDS = ("deceased", "child", "father", "mother", "informant", "groom", "bride")
WORD = re.compile(r"[А-ЯІЇЄҐ][а-яіїєґё'ʼ]+")
PATRONYMIC = re.compile(r"(вич|ич|вна|чна)$")


def names(book: dict, done) -> tuple[set, set, set]:
    surnames, given, patronymics = set(), set(), set()
    # A part's records, through the parts; a file from before spec 1.0 has one list.
    records = [r for part in book["parts"] for r in part["records"]] if "parts" in book else book.get("records", [])
    for index, record in enumerate(records):
        # .done.json names records by id; one from before records had ids, by position.
        if done is not None and record.get("id") not in done and index not in done:
            continue
        for key in PERSON_FIELDS:
            value = record.get("fields", {}).get(key, "")
            head = value.split(",")[0]
            if not head or "__" in value or "~~" in value or "[" in value or "(" in head:
                continue
            words = WORD.findall(head)
            if len(words) < 2:  # a lone first name, or nothing: no surname to learn
                continue
            surnames.add(words[0])
            rest = words[1:]
            if key == "child":  # surname and name only
                given.update(rest[:1])
                continue
            for word in rest[:2]:
                (patronymics if PATRONYMIC.search(word) else given).add(word)
    return surnames, given, patronymics


def main(argv):
    every = "--all" in argv
    folders = [Path(a) for a in argv if a != "--all"]
    if not folders:
        sys.exit(__doc__)
    total = (set(), set(), set())
    for folder in folders:
        book = json.loads((folder / "t.json").read_text(encoding="utf-8"))
        done = None
        if not every:
            try:
                done = set(json.loads((folder / ".done.json").read_text(encoding="utf-8")))
            except (OSError, ValueError):
                done = set()
        for target, found in zip(total, names(book, done)):
            target |= found
    for title, found in zip(("Surnames", "Given names", "Patronymics"), total):
        print(f"{title} ({len(found)}): {', '.join(sorted(found))}\n")


if __name__ == "__main__":
    main(sys.argv[1:])
