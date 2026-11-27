Transcribe one chunk of an archive book's scans into a JSON chunk file.

## The book

{what the book is: place, kind of record, years, language and hand, and how a record is
laid out on the scans, for example "each act is a printed form filled in by hand, front on
one scan and back on the next"}

## Words you will meet

{the place's glossary.md, whole: place names, kolkhozes, medics, surnames, given names,
patronymics, stock phrases and notes on the clerks' hands, confirmed in reviewed books}

When the strokes on your crop fit a word of this list, write that word plainly, with no
doubt mark: «Сосидко», «Домоткань», «украинка», «Ч-Хлибороб», a listed surname. The
list is not closed and it does not overrule clear ink: a name that is not on it, or one
whose letters plainly differ from every listed form, is read letter by letter.

{the hand sheet, if this clerk has one: "**The hand sheet.** Words and digits cut from
pages of this same hand, each with the reading a person confirmed, are in <folder>: open
every sheet-NN.jpeg with the Read tool before you start and read sheet.md. Whenever a
letter or digit on your crop could be two things, open the sheet again and compare the
shapes before you write." Leave the paragraph out when there is none.}

## Your chunk

Reading copies (2200 px), in order:
{one absolute path per line}

Scan after your chunk, for a record that runs past your last scan: {absolute path, or "none: your chunk is the last"}
Full-size originals (about 5000 px), same file names: {absolute path of the scan folder}
Folder for your crops: {absolute path, W/crops/<chunk number>}
Crop tool: {absolute path of S/scripts/crop.py}
Write your chunk file to: {absolute path, W/parts/NNN.json}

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
   Digits: clerks of the 1930s-40s often write 7 with a crossbar and a flat foot, so it
   looks like 2 or Z; compare
   every 2, 7 and 9 with the 7 of the year on the same sheet, and set an age against the
   cause of death and against a birth year written beside it.
   Dates must agree with each other: a death is registered on the day or within a few
   days after it, and the medical certificate is dated between the two. If your reading
   puts the death after the registration or a month before it, read the months again
   («июня» and «июля», «марта» and «мая» look alike).
   «ё» is written only where two dots stand over the letter; otherwise the clerk's own
   letters («льогких», «легких»).
   The soft sign is the letter most often lost: in cursive «ь» is a small hook or loop
   after the consonant, easy to take for the end of the stroke. Wherever a name could
   have one («Василь», «Кузьма», «Ольга», «Домоткань»), look for it on the crop and write
   it when it is there; leave it out only when the ink really has none.
5. Mark what is still in doubt after the crop (next section) and write the chunk file.
   Run `python3 -m json.tool "<chunk file>" > /dev/null` and fix it until it passes. Then
   delete your crop images but leave `crops.jsonl`.

## Text

- The source's language and spelling: «Владимер» stays «Владимер», «серця» stays
  «серця», Russian stays Russian. A clerk who mixes Ukrainian and Russian is copied
  letter by letter: «Іван», «Івашина», «Олексійовна», «эмфізема», «мозгових» where he
  dotted the «і»; «Иван» only where he wrote «и». Do not even a word out to either
  language.
  Abbreviations stay as written («к-з», «кол-ца», «м/п»).
- Tidy these things and nothing else:
  - Capitals: names of people, places and kolkhozes begin with a capital («Сергеевич»,
    «Червоный Хлибороб»); nationality, occupation and month names begin with a small
    letter («украинец», «колхозник», «6 марта»), also «м/пунктом», «колхоз».
  - A kolkhoz gets its one normal name from the table in the list above, with «колхоз»
    spelled out: «к-з Ч-Хлиб.» and «Кз Чер. хлебороб» are both «колхоз Червоный
    Хлибороб». What follows the name stays as written («… Домотканского с/с»).
  - No final point after a single word or a short phrase the clerk closed with one:
    a name, a nationality, an occupation, a cause of death.
  - A space before «г.» after a year: «от 23/I-46 г.».
  - A certificate or passport series is capitals without points or spaces: «Я.Р.»,
    «Я Р» and «Яр» are «ЯР №751383».
  - The stock answers of the births form are lower case: «одно», «двое», «первое».
  - No space after «№», whatever the clerk left: «№2180747», «УЖ №516104», «от 24/XI-47 г.
    №426».
  - In `informant`, a comma between the name and each part of the address: «Тесленко
    Фадей Константинович, с. Домоткань, к-з Калинина».
  - A word broken at the end of a line is joined: «Домот-канского» is «Домотканского».
  - A stock word the clerk cut short gets its point: «выд.», «рай.», «Справ.». A
    patronymic cut short in the informant's box is written in full when it can only be
    one name, most often because the same record has the father's name: the informant
    «Тесленко Иван Вол.» of the deceased «Тесленко Володимер …» is «Тесленко Иван
    Володимирович». When two names fit, leave it as written.
  - The home address in `address` in full, as the Fields section says.
- Connecting words that are yours («заявник», «свідоцтво №», «закреслено») are in
  Ukrainian.
- An entry written in the wrong box goes in the field it belongs to by meaning, with no
  remark about the box.
- A slip the clerk put right himself, in the same ink, gives only the final text: a
  struck word with the right one beside it, a name begun in the wrong box, a word
  written twice («Семен семен Акимович» is «Семен Акимович»).
- A change made later by another hand or ink (a surname changed by court decision, a
  father added, an adoption) is part of the record, told once and briefly. The fields
  keep readable names. The child's field has the name as it stands after the change,
  with no remark: «Баховец Любовь». A parent's field has the entry as first written,
  struck through or not, then the later one in brackets with «пізніше:» and no ink
  colour: «Костенко (пізніше: Баховец) Нина Андреевна», «Иван (пізніше: Петренко Иван
  Тимофеевич)», «Секлета (пізніше: Синклитикия) Якимовна». The inscription that gives
  the ground for the change (a court decision, an article of the instruction, the
  parents' joint statement) is quoted in `notes`, once and without its stamps,
  signatures or «Зав. ЗАГС». The `~~` mark is never used for struck-through text.
- When two boxes of a form say the same thing, write it once.
- A later inscription in `notes`: which side it is on in two or three words («На
  лицьовому боці:», «На зворотному боці:»), then the quotation. No ink colour, no box
  number, no count of lines, no description of stamps or of what was crossed out. Quote
  an inscription only when most of it reads; one or two `[unreadable]` inside it are
  fine, a line that is mostly `[unreadable]` is left out. A reissue line («Выдано …»,
  «Видано …» with a series, number and date) is left out altogether.
- An evident slip of the clerk in clear ink (a man's name and patronymic in the mother's
  box, a birth year later than the death) is copied as written and followed by «(sic!)».
  No explanation in `notes`.
- Leave out: the printed text of a form, its empty boxes, every signature (do not read
  signatures and do not mention that there is one), the clerk's working jottings (a date
  or a running number in the margin, a pencil sum, an act number he corrected himself),
  anything about the family tree, and anything about how the reading went.
  One exception to signatures: where witnesses signed in the box for documents or
  witnesses instead of a document being named, read the surnames from the signatures:
  «Підписи свідків: 1. Майстренко, 2. Бублейник».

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

{for each field key: what goes in it and in what order; what `no` and `date` hold; the
record `type` and which year is the record's `year`}

## Example

One record of this book, in the exact shape wanted. Its readings and marks show the
shape only; they are not a guide to which words are hard.

{a complete record as JSON, with doubts marked}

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
