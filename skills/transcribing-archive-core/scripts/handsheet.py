#!/usr/bin/env python3
"""Keep a hand sheet: words and digits cut from scans of one scribe, each with the reading
a person has confirmed. A chunk agent opens the sheet and compares its doubtful letters
with it; it is the same hand, so it settles more than a description of the letters does.

    python3 handsheet.py init  <hand dir> --title "…" [--script …] [--period …] [--place …] [--source …]
    python3 handsheet.py add   <hand dir> --scan <original scan> --box L T R B --text "Зануда"
                               [--group surnames] [--note "н, not п; the narrow у"]
    python3 handsheet.py build <hand dir>
    python3 handsheet.py list  <hand dir>
    python3 handsheet.py publish <hand dir> <library dir>/<id>

A hand dir holds:
  hand.json        what the hand is: title, script, period, place, source of the scans
  entries.json     [{"n", "text", "group", "note", "scan", "box", "file"}]
  crops/NNN.jpeg   the cut words
  sheet-NN.jpeg    built: the crops in a grid, each with its number and reading
  sheet.md         built: the same list as text, with the notes; the brief for agents

Groups are free words; these come first on the sheet: letters, digits, names, surnames,
words. Only confirmed readings go in: a word the reviewer left marked is not an example.
The box is in fractions of the scan, as in crop.py. Needs Pillow.
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from crop import cut  # noqa: E402

ORDER = ["letters", "digits", "names", "surnames", "words"]
FONTS = ["/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/Library/Fonts/Arial Unicode.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans.ttf",
         "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", "C:/Windows/Fonts/arial.ttf",
         "C:/Windows/Fonts/segoeui.ttf"]
COLUMNS, ROWS, CELL_W, CELL_H, TEXT_H = 3, 8, 520, 150, 34


def load(folder: Path) -> list[dict]:
    path = folder / "entries.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def save(folder: Path, entries: list[dict]) -> None:
    (folder / "entries.json").write_text(json.dumps(entries, ensure_ascii=False, indent=1) + "\n",
                                         encoding="utf-8")


def font(size: int):
    for path in FONTS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return None


def ordered(entries: list[dict]) -> list[dict]:
    rank = {group: i for i, group in enumerate(ORDER)}
    return sorted(entries, key=lambda e: (rank.get(e["group"], len(ORDER)), e["group"], e["n"]))


def init(args) -> None:
    args.hand.mkdir(parents=True, exist_ok=True)
    about = {key: getattr(args, key) for key in ("title", "script", "period", "place", "source")
             if getattr(args, key)}
    (args.hand / "hand.json").write_text(json.dumps(about, ensure_ascii=False, indent=1) + "\n",
                                         encoding="utf-8")
    print(f"{args.hand / 'hand.json'}")


def add(args) -> None:
    entries = load(args.hand)
    n = max((e["n"] for e in entries), default=0) + 1
    try:
        piece = cut(args.scan, tuple(args.box), min_side=0)
    except ValueError as error:
        sys.exit(str(error))
    (args.hand / "crops").mkdir(parents=True, exist_ok=True)
    name = f"crops/{n:03d}.jpeg"
    piece.save(args.hand / name, quality=92)
    entries.append({"n": n, "text": args.text, "group": args.group, "note": args.note,
                    "scan": args.scan.stem, "box": args.box, "file": name})
    save(args.hand, entries)
    print(f"{n}: {args.text}  ({piece.width}x{piece.height} px)")


def build(args) -> None:
    entries = ordered(load(args.hand))
    if not entries:
        sys.exit("no entries yet: add some first")
    about = json.loads((args.hand / "hand.json").read_text(encoding="utf-8")) \
        if (args.hand / "hand.json").exists() else {}
    for old in args.hand.glob("sheet-*.jpeg"):
        old.unlink()
    face = font(22)
    per_sheet = COLUMNS * ROWS
    sheets = []
    for start in range(0, len(entries), per_sheet):
        here = entries[start:start + per_sheet]
        page = Image.new("RGB", (COLUMNS * CELL_W, -(-len(here) // COLUMNS) * CELL_H), "white")
        draw = ImageDraw.Draw(page)
        for i, entry in enumerate(here):
            x, y = (i % COLUMNS) * CELL_W, (i // COLUMNS) * CELL_H
            with Image.open(args.hand / entry["file"]) as word:
                word = word.convert("RGB")
                scale = min((CELL_W - 16) / word.width, (CELL_H - TEXT_H - 8) / word.height)
                word = word.resize((max(1, round(word.width * scale)), max(1, round(word.height * scale))),
                                   Image.LANCZOS)
                page.paste(word, (x + 8, y + 4))
            caption = f"{entry['n']}  {entry['text']}" if face else str(entry["n"])
            draw.text((x + 8, y + CELL_H - TEXT_H), caption, fill=(170, 0, 0), font=face)
            draw.rectangle((x, y, x + CELL_W - 1, y + CELL_H - 1), outline=(200, 200, 200))
        target = args.hand / f"sheet-{start // per_sheet + 1:02d}.jpeg"
        page.save(target, quality=88)
        sheets.append(target.name)

    lines = [f"# {about.get('title', args.hand.name)}", ""]
    lines += [f"- {key}: {about[key]}" for key in ("script", "period", "place", "source") if key in about]
    lines += ["", "Words and digits cut from this hand, each with a reading a person confirmed. The",
              "numbers are the red numbers on the sheet images: " + ", ".join(sheets) + ".",
              "Compare a doubtful letter with the same letter here before you write it.", ""]
    group = None
    for entry in entries:
        if entry["group"] != group:
            group = entry["group"]
            lines += ["", f"## {group}", ""]
        note = f": {entry['note']}" if entry.get("note") else ""
        lines.append(f"- {entry['n']}. «{entry['text']}»{note}")
    (args.hand / "sheet.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if not face:
        print("No font with Cyrillic found: the images carry numbers only; the readings are in sheet.md")
    print(f"{len(entries)} entries: {', '.join(sheets)}, sheet.md in {args.hand}")


def show(args) -> None:
    for entry in ordered(load(args.hand)):
        print(f"{entry['n']:>3} {entry['group']:<9} {entry['text']}  [{entry['scan']} {entry['box']}]")


def publish(args) -> None:
    """Copy a built sheet into a library folder, with what is needed to rebuild it."""
    import shutil
    if not list(args.hand.glob("sheet-*.jpeg")):
        sys.exit("build the sheet first")
    if args.target.exists():
        shutil.rmtree(args.target)
    (args.target / "crops").mkdir(parents=True)
    for path in [*args.hand.glob("sheet-*.jpeg"), args.hand / "sheet.md", args.hand / "hand.json",
                 args.hand / "entries.json"]:
        if path.exists():
            shutil.copy(path, args.target / path.name)
    for path in (args.hand / "crops").glob("*.jpeg"):
        shutil.copy(path, args.target / "crops" / path.name)
    print(f"{args.target}: {len(load(args.target))} entries")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("init")
    one.add_argument("hand", type=Path)
    one.add_argument("--title", required=True)
    for key in ("script", "period", "place", "source"):
        one.add_argument(f"--{key}")
    one.set_defaults(run=init)
    two = commands.add_parser("add")
    two.add_argument("hand", type=Path)
    two.add_argument("--scan", required=True, type=Path)
    two.add_argument("--box", required=True, type=float, nargs=4, metavar=("L", "T", "R", "B"))
    two.add_argument("--text", required=True)
    two.add_argument("--group", default="words")
    two.add_argument("--note", default="")
    two.set_defaults(run=add)
    for name, run in (("build", build), ("list", show)):
        sub = commands.add_parser(name)
        sub.add_argument("hand", type=Path)
        sub.set_defaults(run=run)
    last = commands.add_parser("publish")
    last.add_argument("hand", type=Path)
    last.add_argument("target", type=Path)
    last.set_defaults(run=publish)
    args = parser.parse_args()
    args.run(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
