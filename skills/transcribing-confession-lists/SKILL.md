---
name: transcribing-confession-lists
description: Use when asked to transcribe, parse or index scans of a сповідний розпис (сповідна відомість, исповѣдная роспись - a parish's yearly confession list of households, 18th-19th century, often in скоропис) into t.json, or to continue one that is partly transcribed. Not for a метрична книга (births, marriages, deaths) or a civil register, which have their own skills.
---

# Transcribing confession lists (сповідні розписи)

A сповідний розпис lists every household of a parish in one year: the head, then wife,
children, relatives and servants, each with an age and a mark of who was at confession.
It is the closest thing to a census the 18th century left, and one parish is usually a
few dozen pages inside a bound volume of a whole district.

The roles, scripts, steps, doubt marks, hand sheets and glossaries are in
`transcribing-archive-core`: **read its SKILL.md first** (`C` is its folder: `transcribing-archive-core`, beside this
skill's own folder). This skill
adds what a confession list needs. `M` is this skill's folder (the one this file is in), `F` the folder of scans.

## The shape

- **One record per двір**: the head in `head`, everyone else in `members` in the order
  written. Never one record per person. The parish heading, the summary table and the
  closing statement are records too, with no `no`.
- `type` of every record is `other`; `year` is the year of the list. Name the part in
  `book.json`: `"part": {"id": "households", "title": "Двори"}`.
- Fields: `head`: Голова двору / Head of household; `members`: Домашні / Household
  members; `estate`: Стан / Estate; `confession`: Сповідь / Confession; `notes`:
  Примітки / Notes. What goes in each is written out in `M/chunk-agent.md`.
- The book `id` is the archive file (`tsdiak-990-1-291`); `title` «Сповідний розпис,
  1758 р.»; `description` names the volume and says which parish of it is transcribed.

## Steps that differ from the core

1. **Find the parish inside the volume.** The user usually names a range of scans. Open
   the first: the parish begins with a heading of several lines («Роспись Епархіи … церкви
   … 1758 года»), often on the right page while the left page ends another parish. Open
   the last: after the last household come a summary table (people by estate and by
   confession, with totals) and a closing statement with the clergy's attestations, which
   may stand on the scan after the range.
2. **One spread per chunk, read by `opus` agents** (the core says why). Run `prepare.py --overview`, write the groups file (films of
   these volumes hold every spread two or three times), prepare again with `--groups` and
   `--chunk 1`. A spread holds seven to twelve households, about thirty people.
3. **Start with one or two spreads and stop for review.** The first review of a hand
   teaches more than any brief: it gives the surname list, the clerk's spellings and the
   first hand sheet. Then continue with `merge.py --append`.
4. **The brief** is `M/chunk-agent.md` with its slots filled, written to `F/brief.md`.
   `M/example-brief.md` is a real one after three review rounds. Give it:
   - the columns of this book's table and the estate headings seen so far;
   - the hand sheet (`F/hand/`, or one from `C/hands/` of the same scribe or script) and
     the general letter table `C/hands/skoropys-general.jpg`;
   - from the place's `glossary-church.md`: confirmed surnames, the clerk's spellings of
     common names, relation words, the pairs of shapes that were confused;
   - two or three reviewed households as the example.
5. **Checks on each chunk** (crop two bands of its scan yourself):
   - **Running numbers.** Males and females are each numbered through the parish. Ask
     every agent for its first and last numbers and join them across chunks; the last
     ones must equal the «всего» of the summary table. A gap is a skipped line.
   - **A household number read wrong** (1 and 4, 3 and 5 look alike): the numbers go up by
     one across chunks, so «141» after «143» is «144».
   - **Common names put in place of the ink**: «Елена» for «Улияна», «Дмитрій» for
     «Тимофей», «Швецъ» for «Ткачъ», «-енко» for «-ецъ». These come unmarked. Send the
     chunk back when one unmarked name differs on your crop.
   - **A given name that ends like a patronymic** («Иванов, 11») is a misread ending.
   - **Letters of the old alphabet**: ѳ and ф are different letters and both occur
     («Ѳедоръ», «Федоровъ»); so are И and І, «-ій» and «-ѣй», «Ѳедоръ» and «Ѳеодоръ»,
     «Ана» and «Анна». The reviewer corrects each one, and no reader gets them all:
     ask for them on tight crops when you send a chunk back.
   - **«вдовъ» / «вдова» after the surname** is easily lost or fused with it.
   - **A sub-heading at the end of a line** («зять ихъ») belongs to the next line.
   - **Ages against the family**: a child of «1» with no «за малолѣтствомъ» note, a
     mother younger than her child. Mark, do not correct.
6. **The clerk's own slips are copied, not repaired**: a household number written twice
   (the second gets `no` «двір 193 (повторно)» so the two can be told apart), a number
   left out, a block of people copied twice. Report each to the user.
7. **The summary table** is one record: its title as written, then each row as «label:
   numbers with the column each stands in, in your own short Ukrainian words». **The
   closing statement** is one record: read it yourself at full size, it is a formula
   («Сверхъ вишше писанного … прописаннихъ и утаеннихъ дворовъ не имѣется …») and agents
   guess at it.
8. **Confession notes** in the file: all children of a household under one «за
   малолѣтствомъ» note share one phrase ending «не были».

## Text conventions

| | |
|---|---|
| Letters | ѣ, і, ѳ, ъ kept; ω→о, ѕ→з, ꙋ and оу→у, ѧ and ꙗ→я, ѯ→кс, ѱ→пс, є→е |
| Superscript letters | brought down into the line, no brackets; no «ъ» added after a lifted last letter |
| Words under titlo | written out: «стго» is «святаго», «іерей», «церкви» |
| Names | the clerk's spelling in each place: «Даніло» beside «Данило», «Иоанъ» beside «Іоанъ» |
| Ages | a bare number after the name: «Марія Стефановна, 49» |
| Numbers | Cyrillic letter-numerals and Arabic digits both written as Arabic digits |
| Left out | catchwords at the foot of a page, page totals, running numbers of people, signatures' flourishes |

The source's language is never changed: no modern spelling, no «Іван» for «Іоаннъ».

## Common mistakes

| Mistake | Instead |
|---|---|
| One record per person | One record per двір |
| Sonnet readers for скоропис | Opus (see the core): about a third of the wrong names |
| Stopping at the last household | The summary table and the closing statement belong to the parish |
| Renumbering a household the clerk numbered twice | Copy, label «(повторно)», report |
| Splitting unnumbered families into households | They belong to the numbered household above |
| «Феодосія» because «Федоровъ» had ф | Each word has the letter that stands in it; mark what is unusual |
| Transcribing the whole parish before any review | Two spreads, review, hand sheet, then the rest |
