---
name: transcribing-scan-books
description: Use when asked to transcribe, parse or index a folder of civil-register scans (акти ЗАГС: births, marriages, deaths on Soviet-era forms, 1920s-1940s) into its transcript file, t.json. For a метрична книга use transcribing-metric-books; for a сповідний розпис use transcribing-confession-lists.
---

# Transcribing civil registers (акти ЗАГС)

The shared tools, the hand sheets, the place glossaries, appending to a reviewed book and
the handling of duplicate photographs are in `transcribing-archive-core`: **read its
SKILL.md first** (`C` is its folder: `transcribing-archive-core`, beside this skill's own
folder). The steps below are the whole path for a civil
register; where they repeat the core, the core's wording is the newer one.

You are the orchestrator. Sonnet agents read the scans, one chunk each, and write part
files; the scripts in `C/scripts` do the mechanical work; you settle the book's shape, brief the agents
and get a transcript, `t.json` inside the folder of scans, that passes the checks. A person then checks the readings against the
scans in the review tool, so the goal is a complete, valid file in which **every doubtful
reading is marked and the rest was looked at closely**.

`S` is this skill's folder (the one this file is in), `C` the core skill's folder beside it. `F` is the folder of
scans. `W` is the work folder `F/.work`: every temporary file goes there and nowhere
else, and it is deleted at the end. Give agents absolute
paths only.

## Steps

1. **Check the book is new.** If `F/t.json` exists, stop and ask the user what they
   want: it may hold corrections made by hand. (To add the next part of a book, see
   `--append` in the core.) Choose the book's `id`: archive, fonds,
   inventory, file in lower-case Latin with hyphens (`dadno-r-6508-14-164`,
   `dadno-193-2-205`, `tsdiak-990-1-859`).

2. **Prepare.** `python3 C/scripts/prepare.py "F" --work "F/.work"`
   It makes 2200 px reading copies in `W/small/` and `W/chunks.json`. Options: `--chunk N`
   (scans per agent, default 16), `--first ID`, `--last ID`. Running it again with the
   same options resumes; a different range or chunk size needs a new `W`.

