
import unittest

from tools.text_utils import (
    word_count,
    reverse_text,
    slugify,
    normalize_spaces
)


class TestTextUtils(unittest.TestCase):

    def test_word_count(self):
        self.assertEqual(word_count("Hello World"), 2)

    def test_reverse_text(self):
        self.assertEqual(reverse_text("GitHub"), "buHtiG")

    def test_slugify(self):
        self.assertEqual(
            slugify("Developer Toolkit"),
            "developer-toolkit"
        )

    def test_normalize_spaces(self):
        self.assertEqual(
            normalize_spaces("Hello   World"),
            "Hello World"
        )


if __name__ == "__main__":
    unittest.main()
