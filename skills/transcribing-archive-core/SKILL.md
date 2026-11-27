---
name: transcribing-archive-core
description: Use when another transcribing-* skill sends you here, or when asked how the archive-book transcription tools work - preparing a folder of scans, chunking by spread, briefing reading agents, merging chunk files into t.json, appending to a reviewed transcript, building or using a hand sheet (a library of a scribe's letter forms), or keeping a place's glossary.
---

# Transcribing archive books: the shared core

Scans of an archive book become `t.json`, a transcript a person then checks against the
scans in the review tool. The document-type skills say what a record is and how to check
it:

| The book | Skill |
|---|---|
| Civil registers (акти ЗАГС: births, marriages, deaths on forms) | `transcribing-scan-books` |
| Метрична книга (church births, marriages, deaths) | `transcribing-metric-books` |
| Сповідний розпис (confession list of households) | `transcribing-confession-lists` |

This skill holds what they share: the roles, the scripts, the transcript format, the doubt
marks, the hand sheets and the place glossaries. `C` is this skill's folder (the one this file is in), `F` the
folder of scans, `W = F/.work` the work folder (every temporary file goes there; it is
deleted at the end). Give agents absolute paths only.

## Roles

These skills were written and measured in Claude Code, and they name its tools and
models (`general-purpose` agents, `sonnet`, `opus`, the Read and Write tools). **In any
other agent, read `C/harnesses.md` first**: it says what each of those is called there.

You are the orchestrator. Reading agents (`general-purpose`, at most five at a time; the
model is chosen below) read the scans, one chunk each, and write chunk files. You settle the book's
shape, write the brief, check each chunk on your own full-size crops, send it back with
the letters you saw, and merge. A person reviews every reading afterwards, so the goal is
a complete, valid file in which **every doubtful reading is marked and no name was filled
in from expectation**.

**Which model reads.** `sonnet` for printed forms filled in a 20th-century hand. `opus`
for скоропис and other hard hands: in a blind test on a reviewed spread of 1758 (190
words of names and ages), two Sonnet readers had 34 and 37 words different from the
reviewed text, about ten of them plainly wrong names; two Opus readers had 21 and 23,
about three wrong names, at the same number of tokens. What stays wrong for every reader
is fine spelling (і / и, ѳ / ф, ѣ / е) and the surnames the reviewer could not settle
either. Ask the user before a long run with the dearer model.

Cost, so the user can decide: one agent reads a spread of about thirty people in 110-150
thousand tokens, and as much again if it is sent back. Say the number of spreads and this
figure before a long run.

## Scripts (`C/scripts`, Python 3 with Pillow)

| Script | Does |
|---|---|
| `prepare.py "F" --work W [--first ID --last ID] [--chunk N] [--overview] [--groups FILE]` | Reading copies (2200 px) and `chunks.json`. A scan is any .jpeg/.jpg/.png; its id is the file name without extension. `--overview` writes contact sheets to `W/overview` and prints which neighbours look alike. `--groups` takes a file with one spread per line (all photographs of it, the one to read first): the others become `duplicates`, which nobody reads or cites. |
| `crop.py SCAN L T R B --out FILE --label "…"` | A box of the original (fractions of the page), enlarged to at least 1500 px. Refuses boxes over 12% of the page. Logs scan, box and label in `crops.jsonl` beside the crop. |
| `merge.py --work W --out F/t.json [--append]` | Checks the chunk files and writes the book: one part holding every record, each record with a new id. Prints problems and writes nothing if any chunk file is wrong. `--append` adds the records to a transcript that exists (a reviewed first instalment of the same book), after copying it to `F/.backup/`: each goes to the end of the part it belongs to, old records keep their ids, and a part that receives records goes back to `draft`. |
| `names.py "F" [--all]` | Lists the names in records ticked as done, for a glossary. |
| `handsheet.py init / add / build / list / publish` | Keeps a hand sheet (below). |
| `split_parts.py "F"` | Turns the one part of a merged метрична книга into three parts of the same `t.json`: births, marriages, deaths. Records keep their ids. |
| `score.py "<reviewed t.json>" <chunk files> [-v]` | Counts the words of a blind reading that differ from the reviewed text, and how many of those were unmarked. For testing a change to a brief, a template or the reader model on a reviewed spread. |
| `check_books.py "F"` | Checks `t.json` against the format and that every scan a record names is an image in the folder. |
| `validate.py <file or folder>` | The format's reference validator, without the look at the scans. |
| `migrate.py --author … --email … --license … <file>` | Upgrades a transcript written before version 1 of the format. |

The transcript format is the Genealogical Document Spec; `C/format.md` is a copy of it.
The checker is `python3 C/scripts/check_books.py "F"`. The review tool is the Reviewer app
(https://github.com/hedgehog-solutions-org/reviewer/releases): the person opens `F` in it.

## The header: author and licence

`W/book.json` is the book header: every key of the format's book except `createdAt`,
`updatedAt` and `parts`, which `merge.py` writes, plus one key of its own, `fields`: the
field list of the book's records, as the format describes it for a part. `merge.py` puts
every record into one part, with that field list and the status `draft`, and gives each
record its id; nobody writes ids by hand. The part is named after what it holds (`births`
/ «Народження», `marriages`, `deaths`, otherwise `records` / «Записи»); to name it
yourself, add `"part": {"id": "households", "title": "Двори"}`. `archive` is an object
(`{"name": "ДАДнО", "fonds": "Р-6508", "inventory": "14", "file": "164"}`) and is left
out for a document that belongs to no archive. The format requires `authors` (name and
e-mail) and `license`. Ask the user for them once, before the first book, and use the
same for the next ones: never invent a name, an address or a licence. `spec` is written
by `merge.py`. Add `scanSource` when the scans come from a film or a site (for
FamilySearch: `{"name": "FamilySearch", "idPattern": "\\d{9}_\\d{5}"}`), and
`generator` with this plugin's name and the reading model.

## Steps every book goes through

1. **Is there a transcript already?** If `F/t.json` exists, it may hold a person's
   corrections. Ask what is wanted: usually the next part of the same book, which is
   merged with `--append` (the header in `W/book.json` is then copied from `t.json`
   without `parts` and `updatedAt`, with the `fields` of its one part; for a метрична
   книга already split into births, marriages and deaths, with the field list the first
   instalment was read with, headline `person`). A transcript without `parts` was
   written before version 1 of the format: upgrade it with `migrate.py` first. Never
   replace it.
2. **Prepare with `--overview` and look at the contact sheets.** Archive films often hold
   every spread twice, sometimes three times, and not always in pairs. Write the groups
   file from what you see (page numbers in the corners settle it; the likeness figures are
   only a hint) and prepare again with `--groups`. One spread per chunk for handwriting
   read name by name; more for printed forms.
3. **Look at the book and read your own example at full size**: the title page, one
   spread of each part, the last scans. Find where the book or the parish ends: a summary
   table or a closing statement gives totals to check the count against.
4. **Write the brief to a file, `F/brief.md`,** from the document-type skill's template,
   and keep it beside the book: the next part of the same book starts from it. Rules:
   - Only names you read yourself at full size or a person confirmed. A guess written in
     a brief is copied by every agent.
   - A hand note says which shapes are confused, not which way to resolve them.
   - Name the hand sheet if the hand has one (below).
5. **Dispatch.** A short prompt per agent: read the brief whole, then the chunk's paths
   (reading copies, the scan after the chunk, the folder of originals, its crop folder
   `W/crops/<n>`, its chunk file). Add: write the chunk file with the Write tool; a helper
   script lives in the agent's own crop folder; never run a script it did not write; every
   crop gets a label.
   Keep each agent's id: corrections go back to the same agent.
6. **Check each chunk when it reports.** Cut two bands of its scan yourself and compare
   with the chunk file. If an unmarked reading differs, send the chunk back with the
   letters you saw, not the answer, and ask for the reading to stay marked where the
   strokes do not settle it. With Sonnet readers 17 of 20 spreads of one book needed this
   pass, and it is this pass, not the first reading, that removed most wrong names. Do
   not empty a crop folder while its agent is working.
7. **Merge**, then the checks of the document-type skill, then
   `check_books.py "F"` must end in `OK`.
8. **Finish.** Copy `W/crops/*/crops.jsonl` into `F/hand/crops.jsonl` (the boxes of every
   word read, for the hand sheet), delete `W`, and tell the user: the file, records and
   doubt marks, which chunks were re-read, which readings you changed towards letters you
   named, gaps and repeats in the numbering, and that the next step is to open `F` in
   the Reviewer app.
9. **After the person's review.** The file as it was before is in `F/.backup/`. Compare,
   then: add the confirmed names and the corrected misreadings to the place's glossary;
   add corrected words to the hand sheet; add a rule to the document-type skill only for
   a correction made many times in more than one book.

## What you may change yourself

A key in the wrong place; your own connecting words; adding a doubt mark; a typing slip
that changes no reading (a Latin letter, «є» in old-orthography text). A reading goes
back to the agent that has the scans. One exception: a single block of running text (a
heading, a closing statement) you have read yourself at full size.

## Doubt marks

| Mark | When |
|---|---|
| `__Слабко__` | The best reading, but another is possible. A number counts: `__38__` |
| `~~Сират~~` | A guess from a few strokes |
| `[unreadable]` | Nothing can be read there |

The mark is the whole of it: no second reading in notes, no `?`, `(?)`, `…` or «можливо»
(`merge.py` rejects them). Mark the smallest piece. Do not mark a word of the glossary or
the hand sheet whose strokes fit it: fifty marks on common words hide the five that
matter.

## Hand sheets: a library of letter forms

A hand sheet is a set of words and digits cut from scans of one scribe, each with the
reading a person confirmed, laid out as images with numbers (`sheet-NN.jpeg`) and a list
(`sheet.md`). It is the record of how one scribe writes each letter and digit, in his own
ink: for you when you check a chunk, for the person who reviews, for the next book by the
same scribe, and for other people reading the same script.

What it does not do, as measured: in the blind test above, readers given the sheet did no
better on a first pass than readers without it (Sonnet 37 against 34 words, Opus 21
against 23). Name it in the brief, but do not expect it to replace the stronger reader
or your own check.

- **Where.** A book's own sheet is `F/hand/`. Sheets worth sharing are published to
  `C/hands/<id>/`; `C/hands/README.md` lists them by script, period and region.
- **Using one.** Before writing a brief, look in `F/hand/` and in `C/hands/` for the same
  scribe, or failing that the same script, period and region. Name its folder in the
  brief: agents open the sheet images first and again at every doubtful letter. A sheet
  of another scribe is a guide to the script only; say so in the brief.
- **Building one.** After a review: for each word the reviewer confirmed or corrected
  that shows a letter form worth knowing (every look-alike pair, each digit, the common
  names, a few surnames), find its box in `F/hand/crops.jsonl` or cut it yourself, and
  `handsheet.py add "F/hand" --scan <original> --box L T R B --text "Зануда" --group surnames --note "н, not п"`.
  Then `handsheet.py build "F/hand"` and open the sheet to see that every crop holds its
  word. Groups: `letters`, `digits`, `names`, `surnames`, `words`.
- **Only confirmed readings.** A word the reviewer left marked is not an example.
- **Publishing.** `handsheet.py publish "F/hand" "C/hands/<id>"`. The id says period,
  region, place: `1758-pereiaslav-domotkan`. Before sharing a sheet outside the project,
  the user decides whether the archive's or the film owner's terms allow passing on
  pieces of its images.

## Place glossaries

Knowledge about a place lives beside its books, not in the skills: `glossary.md` (civil
registers) and `glossary-church.md` (church books) in the place's folder, for example
`sources/books/<place>/`. They hold place names, institutions, clergy, surnames, name
spellings, stock phrases, notes on each clerk's hand and the list of corrected
misreadings, all confirmed in reviewed books. A new place starts its glossary from the
first reviewed book. The brief takes the glossary's surnames and misreadings; a name that
is not on the list is read letter by letter, and a listed one does not overrule clear ink.

## Common mistakes

| Mistake | Instead |
|---|---|
| Reading the chunks yourself to save a dispatch | Agents read; you check on crops and merge |
| Correcting an agent's reading by hand | Send it back with the letters you saw |
| Accepting a chunk because it merges and its marks look thoughtful | Crop two bands; the errors are in the unmarked names |
| Treating two photographs of one spread as two spreads | `--overview`, a groups file, `duplicates` |
| Building a scratch folder to merge the next part of a reviewed book | `merge.py --append` |
| A guessed name or «X, not confirmed» in the brief | Read it yourself or leave it out |
| Expecting a brief, a hand sheet or more crops to make a weak reader read a hard hand | A stronger reader model; then your check on crops |
| Changing a brief or template because it «should» help | `score.py` on a reviewed spread, with and without the change |
| Putting a village's surnames or kolkhozes into a skill | The place's glossary |
| Leaving `W` behind | Delete it after saving `crops.jsonl` |
