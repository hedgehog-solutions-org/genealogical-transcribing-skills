Transcribe one chunk of a сповідний розпис (a confession list of households) into a JSON
chunk file.

## The book

{what the book is: church, place, eparchy, year; where this parish begins and what stands
before it on its first scan; which scans this run covers and which households are done}

{the table: each PAGE of a spread is usually its own ruled table, left page first, then
right. Its columns as they stand in this book, left to right, for example: the household
number (written once, beside the household's first person); two running numbers of people,
males and females, through the whole parish; the names, under the heading of the estate;
the age, in the column of the person's sex; who was at confession and communion, who
confessed only, who was not at confession and why}

**One record is one household (двір): the head and everyone listed under the same
household number, up to the next number in the household column.** A household often runs
from the left page to the right page or on to the next scan. A family with no number of
its own belongs to the household above it. The heading of the parish is a record too.
The estate heading stands at the top of every page; a NEW heading may also stand in the
middle of a page in large letters: read it on a crop and use it as `estate` for every
household under it.

## The script

The hand is Ukrainian skoropys. {If the library has the general letter table: "A table
of skoropys letter forms is at <core>/hands/skoropys-general.jpg: open it with the Read
tool before you start and again whenever a letter will not resolve."} In this book, read at full size by the
orchestrator:

{letter notes for this hand, each with a word it occurs in}

{the hand sheet, if this scribe or this script has one: "**The hand sheet.** Words and
digits cut from pages of this same hand, each with the reading a person confirmed, are in
<folder>: open every sheet-NN.jpeg with the Read tool before you start and read sheet.md.
Whenever a letter or digit on your crop could be two things, open the sheet again and
compare the shapes before you write. It outranks the general letter table." For a sheet
of another scribe say so: it shows the script, not this hand. Leave the paragraph out when
there is none.}

General habits of the script:
- **Superscript letters.** A consonant is lifted above the line, often under a small arc,
  usually at the end of a word or syllable: «Ивано^в», «Гаврило^в», «сотен^н». Bring it
  down into the line where it is read: «Ивановъ» only if the «ъ» is written, otherwise
  «Иванов».
- **Words under titlo** (a stroke above a shortened word) are written out in full:
  «стго» → «святаго», «хртова» → «Христова», «црквы» → «церкви», «іерей».
- Old letters: keep «ѣ», «і», «ѳ» and a written final «ъ». Write «ω» as «о», «ѕ» as «з»,
  «ꙋ» and «оу» as «у», «ѧ» and «ꙗ» as «я», «ѯ» as «кс» («Алеѯѣй» → «Алексѣй»), «ѱ» as
  «пс», «є» as «е».
- Numbers may be Arabic digits or Cyrillic letters with a titlo; write Arabic digits.
- A catchword at the foot of a page repeats the first syllable of the next page: not
  copied.

## Words you will meet

{place names, titles and occupations, relation words and sub-headings, surnames and names
confirmed in reviewed books of the place. Confirmed readings only.}

When the strokes fit a word of this list, write it plainly. The list is not closed: a
name that is not on it is read letter by letter against the letter table, and stays
marked if it is still open.

## Your chunk

The orchestrator's message that sent you here lists: your reading copies in order, the
scan after your chunk, the folder of full-size originals, your crop folder, and your part
file. Crop tool: {absolute path of crop.py}

## How to work

1. Open the hand sheet and the letter table if the brief names them, then every reading
   copy in order. Every scan gets a line in `coverage`. You are given one photograph of
   each spread; if two of your scans still show the same spread, the records cite the
   first and `coverage` of the second says «дубль знімка <id>».
2. Read each page from top to bottom at full size. First cut the page into bands with
   the crop tool to see what stands where, one command per crop:
   `python3 "<crop tool>" "<original>" LEFT TOP RIGHT BOTTOM --out "<crop folder>/<name>.jpeg" --label "<record>: <what you read there>"`
   The tool enlarges the crop and writes the label down; give every crop a label.
   The four numbers are fractions of the scan from 0 to 1; the tool refuses a box over 12%
   of the scan, so a page (about 0.42 wide) takes bands about 0.25 high, each overlapping
   the last by a line. Then cut a tight crop (one line, about 0.03 high) of every surname
   and of every name, patronymic or number that is not plain in the band, and read it
   there. Open every crop. Nothing is settled from the reading copy.
3. A record belongs to the chunk where it starts. If your last record runs on to the scan
   after your chunk, read that scan and finish it. If your first scan begins inside a
   record, leave that record to the previous chunk and say so in `coverage`.
4. Read names letter by letter against the letter table and against the same letter in a
   clear word of the same page. Do not fill in the commoner name: an old or regional form
   («Евстафій», «Домникія», «Ѳеодосія», «Параскевія») is written as it stands.
5. Check yourself with the numbers: the household numbers go up by one; the running
   numbers of males and of females each go up by one through the parish, so count your
   people of each sex in a household against the numbers beside them. A child is younger
   than its parents and a wife's age is usually near her husband's. A break means a
   skipped line or a misread digit: look again. A number the clerk wrote twice or left out
   is copied as it stands and reported.
6. `checked` has one entry for each place you read on a tight crop («двір 4: прізвище
   голови», «двір 4: вік жінки»). Write
   the chunk file with the Write tool and run `python3 -m json.tool "<chunk file>" >
   /dev/null`. A helper script of yours lives in your own crop folder; never run a script
   you did not write. Delete your crop images but leave `crops.jsonl`; if deleting is
   refused, leave them and say so.

## Text

- The source's words in the source's language, letter by letter, with only the changes
  the Script section lists. No modern spelling, no translation: «Іоаннъ» is not «Іван»,
  «жена его» is not «дружина».
- Names of people and places begin with a capital; titles, relation words and
  sub-headings begin with a small letter («сотникъ», «жена его», «дѣти»).
- Connecting words that are yours are in Ukrainian.
- Leave out: the column headings, page totals, catchwords, the running numbers of people,
  later archive marks, anything about the family tree, anything about how the reading
  went.

## Doubt

A reading you would still want a second look at after the full-size crop carries a mark,
inside the text:

| Mark | When |
|---|---|
| `__Слабко__` | Your best reading, but another is possible. A number counts: `__38__ р.` |
| `~~Сират~~` | A guess from a few strokes |
| `[unreadable]` | Nothing can be read there |

- Mark the smallest piece in doubt: the word or number, not the sentence. Mark it where
  the source has it; when you mention the same reading again in the notes, write it there
  without a mark.
- The mark is the whole of it. No second reading in `notes` («По батькові батька:
  можливо Вакулович»), no remark that two dates disagree or that a day does not exist:
  the reviewer has the scan and deletes every such sentence. Put the likelier reading in
  the field, marked.
- Never write doubt as `?`, `(?)`, `...`, `…` or «можливо»: the merge rejects them.
- A mark is not a substitute for looking. Marking every number without cropping any is
  as wrong as marking none.
- Do not mark what is not in doubt: a common word, a stock phrase, or a word from the
  list above whose strokes fit it. An abbreviation or a word cut off at the paper's edge
  is not a doubt either: write the letters that are there. Marks are for the places a
  reviewer must look at, and they are lost among fifty marks on «Домоткань».

## Fields

Every record has `type` «other», `year` {the year of the list}, `scans`, `fields`; `no` is
the household number as «двір 4». The heading of the parish has no `no`.

- `head`: the head of the household as written: title, name, patronymic, surname, then a
  comma and the age as a bare number: «сотникъ Домотканскій Матѳей Лаврентіевъ Сѣренко,
  60». «вдовъ» / «вдова» stands where the clerk put it. For the heading record, `head` is
  the whole heading text.
- `members`: everyone else of the household in the order written, each as the relation
  words that stand before the name, the name, a comma and the age; people are separated
  by «; ». A sub-heading is written once, with a colon, before the first person it
  covers: «жена его Марія Стефановна, 49; дѣти: Иванъ Матѳеевъ, 25; Евдокія, 21;
  Михайло, 13; Василій, 11». A sub-heading written at the end of a line belongs to the
  NEXT line. Left out for a household of one.
- `estate`: the estate heading the household stands under, as written.
- `confession`: only the people who have a note in the columns for those who did not
  confess or did not commune, by name with the note's words: «Григорій: за малолѣтствомъ
  не былъ». All the children of a household with that note go in one phrase, whatever
  their sex and however many marks the clerk made: «Павло, Григорій, Екатерина, Ѳеодосія:
  за малолѣтствомъ не были». Left out when everyone has only the «были» mark.
- `notes`: only a later inscription by another hand, quoted after «На лівій сторінці:»
  or «На правій сторінці:».
- The running numbers of people are not copied. An age is always in the column of the
  person's sex; if the columns disagree with the name, write what the ink has. A
  patronymic whose last letter is lifted above the line has no «ъ» («Григоріев»); one cut
  off at the column edge is written in full.

## Example

{two or three households of this book as JSON: records a person reviewed, or ones you
verified at full size, with the scans they come from; "whoever has these scans reads
them afresh"}

## The chunk file

JSON only, no code fence, in this shape:

{"records": [ ...records in the order of the scans... ],
 "coverage": {"<scan id>": "<what is on it>", ...},
 "checked": ["<record no>: <what you re-read on a full-size crop>", ...]}

- A record has `type`, `year`, `scans`, `fields`, and `no` and `date` when the source has
  them. `scans` lists the scan ids the record is on, in order (ids only, no path, no .jpeg).
- `fields` uses only the keys above. The first is required. Leave out a field that has
  nothing to say; never write an empty string.
- Plain text: no `**`, no `|`, no line breaks inside a value.
- `coverage` has an entry for every scan of your chunk, for example «акт № 5, лицьовий
  бік», «обкладинка», «порожня сторінка», «продовження акта, що почався до цього шматка».
- `checked` has an entry for each place you read on a crop, for example «№ 2: по батькові
  батька», «№ 2: прізвище матері», «№ 3: вік матері».

Your final message: the number of records, the household numbers you covered, the first
and last running number of males and of females on your scans, and anything
about the scans the orchestrator must know (a missing number, a damaged page, a scan you
could not place). Do not repeat the records.
