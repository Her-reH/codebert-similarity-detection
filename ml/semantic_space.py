# Centering + whitening embedding CodeBERT untuk cosine yang informatif.
from __future__ import annotations

import numpy as np

WHITENING_VERSION = "bert_whitening"
# Jumlah komponen whitening bawaan (dimensi embedding setelah whitening)
DEFAULT_COMPONENTS = 128


# Menyimpan parameter whitening (rata-rata dan matriks komponen) dan menerapkannya
class EmbeddingWhitener:
    def __init__(self, mean=None, components=None):
        self.mean = None if mean is None else np.asarray(mean, dtype=np.float64)
        self.components = None if components is None else np.asarray(components, dtype=np.float64)

    @property
    def fitted(self) -> bool:
        return self.mean is not None and self.components is not None

    # Menghitung parameter whitening dari embedding data latih
    def fit(self, embeddings, n_components: int = DEFAULT_COMPONENTS) -> "EmbeddingWhitener":
        matrix = np.asarray(embeddings, dtype=np.float64)
        if matrix.ndim != 2 or matrix.shape[0] < 3:
            raise ValueError("Whitening membutuhkan minimal 3 embedding training.")
        if not np.isfinite(matrix).all():
            raise ValueError("Embedding training mengandung NaN/inf.")
        k = int(max(1, min(n_components, matrix.shape[0] - 1, matrix.shape[1])))
        mean = matrix.mean(axis=0)
        covariance = np.cov((matrix - mean).T)
        u, s, _ = np.linalg.svd(covariance)
        s = np.maximum(s[:k], 1e-12)
        self.mean = mean
        # Matriks whitening: arah utama dibagi akar varians agar sebarannya setara
        self.components = u[:, :k] / np.sqrt(s)
        return self

    # Menerapkan whitening: kurangi rata-rata lalu proyeksikan ke matriks komponen
    def transform(self, embedding) -> np.ndarray:
        mean, components = self.mean, self.components
        if mean is None or components is None:
            raise RuntimeError("EmbeddingWhitener belum di-fit.")
        vector = np.asarray(embedding, dtype=np.float64)
        if vector.shape[-1] != mean.shape[0]:
            raise ValueError(
                f"Dimensi embedding {vector.shape[-1]} != dimensi whitener {mean.shape[0]}."
            )
        return (vector - mean) @ components

    # Cosine similarity dua embedding setelah keduanya di-whitening
    def cosine(self, embedding_a, embedding_b) -> float:
        a, b = self.transform(embedding_a), self.transform(embedding_b)
        norm = float(np.linalg.norm(a) * np.linalg.norm(b))
        if norm == 0.0:
            return 0.0
        return float(np.clip(np.dot(a, b) / norm, -1.0, 1.0))

    # Parameter whitening disimpan bersama model agar inferensi memakai ruang yang sama
    def to_dict(self) -> dict:
        mean, components = self.mean, self.components
        if mean is None or components is None:
            raise RuntimeError("EmbeddingWhitener belum di-fit.")
        return {
            "version": WHITENING_VERSION,
            "mean": mean.astype(np.float32),
            "components": components.astype(np.float32),
        }

    @classmethod
    def from_dict(cls, payload: dict) -> "EmbeddingWhitener":
        if not isinstance(payload, dict) or payload.get("version") != WHITENING_VERSION:
            raise ValueError("Parameter whitening pada artifact tidak dikenali.")
        return cls(payload["mean"], payload["components"])
