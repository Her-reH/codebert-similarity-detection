import unittest

from ml.linecover import evidence_statements, matched_line_groups


def semantic_lines(source):
    return {line for item in evidence_statements(source) for line in item.lines}


class StructuralOnlyLineEvidenceTests(unittest.TestCase):
    def test_closing_parenthesis_is_not_independent_evidence(self):
        source = 'score = (\n    frame["grade"] * 20\n)\n'
        statements = evidence_statements(source)
        self.assertEqual(len(statements), 1)
        self.assertEqual((statements[0].start, statements[0].end), (1, 3))
        self.assertEqual(semantic_lines(source), {1, 2})

    def test_closing_bracket_comma_is_not_independent_evidence(self):
        source = 'values = [\n    10,\n]\n'
        self.assertEqual(semantic_lines(source), {1, 2})

    def test_matched_lines_never_include_punctuation_only_lines(self):
        source_a = 'result = (\n    data["x"] + 1\n)\n'
        source_b = 'output = (\n    table["x"] + 1\n)\n'
        evidence = matched_line_groups(source_a, source_b)
        lines_a = source_a.splitlines()
        lines_b = source_b.splitlines()
        self.assertTrue(evidence["line_pairs"])
        for pair in evidence["line_pairs"]:
            for line in pair["file_a_lines"]:
                self.assertTrue(any(ch.isalnum() or ch == "_" for ch in lines_a[line - 1]))
            for line in pair["file_b_lines"]:
                self.assertTrue(any(ch.isalnum() or ch == "_" for ch in lines_b[line - 1]))


class StatementAlignmentTests(unittest.TestCase):
    BLOCK_1 = (
        "def muat(path):\n"
        "    tabel = pd.read_csv(path)\n"
        "    tabel = tabel.dropna()\n"
        "    return tabel\n"
    )
    BLOCK_2 = (
        "def latih(fitur, target):\n"
        "    model = LogisticRegression(max_iter=500)\n"
        "    model.fit(fitur, target)\n"
        "    return model\n"
    )

    def test_reordered_blocks_are_both_detected(self):
        source_a = self.BLOCK_1 + "\n" + self.BLOCK_2
        source_b = self.BLOCK_2 + "\n" + self.BLOCK_1
        result = matched_line_groups(source_a, source_b)
        self.assertEqual(result["coverage_a"], 100.0)
        self.assertEqual(result["coverage_b"], 100.0)

    def test_multiline_call_is_one_statement_and_highlights_all_semantic_lines(self):
        source_a = "X_train, X_test = train_test_split(\n    X,\n    test_size=0.2,\n    random_state=42,\n)\n"
        source_b = "latih, uji = train_test_split(\n    masukan,\n    test_size=0.2,\n    random_state=42,\n)\n"
        result = matched_line_groups(source_a, source_b)
        self.assertEqual(result["distinctive_a"], [1, 2, 3, 4])
        self.assertEqual(result["match_ranges"][0]["file_a"], {"start_line": 1, "end_line": 5})

    def test_keyword_argument_names_are_kept(self):
        source_a = "model = SVC(C=1.0, kernel=\"rbf\", gamma=\"scale\")\n"
        source_b = "model = SVC(tol=1.0, cache_size=\"rbf\", degree=\"scale\")\n"
        result = matched_line_groups(source_a, source_b)
        self.assertNotIn("distinctive", {row["match_type"] for row in result["line_pairs"]})

    def test_near_match_is_insensitive_to_identifier_renaming(self):
        line_a = 'print(df["status"].value_counts(normalize=True).round(3))\n'
        line_b = 'print(tabel["status"].value_counts(normalize=True).round(4))\n'
        line_c = 'print(data["status"].value_counts(normalize=True).round(4))\n'
        first = matched_line_groups(line_a, line_c)
        second = matched_line_groups(line_b, line_c)
        self.assertEqual(len(first["line_pairs"]), len(second["line_pairs"]))

    def test_corpus_common_lines_are_reported_separately(self):
        corpus = [
            f"import numpy as np\nnp.random.seed(42)\nnilai_{i} = np.arange({i})\n"
            for i in range(4)
        ]
        from ml.linecover import common_evidence_signatures
        common = common_evidence_signatures(corpus)
        result = matched_line_groups(corpus[0], corpus[1], common)
        self.assertEqual(result["common_a"], [2])
        self.assertNotIn(2, result["meaningful_lines_a"])


if __name__ == "__main__":
    unittest.main()
