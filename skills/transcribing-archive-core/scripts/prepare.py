#!/usr/bin/env python3
"""Prepare a folder of scans for transcription: reading copies and chunks.

    python3 prepare.py "<scan folder>" --work <work dir> [--chunk 16] [--first ID] [--last ID]
                       [--overview] [--groups <file>]

A scan is any .jpeg, .jpg or .png in the folder; its id is the file name without the
extension. Writes into the work dir (use "<scan folder>/.work"; delete it when the book
is merged):
  small/<scan id>.jpeg   reading copies, longest side 2200 px
  context/<scan id>.jpeg the folder's first four and last two scans, when --first/--last
                         leave them out: for the orchestrator's look at the book
  overview/NN.jpeg       with --overview: contact sheets, nine scans each with their ids,
                         and a printed hint of which neighbours look like one photograph
                         taken twice
  chunks.json            [{"n", "scans": [ids], "next": id or null, "part": "parts/NNN.json",
                           "duplicates": {id: id of the photograph it repeats}}]
  parts/                 empty; each chunk agent writes its chunk file here

--chunk counts scans, or groups when --groups is given. A groups file has one line per
spread: the ids of all photographs of it, separated by spaces, the one to read first.
The other ids of a line go to "duplicates": nobody reads them and no record cites them.
Run again with the same arguments to resume. Needs Pillow.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw

IMAGES = {".jpeg", ".jpg", ".png"}


def natural(path: Path):
    return [int(piece) if piece.isdigit() else piece.lower() for piece in re.split(r"(\d+)", path.stem)]


def reading_copy(source: Path, target: Path, size: int) -> None:
    with Image.open(source) as page:
        page = page.convert("RGB")
        page.thumbnail((size, size), Image.LANCZOS)
        page.save(target, quality=85)


def likeness(first: Path, second: Path) -> float:
    """Rough likeness of two reading copies, 1.0 for the same picture. A hint only: two
    photographs of one spread taken at a different angle can score lower than two
    different spreads of the same ruled table."""
    def vector(path):
        with Image.open(path) as page:
            pixels = list(page.convert("L").resize((160, 120)).tobytes())
        mean = sum(pixels) / len(pixels)
        return [p - mean for p in pixels]
    a, b = vector(first), vector(second)
    norm = (sum(x * x for x in a) * sum(y * y for y in b)) ** 0.5
    return sum(x * y for x, y in zip(a, b)) / norm if norm else 0.0


def overview(copies: list[Path], folder: Path) -> list[Path]:
    """Contact sheets of the reading copies, nine to a sheet, each with its id."""
    folder.mkdir(exist_ok=True)
    sheets = []
    for start in range(0, len(copies), 9):
        sheet = Image.new("RGB", (3 * 640, 3 * 500), "white")
        draw = ImageDraw.Draw(sheet)
        for i, path in enumerate(copies[start:start + 9]):
            with Image.open(path) as page:
                page.thumbnail((640, 470))
                sheet.paste(page, ((i % 3) * 640, (i // 3) * 500 + 26))
            draw.text(((i % 3) * 640 + 6, (i // 3) * 500 + 6), path.stem, fill="red")
        target = folder / f"{start // 9 + 1:02d}.jpeg"
        sheet.save(target, quality=80)
        sheets.append(target)
    return sheets


def read_groups(path: Path, ids: list[str]) -> list[list[str]]:
    groups = [line.split() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    listed = [scan for group in groups for scan in group]
    if sorted(listed) != sorted(ids):
        missing, extra = sorted(set(ids) - set(listed)), sorted(set(listed) - set(ids))
        sys.exit(f"{path}: every scan of the range must stand on exactly one line"
                 + (f"; missing: {', '.join(missing)}" if missing else "")
                 + (f"; not in the range or repeated: {', '.join(extra)}" if extra or len(listed) != len(set(listed)) else ""))
    return groups


def make_chunks(groups: list[list[str]], size: int) -> list[dict]:
    chunks = []
    for start in range(0, len(groups), size):
        own = groups[start:start + size]
        after = groups[start + size][0] if start + size < len(groups) else None
        n = len(chunks) + 1
        chunk = {"n": n, "scans": [group[0] for group in own], "next": after, "part": f"parts/{n:03d}.json"}
        duplicates = {scan: group[0] for group in own for scan in group[1:]}
        if duplicates:
            chunk["duplicates"] = duplicates
        chunks.append(chunk)
    return chunks


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--chunk", type=int, default=16, help="scans (or groups) per agent (default 16)")
    parser.add_argument("--first", help="first scan id to include")
    parser.add_argument("--last", help="last scan id to include")
    parser.add_argument("--size", type=int, default=2200, help="longest side of reading copies")
    parser.add_argument("--overview", action="store_true", help="contact sheets and duplicate hints")
    parser.add_argument("--groups", type=Path, help="file with one spread per line: its photographs' ids")
    args = parser.parse_args()

    everything = sorted((p for p in args.folder.iterdir()
                         if p.is_file() and p.suffix.lower() in IMAGES and not p.name.startswith(".")),
                        key=natural)
    skipped = sorted(p.name for p in args.folder.iterdir()
                     if p.is_file() and p not in everything and not p.name.startswith(".")
                     and p.name != "t.json")
    order = {p.stem: i for i, p in enumerate(everything)}
    for edge in (args.first, args.last):
        if edge and edge not in order:
            sys.exit(f"no scan {edge} in {args.folder}")
    low = order[args.first] if args.first else 0
    high = order[args.last] if args.last else len(everything) - 1
    scans = everything[low:high + 1]
    if not scans:
        sys.exit(f"no scans (.jpeg, .jpg, .png) in {args.folder}")

    small = args.work / "small"
    small.mkdir(parents=True, exist_ok=True)
    (args.work / "parts").mkdir(exist_ok=True)
    context = [p for p in everything[:4] + everything[-2:] if p not in scans]
    if context:
        (args.work / "context").mkdir(exist_ok=True)
    targets = {p: small / f"{p.stem}.jpeg" for p in scans}
    targets.update({p: args.work / "context" / f"{p.stem}.jpeg" for p in context})
    need = [p for p in targets if not targets[p].exists()]
    free = shutil.disk_usage(args.work).free
    if free < len(need) * 1_500_000:
        sys.exit(f"not enough free disk for {len(need)} reading copies ({free // 1_000_000} MB free)")
    for p in need:
        reading_copy(p, targets[p], args.size)

    ids = [p.stem for p in scans]
    if args.overview:
        sheets = overview([targets[p] for p in scans], args.work / "overview")
        print(f"Contact sheets: {sheets[0].parent} ({len(sheets)})")
        alike = [f"{b.stem}~{a.stem} {likeness(targets[a], targets[b]):.2f}" for a, b in zip(scans, scans[1:])]
        print("Likeness to the scan before (near 1.00 may be the same spread photographed twice; "
              "look at the sheets before you decide):\n  " + "  ".join(alike))

    chunks_path = args.work / "chunks.json"
    groups = read_groups(args.groups, ids) if args.groups else [[scan] for scan in ids]
    if chunks_path.exists():
        chunks = json.loads(chunks_path.read_text(encoding="utf-8"))
        had = sorted(s for c in chunks for s in [*c["scans"], *c.get("duplicates", {})])
        fresh = make_chunks(groups, args.chunk)
        if had != sorted(ids):
            sys.exit(f"{chunks_path} was made for a different set of scans; use a new work dir")
        if args.groups and [c["scans"] for c in fresh] != [c["scans"] for c in chunks]:
            if any((args.work / c["part"]).exists() for c in chunks):
                sys.exit(f"{chunks_path} has other chunks and some parts are written; use a new work dir")
            chunks = fresh
            chunks_path.write_text(json.dumps(chunks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        chunks = make_chunks(groups, args.chunk)
        chunks_path.write_text(json.dumps(chunks, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"{len(ids)} scans, {len(chunks)} chunks, reading copies in {small}")
    if context:
        print(f"Start and end of the folder, outside the range: {args.work / 'context'}")
    if skipped:
        print(f"Not scans, ignored: {', '.join(skipped)}")
    for c in chunks:
        done = "done" if (args.work / c["part"]).exists() else "to do"
        twice = f", {len(c['duplicates'])} duplicate photographs" if c.get("duplicates") else ""
        print(f"  chunk {c['n']:>3}: {c['scans'][0]} … {c['scans'][-1]} ({len(c['scans'])}{twice})  {done}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
