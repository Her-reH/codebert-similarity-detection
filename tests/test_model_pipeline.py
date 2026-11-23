"""Whitening, labels.csv benchmark, dan artifact model."""
import tempfile
import unittest
from pathlib import Path

import numpy as np

from ml.benchmark import load_pair_labels
from ml.model_manager import load_artifact, save_artifact
from ml.semantic_space import EmbeddingWhitener
from tests._fakes import FakeEstimator, fake_whitener


class WhitenerTests(unittest.TestCase):
    def test_whitening_removes_common_direction(self):
        rng = np.random.default_rng(1)
        shared = rng.normal(size=16) * 50
        data = shared + rng.normal(size=(200, 16))
        raw = [float(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)) for a, b in zip(data[:50], data[50:100])]
        white = EmbeddingWhitener().fit(data[100:], n_components=8)
        whitened = [white.cosine(a, b) for a, b in zip(data[:50], data[50:100])]
        self.assertGreater(np.mean(raw), 0.99)
        self.assertLess(abs(np.mean(whitened)), 0.3)

    def test_roundtrip_dict(self):
        white = fake_whitener()
        again = EmbeddingWhitener.from_dict(white.to_dict())
        vector = np.arange(8, dtype=float)
        self.assertAlmostEqual(white.cosine(vector, vector[::-1]), again.cosine(vector, vector[::-1]), places=4)


class LabelsCsvTests(unittest.TestCase):
    def write(self, text):
        handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
        handle.write(text)
        handle.close()
        return handle.name

    def test_unlisted_pairs_default_to_not_similar(self):
        path = self.write("file_a,file_b,label\nb.py,a.py,Sangat Mirip\n")
        labels, defaulted = load_pair_labels(path, ["a.py", "b.py", "c.py"])
        self.assertEqual(labels[frozenset(("a.py", "b.py"))], 2)
        self.assertEqual(labels[frozenset(("a.py", "c.py"))], 0)
        self.assertEqual(defaulted, 2)

    def test_strict_mode_and_unknown_files_are_rejected(self):
        path = self.write("file_a,file_b,label\na.py,b.py,1\n")
        with self.assertRaises(ValueError):
            load_pair_labels(path, ["a.py", "b.py", "c.py"], strict=True)
        bad = self.write("file_a,file_b,label\na.py,z.py,1\n")
        with self.assertRaises(ValueError):
            load_pair_labels(bad, ["a.py", "b.py"])


class ArtifactTests(unittest.TestCase):
    def test_artifact_roundtrip_and_overwrite_guard(self):
        from ml.codebert_encoder import ENCODER_VERSION, MODEL_NAME
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.joblib"
            meta = {"model_name": MODEL_NAME, "encoder_version": ENCODER_VERSION}
            save_artifact(path, FakeEstimator(1), fake_whitener(), meta)
            estimator, whitener, metadata = load_artifact(path)
            self.assertEqual(estimator.prediction, 1)
            self.assertEqual(metadata["artifact_version"], 1)
            with self.assertRaises(FileExistsError):
                save_artifact(path, FakeEstimator(1), whitener, meta)


if __name__ == "__main__":
    unittest.main()