3. **Look at the book yourself.** Read reading copies from the start of the folder until
   you have seen two complete records (and the title page, if there is one). With a
   `--first`/`--last` range, the folder's first four and last two scans are in
   `W/context/`. Then write
   `W/book.json`: the book header, every key of the format's book except `createdAt`,
   `updatedAt` and `parts`, plus `fields`, the field list of its records (see «The
   header» in the core skill). `merge.py` writes today's date into both dates and puts
   the records into one part with `"status": "draft"`; the review tool moves `updatedAt`
   on every edit, and the reviewer sets the part to `done` there when it is checked.
   Only a book that is transcribed again keeps
   its first `createdAt`: copy it into `book.json`. `authors` and `license` come from
   the user (see the core skill).
   - Format: `C/format.md`.
     It describes the doubt markers used below; its examples are terser than what is
     wanted here.
   - `title`, `place`: from the title page; without one, from the form's heading and
     the folder name. Folder names get years wrong; trust the scans. The title is
     short, what the book records and when, without the place: «Записи актів про
     народження, 1939 р.», «Записи актів про смерть, 1944–1945 рр.».
   - `description`: the name of the file in the archive's inventory, then what it
     holds and which office kept it: «Книга державної реєстрації актів цивільного стану
     про народження. Записи актів про народження, Домотканська сільська рада, 1946»
     (an example from one village; the examples in this skill all come from it).
     The inventory names of ДАДнО Р-6508 are on Wikisource
     (`https://uk.wikisource.org/wiki/Архів:ДАДнО/Р-6508`, then the опис). When the
     inventory's name does not fit what the scans hold, leave it out and tell the user.
   - `yearFrom`/`yearTo` must cover every record's `year`; read the last scans too.
   - **Glossary.** Read `glossary.md` in the folder above `F` (one per place, for
     example `sources/books/Домоткань/glossary.md`): the place names, kolkhozes, medics,
     surnames, names and stock phrases already confirmed in reviewed books, and notes on
     each clerk's hand. If the place has none yet, start one from what you see written
     clearly in step 3 and from any reviewed sibling book
     (`python3 C/scripts/names.py "<book folder>"` lists the names of the records ticked
     as done in the review tool; `--all` takes every record; weed the list by hand).
   - Fields: **one field per box or column of the source form.** Go through the form box
     by box (both sides) and give each box that holds its own kind of fact a field of its
     own; boxes that together describe one person (name, nationality, age, occupation,
     workplace) share that person's field. `notes` is only for what belongs to no box:
     the form's own "special remarks" box, and later inscriptions and stamps. A fact that
     has a box never goes to `notes`. Forms differ by period, so derive the list from the
     scans in front of you; reuse keys and labels from an existing transcript of the same
     form (a `t.json` in a sibling folder) and from the table below where they fit, and
     add fields for boxes they do not cover. A church book written as running text has
     no boxes and keeps the single `entry` field.

   | Book | Fields (key: uk / en label) |
   |---|---|
   | Civil births, 1940s NKVD form | `child`: Дитина / Child; `sex`: Стать / Sex; `born`: Дата народження / Date of birth; `birth`: Про народження / Birth details; `father`: Батько / Father; `mother`: Мати / Mother; `address`: Адреса батьків / Parents' address; `documents`: Документи або свідки / Documents or witnesses; `certificate`: Свідоцтво / Certificate; `informant`: Заявник / Informant; `notes`: Примітки / Notes |
   | Civil deaths | `deceased`: Померлий / Deceased (name only); `sex`: Стать / Sex; `nationality`: Національність / Nationality (its own field here, not joined to the name; in births books the parents' nationality stays inside `father`/`mother`); `died`: Дата смерті / Date of death; `age`: Вік / Age; `occupation`: Заняття і місце праці / Occupation and workplace; `address`: Місце проживання / Residence; `cause`: Причина / Cause; `documents`: Документи або свідки / Documents or witnesses; `passport`: Паспорт, військовий квиток / Passport, military card; `informant`: Заявник / Informant; `notes`: Примітки / Notes |
   | Church book (метрична книга, сповідний розпис) | `church` | Not this skill: `transcribing-metric-books` |

   A worked example of the births form: `sources/books/Домоткань/ДАДнО-Р-6508-14-164
   (Домоткань народження 1946)/t.json`. A worked example of the deaths form:
   `sources/books/Домоткань/ДАДнО-Р-6508-14-169 (Домоткань смерть 1946)/t.json`.

4. **Write the brief.** The brief is `S/chunk-agent.md` with every `{slot}` filled, written to `F/brief.md`; it is
   the whole prompt of each chunk agent. Two slots are yours to write from step 3, and
   the glossary slot takes the place's `glossary.md` whole. Without the glossary agents
   misread «30 иркут.» as «Зоркуй» and «Сосидко» as «Соседно», and mark every common
   word they meet. In the book slot, describe the hand of this book's clerk when the
   glossary does not already (how his 7, final «а», final «ч» look).
   - **Fields:** for each key, which boxes of the form it holds and in what order, with
     the box numbers when the form has them. Conventions for civil registers, unless an
     existing book of the same form does it differently:
     - `no`: the act number as written. `date`: the registration date, `DD.MM.YYYY`.
       `year`: the registration year.
     - A person's field: name as written, then nationality, age, occupation and
       workplace, joined with ", ".
     - Fixed forms: dates that have their own field (`born`, `died`) are `DD.MM.YYYY`;
       `sex` is «чоловіча» or «жіноча» from the box. When the box is empty, covered
       or missing (a record on a scrap of paper), it is taken from the name and marked as
       an assumption, «__жіноча__»; «невідома» only when the name does not tell either.
       Every record has the field;
       an age is the number with the Ukrainian unit that fits it («21 рік», «23 роки»,
       «78 років»), and when the box gives only a birth year, the age reckoned from the
       registration year, marked: «__74__ роки, рік народження 1873». When the box
       holds a full birth date instead of an age (children in the 1945 deaths), the
       field is «народився 06.03.1944» and no age is reckoned.
     - In a deaths book's `occupation`, «на утриманні» and the person it names are one
       phrase with no comma: «на утриманні батька Черненко Трохим, колхоз Червоный
       Хлибороб».
     - `address` is written in full whatever the clerk abbreviated or cut off: «село
       Домоткань, район Верхнеднепровский, область Днепропетровская» (the full names of
       the book's own village, district and oblast are in the place's glossary). The home district and oblast are written even when the
       clerk left one of them out. Another place is copied as written.
     - Words are the source's words in the source's language: «украинец» never becomes
       «українець», «спровка» and «серця» stay when the letters are clear. What is tidied
       is listed in the brief's Text section: capitals, a few points and commas, words
       broken at a line end. Nationality is lower case with no final point everywhere,
       in a death book's `nationality` field and inside `father` / `mother`.
     - A kolkhoz is written by its one normal name from the glossary («колхоз Червоный
       Хлибороб», «колхоз им. НКВД»), whatever abbreviation the clerk used.
     - `notes`: the "special remarks" box and every later inscription about a legal
       change to the record (a correction by court decision, a father added, an
       adoption), quoted after the side it is on: «На лицьовому боці: «Испр. по
       основании ст. 132 инструк УССР от 1958г. обоюдное заявление родителей»». No
       ink colour, box numbers or description of stamps; an inscription that is mostly
       unreadable is left out. Reissue lines («Выдано: III-ЯР №652031 19/XII-58г.») are
       left out: the reviewer deleted them in four books of five. Not the printed form
       text, the office's own stamps and seals, archive sheet numbers, the 2015 «Внесено
       до ДРАЦСГ» stamp, or the clerk's own working jottings (a date or running number in
       the margin, a pencil sum, an act number he corrected himself).
     - `address` of a births form with a column for each parent: one full address when
       they are the same; «батько: …; мати: …», each in full, when they differ.
     - Every handwritten word on both sides of the form ends up in some field, except
       signatures: no signature is read or mentioned (the informant's, the clerk's, or
       one under a later inscription), not even as «підпис». The one exception:
       witnesses who signed in the documents box in place of a document are read by
       surname, «Підписи свідків: 1. Дунай, 2. Бугай».
   - **Example:** one complete record of this book in the shape you want, taken from a
     scan *outside* the range being transcribed when the folder has one. If it has to
     come from inside the range, tell that chunk's agent the example's readings are
     unchecked and it must read that record afresh.

