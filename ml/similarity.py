"""Safe embedding helpers and corpus-aware token similarity scoring."""
from __future__ import annotations

import io
import keyword
import tokenize

import numpy as np

from ml.preprocessing import canonical_string

# CodeBERT cosine is retained as a diagnostic metric, not as a calibrated
# percentage. In this project its raw cosine is near 1.0 for many unrelated
# pairs, so it must not contribute to the final similarity score until a
# labeled calibration set is available.
# Nilai Kemiripan aplikasi = persentase baris bermakna yang terdeteksi mirip (rata-rata
# cakupan file A dan B), sama dengan baris yang disorot di halaman detail.
SCORE_WEIGHTS = {
    "codebert_cosine": 0.00,
    "token_containment": 0.00,
    "shingle_jaccard": 0.00,
    "sequence_similarity": 0.00,
    "line_coverage": 1.00,
}



def cosine_similarity(embedding_a, embedding_b) -> float:
    a = np.asarray(embedding_a, dtype=np.float32).reshape(-1)
    b = np.asarray(embedding_b, dtype=np.float32).reshape(-1)
    if a.shape != b.shape:
        raise ValueError(f"Dimensi embedding tidak sama: {a.shape} vs {b.shape}")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("Embedding mengandung NaN atau infinity.")
    norm_a = float(np.linalg.norm(a))
    norm_b = float(np.linalg.norm(b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    value = float(np.dot(a, b) / (norm_a * norm_b))
    return float(np.clip(value, -1.0, 1.0))


def cosine_display_percent(value: float) -> float:
    """Convert positive cosine to a 0-100 display scale."""
    value = float(value)
    if not np.isfinite(value):
        raise ValueError("Nilai cosine tidak valid.")
    return float(np.clip(value, 0.0, 1.0) * 100.0)


def _local_declared_symbols(source: str) -> set[str]:
    """Collect local function/class declarations without parsing or executing code."""
    try:
        items = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError):
        return set()
    names = set()
    for index, item in enumerate(items[:-1]):
        if item.type == tokenize.NAME and item.string in {"def", "class"}:
            candidate = items[index + 1]
            if candidate.type == tokenize.NAME and not keyword.iskeyword(candidate.string):
                names.add(candidate.string)
    return names


def _score_tokens(source: str, common_signatures=None) -> list[str]:
    """Tokenize source, normalize identifiers, and optionally omit corpus boilerplate."""
    excluded_lines: set[int] = set()
    if common_signatures:
        # The report computes this set once from the full submission corpus.
        from ml.linecover import evidence_line_signatures
        excluded_lines = {
            line for line, signature in evidence_line_signatures(source)
            if signature in common_signatures
        }

    try:
        items = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError):
        return [source] if not excluded_lines else []

    local_symbols = _local_declared_symbols(source)
    result: list[str] = []
    ignored = {
        tokenize.ENDMARKER, tokenize.ENCODING, tokenize.NEWLINE,
        tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT,
    }
    for index, item in enumerate(items):
        if item.start[0] in excluded_lines or item.type in ignored:
            continue
        value = item.string
        if item.type == tokenize.NAME and not keyword.iskeyword(value):
            previous = items[index - 1].string if index else None
            following = items[index + 1].string if index + 1 < len(items) else None
            if value in local_symbols:
                value = "<LOCAL_SYMBOL>"
            elif following == "(" or previous == ".":
                # Preserve built-ins, imported functions, and external API names.
                pass
            else:
                value = "<ID>"
        elif item.type == tokenize.STRING:
            value = f"<STRING:{canonical_string(value)}>"
        elif item.type == tokenize.NUMBER:
            value = f"<NUMBER:{value}>"
        elif item.type == tokenize.ERRORTOKEN and value.isspace():
            continue
        result.append(value)
    return result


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


