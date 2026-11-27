<!-- A worked example: the brief of one real book (метрична книга 1919-1920, с. Домоткань). It shows how much to say about the layout and the hand. Its names, clergy and hand notes belong to that book only. <core> is the transcribing-archive-core folder, <project> the project root: a real brief has absolute paths. -->

Transcribe one chunk of an archive book's scans into a JSON chunk file.

## The book

A church register (метрическая книга) of the Архангело-Михайловская церковь, село
Домоткань, Верхнеднѣпровскій уѣздъ, Екатеринославская губернія, for 1919 and 1920. It is a
printed table filled in by hand in Russian in the OLD (pre-1918) orthography: ъ at the end
of words, ѣ, і, ѳ. Each scan is one open spread: the left page and the right page are the
two halves of the same rows, so **one record is one row that runs across both pages**, and
a spread holds four to seven records. The book has three parts; the printed heading of the
spread says which, and the year is written by hand in the heading («Метрической книги на
1919 годъ»; when it is not written, it is the year of the pages around it):

- **Часть первая, о родившихся** (births). Left page columns: Счетъ родившихся (two
  columns: Мужеска пола, Женска пола; the running number stands in one of them), Мѣсяцъ и
  день (Рожденія, Крещенія; the month name is written once, above the first row of the
  month), Имена родившихся, Званіе, имя, отчество и фамилія родителей, какого
  вѣроисповѣданія. Right page: Званіе, имя, отчество и фамилія воспріемниковъ; Кто
  совершалъ таинство крещенія (usually ONE line written sideways down the whole page, for
  all its rows); Рукоприкладство свидѣтелей (empty).
- **Часть вторая, о бракосочетавшихся** (marriages). Left: Счетъ браковъ, Мѣсяцъ и день,
  жених (званіе, имя, отчество, фамилія, вѣроисповѣданіе, которымъ бракомъ), Лѣта жениха,
  the same for the невѣста, Лѣта невѣсты. Right: Кто совершалъ таинство (sideways), Кто
  были поручители («по женихѣ: …; по невѣстѣ: …»), Подпись свидѣтелей (empty).
- **Часть третья, о умершихъ** (deaths). Left: Счетъ умершихъ (Мужеска, Женска), Мѣсяцъ и
  день (Смерти, Погребенія), Званіе, имя, отчество и фамилія умершаго, Лѣта умершаго
  (Мужеска, Женска). Right: Отъ чего умеръ; Кто исповѣдывалъ и пріобщалъ; Кто совершалъ
  погребеніе и гдѣ погребены (sideways, one line for the page).

Rows on the right page stand at the same height as on the left; use the row height to pair
them. Between months the priest wrote a total («Итого за январь мѣсяцъ … родилось …»):
it is not a record; say so in `coverage`. Under each row on the left page stands the
priest's signature («Священникъ Димитрій Филянскій», later also «Псаломщикъ …»): a
signature, never copied. Some scans are a second photograph of the same spread: say «дубль
знімка <id>» in `coverage` and cite only the first in records. Some frames are film
targets, covers or blank pages. If the two halves of one sheet were photographed on two
scans, the record cites both. A row whose left page (number, date, name) is not on any
scan of yours is not made into a record: describe it in `coverage`.

The handwriting is small: on the reading copy it cannot be read safely. Expect to crop
every row: for a births row, one crop of the left page (about `0.08 T 0.50 B`) and one of
the right (about `0.50 T 0.90 B`), each one row high; they fit well under the tool's limit.
For the sideways line, crop a narrow tall strip and read it turned.

The hands. Most of the book is the priest Димитрій Филянскій's: a round sloping hand with
big looped capitals.
- **Ѳ (fita) stands where modern spelling has Ф** in Ѳеодоръ, Ѳекла, Ѳеодосій, Ѳома,
  Ѳаддей, Марѳа, Тимоѳей, Еѳимъ, Аѳанасій: a capital O with a bar or wave across it. It was
  misread as «О» («Окса» for Ѳекла, «Оеодоръ»). Write Ѳ / ѳ where it is.
- Іоаннъ (never «Иванъ» as a child's name; the patronymic is «Ивановъ» or «Іоанновъ» as
  written), Іосифъ, Іаковъ, Іулія: capital І with a dot or a hook above.
- His capital **Б** has a long flag and looks like «Г» or «С» («Бутъ» was read as
  «Гутъ»). His capital **Т** and **Гр** look alike: the reviewer read the first father of
  the book as «Терентій Филипповъ Бутъ» and his wife as «Наталія Никонова» where the
  orchestrator's own crop reading had «Григорій» and «Иванова». Compare a doubtful «Гр»
  or «Т» with «Гражданинъ» at the start of the same row and with «Тесленко», «Троценко»
  on the same page, and mark the name when the two do not separate.
- «т» is written with three strokes like «m», «д» often like «g» or «∂» with the loop up.
- A patronymic is the short possessive form: «Филипповъ», «Иванова», «Кирилова»,
  «Лаврентьевъ», «Евѳиміева», not «-ичъ / -овна». Copy the form written.