5. **Dispatch.** One Agent call per chunk: `subagent_type: "general-purpose"`,
   `model: "sonnet"`, the filled brief as the prompt, at most five running at a time.
   Keep each agent's id next to its chunk number: corrections go back to the same agent.
   A chunk whose chunk file already exists is done.

6. **Merge.** `python3 C/scripts/merge.py --work "F/.work" --out "F/t.json"`
   - If it prints problems, nothing was written. Send each chunk's problem lines to the
     agent that wrote that part (SendMessage) and have it correct the chunk file, then
     merge again. Repair a chunk file yourself only when the repair changes no reading
     (a wrong key name, a code fence around the JSON).
   - Merging again after a part changed is fine: `merge.py` replaces its own earlier
     output as long as nobody has edited it since.

7. **Check what merge cannot.** A clean merge only proves the shape.
   - `python3 C/scripts/check_books.py "F"` must end in `OK`.
   - **Scan every record for a missing ь** («Васил», «Кузма», «Олга», «Домоткан» where no
     abbreviation point follows) and for any mention of a signature. Send the places
     back to be read on a crop; do not add the letter yourself.
   - **Count the marks on glossary words.** A mark on «Домоткань», «Сосидко»,
     «украинка», a kolkhoz name or a surname from the glossary is almost always a
     reading the agent should have settled: send those back with the glossary line.
   - **Set surnames within a record against each other.** Child, father, mother and
     informant usually share one; a record where they differ by a letter («Черков» and
     «Чернов», «Черевно» and «Черевко») goes back to be read on a crop. And a record
     where all of them carry the village's commonest surname deserves a look at the
     crop too: «Бут» was read as «Бугай» four times in one act.
   - **Look for «И» at the start of a name in a Ukrainian-language book** («Ивашина»,
     «Иван» beside «Марія», «Яків»): the clerk's letter is «І»; send it back.
   - **Look for a bare «Підписи свідків»** with no surnames after it: the reviewer of
     спр. 149 read the witnesses' surnames in eight such records. Send each back to be
     read on a crop of the signatures.
   - **Look for «ё»** in the merged file. These clerks wrote «ьо» or «е»; each «ё» goes
     back to be checked for the two dots.
   - **Set the dates against each other:** death, medical certificate, registration,
     in that order and a few days apart. A death a month before its registration, or
     after it, is usually a misread month.
   - **Set ages against the rest of the record.** An age under 40 with «старческая
     дряхлость», or one that disagrees with a birth year in the same box, is a misread
     digit (2 for 7, 2 for 9): send it back.
   - **Read `notes` of every record:** anything there that has a box on the form (an
     address, a certificate number, an informant) means the fields were not followed;
     a remark about the reading, an ink colour or a line that is mostly `[unreadable]`
     is taken out;
     and any Ukrainian word in a value copied from a Russian form (or the reverse) means
     it was translated. Either sends the chunk back.
   - **Read one record per chunk against its reading copy:** the one its agent called
     hard, or the one with the most marks or the longest notes, not one you read in
     step 3. If a name, number or quoted inscription is plainly different from what you
     see, or the record does not follow the example's shape, send the chunk back with
     what you found. Do not correct it yourself.
   - **Scans in no record** (printed by `merge.py`): open each and confirm it is a cover,
     a blank or a continuation. A scan that holds a record goes back to an agent.
   - **Record numbers in order** (printed by `merge.py`): for every gap or repeat, look
     at the scans around it before reporting it as a gap in the book.
   - Each part's `checked` list says what its agent re-read at full size. Entries should
     name single places («№ 6: по батькові батька»). Fewer than about three entries per
     handwritten record, or entries as broad as «№ 6: зворот», mean the names were not
     checked one by one: send the chunk back asking for a crop of one or two lines per
     name.

