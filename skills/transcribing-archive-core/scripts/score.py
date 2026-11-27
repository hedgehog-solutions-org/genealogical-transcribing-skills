#!/usr/bin/env python3
"""Score a blind reading against a transcript a person has reviewed.

    python3 score.py "<reviewed t.json>" <chunk file> [<chunk file> …] [-v]

For every record of a chunk file whose `no` is in the reviewed book, the words of its
fields are set against the reviewed words. Prints, per chunk file: words compared, words
that differ, and how many of those carried no doubt mark (the dangerous ones). With -v
also every difference as «record: reviewed→read», a star for a marked reading.

Use it to test a change to a brief, a template, a hand sheet or the reader model: have
fresh agents read a reviewed spread without access to the transcript, once with the
change and once without, and compare. One reading per arm is noisy: a difference of a few
words means nothing.
"""
import difflib
import json
import re
import sys
from pathlib import Path

WORD = re.compile(r"(?:__|~~)?[\w\[\]]+(?:__|~~)?")


def words(record: dict) -> list[tuple[str, bool]]:
    """(word, carries a doubt mark) for every word of the record's fields."""
    result, marked = [], False
    for text in record["fields"].values():
        for raw in WORD.findall(text):
            opens = raw.startswith(("__", "~~"))
            closes = raw.endswith(("__", "~~")) and len(raw) > 2
            result.append((re.sub(r"__|~~", "", raw), marked or opens or closes))
            if opens and not closes:
                marked = True
            elif closes and not opens:
                marked = False
    return result


def score(truth: dict, part: dict) -> tuple[int, int, int, list[str]]:
    # A reviewed book has parts; a copy from before spec 1.0 has one list of records.
    records = [r for p in truth["parts"] for r in p["records"]] if "parts" in truth else truth["records"]
    by_no = {r["no"]: r for r in records if "no" in r}
    total = wrong = unmarked = 0
    notes = []
    for record in part["records"]:
        reviewed = by_no.get(record.get("no"))
        if not reviewed:
            continue
        a = [w for w, _ in words(reviewed)]
        b = words(record)
        read = [w for w, _ in b]
        total += len(a)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, read, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            size = max(i2 - i1, j2 - j1)
            doubted = any(mark for _, mark in b[j1:j2])
            wrong += size
            unmarked += 0 if doubted else size
            notes.append(f"{record['no']}: {' '.join(a[i1:i2])}→{' '.join(read[j1:j2])}{'*' if doubted else ''}")
    return total, wrong, unmarked, notes


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "-v"]
    if len(args) < 2:
        sys.exit(__doc__)
    truth = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    for path in args[1:]:
        total, wrong, unmarked, notes = score(truth, json.loads(Path(path).read_text(encoding="utf-8")))
        print(f"{Path(path).name}: {total} words, {wrong} differ, {unmarked} of them unmarked")
        if "-v" in sys.argv:
            print("    " + "; ".join(notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
