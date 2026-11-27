import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge  # noqa: E402
import split_parts  # noqa: E402
from validate import validate_book  # noqa: E402

HEADER = {
    "id": "t-1", "place": "Домоткань",
    "archive": {"name": "ДАДнО", "fonds": "Р-6508", "inventory": "14", "file": "164"},
    "title": "Тест", "description": "Книга для перевірок.",
    "authors": [{"name": "Olena Example", "email": "olena@example.org"}], "license": "CC-BY-4.0",
    "yearFrom": 1946, "yearTo": 1946,
    "fields": [{"key": "child", "label": {"uk": "Дитина", "en": "Child"}},
               {"key": "notes", "label": {"uk": "Примітки", "en": "Notes"}}],
}
A, B, C, D = "120645240_00316", "120645240_00317", "120645240_00318", "120645240_00319"


def record(scans, **extra):
    base = {"type": "birth", "year": 1946, "no": "1", "scans": scans, "fields": {"child": "Дунай __Володя__"}}
    base.update(extra)
    return base


class MergeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        (self.work / "parts").mkdir()
        self.chunks = [{"n": 1, "scans": [A, B], "next": C, "part": "parts/001.json"},
                       {"n": 2, "scans": [C, D], "next": None, "part": "parts/002.json"}]
        (self.work / "chunks.json").write_text(json.dumps(self.chunks))
        (self.work / "book.json").write_text(json.dumps(HEADER, ensure_ascii=False))
        self.part(1, [record([A, B])], {A: "акт 1, лицьовий", B: "акт 1, зворот"})
        self.part(2, [record([C, D], no="2")], {C: "акт 2, лицьовий", D: "акт 2, зворот"})

    def part(self, n, records, coverage, checked=("акт: по батькові батька",)):
        (self.work / "parts" / f"{n:03d}.json").write_text(
            json.dumps({"records": records, "coverage": coverage, "checked": list(checked)},
                       ensure_ascii=False))

    def problems(self):
        return merge.collect(self.work)[1]

    def test_clean_parts_merge_in_order(self):
        book, problems = merge.collect(self.work)
        self.assertEqual(problems, [])
        (part,) = book["parts"]
        self.assertEqual([r["no"] for r in part["records"]], ["1", "2"])
        self.assertEqual(list(book)[-3:], ["createdAt", "updatedAt", "parts"])
        self.assertEqual(list(part), ["id", "title", "status", "fields", "records"])
        self.assertEqual((part["id"], part["title"], part["status"]), ("births", "Народження", "draft"))
        self.assertEqual(part["fields"], HEADER["fields"])
        ids = [r["id"] for r in part["records"]]
        self.assertEqual(len(set(ids)), 2)
        for record_id in ids:
            self.assertRegex(record_id, r"^[a-z0-9]{12}$")
        self.assertEqual(validate_book(book), [])

    def test_the_header_may_name_the_part(self):
        header = dict(HEADER, part={"id": "households", "title": "Двори"})
        (self.work / "book.json").write_text(json.dumps(header, ensure_ascii=False))
        book, problems = merge.collect(self.work)
        self.assertEqual(problems, [])
        self.assertEqual((book["parts"][0]["id"], book["parts"][0]["title"]), ("households", "Двори"))
        self.assertNotIn("part", book)
        today = merge.time.strftime("%Y-%m-%d")
        self.assertEqual((book["createdAt"], book["updatedAt"]), (today, today))

    def test_dates_in_the_header_are_kept(self):
        header = dict(HEADER, createdAt="2026-11-01", updatedAt="2026-11-02")
        (self.work / "book.json").write_text(json.dumps(header, ensure_ascii=False))
        book, _ = merge.collect(self.work)
        self.assertEqual((book["createdAt"], book["updatedAt"]), ("2026-11-01", "2026-11-02"))
        self.assertEqual(list(book["parts"][0]["records"][0]), ["id", "type", "year", "no", "scans", "fields"])

    def test_missing_part(self):
        (self.work / "parts" / "002.json").unlink()
        self.assertIn("chunk 2: no chunk file parts/002.json", self.problems())

    def test_part_is_not_json(self):
        (self.work / "parts" / "001.json").write_text("```json\n[]\n```")
        self.assertTrue(any(p.startswith("chunk 1: not valid JSON") for p in self.problems()))

    def test_every_scan_must_be_covered(self):
        self.part(1, [record([A, B])], {A: "акт 1"})
        self.assertIn(f"chunk 1: scan {B} is missing from coverage", self.problems())

    def test_scan_outside_the_chunk(self):
        self.part(2, [record([C, "120645240_00999"], no="2")], {C: "x", D: "y"})
        self.assertTrue(any("120645240_00999 is not in this chunk" in p for p in self.problems()))

    def test_record_may_run_onto_the_next_scan(self):
        self.part(1, [record([B, C])], {A: "обкладинка", B: "акт 1"})
        self.part(2, [], {C: "продовження акта 1", D: "порожня"})
        self.assertEqual(self.problems(), [])

    def test_record_must_start_in_its_own_chunk(self):
        self.part(1, [record([C])], {A: "x", B: "y"})
        self.assertTrue(any("must start on a scan of this chunk" in p for p in self.problems()))

    def test_record_shape(self):
        cases = {
            "unknown keys: surname": record([A], surname="x"),
            "type 'baptism'": record([A], type="baptism"),
            "year 1950 is outside 1946–1946": record([A], year=1950),
            "no scans": record([]),
            "field 'father' is not declared": record([A], fields={"child": "x", "father": "y"}),
            "first field 'child' is empty": record([A], fields={"notes": "y"}),
            "field 'notes' is empty: leave it out": record([A], fields={"child": "x", "notes": " "}),
            "markdown in field 'child'": record([A], fields={"child": "**Дунай** Володя"}),
            "family-tree reference in field 'notes'": record([A], fields={"child": "x", "notes": "див. I500392"}),
            "no must be text": record([A], no=1),
        }
        for message, bad in cases.items():
            self.part(1, [bad], {A: "x", B: "y"})
            self.assertTrue(any(message in p for p in self.problems()), f"{message!r} not in {self.problems()}")

    def test_records_need_places_checked_at_full_size(self):
        self.part(1, [record([A, B])], {A: "x", B: "y"}, checked=())
        self.assertTrue(any('chunk 1: "checked" is empty' in p for p in self.problems()))
        self.part(1, [], {A: "обкладинка", B: "порожня"}, checked=())
        self.assertEqual(self.problems(), [])

    def test_doubt_written_without_markers(self):
        for text in ("Слабко(?)", "Слабко?", "38? р.", "Исправлено ... 1951", "Черн…",
                     "По батькові: можливо Вакулович."):
            self.part(1, [record([A], fields={"child": text})], {A: "x", B: "y"})
            self.assertTrue(any("doubt must use the markers" in p for p in self.problems()), text)
        self.part(1, [record([A], fields={"child": "__Слабко__ і ~~Черн~~, [unreadable]"})], {A: "x", B: "y"})
        self.assertEqual(self.problems(), [])

    def test_numbers_in_order(self):
        self.assertEqual(merge.numbers(merge.collect(self.work)[0]), "1, 2")

    def test_write_replaces_its_own_untouched_output(self):
        out = self.work / "t.json"
        book = merge.collect(self.work)[0]
        merge.write(book, out, self.work)
        book["parts"][0]["records"].pop()
        merge.write(book, out, self.work)
        self.assertEqual(len(json.loads(out.read_text())["parts"][0]["records"]), 1)
        out.write_text(out.read_text().replace("Володя", "Вова"))  # edited by a person
        with self.assertRaises(SystemExit):
            merge.write(book, out, self.work)

    def test_same_record_from_two_chunks(self):
        self.part(2, [record([C, D], no="2"), record([C, D], no="2")], {C: "x", D: "y"})
        self.assertTrue(any("duplicates" in p for p in self.problems()))

    def test_report_lists_scans_in_no_record(self):
        self.part(1, [record([B, C])], {A: "обкладинка", B: "акт 1"})
        self.part(2, [], {C: "продовження акта 1", D: "порожня"})
        book = merge.collect(self.work)[0]
        self.assertEqual(merge.scans_without_records(self.work, book),
                         [(A, "обкладинка"), (D, "порожня")])

    def test_write_refuses_to_replace_a_book(self):
        out = self.work / "t.json"
        out.write_text("{}")
        with self.assertRaises(SystemExit):
            merge.write(merge.collect(self.work)[0], out, self.work)
        self.assertEqual(out.read_text(), "{}")

    def test_write_format(self):
        out = self.work / "t.json"
        book = merge.collect(self.work)[0]
        merge.write(book, out, self.work)
        self.assertEqual(out.read_text(encoding="utf-8"),
                         json.dumps(book, ensure_ascii=False, indent=2) + "\n")

    def test_output_must_be_named_t_json(self):
        book = merge.collect(self.work)[0]
        with self.assertRaises(SystemExit):
            merge.write(book, self.work / "other.json", self.work)


