"""Checks for name_variants.py. Run with: python3 -m unittest"""
import unittest

from name_variants import variants, without_accents


class VariantsTest(unittest.TestCase):
    def test_typed_spelling_comes_first(self):
        self.assertEqual(variants("weisz")[0], "Weisz")

    def test_sz_and_ss(self):
        self.assertEqual(variants("Weisz"), ["Weisz", "Weiss", "Veisz", "Veiss"])
        self.assertIn("Grosz", variants("Gross"))

    def test_old_cz_spelling(self):
        self.assertIn("Miskolc", variants("Miskolcz"))
        self.assertIn("Rácz", variants("Rác"))

    def test_german_and_hungarian_spelling(self):
        spellings = variants("Schwartz")
        self.assertIn("Schwarcz", spellings)
        self.assertIn("Svarc", spellings)

    def test_double_n_and_th(self):
        self.assertIn("Friedman", variants("Friedmann"))
        self.assertIn("Tót", variants("Tóth"))

    def test_y_and_i_at_the_end(self):
        self.assertIn("Kállai", variants("Kállay"))
        self.assertIn("Kállay", variants("Kállai"))

    def test_y_stays_after_g_l_n_t(self):
        self.assertEqual(variants("Nagy"), ["Nagy"])

    def test_spellings_without_accents_are_added(self):
        self.assertEqual(without_accents("Kovács"), "Kovacs")
        self.assertIn("Kovacs", variants("Kovács"))
        self.assertIn("Tot", variants("Tóth"))

    def test_cs_is_not_changed(self):
        self.assertNotIn("Kovácsz", variants("Kovács"))
        self.assertNotIn("Kováczs", variants("Kovács"))

    def test_no_repeats(self):
        spellings = variants("Schwartz")
        self.assertEqual(len(spellings), len(set(spellings)))

    def test_empty_name(self):
        self.assertEqual(variants("   "), [])


if __name__ == "__main__":
    unittest.main()
