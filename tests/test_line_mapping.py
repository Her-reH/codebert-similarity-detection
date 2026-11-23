"""Regression tests for source preprocessing and original-line evidence mapping.

Run from the project root with:
    python -m unittest tests.test_line_mapping -v
"""
import unittest

from ml.linecover import (
    common_evidence_signatures,
    evidence_line_signatures,
    matched_line_groups,
)
from ml.preprocessing import PREPROCESS_VERSION, preprocess


class LineMappingTests(unittest.TestCase):
    def test_docstrings_are_excluded_from_line_evidence_without_changing_source_line_ids(self):
        source = '''"""Module documentation"""\n\ndef calculate(left, right):\n    """Function documentation"""\n    result = left + right  # inline comment\n    return result\n'''
        processed = preprocess(source)
        self.assertNotIn("Module documentation", processed)
        self.assertNotIn("Function documentation", processed)
        self.assertNotIn("inline comment", processed)
        self.assertEqual(
            [line for line, _ in evidence_line_signatures(source)],
            [3, 5, 6],
        )
        self.assertEqual(PREPROCESS_VERSION, "token_normalization_quote")

    def test_identifier_renaming_maps_both_original_line_numbers(self):
        source_a = '''"""A docs"""\ndef sum_values(left, right):\n    total = left + right\n    return total\n'''
        source_b = '''# B comment\ndef add(first, second):\n    result=first+second\n    return result\n'''
        result = matched_line_groups(source_a, source_b)
        self.assertEqual(
            [(row["file_a_line"], row["file_b_line"]) for row in result["line_pairs"]],
            [(2, 2), (3, 3), (4, 4)],
        )
        self.assertEqual(
            result["match_ranges"][0]["file_a"],
            {"start_line": 2, "end_line": 4},
        )
        self.assertEqual(
            result["match_ranges"][0]["file_b"],
            {"start_line": 2, "end_line": 4},
        )

    def test_whitespace_and_comments_do_not_break_exact_matches(self):
        source_a = "def f(x):\n    value = x + 2\n    return value\n"
        source_b = "# header\ndef f(x):  \n\tvalue=x+2  # comment\n\treturn value\n"
        result = matched_line_groups(source_a, source_b)
        self.assertEqual(len(result["exact_a"]), 3)
        self.assertEqual(
            result["match_ranges"][0],
            {
                "file_a": {"start_line": 1, "end_line": 3},
                "file_b": {"start_line": 2, "end_line": 4},
                "match_type": "exact",
                "similarity": 100.0,
            },
        )

    def test_common_template_lines_are_not_highlighted(self):
        corpus = [
            "def a(x):\n    return len(x)\n    total = sum(x)\n",
            "def b(y):\n    return len(y)\n    total = max(y)\n",
            "def c(z):\n    return len(z)\n    total = min(z)\n",
            "def d(w):\n    return len(w)\n    total = sorted(w)\n",
        ]
        common = common_evidence_signatures(corpus)
        result = matched_line_groups(corpus[0], corpus[1], common)
        self.assertEqual(result["common_a"], [1, 2])
        self.assertEqual(result["common_b"], [1, 2])
        self.assertEqual(result["line_pairs"], [])
        self.assertEqual(result["coverage_a"], 0.0)
        self.assertEqual(result["coverage_b"], 0.0)

    def test_near_match_requires_raw_token_similarity(self):
        unrelated_a = 'orders.loc[rs.choice(order_count, 10, replace=False), "unit_price"] = np.nan\n'
        unrelated_b = 'energy.loc[rng.choice(samples, 6, replace=False), "outside_temp"] = np.nan\n'
        result = matched_line_groups(unrelated_a, unrelated_b)
        self.assertEqual(result["line_pairs"], [])

        close_a = "result = calculate_score(items, scale=1.0)\n"
        close_b = "result = calculate_score(items, scale=1.1)\n"
        near = matched_line_groups(close_a, close_b)
        self.assertEqual(len(near["line_pairs"]), 1)
        self.assertEqual(near["line_pairs"][0]["match_type"], "near")

    def test_common_imports_are_kept_as_evidence(self):
        source_a = "from sklearn.metrics import accuracy_score\nvalue = 1\n"
        source_b = "from sklearn.metrics import accuracy_score\nvalue = 2\n"
        common = common_evidence_signatures([source_a, source_b])
        self.assertFalse(any(item.startswith("IMPORT|") for item in common))
        result = matched_line_groups(source_a, source_b, common)
        self.assertIn(1, result["exact_a"])
        self.assertIn(1, result["exact_b"])

    def test_imports_split_across_lines_match_grouped_import_without_ast(self):
        source_a = "from sklearn.metrics import accuracy_score\nfrom sklearn.metrics import classification_report\nfrom sklearn.metrics import confusion_matrix\n"
        source_b = "from sklearn.metrics import (\n    accuracy_score,\n    classification_report,\n    confusion_matrix\n)\n"
        result = matched_line_groups(source_a, source_b)
        matched = {(item["file_a_line"], item["file_b_line"]) for item in result["line_pairs"]}
        self.assertEqual(matched, {(1, 2), (2, 3), (3, 4)})



class QuoteStyleTests(unittest.TestCase):
    def test_single_and_double_quotes_match(self):
        from ml.linecover import matched_line_groups
        a = 'def main():\n    print("halo dunia", 1)\n\nif __name__ == "__main__":\n    main()\n'
        b = "def main():\n    print('halo dunia', 1)\n\nif __name__ == '__main__':\n    main()\n"
        evidence = matched_line_groups(a, b)
        self.assertEqual(evidence["coverage_a"], 100.0)
        self.assertEqual(evidence["coverage_b"], 100.0)


if __name__ == "__main__":
    unittest.main()
