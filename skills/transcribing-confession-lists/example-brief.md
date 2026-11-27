<!-- A worked example: the brief of one real book (сповідний розпис 1758, слобода Домоткань), as it stood after three review rounds. It shows how much to say about the layout and the hand. Its names and hand notes belong to that book only. <core> is the transcribing-archive-core folder, <project> the project root: a real brief has absolute paths. -->

Transcribe one chunk of an 18th-century church book written in skoropys into a JSON
chunk file.

## The book

A сповідний розпис (confession list) of 1758: the church of Святий Архистратигъ Михаилъ
in слобода Домоткань, Переяславська єпархія. It is one parish inside a bound volume of
many; it begins on the RIGHT page of scan 004810535_00310 with a heading of seven lines
(«Роспись Епархіи Переясловской … 1758 года»). The LEFT page of that scan is the end of
another parish's list (running text and signatures): not transcribed, say so in
`coverage`.

Each page of a spread is its own ruled table; read the left page top to bottom, then the
right page. The columns, left to right: «Число»: дворовъ (the household number, written
once, beside the household's first person), людей мужеска пола, женска пола (two running
numbers, one for males and one for females, through the whole parish); then the wide
column of names under the heading of the estate («Духовніе и ихъ домашніе», «Военніе и
ихъ домашніе», later others); then «Лѣта от рожденія» мужеска / женска (the age, in the
column of the person's sex); then «Показаніе дѣйства» in three narrow columns: who was at
confession and communion (a short «были» / «билъ» / «била», often one mark for several
people), who confessed only, and who was not at confession (usually «за малолѣтствомъ не
былъ / не была / не были» for small children).

In the names column a household starts with its head, often with a title above or before
the name («Іерей», «Пономарь», «Сотникъ Домотканскій», «Атаманъ», «Писарь»), then «жена
его …», then small centred sub-headings («дѣти», «дѣти ихъ», «наемники ихъ», «наемницы
ихъ», «дворовіе ихъ», «зять ихъ», «братъ его») each followed by the people it covers.

**One record is one household (двір): the head and everyone listed under the same
household number, up to the next number in the «дворовъ» column.** A household often runs
from the left page to the right page or on to the next scan. The heading of the parish is
a record too (the first one). At the foot of a page stand catchwords (the first syllable
of the next page, three times): not copied.

## The script

The hand is Ukrainian skoropys. A table of its letter forms is at
<core>/hands/skoropys-general.jpg: open it with the Read tool before you start and
again whenever a letter will not resolve. In this book, read at full size by the
orchestrator:

- «г» is a tall hook like a Latin «r» or a «ч»: «Гавриловъ», «Григорій», «его» (it looks
  like «Чаврило», «Чригорій», «ечо»). The real «ч» is rarer and sits lower.
- «ж» is a «Z» with a stroke through it and a tail: «Жена».
- «д» is like a Latin «g» or «q» with the loop below («дѣти» looks like «qѣти»); capital
  «Д» in «Домникія», «Данило» has a long tail to the left.
- «т» has three legs, like a Latin «m», and in this hand **«м» is often written the same
  way**: «Герасимъ» looks like «Герасить», «Матрона» like «Татрона». Decide «м» or «т» from the whole name and from the
  letters after it («-атрона» is Матрона, «-етіяна» Тетіяна), and mark the name when
  both fit.
- «в» is a small square, close to «б»; «н» looks like a Latin «N» or «H»; «и» like «u».
- «з» goes below the line like a «3» with a tail; «ѣ» is a tall cross-barred letter:
  «дѣти», «Алексѣй».
- «ѳ» (a crossed oval) stands in «Матѳей», «Аѳанасіевъ», «Ѳеодосія»; «ф» in «Стефановна»,
  «Евфросинія».
- **Digits: 1 is written like a «Л» or a caret («Л758» is 1758, «ЛЛ» is 11, «Л8» is 18);
  2 has a loop and can look like 9; 4 is open at the top and looks like «ч» or «+»; 5 has
  a flag to the right; 7 is a plain hook.** Check every age against the family: a wife of
  «40» beside a husband of 48, a child of «1» with the note «за малолѣтствомъ».
- Superscript letters: the «в» of a patronymic («Ивано^в», «Василіе^в», «Гаврило^в»), the
  «н» of «сотен^ній», the «т» of «бра^т». The final «ъ» is written after most names
  («Иванъ», «Василіевъ»): write it where it stands.

**The hand sheet.** Words and digits cut from pages of this same hand, each with the
reading a person confirmed, are in <project>/sources/books/ЦДІАК-990-1-291_1758/hand: open every sheet-NN.jpeg with the Read tool
before you start and read sheet.md. Whenever a letter or digit on your crop could be two
things, open the sheet again and compare the shapes before you write. It outranks the
general letter table.

**What the reviewer corrected in households 1-20, and the orchestrator's crops in 21-41.**
A first pass made each of these mistakes without a doubt mark. The pairs say which shapes
are confused; settle each case from the strokes and from the same letter in a clear word
on the page, and mark the name when it stays open.

- «Семенъ» is written «Семе» with a small «н» lifted above the line; it was read as
  «Стефанъ», and «Семеновна» as «Степановна». A real «Стефанъ» has «ф».
- «к» is two separate strokes («ιс») and was read as «н», «и», «ик», «ів», «чу»:
  «Ияковъ» as «Иановъ», «Вовкъ» as «Вовикъ», «Гайдукъ» as «Гайдуків».
- Capital «Т» and «Ш», «Н» and «Л», «М» and «Т» are confused («Таранъ», «Назаръ»,
  «Матрона»). Capital «Ч» is the letter that begins «Число» in the table head; it was
  read as «Г», «С», «Т» («Чхайко», «Чорнополскій», «Чорненко»).
- «б» and «д» («Лазебникъ»); «у» is a narrow «ȣ» («Лубяненко», «Гайдученко»); «ѯ»
  begins «Ксенія», read as «Евдокія».
- The ending «-ецъ»: «е», then «ц» with a tail, then a final «ъ» that looks like «в»:
  «Канѣвецъ», «Кравецъ», «Швецъ». It was read as «-цув», «-чукъ», «-евичув» (the
  orchestrator's own wrong hint was «-цув»). «Сорокоувъ» is a different, real ending.
- «б» and «д» again: «Слабкій» was read «Сладкій». «ѣ» inside surnames was missed:
  «Перемѣтко», «Великорѣдчиха». «У» at the start of a word is «ȣ»: «Удовиченко» (read
  «Вдовиченко»), «Улияна».
- «Пелагія» and «Меланія» look alike; «Житній», «Тютюнникъ», «Жутаръ», «Коливушка»,
  «Дрижанъ» are surnames the first pass could not read. A line beginning «помянутого
  Михайла сродникъ …» is a relation phrase, not a name.
- Ages: 4 and 1 are confused (61 / 64, 11 / 14).
- This clerk's spellings: «Тетіяна», «Тимофей», «Ефимъ», «Мойсей», «Иуліяна», «Лукіянъ»,
  «Самойловна», «Ѳеодоръ» / «Ѳедоръ», «Прокопѣй», «Семеонъ» / «Семіонъ».
  «Яковъ» and «Ияковъ», «Іванъ» and «Иванъ» both occur: write the one that stands.
- A patronymic cut off at the column edge is written in full («Григоріевна»); one whose
  last letter is lifted above the line has no «ъ» («Григоріев»).
- «вдовъ» / «вдова» after a name is copied.
- Corrected in households 42-65 (each was written without the right letters): «н» and
  «п», «у» and «ѣ» («Зануда» was read «Запѣда», «Запара»); capital «Б» and «С», «й» and
  «и» («Буйволъ» was read «Свиволъ»); capital «П» and «Т» («Прокопѣев» was read
  «Тихонѣев»); «ст» and «см» («Коста» was read «Косма», his son's «Костинъ» as
  «Созтинъ»); capital «Я» and «А» («Яремовна» was read «Артемовна»).
- The final letter of a surname may be «ь», not «ъ»: «Таранець» beside «Канѣвецъ». No
  «ь» is added where the ink has none: «Приходко».
- This clerk writes «і» where «и» is expected: «Даніло», «Виннікъ», «Солянікъ»,
  «Стефаніда», «Діонісовна», «Пантелімоновна», «сроднікъ»; and «-ѣй» at the end of a
  name: «Гордѣй», «Артемѣй», «Прокопѣй». «Алексіевъ», «Алексіевна», «Алексеевна»,
  «Мойсеевна» have no «ѣ»; «Мусѣевна», «Еремѣевна», «Илѣчна» have it. «Ана» and «Анна»,
  «Уліяна» / «Улияна» / «Иуліяна», «Илия» all occur: the letters that stand.
- Relation words that were misread: «служитель ихъ», «сроднікъ ихъ» (both read
  «сожитель»), «сынъ ей».
- Ages: 3 and 5 (30 / 50), 2 and 9, 1 and 4 again (a child of «1» was 4).
- Every name, patronymic and surname is read on its own crop of one or two lines,
  (the crop tool enlarges it), with one `checked` entry each. A pass with a dozen `checked`
  entries for a spread had a wrong surname in one household of three.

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

Place: слобода Домоткань (adjective «Домотканскій»).
Titles and occupations seen: іерей, дяконъ, пономарь, сотникъ, сотникъ младшій, атаманъ,
атаманъ младшій, писарь, хорунжій, ключникъ, титарь.
Relation words and sub-headings: жена его, дѣти, дѣти ихъ, сынъ ихъ, дочь ихъ, братъ его,
братъ его родній, братъ его двоюродній, сестра ихъ, теща его, невѣстка его, зять ихъ,
наемникъ, наемники ихъ, наемницы ихъ, дворовіе ихъ, служитель ихъ, сроднікъ ихъ, шуринъ его,
племяница ихъ, вдова, вдовъ.
Confession column: были, билъ, била; за малолѣтствомъ не былъ (не была, не были).
Given names seen: Василій, Герасимъ, Иванъ, Іоаннъ, Алексѣй, Симеонъ, Максимъ,
Пантелимонъ, Прокопъ, Филипъ, Климъ, Павло, Данило, Артемъ, Матѳей, Михайло, Григорій,
Стефанъ, Кондратъ, Лазарь, Трофимъ, Мойсей, Петро, Карпъ, Кирило, Іосифъ, Власъ; Тетіяна,
Елена, Анна, Акилина, Христина, Меланія, Параскевія, Ѳекла, Улияна, Матрона, Евфросинія,
Марія, Евдокія, Наталія, Домникія, Варвара, Любовь, Агафія, Екатерина, Ѳеодосія, Марѳа,
Агрипина, Ксенія.
Surnames confirmed by the reviewer in households 1-65: Бердникъ, Буйволъ, Великорѣдчиха,
Виннікъ, Вовкъ, Гайдукъ, Гайдученко, Гребенникъ, Гура, Гуренко, Дрижанъ, Желѣзнякъ,
Житній, Жутаръ, Зануда, Ивашина, Канѣвецъ, Капащиха, Коваль, Коливушка, Кравецъ, Кришенъ,
Лазебникъ, Лазориха, Литвиненко, Лубенскій, Лубяненко, Майстеръ, Медвѣдь, Перванъ,
Перемѣтко, Попадка, Приходко, Рибалка, Сѣренко, Скирта, Слабкій, Солянікъ, Сорокоувъ,
Таранъ, Таранець, Тертичній, Ткачъ, Тютюнникъ, Удовиченко, Хведенко, Царинъ, Чорненко,
Чорнополскій, Шаповалъ, Швецъ, Швидкій, Шевченко, Шпурко. A widow carries her husband's
surname with «-иха» («Капащиха», «Лазориха»); a son may be named after his father
(«Корній Костинъ», son of Коста).
Surnames of the village known from books of the 19th-20th centuries (many are younger
than 1758; use them only when the strokes fit): Бугай, Бутъ, Грицай, Дунай, Запара,
Ивашина, Казидубъ, Коваль, Лобовко, Лютый, Макуха, Перемитько, Сизенко, Скорикъ, Слабко,
Стадникъ, Страшко, Тарануха, Тесленко, Троценко, Хижнякъ, Черевко, Швецъ, Шаповалъ.

When the strokes fit a word of this list, write it plainly. The list is not closed: a
name that is not on it is read letter by letter against the letter table, and stays
marked if it is still open.

## Your chunk

The orchestrator's message that sent you here lists: your reading copies in order, the
scan after your chunk, the folder of full-size originals, your crop folder, and your part
file. Crop tool: <core>/scripts/crop.py

## How to work

1. Open the letter table, then every reading copy in order. Every scan gets a line in
   `coverage`. Compare each scan with the one before it: two photographs of the same
   spread are common; records cite the first, and `coverage` of the second says «дубль
   знімка <id>».
2. Read each page from top to bottom at full size. Cut the page into bands with the crop
   tool, one command per crop:
   `python3 "<crop tool>" "<original>" LEFT TOP RIGHT BOTTOM --out "<crop folder>/<name>.jpeg" --label "<двір>: <what you read there>"`
   The four numbers are fractions of the scan from 0 to 1; the tool refuses a box over 12%
   of the scan, so a page (about 0.42 wide) takes bands about 0.25 high, each overlapping
   the last by a line. Open every crop. Nothing is settled from the reading copy.
3. A record belongs to the chunk where it starts. If your last record runs on to the scan
   after your chunk, read that scan and finish it. If your first scan begins inside a
   record, leave that record to the previous chunk and say so in `coverage`.
4. Read names letter by letter against the letter table and against the same letter in a
   clear word of the same page. Do not fill in the commoner name: an old or regional form
   («Евстафій», «Домникія», «Ѳеодосія», «Параскевія») is written as it stands.
5. Check yourself with the numbers: the household numbers go up by one; the running numbers of males and of females
each go up by one through the parish (use them to make sure no line was skipped: count
your people of each sex in a household against the numbers beside them); a child is
younger than its parents and a wife's age is usually near her husband's. A break means a skipped line or a misread digit: look again.
6. `checked` lists each band you read («двір 4: голова і жінка», «двір 4: діти»). Write
   the chunk file with the Write tool and run `python3 -m json.tool "<chunk file>" >
   /dev/null`. A helper script of yours lives in your own crop folder; never run a script
   you did not write. Delete your crops; if that is refused, leave them and say so.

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

Every record has `type` «other», `year` 1758, `scans`, `fields`; `no` is the household
number as «двір 4». The heading of the parish has no `no`.

- `head`: the head of the household as written: title, name, patronymic, surname, then a
  comma and the age as a bare number: «сотникъ Домотканскій Матѳей Лаврентіевъ Сѣренко,
  60». For the heading record, `head` is the whole heading text.
- `members`: everyone else of the household in the order written, each as the relation
  words that stand before the name, the name, a comma and the age; people are separated
  by «; ». A sub-heading is written once, with a colon, before the first person it
  covers: «жена его Марія Стефановна, 49; дѣти: Иванъ Матѳеевъ, 25; Евдокія, 21;
  Михайло, 13; Василій, 11». Left out for a household of one.
- `estate`: the estate heading the household stands under, as written at the top of its
  page: «Духовніе и ихъ домашніе», «Военніе и ихъ домашніе».
- `confession`: only the people who have a note in the second or third «Показаніе»
  column, by name with the note's words: «Григорій: за малолѣтствомъ не былъ». All the
  children of a household with that note go in one phrase, whatever their sex and
  however many marks the clerk made: «Павло, Григорій, Екатерина, Ѳеодосія: за
  малолѣтствомъ не были».
  Left out when everyone has only the «были» mark.
- `notes`: only a later inscription by another hand, quoted after «На лівій сторінці:»
  or «На правій сторінці:».
- The running numbers of people are not copied. An age is always in the column of the
  person's sex; if the columns disagree with the name, write what the ink has.

## Example

Three records read by the orchestrator at full size on scans 004810535_00310 (the
heading) and 004810535_00312 (households 5 and 6). They show the shape; whoever has these
scans reads them afresh, and the marks show where the orchestrator was not sure.

{"type": "other", "year": 1758, "scans": ["004810535_00310"], "fields": {"head": "Роспись Епархіи Переясловской __Намѣстніи__ крестовой Каменской, слободы Домотканской, церкви Святаго Архистратига Христова Михаила, іереевъ Василія Иванова да Алексѣя Василіева, обрѣтающихся при оной церквѣ въ приходѣ нижеявленныхъ чиновъ людей, со изъявленіемъ противъ каждого имени о бытіи ихъ въ святую четыредесятницу у исповѣди и святыхъ таинъ причастіи и кто исповѣдался токмо а не причастился, кто жъ и не исповѣдался 1758 года"}}

{"type": "other", "year": 1758, "no": "двір 5", "scans": ["004810535_00312"], "fields": {"head": "сотникъ младшій Иванъ Гавриловъ __Сѣренко__, 25", "members": "жена его Наталія Ивановна, 19; сынъ ихъ Григорій, 1; наемницы ихъ: Евфросинія, 17; Наталія, 5", "estate": "Военніе и ихъ домашніе", "confession": "Григорій: за малолѣтствомъ не былъ"}}

{"type": "other", "year": 1758, "no": "двір 6", "scans": ["004810535_00312"], "fields": {"head": "атаманъ сотенній Иванъ __Слайко__, 45", "members": "жена его Анна Сергіевна, 25; дѣти: Домникія, 16; Марія, 13; теща его Наталія Ивановна, 40", "estate": "Военніе и ихъ домашніе"}}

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
