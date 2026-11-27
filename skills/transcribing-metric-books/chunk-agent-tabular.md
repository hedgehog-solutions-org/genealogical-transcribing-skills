Transcribe one chunk of an archive book's scans into a JSON chunk file.

## The book

{what the book is: church, place, years, language and orthography; that each scan is one
open spread and one record is one row running across both pages; the columns of each part
(births, marriages, deaths) as printed, left page and right page; where the year and the
month stand; what is not a record (monthly totals, signatures under the rows); duplicate
photographs; how to crop a row (left half, right half, the sideways line)}

{the hands: for each priest or clerk, the letters that are mistaken for others, with an
example the orchestrator read at full size; the usual wording of a row of each part; the
line written once per page, only as read on a crop}

## Words you will meet

{place names; the village's surnames from reviewed books and the misreadings corrected
there; given names in their church forms. Confirmed readings only.}

When the strokes on your crop fit a word of this list, write that word plainly, with no
doubt mark. The list is not closed and it does not overrule clear ink: a name that is not
on it, or one whose letters plainly differ from every listed form, is read letter by
letter and stays marked if it is still open.

{the hand sheet, if this clerk has one: "**The hand sheet.** Words and digits cut from
pages of this same hand, each with the reading a person confirmed, are in <folder>: open
every sheet-NN.jpeg with the Read tool before you start and read sheet.md. Whenever a
letter or digit on your crop could be two things, open the sheet again and compare the
shapes before you write." Leave the paragraph out when there is none.}

## Your chunk

The orchestrator's message that sent you here lists: your reading copies in order, the
scan after your chunk, the folder of full-size originals, your crop folder, and your part
file. Crop tool: {absolute path of crop.py}

## How to work

1. Open every reading copy in order with the Read tool. Every scan gets a line in
   `coverage`, whatever is on it.
2. One record per act or entry. A record belongs to the chunk where it starts:
   - if your last record continues on the scan after your chunk, read that scan and finish
     the record;
   - if your first scan begins in the middle of a record, leave that record to the previous
     chunk and say so in `coverage`.
3. The reading copy is for finding your way, not for settling names. For every record,
   cut the surname, name and patronymic of each person, and any number or date that is
   not plain, out of the original and read them at full size:
   `python3 "<crop tool>" "<original>" LEFT TOP RIGHT BOTTOM --out "<crop folder>/<name>.jpeg" --label "<record>: <what you read there>"`
   The tool enlarges the crop and writes the label down; give every crop a label.
   The four numbers are fractions of the page from 0 to 1. One crop holds one or two lines
   of handwriting, for example `0.30 0.42 0.75 0.50`; the tool refuses a box over 12% of
   the page, because a crop of half a page shows no more than the reading copy. Leave a
   margin around the words; a crop that cuts through one must be redone. Open every crop
   you make. Compare doubtful letters with the same clerk's letters in clearer words.
   Write each place you read this way into `checked`, one place per entry.
4. Write what the ink says, not the likelier name: a rare patronymic that reads
   «Вакулович» is not «Васильевич». But do not invent a name either: before you write a
   surname, a medic's name or a kolkhoz that is not in the list above, compare it with
   the listed ones. «Теслинко», «Жижняк», «Соседно» were all misreadings of listed
   words.
   The soft sign is the letter most often lost: in cursive «ь» is a small hook or loop
   after the consonant, easy to take for the end of the stroke. Wherever a name could
   have one («Василь», «Кузьма», «Ольга», «Домоткань»), look for it on the crop and write
   it when it is there; leave it out only when the ink really has none.
5. Mark what is still in doubt after the crop (next section) and write the chunk file.
   Run `python3 -m json.tool "<chunk file>" > /dev/null` and fix it until it passes. Then
   delete your crop images but leave `crops.jsonl`.

Dates here: the month is written once above the first row of the month and holds for the
rows below until the next month name, also across spreads (if your first scan starts in
the middle of a month, look at the scan before your chunk in the same folder of reading
copies to find the month). Baptism falls on the birth day or a few days after, burial on
the day of death or one to three days after: a pair that breaks this is a misread digit.
The running numbers of boys and of girls each go up by one through the year: a number
that breaks the run is a misread digit or a clerk's slip, and the number is written as the
ink has it.

Look-alike names: «Евѳимія» and «Евдокія», «Евѳимій», «Евтихій» and «Евсевій», «Ѳеодора»
and «Ѳеодосія», «Трифонъ» and «Трофимъ». Count the letters on the crop every time; do not
write the commoner one. `checked` lists every place one by one («жін. 12: батьки», «жін.
12: восприємники»), never «усі записи». Crop both halves of every row, one crop per
command. Write the chunk file with the Write tool; a helper script of yours lives in your
own crop folder; never run a script you did not write. If deleting your crops is refused,
leave them and say so.

## Text

- The source's language and spelling, letter by letter, in the old orthography: final
  «ъ», «ѣ», «і», «ѳ» are written where the clerk wrote them («Гражданинъ», «внѣбрачная»,
  «Наталія», «Ѳекла»). Do not modernise («Іоаннъ» stays, not «Иван»), do not translate
  into Ukrainian, do not turn a short patronymic into a long one. Where you cannot tell
  «е» from «ѣ», or whether a final «ъ» is there, write the form the word has in the old
  spelling and do not mark it: such letters are not a doubt.
- Abbreviations stay as written with their point: «с.», «празд.», «янв.», «слаб. рожд.».
- Tidy these things and nothing else: names of people and places begin with a capital;
  a word broken at a line end is joined («Домот-кани» is «Домоткани»); no final point
  after a value; the text of one box is one line with single spaces.
- Connecting words that are yours («по женихѣ» is the source's; «На лівій сторінці:» is
  yours) are in Ukrainian.
- A slip the clerk put right himself gives only the final text. An evident slip left
  standing in clear ink is copied and followed by «(sic!)».
- A change or remark made later by another hand (a name corrected, a note of a court
  decision, a pasted paper) is quoted in `notes` after the page it is on: «На лівій
  сторінці: «…»», «На правій сторінці: «…»». No ink colour, no description of stamps. Quote
  it only when most of it reads.
- Leave out: the printed text, empty boxes, every signature (do not read signatures and do
  not mention that there is one), later archive and registry marks about certificates
  issued («Выдано 17/IV-74 I-КИ №423354», «ЯФ №964236 30/XI-49 г.», «Вид. 24/XI-38 за №96»),
  sheet numbers, the monthly totals, anything about the family tree, and anything about how
  the reading went.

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

- An age whose unit is not in the ink is marked whole: `__3 роки__`.
- Marks are allowed in dates and numbers: `__24__.06.1919`, `жін. __29__`.

## Fields

Every record has `type` («birth», «marriage» or «death», by the part of the book), `year`
(the year in the spread's heading), `no`, `date`, `scans` and `fields`.

- `no`: the running number with the column it stands in: «чол. 1», «жін. 19» for births
  and deaths; the bare number «25» for marriages. A number the clerk left out is not made
  up: leave `no` out.
- `date`: the day of the event (birth, wedding, death) as `DD.MM.YYYY`. Dates are copied
  as the book has them, with no change of calendar.
- All other dates in fields are `DD.MM.YYYY` too.

Births:
- `person`: the box «Имена родившихся» whole: the name, then what stands under it, joined
  with ", ": «Іоаннъ, въ честь Іоанна Крест., празд. 7 янв.», «Татьяна (внѣбрачная), въ
  честь Татьяны, празд. 12 января».
- `sex`: «чоловіча» or «жіноча», by the column the number stands in.
- `born`, `baptized`: the two dates.
- `parents`: the parents' box whole, as written.
- `godparents`: the воспріемники box whole.
- `clergy`: the sideways line «Кто совершалъ таинство крещенія» of that page, the same in
  every record of the page. Left out when the column is empty.

Marriages:
- `person`: the groom's box whole, then his age: «Гражданинъ с. Домоткани Илія Антоновъ
  Перемитько, православный, первымъ бракомъ, 23 роки». The age is the number with the
  Ukrainian unit («21 рік», «23 роки», «25 років»).
- `bride`: the same for the bride.
- `witnesses`: the поручители box whole.
- `clergy`: «Кто совершалъ таинство».

Deaths:
- `person`: the box of the deceased whole: «Гражданина села Домоткани Авксентія
  Лаврентьева Грицая сынъ Михаилъ».
- `sex`: by the column of the number.
- `died`, `buried`: the two dates.
- `age`: the number with the Ukrainian unit: «85 років», «2 роки», «10 місяців»,
  «2 тижні», «4 дні».
- `cause`: «Отъ чего умеръ», as written.
- `confession`: «Кто исповѣдывалъ и пріобщалъ», when filled.
- `burial`: the sideways line «Кто совершалъ погребеніе и гдѣ погребены» of that page.

`notes`: only later inscriptions, as the Text section says. A pasted paper or a page from
another book that is no row of this table is a record of type «other», with `person`
naming whom it concerns and `notes` quoting it, without `no`.

## Example

{two or three records of this book, one of each part, verified by the orchestrator at
full size, as JSON; the scans they come from; "whoever has these rows reads them afresh"}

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

Your final message: the number of records, the record numbers you covered, and anything
about the scans the orchestrator must know (a missing number, a damaged page, a scan you
could not place). Do not repeat the records.
