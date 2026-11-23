"""Symmetric CodeBERT, line-level, lexical, and constant pair features."""
from __future__ import annotations

import io
import re
import tokenize
from collections import Counter
from functools import lru_cache

import numpy as np

from ml.preprocessing import preprocess

# Sebelas fitur pendukung (leksikal dan cakupan baris), urutan tetap.
PAIR_FEATURE_NAMES = (
    "shingle_jaccard",
    "token_containment",
    "sequence_similarity",
    "token_length_ratio",
    "token_jaccard",
    "line_coverage_min",
    "line_coverage_max",
    "line_coverage_mean",
    "line_lcs_similarity",
    "numeric_constant_jaccard",
    "numeric_constant_containment",
)


@lru_cache(maxsize=2048)
def _token_stream_cached(source: str) -> tuple[str, ...]:
    return tuple(_token_stream_uncached(source))


def _token_stream(source: str) -> list[str]:
    return list(_token_stream_cached(source))


def _token_stream_uncached(source: str) -> list[str]:
    """Tokenize token-normalized code; comments and docstrings are already gone."""
    processed = preprocess(source)
    try:
        items = tokenize.generate_tokens(io.StringIO(processed).readline)
        ignored = {
            tokenize.ENCODING, tokenize.ENDMARKER, tokenize.NEWLINE,
            tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT,
        }
        return [
            item.string
            for item in items
            if item.type not in ignored
            and not (item.type == tokenize.ERRORTOKEN and item.string.isspace())
        ]
    except (tokenize.TokenError, IndentationError):
        return re.findall(r"[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?|[^\s]", processed)


@lru_cache(maxsize=2048)
def _numeric_constants_cached(source: str) -> tuple[tuple[str, int], ...]:
    return tuple(sorted(_numeric_constants_uncached(source).items()))


def _numeric_constants(source: str) -> Counter[str]:
    return Counter(dict(_numeric_constants_cached(source)))


def _numeric_constants_uncached(source: str) -> Counter[str]:
    """Return numeric literal tokens, excluding numbers embedded in strings."""
    try:
        return Counter(
            item.string
            for item in tokenize.generate_tokens(io.StringIO(source).readline)
            if item.type == tokenize.NUMBER
        )
    except (tokenize.TokenError, IndentationError):
        return Counter(re.findall(r"(?<![A-Za-z_])(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", source))


def _shingles(tokens: list[str], size: int = 4) -> set[tuple[str, ...]]:
    if not tokens:
        return set()
    if len(tokens) < size:
        return {tuple(tokens)}
    return {tuple(tokens[index:index + size]) for index in range(len(tokens) - size + 1)}


def _safe_jaccard(a: set, b: set) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _multiset_metrics(a: Counter, b: Counter) -> tuple[float, float]:
    """Return multiset Jaccard and containment in a symmetric form."""
    if not a and not b:
        return 1.0, 1.0
    if not a or not b:
        return 0.0, 0.0
    overlap = sum((a & b).values())
    union = sum((a | b).values())
    containment_denominator = min(sum(a.values()), sum(b.values()))
    return overlap / max(1, union), overlap / max(1, containment_denominator)


def _lcs_length_bitset(sequence_a: list[str], sequence_b: list[str]) -> int:
    """Compute exact LCS length with bit-parallel dynamic programming."""
    if not sequence_a or not sequence_b:
        return 0
    # Build masks on the shorter sequence to minimize big-integer width.
    if len(sequence_a) < len(sequence_b):
        sequence_a, sequence_b = sequence_b, sequence_a
    masks: dict[str, int] = {}
    for index, value in enumerate(sequence_a):
        masks[value] = masks.get(value, 0) | (1 << index)
    state = 0
    for value in sequence_b:
        matches = masks.get(value, 0)
        x = matches | state
        y = (state << 1) | 1
        state = x & ~(x - y)
    return state.bit_count()