8. **Finish.** Copy `W/crops/*/crops.jsonl` into `F/hand/crops.jsonl`, then delete `W`. Tell the user: the file; the number of records and of doubt
   marks (marks, not places: one hard inscription can carry several); gaps in the
   numbering and scans you could not place; and that the readings are unchecked until
   reviewed in the Reviewer app (open `F` in it).

9. **After the user has reviewed a book.** Their corrections are the best teacher: the
   review tool keeps the transcript as it was before in `F/.backup/`. Compare it with
   `F/t.json`, add the confirmed names and any new misreading to the place's
   `glossary.md` (`names.py` lists the names), add words that show a clerk's letter
   forms to the hand sheet (core), and add a rule here only when the same kind of
   correction was made many times in more than one place.

## What the transcript must be

- Only what the source says, in the source's own language and spelling, tidied only as
  the brief's Text section says. No conclusions about the family, no tree ids, no ★, no
  remarks about how the reading went.
- A doubt mark is for a reading that is really open. A common word, a place or a name
  from the glossary whose strokes fit is written plainly; fifty marks on «Сосидко» and
  «Домоткань» hide the five that matter.
- Doubt is marked in the text and nowhere else: `__word__` uncertain, `~~word~~` a guess
  from a few strokes, `[unreadable]` nothing readable. `merge.py` rejects `?`, `(?)`,
  `...`, `…` and «можливо». A second reading is not written down anywhere: in the six
  books reviewed together the reviewer deleted every one of some thirty «можливо …»
  remarks.

## Common mistakes

| Mistake | Instead |
|---|---|
| Transcribing the chunks yourself to save a dispatch | Agents read; you write one example record and check their work |
| Correcting an agent's reading by hand | Send it back with what you saw; it can crop the original |
| Dropping the example or the field conventions because they "are obvious" | Without them each agent invents its own date and name format |
| Three or four fields and a long `notes` | One field per box of the form; `notes` only for what has no box |
| Translating stock words (nationality, occupation) | They are source text in the source's language; only what the Text section lists is tidied |
| Marking every «Домоткань», «Сосидко», «украинка» as uncertain, or inventing «Соседно», «Теслинко», «Жижняк» | Give agents the glossary; a word whose strokes fit a listed one is written plainly |
| «лёгких» where the clerk wrote «льогких» | «ё» only where two dots stand over the letter |
| «на иждивении Колхозница», «справка вод», «рай ликцим»: a stock phrase read word by word into nonsense | The glossary lists the phrases whole; strokes that fit one are that phrase |
| A death dated 9 June registered 10 July | The months look alike; the three dates of an act lie a few days apart |
| An age of 22 for a death «от старческой дряхлости» | The 1940s clerks' 7 looks like 2: compare with the 7 in the year on the same sheet |
| «к-з Ч-Хлиб.», «Кз 30 иркутско», «колхоз "НКВД"» copied each its own way | One normal name per kolkhoz, from the glossary table |
| Copying «район В-Днепровс., область Днепропет» into `address` | The home address is written in full from the glossary |
| Recording the clerk's every slip: «(закреслено: …)», a name written twice, margin jottings | The clerk's own correction gives the final text only; legal corrections by a later hand are recorded |
| «Васил», «Кузма», «Домоткан»: the soft sign dropped | In cursive ь is a small hook after the letter; it is there on the crop. Step 7: look for names that normally have ь and are written without it, and send them back |
| Reading signatures, or writing «підпис: …» | Signatures are left out entirely, except witnesses' surnames in the documents box |
| «По батькові матері: можливо Олексіївна.», «Дата реєстрації в акті 29 лютого; такого дня немає» in `notes` | The mark in the field is all; a clear slip of the clerk gets «(sic!)» |
| «Бугай» for «Бут», «Ивашина» for «Івашина», «Олексіївна» for «Олексійовна» | The letters on the crop, not the commoner or more correct form |
| «Угорі справа пізнішим записом фіолетовим чорнилом, вісьмома рядками: …» | «На лицьовому боці: «…»»; reissue lines are dropped |
| «(закреслено: Костенко, надписано червоним: Баховец) Нина» | Child: «Баховец Любовь». Parent: «Костенко (пізніше: Баховец) Нина Андреевна» |
| «Я.Р. № 751389», «Яр № 751388» | «ЯР №751389» |
| «7 років, народився 9.03.1937» from a birth date in the age box | «народився 06.03.1944»: the date only, its year checked against the registration year |
| Treating a clean merge as done | Step 7: a first pass read only from the reading copies merges cleanly and is wrong |
| «№ 2180747», «УЖ № 516104» | No space after «№»: «№2180747» |
| Leaving `W` behind | Delete it; the disk is nearly full |
