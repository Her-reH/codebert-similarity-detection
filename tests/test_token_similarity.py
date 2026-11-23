"""Regression tests for the current token-only similarity implementation."""
import unittest

from ml.similarity import _score_tokens, display_similarity_metrics, transformation_metrics


class TokenSimilarityTests(unittest.TestCase):
    def test_comments_and_layout_do_not_change_token_stream(self):
        first = "x = 10\nprint(x)\n"
        second = "x=10  # comment\n\nprint( x )\n"
        self.assertEqual(_score_tokens(first), _score_tokens(second))

    def test_identifier_renaming_is_normalized_but_literals_are_preserved(self):
        first = 'def load_data(student_name):\n    return pd.read_csv(student_name, sep=",")\n'
        second = 'def get_rows(person):\n    return pd.read_csv(person, sep=",")\n'
        tokens_a = _score_tokens(first)
        tokens_b = _score_tokens(second)
        self.assertEqual(tokens_a, tokens_b)
        self.assertIn("<STRING:','>", tokens_a)

    def test_changed_string_literal_changes_similarity(self):
        first = 'result = load_data("students.csv")\n'
        second = 'result = load_data("weather.csv")\n'
        jaccard, containment, sequence = display_similarity_metrics(first, second)
        self.assertLess(jaccard, 1.0)
        self.assertLess(containment, 1.0)
        self.assertLess(sequence, 1.0)

    def test_transformation_metrics_report_identifier_and_format_signals(self):
        first = "def calculate(values):\n    total = sum(values)\n    return total\n"
        renamed = "def compute(items):\n    result = sum(items)\n    return result\n"
        metrics = transformation_metrics(first, renamed)
        self.assertGreaterEqual(metrics["identifier_normalized_sequence"], 95.0)
        self.assertLessEqual(metrics["format_similarity"], 100.0)


if __name__ == "__main__":
    unittest.main()
