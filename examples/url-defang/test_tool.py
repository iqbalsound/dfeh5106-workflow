import unittest

from tool import analyse


class TestTool(unittest.TestCase):
    def test_url_is_defanged(self):
        self.assertEqual(analyse("see https://example.com/a"), ["hxxps://example[.]com/a"])

    def test_clean_input_is_quiet(self):
        self.assertEqual(analyse("no links here"), [])


if __name__ == "__main__":
    unittest.main()
