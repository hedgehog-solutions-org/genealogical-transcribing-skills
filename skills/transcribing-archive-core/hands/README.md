# Hand sheets

Each folder is one scribe: `sheet-NN.jpeg` (words and digits cut from his pages, numbered),
`sheet.md` (the confirmed reading of each number, with notes), `hand.json` (what the hand
is), and `entries.json` + `crops/` to rebuild or extend the sheet with `handsheet.py`.

| Folder | Script | Period | Region, place | Document |
|---|---|---|---|---|
| `1758-pereiaslav-domotkan` | Ukrainian skoropys, one clerk | 1758 | Переяславська єпархія, слобода Домоткань | сповідний розпис, ЦДІАК 990-1-291 |

`skoropys-general.jpg` is a general table of skoropys letter forms. It is not any one
hand: use it when no sheet of the scribe exists, and prefer a sheet of the same period
and region to it.

A sheet of the same scribe settles letters. A sheet of another scribe of the same script
shows what to expect, no more: say which it is when you name a sheet in a brief.

To add a sheet: build it beside the book (`<book>/hand/`), then
`python3 ../scripts/handsheet.py publish "<book>/hand" "<this folder>/<period>-<region>-<place>"`
and add a line to the table.
