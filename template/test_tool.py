import unittest

from tool import analyse


class TestTool(unittest.TestCase):
    def test_bad_input_is_reported(self):
        # Replace with a line your tool must report.
        self.assertTrue(analyse("REPLACE ME WITH BAD INPUT"))

    def test_clean_input_is_quiet(self):
        self.assertEqual(analyse(""), [])


if __name__ == "__main__":
    unittest.main()
