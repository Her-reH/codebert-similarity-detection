# Pretrained CodeBERT embedding extractor with bounded chunking and caching.
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

import numpy as np

from ml.preprocessing import PREPROCESS_VERSION, preprocess

# Model CodeBERT pre-trained dari HuggingFace (tidak dilatih ulang)
MODEL_NAME = "microsoft/codebert-base"
# Penanda versi; bila berubah, cache embedding lama otomatis tidak dipakai
ENCODER_VERSION = "codebert_token_mean_chunkmean"
# Dimensi model yang diketahui, supaya pengecekan cache/artifact tidak perlu
# memuat bobot CodeBERT (~500 MB) ketika semua embedding sudah ada di cache.
KNOWN_DIMENSIONS = {MODEL_NAME: 768}


# Menyimpan embedding ke folder cache lewat file sementara agar file tidak rusak setengah jadi
def _save_embedding_cache(path, vector, attempts: int = 3, retry_delay: float = 0.05):
    import os
    import time
    target = Path(path)
    temporary = target.with_suffix(".tmp.npy")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        for attempt in range(max(1, int(attempts))):
            try:
                with temporary.open("wb") as stream:
                    np.save(stream, np.asarray(vector, dtype=np.float32), allow_pickle=False)
                os.replace(temporary, target)
                return True, None
            except PermissionError as exc:
                temporary.unlink(missing_ok=True)
                if attempt + 1 >= max(1, int(attempts)):
                    return False, str(exc)
                time.sleep(max(0.0, float(retry_delay)))
            except OSError as exc:
                temporary.unlink(missing_ok=True)
                return False, str(exc)
    finally:
        temporary.unlink(missing_ok=True)
    return False, "Cache write failed"