class SplitTest(unittest.TestCase):
    L = staticmethod(lambda key, uk, en: {"key": key, "label": {"uk": uk, "en": en}})

    def book(self):
        fields = [self.L("person", "Особа", "Person"), self.L("born", "Дата народження", "Date of birth"),
                  self.L("bride", "Наречена", "Bride"), self.L("cause", "Причина", "Cause"),
                  self.L("notes", "Примітки", "Notes")]

        def rec(n, kind, year, **values):
            return {"id": f"r{n:011d}", "type": kind, "year": year, "no": str(n), "scans": [A], "fields": values}

        return {"spec": "1.0", "id": "t-1", "place": "Домоткань", "title": "Тест", "description": "Книга.",
                "yearFrom": 1919, "yearTo": 1921, "authors": HEADER["authors"], "license": "CC-BY-4.0",
                "createdAt": "2026-11-25", "updatedAt": "2026-11-25",
                "parts": [{"id": "records", "title": "Записи", "status": "draft", "fields": fields, "records": [
                    rec(1, "birth", 1919, person="Пелагія", born="03.05.1919"),
                    rec(2, "other", 1921, person="Рішення суду", notes="вклеєно"),
                    rec(3, "marriage", 1919, person="Иванъ Лобовко", bride="Анна"),
                    rec(4, "death", 1920, person="Анна Сизенко", cause="тиф"),
                    rec(5, "birth", 1920, person="Марія"),
                ]}]}

    def test_three_parts_with_their_own_fields_and_the_same_records(self):
        book = self.book()
        result = split_parts.split(book)
        self.assertEqual(validate_book(result), [])
        births, marriages, deaths = result["parts"]
        self.assertEqual([(p["id"], p["title"]) for p in result["parts"]],
                         [("births", "Народження"), ("marriages", "Шлюби"), ("deaths", "Смерті")])
        self.assertEqual([f["key"] for f in births["fields"]], ["child", "born", "notes"])
        self.assertEqual([f["key"] for f in marriages["fields"]], ["groom", "bride"])
        self.assertEqual([f["key"] for f in deaths["fields"]], ["deceased", "cause"])
        self.assertEqual([r["id"][-1] for r in births["records"]], ["1", "2", "5"])  # the court decision stays with the births
        self.assertEqual(births["records"][0]["fields"], {"child": "Пелагія", "born": "03.05.1919"})
        self.assertEqual(marriages["records"][0]["fields"], {"groom": "Иванъ Лобовко", "bride": "Анна"})
        ids = sorted(r["id"] for p in result["parts"] for r in p["records"])
        self.assertEqual(ids, sorted(r["id"] for r in book["parts"][0]["records"]))  # every record, its id kept
        self.assertNotIn("yearFrom", births)  # the births cover the book's years
        self.assertEqual((marriages["yearFrom"], marriages["yearTo"]), (1919, 1919))
        self.assertEqual((deaths["yearFrom"], deaths["yearTo"]), (1920, 1920))
        self.assertEqual(list(marriages)[:4], ["id", "title", "yearFrom", "yearTo"])

    def test_refuses_a_book_already_in_parts_or_starting_with_other(self):
        with self.assertRaises(SystemExit):
            split_parts.split(split_parts.split(self.book()))
        book = self.book()
        book["parts"][0]["records"][0]["type"] = "other"
        with self.assertRaises(SystemExit):
            split_parts.split(book)

    def test_cli_rewrites_the_file_in_place_with_a_backup(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "t.json"
            path.write_text(json.dumps(self.book(), ensure_ascii=False), encoding="utf-8")
            (Path(folder) / ".done.json").write_text('["r00000000003"]')
            argv, sys.argv = sys.argv, ["split_parts.py", folder]
            try:
                self.assertEqual(split_parts.main(), 0)
            finally:
                sys.argv = argv
            self.assertEqual(len(json.loads(path.read_text(encoding="utf-8"))["parts"]), 3)
            self.assertEqual(len(list((Path(folder) / ".backup").glob("t.*.before-split.json"))), 1)
            self.assertEqual((Path(folder) / ".done.json").read_text(), '["r00000000003"]')  # ticks are by id
            self.assertEqual(sorted(p.name for p in Path(folder).iterdir()), [".backup", ".done.json", "t.json"])


class AppendTest(MergeTest):
    def test_append_keeps_the_old_records_and_makes_a_backup(self):
        folder = self.work / "book"
        folder.mkdir()
        out = folder / "t.json"
        old = self.book(createdAt="2020-01-01", updatedAt="2020-01-02", parts=[{
            "id": "births", "title": "Народження", "status": "done", "fields": HEADER["fields"],
            "records": [dict(record([A], no="0"), id="old000000001")]}])
        out.write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
        book, problems = merge.collect(self.work)
        self.assertEqual(problems, [])
        whole = merge.append(book, out)
        (part,) = whole["parts"]
        self.assertEqual([r["no"] for r in part["records"]], ["0", "1", "2"])
        self.assertEqual(part["records"][0]["id"], "old000000001")  # an old record keeps its id
        self.assertEqual(len({r["id"] for r in part["records"]}), 3)
        self.assertEqual((part["status"], whole["createdAt"]), ("draft", "2020-01-01"))  # unchecked records came
        self.assertEqual(validate_book(whole), [])
        self.assertEqual(len(list((folder / ".backup").glob("t.*.json"))), 1)
        with self.assertRaises(SystemExit):
            merge.append(book, out)

    def book(self, **changes):
        book = {"spec": "1.0", **{k: v for k, v in HEADER.items() if k != "fields"}}
        book.update(changes)
        return book

    def test_append_to_a_split_book_puts_each_record_in_its_part(self):
        fields = [{"key": "person", "label": {"uk": "Особа", "en": "Person"}},
                  {"key": "bride", "label": {"uk": "Наречена", "en": "Bride"}},
                  {"key": "cause", "label": {"uk": "Причина", "en": "Cause"}}]
        (self.work / "book.json").write_text(json.dumps(dict(HEADER, fields=fields), ensure_ascii=False))
        self.part(1, [record([A, B], fields={"person": "Дунай Володя"}),
                      record([B], no="7", type="death", fields={"person": "Коваль Яков", "cause": "тиф"})],
                  {A: "x", B: "y"})
        self.part(2, [record([C, D], no="2", type="marriage", fields={"person": "Бугай Иван", "bride": "Анна"})],
                  {C: "x", D: "y"})
        child = {"key": "child", "label": {"uk": "Дитина", "en": "Child"}}
        dead = {"key": "deceased", "label": {"uk": "Померлий", "en": "Deceased"}}
        old = self.book(createdAt="2020-01-01", updatedAt="2020-01-02", parts=[
            {"id": "births", "title": "Народження", "status": "done", "fields": [child],
             "records": [dict(record([A], no="0", fields={"child": "Стадник Виктор"}), id="old000000001")]},
            {"id": "deaths", "title": "Смерті", "yearFrom": 1946, "yearTo": 1946, "status": "done", "fields": [dead],
             "records": [dict(record([A], no="5", type="death", fields={"deceased": "Хижняк Анна"}), id="old000000002")]},
        ])
        folder = self.work / "book"
        folder.mkdir()
        out = folder / "t.json"
        out.write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
        book, problems = merge.collect(self.work)
        self.assertEqual(problems, [])
        whole = merge.append(book, out)
        self.assertEqual(validate_book(whole), [])
        by_id = {part["id"]: part for part in whole["parts"]}
        self.assertEqual(list(by_id), ["births", "deaths", "marriages"])
        self.assertEqual([r["fields"] for r in by_id["births"]["records"]],
                         [{"child": "Стадник Виктор"}, {"child": "Дунай Володя"}])
        self.assertEqual([r["fields"] for r in by_id["deaths"]["records"]],
                         [{"deceased": "Хижняк Анна"}, {"deceased": "Коваль Яков", "cause": "тиф"}])
        self.assertEqual([f["key"] for f in by_id["deaths"]["fields"]], ["deceased", "cause"])  # a new column
        self.assertEqual([r["fields"] for r in by_id["marriages"]["records"]], [{"groom": "Бугай Иван", "bride": "Анна"}])
        self.assertEqual([p["status"] for p in whole["parts"]], ["draft", "draft", "draft"])

    def test_append_refuses_a_file_from_before_spec_1(self):
        folder = self.work / "book"
        folder.mkdir()
        out = folder / "t.json"
        out.write_text(json.dumps(dict(HEADER, status="done", records=[]), ensure_ascii=False), encoding="utf-8")
        with self.assertRaises(SystemExit) as caught:
            merge.append(merge.collect(self.work)[0], out)
        self.assertIn("migrate.py", str(caught.exception))

    def test_append_needs_a_book(self):
        book, _ = merge.collect(self.work)
        with self.assertRaises(SystemExit):
            merge.append(book, self.work / "t.json")

    def test_second_photograph_is_not_cited(self):
        self.chunks[0]["duplicates"] = {B: A}
        self.chunks[0]["scans"] = [A]
        (self.work / "chunks.json").write_text(json.dumps(self.chunks))
        self.part(1, [record([A, B])], {A: "акт 1"})
        self.assertTrue(any("second photograph" in p for p in self.problems()), self.problems())


if __name__ == "__main__":
    unittest.main()