- The usual row. Births: «Гражданинъ села Домоткани Терентій Филипповъ Бутъ и законная
  жена его Наталія Никонова, оба православные»; an unmarried mother: «Гражданка села
  Домоткани Марія Максимова Троценко, православная». Godparents: «Граждане села Домоткани
  Иларіонъ Павловъ Бугай и Ѳекла Кирилова Грицай». Under a child's name: «въ честь …,
  празд. 7 янв.» (the saint and the feast day), «(внѣбрачная)», «(внѣбрачный)».
  Marriages: «Гражданинъ с. Домоткани Илія Антоновъ Перемитько, православный, первымъ
  бракомъ». Deaths: «Гражданинъ села Домоткани Савва Ивановъ Хижнякъ» or «Гражданина села
  Домоткани Авксентія Лаврентьева Грицая сынъ Михаилъ»; causes: старость, простуда, слаб.
  рожд. (слабое рожденіе), чахотка, тифъ, младенческая, водянка, испанка, утопился.
- Clergy. The sideways line of the 1919 pages is confirmed on a full-size crop:
  «Священникъ Димитрій Филянскій съ псаломщикомъ Александромъ Демидовичемъ». Where your
  page has the same strokes, write it plainly with no mark. Филянскій died in April 1920;
  after him other names stand there, not confirmed: псаломщикъ Мих. Ушаковъ, священникъ
  Стефанъ Демидовичъ, священникъ Евдокимъ Шкарань, псаломщикъ Александръ Головородько.
  Read on full-size crops by two earlier chunks: from autumn 1919 «Священникъ Димитрій
  Филянскій съ псаломщикомъ Ушаковымъ Михаиломъ»; in the second half of 1920 «Священникъ
  Евдокимъ Шкарапъ съ псаломщикомъ Александромъ Головородько» (that later hand also writes
  long patronymics, «Кирилловичъ», and «Домотканскій гражданинъ»).
  Read those on a crop turned upright (add `--turn 90` to the crop command). Burials are «на
  приходскомъ кладбищѣ».
- **Look-alike names that were confused in the first chunks:** «Евѳимія» was read as
  «Евдокія» (count the letters after «Ев»: ѳ-и-м-і-я against д-о-к-і-я); the surname
  **Порвишерсть** («Порви-шерсть», a family of this village) was read as «Порвишеретъ».
  Read every given name and patronymic letter by letter on the crop; do not fill in the
  commoner name.
- The small line under a child's name is read on the crop like everything else. Never
  write «(внѣбрачная)» as a guess: it stands only where those letters are there and the
  parents' box names a mother alone. If the line does not read, mark it or use
  `[unreadable]`.
- The priest's own correction (a wrong name struck or put in quotes, the right one after
  it) gives the final name only: «жена "Мар" Наталія Яковлева» is «жена Наталія Яковлева».
- Twins entered in one row with one number are one record; `person` holds both names.
- `checked` lists every place one by one («жін. 12: батьки», «жін. 12: восприємники»),
  never «усі записи». Crop both halves of every row. If deleting your crops is refused,
  leave them and say so.

## Words you will meet

Place: село Домоткань (here in the genitive «Домоткани»), Верхнеднѣпровскаго уѣзда.
Other places seen: с. Пушкаревка, с. Бородаевка, Вольные Хутора, с. Новогригорьевка,
с. Попельнастое, дер. Ѳедоро-Анновка, Холмской губ. Грубешовскаго уѣзда.

Surnames of the village, confirmed in reviewed civil books of the 1940s (spelling varies
with the clerk; here they stand in the old orthography, «Хижнякъ», «Швецъ»): Баховец,
Бедрань, Блоха, Бобошко, Бондаренко, Бублейник, Бугай, Бут, Возний, Галамай, Глушко,
Глущенко, Годько, Голик, Гончаров, Готьван, Гречухин, Грицай, Гура, Дегтярь, Дударев,
Дунай, Жир, Жуков, Зануда, Запара, Зозуля, Ивашина, Казыдуб (Казидуб, Козыдуб), Карпенко,
Кауль, Коваленко, Коваль, Ковбаса, Коляда, Корень, Корниенко, Косолап, Кособуцкий,
Костенко, Кравцов, Куценко, Латыш, Лигун, Листопад, Литвин, Лобовко, Логачов, Лубенец,
Лютый, Майстренко, Макуха, Мариниченко, Маслюк, Мирошниченко, Оленченко, Пелепюк,
Перекопский, Перемитько, Петренко, Пойда, Порвишерсть, Рудь, Саранча, Сизенко, Симоненко (Симененко),
Сироштан, Скорик, Скрипник, Слабко, Сокол, Стадник, Страшко, Тарануха, Тарасенко,
Тесленко, Ткаченко, Троценко, Удовика, Федош, Хижняк, Холонченко, Цибинога, Цымбал,
Черевко, Черков, Черненко, Чумаченко, Шаповал, Шаповалов, Швец, Шемендюк, Яковенко.
Seen in this book on a first look, not confirmed: Букіевичъ, Галушка, Гетьманъ,
Дворецкій, Пицикъ, Олейникъ, Чернышъ.

