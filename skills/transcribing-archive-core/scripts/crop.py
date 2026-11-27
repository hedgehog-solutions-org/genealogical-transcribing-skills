#!/usr/bin/env python3
"""Cut a piece out of a full-size scan and enlarge it, to read a hard place.

    python3 crop.py "<original scan>" LEFT TOP RIGHT BOTTOM --out <crop>.jpeg [--label "двір 4: прізвище голови"] [--turn 90]

The four numbers are fractions of the page (0 to 1), so they do not depend on the size
the scan was shown at: the top-right quarter is  0.5 0 1 0.5 . Take a generous box: a
crop that cuts through the word has to be redone. A box larger than MAX_AREA of the page
is refused: at that size the crop shows no more than the reading copy does.

The crop is enlarged so that its longer side is at least MIN_SIDE pixels. Every crop is
also written down in `crops.jsonl` beside the crop (scan, box, label): that list outlives
the crop files and is what a hand sheet is later built from. Needs Pillow.
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image

MAX_AREA = 0.12  # of the page; one or two lines of handwriting across a column
MIN_SIDE = 1500  # pixels; smaller crops are enlarged to this


def box_pixels(width: int, height: int, left: float, top: float, right: float, bottom: float):
    """Return (left, top, right, bottom) in pixels."""
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError("need 0 <= LEFT < RIGHT <= 1 and 0 <= TOP < BOTTOM <= 1")
    if (right - left) * (bottom - top) > MAX_AREA:
        raise ValueError(f"box covers {(right - left) * (bottom - top):.0%} of the page; "
                         f"crop one or two lines of handwriting (at most {MAX_AREA:.0%})")
    return round(left * width), round(top * height), round(right * width), round(bottom * height)


def cut(scan: Path, box: tuple[float, float, float, float], min_side: int = MIN_SIDE) -> Image.Image:
    """The box of the scan as an image, enlarged to at least min_side on its longer side."""
    with Image.open(scan) as page:
        piece = page.convert("RGB").crop(box_pixels(*page.size, *box))
    longer = max(piece.size)
    if longer < min_side:
        scale = min_side / longer
        piece = piece.resize((round(piece.width * scale), round(piece.height * scale)), Image.LANCZOS)
    return piece


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("scan", type=Path)
    for name in ("left", "top", "right", "bottom"):
        parser.add_argument(name, type=float)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--label", default="", help="what this crop is: record and place read")
    parser.add_argument("--turn", type=int, default=0, choices=(0, 90, 180, 270),
                        help="turn the crop clockwise by this many degrees (text written up the margin)")
    args = parser.parse_args()

    box = (args.left, args.top, args.right, args.bottom)
    try:
        piece = cut(args.scan, box)
    except ValueError as error:
        sys.exit(str(error))
    if args.turn:
        piece = piece.rotate(-args.turn, expand=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    piece.save(args.out, quality=90)
    with (args.out.parent / "crops.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps({"scan": args.scan.stem, "box": box, "label": args.label},
                             ensure_ascii=False) + "\n")
    print(f"{args.out}  ({piece.width}x{piece.height} px)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
