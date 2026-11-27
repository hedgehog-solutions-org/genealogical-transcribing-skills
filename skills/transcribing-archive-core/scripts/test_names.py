import unittest

from names import names

BOOK = {"records": [
    {"fields": {"deceased": "Тесленко Яков Константинович", "informant": "Тесленко Фадей Константинович, с. Домоткань"}},
    {"fields": {"child": "Дунай Володя", "father": "Иван", "mother": "Дунай Мария Ивановна, Русская, 25 років"}},
    {"fields": {"deceased": "__Перемитько__ Хома Антонович", "informant": "(закреслено: Казидуб) Хижняк Анна"}},
    {"fields": {"deceased": "Коваль Палагея Тимофеевна"}},
]}


IN_PARTS = {"parts": [
    {"records": [{"id": "a1", "fields": {"deceased": "Тесленко Яков Константинович"}}]},
    {"records": [{"id": "b1", "fields": {"child": "Дунай Володя"}},
                 {"id": "b2", "fields": {"deceased": "Коваль Палагея Тимофеевна"}}]},
]}


class NamesTest(unittest.TestCase):
    def test_reads_through_the_parts_and_takes_done_records_by_id(self):
        self.assertEqual(names(IN_PARTS, None)[0], {"Тесленко", "Дунай", "Коваль"})
        self.assertEqual(names(IN_PARTS, {"b1"})[0], {"Дунай"})
        self.assertEqual(names(IN_PARTS, {2})[0], {"Коваль"})  # a .done.json of positions

    def test_collects_names_of_done_records(self):
        surnames, given, patronymics = names(BOOK, {0, 1, 2})
        self.assertEqual(surnames, {"Тесленко", "Дунай"})
        self.assertEqual(given, {"Яков", "Фадей", "Володя", "Мария"})
        self.assertEqual(patronymics, {"Константинович", "Ивановна"})

    def test_none_means_every_record(self):
        self.assertIn("Коваль", names(BOOK, None)[0])

    def test_marked_and_corrected_values_are_skipped(self):
        surnames, given, _ = names(BOOK, {2})
        self.assertEqual((surnames, given), (set(), set()))


if __name__ == "__main__":
    unittest.main()