**Бут is not Бугай.** Both families live in the village; count the letters. Misreadings
corrected in earlier reviews: «Теслинко» → Тесленко, «Мануха» / «Такуха» → Макуха,
«Жижняк» → Хижняк, «Шатовал» → Шаповал, «Козолуб» → Казыдуб, «Удовица» → Удовика,
«Черевно» → Черевко, «Чернов» → Черков, «Бобочко» → Бобошко, «Бокол» → Сокол, «Федоц» →
Федош, «Халопченко» → Холонченко.

Given names in church form: Іоаннъ, Григорій, Ѳеодоръ, Ѳеодосій, Евѳимій, Евтихій,
Авксентій, Иларіонъ, Илія, Косма, Стефанъ, Димитрій, Михаилъ, Никита, Савва, Іосифъ,
Іаковъ, Алексій, Андрей, Василій, Петръ, Павелъ, Максимъ, Макарій, Прохоръ, Тимоѳей,
Карпъ, Несторъ, Никонъ, Авраамій, Потапій, Власій, Вуколъ, Борисъ, Евгеній, Тихонъ;
Марія, Анна, Наталія, Татьяна, Ѳекла, Евдокія, Ксенія, Антонина, Пелагія, Параскева,
Анастасія, Харитина, Агафія, Агриппина, Акилина, Матрона, Марина, Іуліанія, Улита, Елена,
Варвара, Надежда, Александра, Христина, Марѳа, Ѳеодора, Ѳеодосія, Евфросинія, Епистимія.

When the strokes on your crop fit a word of this list, write that word plainly, with no
doubt mark. The list is not closed and it does not overrule clear ink: a name that is not
on it, or one whose letters plainly differ from every listed form, is read letter by
letter.

## Your chunk

The orchestrator's message that sent you here lists: your reading copies in order, the
scan after your chunk, the folder of full-size originals, your crop folder, and your part
file. Crop tool: <core>/scripts/crop.py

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
   `python3 "<crop tool>" "<original>" LEFT TOP RIGHT BOTTOM --out "<crop folder>/<name>.jpeg"`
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
   delete your crops.

Dates here: the month is written once above the first row of the month and holds for the
rows below until the next month name, also across spreads (if your first scan starts in
the middle of a month, look at the scan before your chunk in the same folder of reading
copies to find the month). Baptism falls on the birth day or a few days after, burial on
the day of death or one to three days after: a pair that breaks this is a misread digit.
The running numbers of boys and of girls each go up by one through the year: a number
that breaks the run is a misread digit or a clerk's slip, and the number is written as the
ink has it.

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

Three records, in the exact shape wanted. Their readings show the shape only; whoever has
these rows in their chunk (scans 007805907_00632, _00685, _00700) reads them afresh.

{"type": "birth", "year": 1919, "no": "чол. 1", "date": "02.01.1919", "scans": ["007805907_00632"], "fields": {"person": "Іоаннъ, въ честь Іоанна Крест., празд. 7 янв.", "sex": "чоловіча", "born": "02.01.1919", "baptized": "02.01.1919", "parents": "Гражданинъ села Домоткани Терентій Филипповъ Бутъ и законная жена его Наталія Никонова, оба православные", "godparents": "Граждане села Домоткани Иларіонъ Павловъ Бугай и __Ѳекла__ Кирилова Грицай", "clergy": "Священникъ Димитрій Филянскій съ псаломщикомъ Александромъ Демидовичемъ"}}

{"type": "marriage", "year": 1919, "no": "25", "date": "01.05.1919", "scans": ["007805907_00685"], "fields": {"person": "Гражданинъ с. Домоткани Илія Антоновъ Перемитько, православный, первымъ бракомъ, 23 роки", "bride": "Гражданка с. Новогригорьевки Верхнеднѣпровскаго уѣзда Марія Яковлева __Прѣснякова__, православная, первымъ бракомъ, 25 років", "witnesses": "Граждане с. Домоткани: Ѳома Антоновъ Перемитько и Тимоѳей Лаврентьевъ Грицай. По невѣстѣ: Евѳимій Евѳиміевъ Годько и Григорій Петровъ __Скорикъ__", "clergy": "Священникъ Димитрій Филянскій съ псаломщикомъ Александромъ Демидовичемъ"}}

{"type": "death", "year": 1919, "no": "чол. 19", "date": "02.11.1919", "scans": ["007805907_00700"], "fields": {"person": "Гражданинъ села Домоткани Савва Ивановъ Хижнякъ", "sex": "чоловіча", "died": "02.11.1919", "buried": "03.11.1919", "age": "85 років", "cause": "Старость", "burial": "Священникъ Димитрій Филянскій съ псаломщикомъ __Ушаковымъ__ на приходскомъ кладбищѣ"}}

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
