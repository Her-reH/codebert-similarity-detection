"""Komponen palsu bersama untuk test detector (tanpa memuat CodeBERT)."""
import numpy as np

from ml.semantic_space import EmbeddingWhitener


class FakeEncoder:
    embedding_dimension = 8

    def encode(self, source: str) -> np.ndarray:
        return np.asarray([
            len(source), source.count("\n"), source.count("def "), source.count("class "),
            source.count("return"), source.count("import "), source.count("="), 1.0,
        ], dtype=np.float32)


class FakeEstimator:
    def __init__(self, prediction=0):
        self.prediction = prediction
        self.last_features = None

    def predict(self, features):
        self.last_features = np.asarray(features)
        return np.full(len(features), self.prediction)


def fake_whitener(dimension=8, seed=0):
    rng = np.random.default_rng(seed)
    return EmbeddingWhitener().fit(rng.normal(size=(40, dimension)), n_components=6)