# Pembungkus CodeBERT untuk mengubah source code menjadi embedding 768 dimensi
class CodeBERTEncoder:
    def __init__(
        self,
        model_name: str = MODEL_NAME,
        device: str | None = None,
        cache_dir: str | Path | None = None,
        local_files_only: bool = False,
        max_tokens: int = 510,
        overlap: int = 64,
    ):
        self.model_name = model_name
        self.device_override = device
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self.local_files_only = bool(local_files_only)
        self.max_tokens = int(max_tokens)
        self.overlap = int(overlap)

        if self.max_tokens < 32 or not 0 <= self.overlap < self.max_tokens:
            raise ValueError("Konfigurasi chunk CodeBERT tidak valid.")

        self._tokenizer: Any | None = None
        self._model: Any | None = None
        self._torch: Any | None = None
        self._device: str | None = None

        if self.cache_dir:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

    # Memuat tokenizer dan model CodeBERT hanya saat pertama kali dibutuhkan
    def _load(self) -> None:
        if (
            self._model is not None
            and self._tokenizer is not None
            and self._torch is not None
        ):
            return

        try:
            import torch
            from transformers import AutoModel, AutoTokenizer
        except ImportError as exc:
            raise RuntimeError(
                "Dependensi CodeBERT belum terpasang. Jalankan: "
                "python -m pip install -r requirements.txt"
            ) from exc

        device = self.device_override or (
            "cuda" if torch.cuda.is_available() else "cpu"
        )
        tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            local_files_only=self.local_files_only,
        )
        model = AutoModel.from_pretrained(
            self.model_name,
            local_files_only=self.local_files_only,
        ).to(device)
        model.eval()

        self._torch = torch
        self._device = device
        self._tokenizer = tokenizer
        self._model = model

    @property
    def embedding_dimension(self) -> int:
        if self._model is None and self.model_name in KNOWN_DIMENSIONS:
            return KNOWN_DIMENSIONS[self.model_name]
        self._load()
        assert self._model is not None
        return int(self._model.config.hidden_size)

    @property
    def device(self) -> str:
        self._load()
        assert self._device is not None
        return self._device

    # Nama file cache dibuat dari hash isi kode yang sudah dipreprocessing beserta pengaturan model
    def _cache_path(self, processed: str) -> Path | None:
        if self.cache_dir is None:
            return None

        digest = hashlib.sha256(
            f"{self.model_name}|{ENCODER_VERSION}|{PREPROCESS_VERSION}|"
            f"{self.max_tokens}|{self.overlap}|{processed}".encode("utf-8")
        ).hexdigest()
        return self.cache_dir / f"{digest}.npy"

    # Mengubah satu source code menjadi satu embedding
    def encode(self, source: str) -> np.ndarray:
        # Kode dibersihkan dulu (preprocessing) sebelum masuk ke CodeBERT
        processed = preprocess(source)
        cache_path = self._cache_path(processed)

        # Bila embedding sudah ada di cache, langsung dipakai tanpa menjalankan CodeBERT
        if cache_path is not None and cache_path.is_file():
            try:
                cached = np.load(cache_path, allow_pickle=False).astype(np.float32)
                if cached.ndim == 1 and cached.size:
                    return cached
            except (OSError, ValueError):
                cache_path.unlink(missing_ok=True)

        self._load()
        tokenizer = self._tokenizer
        model = self._model
        torch = self._torch
        device = self._device

        assert tokenizer is not None
        assert model is not None
        assert torch is not None
        assert device is not None

        # Tokenize without automatic special tokens, then split into bounded chunks.
        token_ids = tokenizer.encode(processed, add_special_tokens=False)
        if not token_ids:
            raise ValueError("Source code tidak menghasilkan token CodeBERT.")

        # CodeBERT uses the RoBERTa single-sequence layout: <s> tokens </s>.
        # Use token IDs directly instead of tokenizer helper methods because
        # some installed tokenizer variants do not expose those helper methods.
        cls_token_id = tokenizer.cls_token_id
        sep_token_id = tokenizer.sep_token_id
        if cls_token_id is None or sep_token_id is None:
            raise RuntimeError(
                "Tokenizer CodeBERT tidak memiliki cls_token_id atau sep_token_id."
            )

        # Kode panjang dipotong per 510 token dengan tumpang tindih 64 token
        step = self.max_tokens - self.overlap
        chunks = [
            token_ids[index : index + self.max_tokens]
            for index in range(0, len(token_ids), step)
        ]

        vectors: list[tuple[np.ndarray, int]] = []
        with torch.inference_mode():
            for chunk in chunks:
                input_ids = [int(cls_token_id), *map(int, chunk), int(sep_token_id)]
                input_tensor = torch.tensor(
                    [input_ids],
                    dtype=torch.long,
                    device=device,
                )
                attention_mask = torch.ones_like(input_tensor, dtype=torch.long)

                output = model(
                    input_ids=input_tensor,
                    attention_mask=attention_mask,
                )
                # Mean-pool code-token states, excluding <s> and </s>.
                # CLS pooling can produce overly similar vectors for unrelated
                # short snippets with a base RoBERTa/CodeBERT encoder.
                token_states = output.last_hidden_state[0, 1:-1, :]
                token_count = int(token_states.shape[0])
                if token_count == 0:
                    continue

                chunk_mean = (
                    token_states.mean(dim=0)
                    .detach()
                    .cpu()
                    .numpy()
                )
                vectors.append((chunk_mean, token_count))

        if not vectors:
            raise RuntimeError("Tidak ada token kode yang dapat di-embed.")

        # Weight each chunk by its token count so the final partial chunk
        # does not receive the same weight as a full chunk.
        chunk_vectors = np.vstack([item[0] for item in vectors])
        chunk_weights = np.asarray([item[1] for item in vectors], dtype=np.float64)
        # Embedding akhir = rata-rata embedding setiap potongan, dibobot jumlah tokennya
        embedding = np.average(
            chunk_vectors, axis=0, weights=chunk_weights
        ).astype(np.float32)
        if not np.isfinite(embedding).all():
            raise RuntimeError("CodeBERT menghasilkan embedding non-finite.")

        if cache_path is not None:
            _save_embedding_cache(cache_path, embedding)

        return embedding

    # Versi untuk banyak file sekaligus; potongan diproses per batch agar lebih cepat
    def encode_many(self, sources: dict[str, str], batch_size: int = 8) -> dict[str, np.ndarray]:
        if not isinstance(sources, dict):
            raise TypeError("sources harus berupa dict[path, source_code].")
        if batch_size < 1:
            raise ValueError("batch_size harus minimal 1.")
        if not sources:
            return {}

        results: dict[str, np.ndarray] = {}
        pending: dict[str, tuple[str, Path | None]] = {}
        chunk_jobs: list[tuple[str, list[int]]] = []

        # Resolve cached files and tokenize the remaining unique source texts.
        for key, source in sources.items():
            name = str(key)
            processed = preprocess(str(source))
            cache_path = self._cache_path(processed)
            if cache_path is not None and cache_path.is_file():
                try:
                    cached = np.load(cache_path, allow_pickle=False).astype(np.float32)
                    if cached.ndim == 1 and cached.size == self.embedding_dimension and np.isfinite(cached).all():
                        results[name] = cached
                        continue
                except (OSError, ValueError):
                    pass
                cache_path.unlink(missing_ok=True)

            self._load()
            assert self._tokenizer is not None
            token_ids = self._tokenizer.encode(processed, add_special_tokens=False)
            if not token_ids:
                raise ValueError(f"Source code tidak menghasilkan token CodeBERT: {name}")
            step = self.max_tokens - self.overlap
            chunks = [
                token_ids[index:index + self.max_tokens]
                for index in range(0, len(token_ids), step)
            ]
            pending[name] = (processed, cache_path)
            chunk_jobs.extend((name, list(map(int, chunk))) for chunk in chunks)

        if not chunk_jobs:
            return results

        self._load()
        tokenizer = self._tokenizer
        model = self._model
        torch = self._torch
        device = self._device
        assert tokenizer is not None and model is not None
        assert torch is not None and device is not None

        cls_id = tokenizer.cls_token_id
        sep_id = tokenizer.sep_token_id
        pad_id = tokenizer.pad_token_id
        if cls_id is None or sep_id is None or pad_id is None:
            raise RuntimeError("Tokenizer CodeBERT tidak menyediakan special token yang diperlukan.")

        vectors_by_source: dict[str, list[tuple[np.ndarray, int]]] = {
            name: [] for name in pending
        }
        with torch.inference_mode():
            for start in range(0, len(chunk_jobs), batch_size):
                batch = chunk_jobs[start:start + batch_size]
                sequences = [[int(cls_id), *tokens, int(sep_id)] for _, tokens in batch]
                max_length = max(len(sequence) for sequence in sequences)
                input_ids = torch.full(
                    (len(sequences), max_length), int(pad_id),
                    dtype=torch.long, device=device,
                )
                attention_mask = torch.zeros_like(input_ids, dtype=torch.long)
                for row_index, sequence in enumerate(sequences):
                    sequence_tensor = torch.tensor(sequence, dtype=torch.long, device=device)
                    input_ids[row_index, :len(sequence)] = sequence_tensor
                    attention_mask[row_index, :len(sequence)] = 1

                output = model(input_ids=input_ids, attention_mask=attention_mask)
                hidden = output.last_hidden_state
                for row_index, (name, tokens) in enumerate(batch):
                    token_count = len(tokens)
                    # Mean pooling: rata-rata vektor token kode, tanpa token <s>, </s>, dan padding
                    token_states = hidden[row_index, 1:token_count + 1, :]
                    vector = token_states.mean(dim=0).detach().cpu().numpy().astype(np.float32)
                    vectors_by_source[name].append((vector, token_count))

                if (start // batch_size + 1) % 20 == 0 or start + len(batch) == len(chunk_jobs):
                    processed_chunks = min(start + len(batch), len(chunk_jobs))
                    print(f"CodeBERT batch: {processed_chunks}/{len(chunk_jobs)} chunks")

        # Combine chunk means by token count, then write embeddings atomically.
        for name, chunk_vectors in vectors_by_source.items():
            if not chunk_vectors:
                raise RuntimeError(f"Tidak ada embedding chunk yang terbentuk untuk {name}.")
            matrix = np.vstack([item[0] for item in chunk_vectors])
            weights = np.asarray([item[1] for item in chunk_vectors], dtype=np.float64)
            embedding = np.average(matrix, axis=0, weights=weights).astype(np.float32)
            if not np.isfinite(embedding).all():
                raise RuntimeError(f"CodeBERT menghasilkan embedding non-finite untuk {name}.")
            results[name] = embedding
            _, cache_path = pending[name]
            if cache_path is not None:
                _save_embedding_cache(cache_path, embedding)

        return results

