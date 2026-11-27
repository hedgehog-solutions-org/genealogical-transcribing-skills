#!/usr/bin/env python3
"""Turn the one part of a merged metric-book transcript into three: births, marriages, deaths.

    python3 split_parts.py "<scan folder>"

Reads <scan folder>/t.json as merge.py wrote it: one part whose field list serves all
record types. Rewrites the same file with a part for each type that has records:

    births      headline field `child`
    marriages   headline field `groom`
    deaths      headline field `deceased`

Each part keeps only the fields its records use, so a birth has no empty marriage and
death fields. A record of type `other` (a pasted court decision, a note) goes to the part
of the record before it. A part gets years of its own when its records cover fewer than
the book. Records keep their ids, so a review already begun is untouched: the Done ticks
in .done.json name records by id. The file as it was goes to .backup/ first.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from migrate import PART_NAMES  # noqa: E402
from validate import PART_ORDER, validate_book  # noqa: E402

# record type -> the headline field of its part, and that field's label
HEADLINE = {
    "birth": ("child", {"uk": "Дитина", "en": "Child"}),
    "marriage": ("groom", {"uk": "Наречений", "en": "Groom"}),
    "death": ("deceased", {"uk": "Померлий", "en": "Deceased"}),
}


def split(book: dict) -> dict:
    """Return `book`, which has one part, with a part for every record type in it."""
    if len(book["parts"]) != 1:
        raise SystemExit("the book already has more than one part: nothing to split")
    source = book["parts"][0]
    headline = source["fields"][0]
    groups: dict[str, list[dict]] = {}
    current = None
    for record in source["records"]:
        if record.get("type") in HEADLINE:
            current = record["type"]
        if current is None:
            raise SystemExit("the first record has no part (type other before any birth, marriage or death)")
        groups.setdefault(current, []).append(record)

    ukrainian = "uk" in headline["label"]
    parts = []
    for kind in HEADLINE:  # births, then marriages, then deaths
        records = groups.get(kind)
        if not records:
            continue
        key, label = HEADLINE[kind]
        part_id, english, in_ukrainian = PART_NAMES[kind]
        # The headline's label in the languages the book's labels are in.
        label = {lang: label.get(lang, text) for lang, text in headline["label"].items()}
        used = {k for r in records for k in r["fields"]}
        fields = [{"key": key, "label": label}] + [f for f in source["fields"][1:] if f["key"] in used]
        part = {"id": part_id, "title": in_ukrainian if ukrainian else english, "status": source["status"],
                "fields": fields, "records": []}
        years = [r["year"] for r in records if "year" in r]
        if years and (min(years), max(years)) != (book["yearFrom"], book["yearTo"]):
            part["yearFrom"], part["yearTo"] = min(years), max(years)
        for record in records:
            new = dict(record)
            values = {(key if k == headline["key"] else k): v for k, v in record["fields"].items()}
            new["fields"] = {f["key"]: values[f["key"]] for f in fields if f["key"] in values}
            part["records"].append(new)
        rank = {k: n for n, k in enumerate(PART_ORDER)}
        parts.append(dict(sorted(part.items(), key=lambda kv: rank.get(kv[0], len(rank)))))
    return {**book, "parts": parts}


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    source = folder / "t.json"
    if not source.is_file():
        sys.exit(f"no t.json in {folder}")
    book = json.loads(source.read_text(encoding="utf-8"))
    if "parts" not in book:
        sys.exit(f"{source} was written before spec 1.0; upgrade it with migrate.py first")
    result = split(book)
    problems = validate_book(result)
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problems; nothing written.")
        return 1
    backup = folder / ".backup"
    backup.mkdir(exist_ok=True)
    (backup / f"t.{time.strftime('%Y%m%d-%H%M%S')}.before-split.json").write_bytes(source.read_bytes())
    source.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for part in result["parts"]:
        years = f", {part['yearFrom']}–{part['yearTo']}" if "yearFrom" in part else ""
        print(f"{part['id']}: {len(part['records'])} records{years}, fields {', '.join(f['key'] for f in part['fields'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
