"""Checks for read_date.py. Run with: python3 -m unittest"""
import unittest

from read_date import in_english, read_date


class ReadDateTest(unittest.TestCase):
    def test_month_name(self):
        self.assertEqual(read_date("1923. május 14."), (1923, 5, 14))
        self.assertEqual(in_english("1923. május 14."), "14 May 1923")

    def test_roman_month(self):
        self.assertEqual(read_date("1923. V. 14."), (1923, 5, 14))
        self.assertEqual(read_date("1901. XII. 2."), (1901, 12, 2))

    def test_number_month(self):
        self.assertEqual(read_date("1923.05.14."), (1923, 5, 14))

    def test_short_month_and_day_ending(self):
        self.assertEqual(read_date("1899. szept. 3-án"), (1899, 9, 3))

    def test_long_formal_form(self):
        self.assertEqual(read_date("1923. évi május hó 14. napján"), (1923, 5, 14))

    def test_capital_letters(self):
        self.assertEqual(read_date("1923. MÁJUS 14."), (1923, 5, 14))

    def test_only_year_and_month(self):
        self.assertEqual(read_date("1923. május"), (1923, 5, None))
        self.assertEqual(in_english("1923. május"), "May 1923")

    def test_only_year(self):
        self.assertEqual(read_date("1923"), (1923, None, None))
        self.assertEqual(in_english("1923"), "1923")

    def test_not_a_date(self):
        self.assertIsNone(read_date("hello"))
        self.assertIsNone(in_english(""))

    def test_impossible_day(self):
        self.assertIsNone(read_date("1923. február 30."))


if __name__ == "__main__":
    unittest.main()
