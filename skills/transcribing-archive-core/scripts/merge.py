#!/usr/bin/env python3
"""Merge the chunk agents' chunk files into one book file.

    python3 merge.py --work <work dir> --out "<scan folder>/t.json" [--append]

Reads <work>/book.json (the book header and the fields of its records, without records),
<work>/chunks.json (from prepare.py) and every chunk's file. Checks each; if anything is
wrong it prints one line per problem, writes nothing and exits 1. It never replaces an
existing transcript that it did not write itself.

The book is written with one part that holds every record, each record with a new id.
The part is named after what it holds (births, marriages, deaths, otherwise records);
book.json may name it itself: "part": {"id": "households", "title": "Двори"}.
split_parts.py turns the one part of a метрична книга into three.

With --append the transcript must exist already (an earlier, perhaps reviewed, instalment
of the same book): its records, their ids and its header are kept as they are, a copy
goes to .backup/ beside it, and the new records are added at the end of the part they
belong to.
"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_parts  # noqa: E402
from migrate import new_record_id, part_name  # noqa: E402
from validate import BOOK_ORDER, MAJOR, MINOR, PART_ORDER, RECORD_ORDER, all_records, validate_book  # noqa: E402

CHUNK_RECORD = ["type", "year", "no", "date", "scans", "fields"]  # what a chunk agent writes
REQUIRED = {"type", "year", "scans", "fields"}
TYPES = ("birth", "marriage", "death", "other")
MARKER = re.compile(r"__(.+?)__|~~(.+?)~~|\[unreadable\]")
LOOSE_DOUBT = re.compile(r"\(\?\)|\w\?|\.\.\.|…|можливо", re.IGNORECASE)
TREE = re.compile(r"\b[IF]\d{6}\b|MyHeritage|GEDCOM|у дереві", re.IGNORECASE)


def _check_text(where: str, text, problems: list[str], bad) -> None:
    if not isinstance(text, str):
        bad(f"{where} must be text")
    elif "**" in text or "|" in text:
        bad(f"markdown in {where} (no ** and no |)")
    elif TREE.search(text):
        bad(f"family-tree reference in {where}")
    elif LOOSE_DOUBT.search(text):
        bad("doubt must use the markers, not ?, … or «можливо» "
            f"(in {where}: {LOOSE_DOUBT.search(text).group()!r})")


def collect(work: Path) -> tuple[dict, list[str]]:
    """Return (book, problems). The book is complete only when problems is empty."""
    work = Path(work)
    header = json.loads((work / "book.json").read_text(encoding="utf-8"))
    chunks = json.loads((work / "chunks.json").read_text(encoding="utf-8"))
    declared = [f["key"] for f in header["fields"]]
    problems: list[str] = []
    records: list[dict] = []
    seen: dict[tuple, int] = {}
    taken: set[str] = set()

    for chunk in chunks:
        n, own, nxt = chunk["n"], chunk["scans"], chunk.get("next")

        def bad(message, n=n):
            problems.append(f"chunk {n}: {message}")

        path = work / chunk["part"]
        if not path.is_file():
            bad(f"no chunk file {chunk['part']}")
            continue
        try:
            part = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            bad(f"not valid JSON ({error}); the file must hold JSON only, no code fences")
            continue
        if not isinstance(part, dict) or not isinstance(part.get("records"), list) \
                or not isinstance(part.get("coverage"), dict):
            bad('must be an object with "records" (a list), "coverage" (an object) and "checked" (a list)')
            continue

        checked = part.get("checked")
        if part["records"] and not (isinstance(checked, list) and checked):
            bad('"checked" is empty: list the places you re-read on a full-size crop '
                "(names, numbers and dates are not settled from the reading copy alone)")

        for scan in own:
            note = part["coverage"].get(scan)
            if not isinstance(note, str) or not note.strip():
                bad(f"scan {scan} is missing from coverage")

        for i, raw in enumerate(part["records"], 1):
            def rbad(message, i=i):
                bad(f"record {i}: {message}")

            if not isinstance(raw, dict):
                rbad("not an object")
                continue
            if REQUIRED - set(raw):
                rbad(f"missing keys: {', '.join(sorted(REQUIRED - set(raw)))}")
                continue
            if set(raw) - set(CHUNK_RECORD):
                rbad(f"unknown keys: {', '.join(sorted(set(raw) - set(CHUNK_RECORD)))}")
            if raw["type"] not in TYPES:
                rbad(f"type {raw['type']!r} is not one of {', '.join(TYPES)}")
            year = raw["year"]
            if not isinstance(year, int) or isinstance(year, bool):
                rbad("year must be an integer")
            elif not header["yearFrom"] <= year <= header["yearTo"]:
                rbad(f"year {year} is outside {header['yearFrom']}–{header['yearTo']}")
            for key in ("no", "date"):
                if key in raw:
                    _check_text(key, raw[key], problems, rbad)
                    if isinstance(raw[key], str) and not raw[key].strip():
                        rbad(f"{key} is empty: leave it out")

            scans = raw["scans"] if isinstance(raw["scans"], list) else []
            if not scans:
                rbad("no scans")
            for scan in scans:
                if not isinstance(scan, str) or not scan.strip():
                    rbad(f"bad scan id {scan!r}")
                elif scan in chunk.get("duplicates", {}):
                    rbad(f"scan {scan} is a second photograph of {chunk['duplicates'][scan]}: cite that one")
                elif scan not in own and scan != nxt:
                    rbad(f"scan {scan} is not in this chunk")
            if scans and scans[0] not in own:
                rbad("a record must start on a scan of this chunk")

            fields = raw["fields"] if isinstance(raw["fields"], dict) else {}
            if not isinstance(raw["fields"], dict):
                rbad("fields must be an object")
            for key, value in fields.items():
                if key not in declared:
                    rbad(f"field {key!r} is not declared in book.json")
                    continue
                _check_text(f"field {key!r}", value, problems, rbad)
                if isinstance(value, str) and not value.strip() and key != declared[0]:
                    rbad(f"field {key!r} is empty: leave it out")
            if not str(fields.get(declared[0], "")).strip():
                rbad(f"first field {declared[0]!r} is empty")

            loose = (scans[0] if scans else None, raw.get("no"))
            if loose in seen and loose[0] is not None and loose[1] is not None:
                rbad(f"duplicates a record of chunk {seen[loose]} (same first scan and number)")
            seen.setdefault(loose, n)

            record = {"id": new_record_id(taken), **{key: raw[key] for key in CHUNK_RECORD if key in raw}}
            taken.add(record["id"])
            if isinstance(raw["fields"], dict):
                record["fields"] = {k: fields[k] for k in declared if k in fields}
            records.append({key: record[key] for key in RECORD_ORDER if key in record})

    # The day the transcript is made. book.json may carry its own dates (a book
    # transcribed again keeps the day it was first made); otherwise it is today.
    today = time.strftime("%Y-%m-%d")
    book = {key: value for key, value in header.items()
            if key not in ("createdAt", "updatedAt", "status", "fields", "records", "part", "parts")}
    book.setdefault("spec", f"{MAJOR}.{MINOR}")
    book["createdAt"] = header.get("createdAt", today)
    book["updatedAt"] = header.get("updatedAt", today)
    named = header.get("part") if isinstance(header.get("part"), dict) else {}
    part_id, title = part_name(records, header["fields"])
    part = {"id": named.get("id", part_id), "title": named.get("title", title),
            "status": "draft",  # until a person has checked it in the review tool
            "fields": header["fields"], "records": records}
    book["parts"] = [_ordered(part, PART_ORDER)]
    book = _ordered(book, BOOK_ORDER)
    if not problems:  # the chunks are sound: is the whole a valid document of the format?
        problems += [f"book.json / t.json: {p}" for p in validate_book(book)]
    return book, problems


def _ordered(obj: dict, order: list[str]) -> dict:
    rank = {key: n for n, key in enumerate(order)}
    return dict(sorted(obj.items(), key=lambda kv: rank.get(kv[0], len(rank))))


def write(book: dict, out: Path, work: Path) -> None:
    """Write the book. An existing file is replaced only if it is this work folder's own
    earlier output, unchanged since."""
    out, stamp = Path(out), Path(work) / "merged.sha256"
    if out.name != "t.json":
        sys.exit(f"the transcript must be named t.json, inside the folder of scans (got {out.name})")
    if out.exists():
        ours = stamp.read_text().strip() if stamp.exists() else ""
        if hashlib.sha256(out.read_bytes()).hexdigest() != ours:
            sys.exit(f"{out} already exists and may hold reviewed corrections: not replaced. "
                     "Ask the user what to do with it.")
    data = (json.dumps(book, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    out.write_bytes(data)
    stamp.write_text(hashlib.sha256(data).hexdigest())


def append(book: dict, out: Path) -> dict:
    """Add the new records to the transcript that is already there. Returns the whole book."""
    out = Path(out)
    if out.name != "t.json":
        sys.exit(f"the transcript must be named t.json, inside the folder of scans (got {out.name})")
    if not out.exists():
        sys.exit(f"--append: there is no {out} to add to")
    old = json.loads(out.read_text(encoding="utf-8"))
    if old.get("id") != book.get("id"):
        sys.exit(f"--append: {out} is book {old.get('id')!r}, book.json says {book.get('id')!r}")
    if "parts" not in old:
        sys.exit(f"--append: {out} was written before spec 1.0; upgrade it with migrate.py first")
    new = book["parts"][0]
    if len(old["parts"]) == 1:
        if [f["key"] for f in old["parts"][0]["fields"]] != [f["key"] for f in new["fields"]]:
            sys.exit("--append: the fields in book.json differ from the transcript's; copy its header")
        arrivals = {old["parts"][0]["id"]: new}
    else:  # a book already split into births, marriages and deaths: split the new records the same way
        arrivals = {part["id"]: part for part in split_parts.split(book)["parts"]}
        for part in old["parts"]:
            if part["id"] in arrivals:
                declared = [f["key"] for f in part["fields"]]
                extra = [f for f in arrivals[part["id"]]["fields"] if f["key"] not in declared]
                part["fields"] += extra  # a column this instalment is the first to fill
    records = all_records(old)
    have = {(r["scans"][0], r.get("no")) for r in records if r["scans"]}
    twice = [r for r in new["records"] if (r["scans"][0], r.get("no")) in have]
    if twice:
        sys.exit(f"--append: {len(twice)} of these records are in {out} already "
                 f"(first: {twice[0].get('no', twice[0]['scans'][0])}); "
                 "to append again, put back the copy from .backup/ first")
    backup = out.parent / ".backup"
    backup.mkdir(exist_ok=True)
    (backup / f"t.{time.strftime('%Y%m%d-%H%M%S')}.json").write_bytes(out.read_bytes())
    taken = {r["id"] for r in records}
    for part_id, arrival in arrivals.items():
        target = next((part for part in old["parts"] if part["id"] == part_id), None)
        if target is None:  # the first records of this kind
            target = dict(arrival, records=[])
            old["parts"].append(target)
        for record in arrival["records"]:
            if record["id"] in taken:
                record["id"] = new_record_id(taken)
            taken.add(record["id"])
            target["records"].append(record)
        if arrival["records"]:
            target["status"] = "draft"  # it holds records no person has checked
            years = [r["year"] for r in target["records"] if "year" in r]
            if "yearFrom" in target and years:  # a part's own years follow its records
                target["yearFrom"], target["yearTo"] = min(years), max(years)
    old["updatedAt"] = time.strftime("%Y-%m-%d")
    old["yearFrom"] = min([old["yearFrom"]] + [r["year"] for r in new["records"]])
    old["yearTo"] = max([old["yearTo"]] + [r["year"] for r in new["records"]])
    out.write_text(json.dumps(old, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return old


def numbers(book: dict) -> str:
    """Record numbers in file order, for spotting gaps and repeats."""
    return ", ".join(record.get("no", "—") for record in all_records(book))


def scans_without_records(work: Path, book: dict) -> list[tuple[str, str]]:
    """(scan id, the agent's coverage note) for every scan that no record cites."""
    work = Path(work)
    cited = {scan for record in all_records(book) for scan in record["scans"]}
    result = []
    for chunk in json.loads((work / "chunks.json").read_text(encoding="utf-8")):
        coverage = json.loads((work / chunk["part"]).read_text(encoding="utf-8"))["coverage"]
        result += [(scan, coverage[scan]) for scan in chunk["scans"] if scan not in cited]
    return result


def count_issues(book: dict) -> int:
    total = 0
    for record in all_records(book):
        texts = [record.get("no", ""), record.get("date", ""), *record["fields"].values()]
        total += sum(len(MARKER.findall(t)) for t in texts)
    return total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="<scan folder>/t.json")
    parser.add_argument("--append", action="store_true",
                        help="add the records to the transcript that is already there")
    args = parser.parse_args()

    book, problems = collect(args.work)
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problems; nothing written.")
        return 1
    if args.append:
        whole = append(book, args.out)
        print(f"Added {len(all_records(book))} records with {count_issues(book)} doubt marks to {args.out}: "
              f"{len(all_records(whole))} records now. The earlier file is in .backup/.")
    else:
        write(book, args.out, args.work)
        print(f"Wrote {args.out}: {len(all_records(book))} records, {count_issues(book)} doubt marks.")
    print(f"Record numbers in order: {numbers(book)}")
    loose = scans_without_records(args.work, book)
    if loose:
        print(f"\n{len(loose)} scans are in no record; check each is really not a record:")
        for scan, note in loose:
            print(f"  {scan}: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