def _line_metrics(source_a: str, source_b: str) -> tuple[float, float, float, float]:
    """Return min/max/mean line coverage and normalized exact line LCS."""
    from ml.linecover import evidence_line_signatures

    lines_a = [signature for _line, signature in evidence_line_signatures(source_a)]
    lines_b = [signature for _line, signature in evidence_line_signatures(source_b)]

    # Bag coverage captures shared lines regardless of order; exact LCS captures
    # order preservation. Both are symmetric and avoid pairwise near-line scans.
    counts_a, counts_b = Counter(lines_a), Counter(lines_b)
    shared_lines = sum((counts_a & counts_b).values())
    coverage_a = shared_lines / max(1, len(lines_a)) if lines_a else (1.0 if not lines_b else 0.0)
    coverage_b = shared_lines / max(1, len(lines_b)) if lines_b else (1.0 if not lines_a else 0.0)
    coverage_min = min(coverage_a, coverage_b)
    coverage_max = max(coverage_a, coverage_b)
    coverage_mean = (coverage_a + coverage_b) / 2.0

    total = len(lines_a) + len(lines_b)
    lcs = _lcs_length_bitset(lines_a, lines_b)
    lcs_similarity = (2.0 * lcs / total) if total else 1.0
    return coverage_min, coverage_max, coverage_mean, lcs_similarity


def pair_metric_values(source_a: str, source_b: str) -> dict[str, float]:
    """Build a stable, symmetric scalar feature map shared by train and inference."""
    tokens_a = _token_stream(source_a)
    tokens_b = _token_stream(source_b)
    shingles_a = _shingles(tokens_a)
    shingles_b = _shingles(tokens_b)
    shingle_jaccard = _safe_jaccard(shingles_a, shingles_b)
    token_containment = (
        len(shingles_a & shingles_b) / min(len(shingles_a), len(shingles_b))
        if shingles_a or shingles_b else 1.0
    )
    from ml.fast_similarity import sequence_ratio
    sequence_similarity = sequence_ratio(tokens_a, tokens_b)
    token_length_ratio = min(len(tokens_a), len(tokens_b)) / max(
        1, max(len(tokens_a), len(tokens_b))
    )
    token_jaccard = _safe_jaccard(set(tokens_a), set(tokens_b))

    line_min, line_max, line_mean, line_lcs = _line_metrics(source_a, source_b)
    number_jaccard, number_containment = _multiset_metrics(
        _numeric_constants(source_a), _numeric_constants(source_b)
    )

    return {
        "shingle_jaccard": float(shingle_jaccard),
        "token_containment": float(token_containment),
        "sequence_similarity": float(sequence_similarity),
        "token_length_ratio": float(token_length_ratio),
        "token_jaccard": float(token_jaccard),
        "line_coverage_min": float(line_min),
        "line_coverage_max": float(line_max),
        "line_coverage_mean": float(line_mean),
        "line_lcs_similarity": float(line_lcs),
        "numeric_constant_jaccard": float(number_jaccard),
        "numeric_constant_containment": float(number_containment),
    }


# ---------------------------------------------------------------------------
# Fitur pasangan untuk SVM
# ---------------------------------------------------------------------------
# Satu fitur utama (cosine CodeBERT setelah whitening) + 11 fitur pendukung.
# Total 12 dimensi, identik untuk training dan inference.
FEATURE_VERSION = "whitened_cosine_statement_lines"
FEATURE_NAMES = ("codebert_whitened_cosine",) + PAIR_FEATURE_NAMES


def pair_features(embedding_a, embedding_b, source_a: str, source_b: str, whitener) -> np.ndarray:
    """Vektor 12 fitur pasangan: cosine CodeBERT (whitening) + 11 fitur pendukung."""
    metrics = pair_metric_values(source_a, source_b)
    values = [whitener.cosine(embedding_a, embedding_b)] + [metrics[name] for name in PAIR_FEATURE_NAMES]
    vector = np.asarray(values, dtype=np.float32)
    if not np.isfinite(vector).all():
        raise ValueError("Fitur pasangan mengandung NaN atau infinity.")
    return vector
