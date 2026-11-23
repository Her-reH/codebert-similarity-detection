"""Unit tests for source transformations using tokenization only (no AST)."""
import io
import tokenize
import unittest

from ml.source_transformations import create_variants
from ml.preprocessing import preprocess


SAMPLE = '''import pandas as pd

price = 10
quantity = 3
total = price * quantity

if total > 0:
    print(total)
'''


def token_signature(source):
    """Return meaningful lexical tokens without parsing a syntax tree."""
    ignored = {
        tokenize.ENCODING,
        tokenize.ENDMARKER,
        tokenize.NEWLINE,
        tokenize.NL,
        tokenize.INDENT,
        tokenize.DEDENT,
        tokenize.COMMENT,
    }
    return [
        (item.type, item.string)
        for item in tokenize.generate_tokens(io.StringIO(source).readline)
        if item.type not in ignored
    ]


class SourceTransformationTests(unittest.TestCase):
    def test_all_variants_compile(self):
        for result in create_variants(SAMPLE).values():
            if result.changed:
                compile(result.source, "<variant>", "exec")

    def test_syntax_change_preserves_meaningful_token_stream(self):
        result = create_variants(SAMPLE)["syntax"]
        self.assertTrue(result.changed)
        self.assertEqual(token_signature(SAMPLE), token_signature(result.source))

    def test_format_change_preserves_meaningful_token_stream(self):
        result = create_variants(SAMPLE)["format"]
        self.assertTrue(result.changed)
        self.assertEqual(token_signature(SAMPLE), token_signature(result.source))

    def test_addition_is_only_appended_diagnostic(self):
        result = create_variants(SAMPLE)["addition"]
        self.assertTrue(result.changed)
        self.assertIn("Additional diagnostic output", result.source)
        self.assertIn('print("Source analysis completed")', result.source)
        self.assertTrue(result.source.startswith(SAMPLE))

    def test_format_variant_has_identical_preprocessed_stream(self):
        result = create_variants(SAMPLE)["format"]
        self.assertTrue(result.changed)
        self.assertEqual(preprocess(SAMPLE), preprocess(result.source))

    def test_comments_do_not_change_preprocessed_stream(self):
        self.assertEqual(preprocess(SAMPLE), preprocess(SAMPLE + "\n# extra comment\n"))

    def test_identifier_change_does_not_change_import_or_attribute(self):
        result = create_variants(SAMPLE)["identifier"]
        self.assertTrue(result.changed)
        self.assertIn("import pandas as pd", result.source)
        self.assertIn("renamed_", result.source)


if __name__ == "__main__":
    unittest.main()