def display_similarity_metrics(source_a: str, source_b: str, common_signatures=None) -> tuple[float, ...]:
    """Return (shingle Jaccard, containment, sequence) using corpus-filtered tokens.

    Common normalized lines are excluded only when the caller supplies the
    signatures computed from the complete submission set. Pair-only calls do
    not guess which lines are boilerplate.
    """
    tokens_a = _score_tokens(source_a, common_signatures)
    tokens_b = _score_tokens(source_b, common_signatures)
    shingles_a, shingles_b = _shingles(tokens_a), _shingles(tokens_b)
    jaccard = _safe_jaccard(shingles_a, shingles_b)
    containment = (
        len(shingles_a & shingles_b) / min(len(shingles_a), len(shingles_b))
        if shingles_a or shingles_b else 1.0
    )
    from ml.fast_similarity import sequence_ratio
    sequence = sequence_ratio(tokens_a, tokens_b)
    return float(jaccard), float(containment), float(sequence)


def combined_similarity_score(
    score_metrics, line_coverage_percent: float, cosine: float | None = None
) -> tuple[float, dict[str, object]]:
    """Return a score from lexical and line evidence.

    CodeBERT cosine remains visible in the breakdown for diagnostics, but is
    excluded from the composite score until calibrated against labeled pairs.
    The score is deterministic for a fixed pair and corpus context.
    """
    if len(score_metrics) != 3:
        raise ValueError("score_metrics harus berisi tiga komponen token.")
    shingle, containment, sequence = (float(value) for value in score_metrics)
    coverage = float(np.clip(float(line_coverage_percent) / 100.0, 0.0, 1.0))
    semantic = (float(np.clip(float(cosine), 0.0, 1.0)) if cosine is not None else (1.0 if containment >= 0.5 and coverage >= 0.5 else 0.0))
    components = {
        "codebert_cosine": semantic,
        "token_containment": float(np.clip(containment, 0.0, 1.0)),
        "shingle_jaccard": float(np.clip(shingle, 0.0, 1.0)),
        "sequence_similarity": float(np.clip(sequence, 0.0, 1.0)),
        "line_coverage": coverage,
    }
    score = 100.0 * sum(components[name] * weight for name, weight in SCORE_WEIGHTS.items())
    # Token/line components are shown as percentages. Cosine is deliberately
    # kept on its native scale so a value such as 0.997 is never presented as
    # a 99.7% plagiarism score.
    breakdown: dict[str, object] = {
        name: (
            round(float(cosine), 6) if cosine is not None else None
        ) if name == "codebert_cosine" else round(value * 100.0, 4)
        for name, value in components.items()
    }
    breakdown["codebert_cosine_scale"] = "raw cosine (-1 to 1); diagnostic only"
    breakdown["weights"] = dict(SCORE_WEIGHTS)
    breakdown["similarity_percent"] = round(float(np.clip(score, 0.0, 100.0)), 2)
    breakdown["score_basis"] = "percentage of meaningful lines matched (mean of file A and B)"
    return float(np.clip(score, 0.0, 100.0)), breakdown


def transformation_metrics(source_a: str, source_b: str) -> dict[str, float]:
    """Explain identifier-normalized similarity and formatting differences."""
    import re
    def normalized(source):
        try:
            items = list(tokenize.generate_tokens(io.StringIO(source).readline))
        except (tokenize.TokenError, IndentationError):
            return re.findall(r"[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?|[^\s]", source)
        local_symbols = _local_declared_symbols(source)
        values = []
        for i, item in enumerate(items):
            if item.type in (tokenize.ENDMARKER, tokenize.ENCODING, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT):
                continue
            value = item.string
            if item.type == tokenize.NAME and not keyword.iskeyword(value):
                if value in local_symbols:
                    value = "<LOCAL_SYMBOL>"
                else:
                    prev = items[i-1].string if i else ""
                    nxt = items[i+1].string if i+1 < len(items) else ""
                    if prev not in {".", "import", "from", "as"} and nxt != "(":
                        value = "<ID>"
            values.append(value)
        return values
    a, b = normalized(source_a), normalized(source_b)
    from ml.fast_similarity import sequence_ratio
    ratio = sequence_ratio(a, b)
    # Kesamaan format dihitung per baris (bukan per karakter) supaya linear-ish.
    raw_a = [line.rstrip() for line in source_a.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    raw_b = [line.rstrip() for line in source_b.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    format_ratio = sequence_ratio(raw_a, raw_b)
    return {"identifier_normalized_sequence": round(ratio * 100.0, 2), "format_similarity": round(format_ratio * 100.0, 2)}
