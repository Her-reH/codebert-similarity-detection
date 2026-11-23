"""Statement-level lexical evidence for source-code comparison (tanpa AST).

Unit bukti adalah *logical line* (satu statement Python menurut ``tokenize``),
bukan baris fisik. Statement multi-baris seperti ``train_test_split(...)``
atau literal dict dibandingkan sebagai satu kesatuan, lalu dipetakan kembali
ke baris fisik aslinya untuk highlight.

Penyelarasan memakai tiga tahap:
  1. Greedy String Tiling (GST) atas signature statement ternormalisasi,
     sehingga blok yang dipindah urutannya tetap terdeteksi.
  2. Pencocokan satu-satu untuk statement informatif yang unik di kedua file.
  3. Near-match pada statement sisa, memakai token mentah ATAU token
     ternormalisasi (identifier diganti) dengan syarat literal tetap mirip.

Baris yang hanya berisi tanda baca tidak pernah dihitung sebagai bukti.
Modul ini hanya menghasilkan bukti penjelas, bukan prediksi model.
"""
from __future__ import annotations

import io
import keyword
import re
import tokenize
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from functools import lru_cache

from ml.preprocessing import canonical_string

EVIDENCE_VERSION = "statement_gst"

_STRUCTURAL_ONLY_OPERATORS = {"(", ")", "[", "]", "{", "}", ",", ":", ";", ".", "\\"}
_IGNORED_TOKENS = {
    tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
    tokenize.DEDENT, tokenize.ENDMARKER, tokenize.ENCODING,
}

GST_MIN_TILE = 2               # minimal panjang tile GST (dalam statement)
MIN_INFORMATIVE_TOKENS = 4     # syarat statement tunggal/near-match dianggap bukti
NEAR_RAW_THRESHOLD = 0.85      # rasio token mentah
NEAR_CANONICAL_THRESHOLD = 0.90  # rasio token ternormalisasi
NEAR_LITERAL_JACCARD = 0.5     # literal (string/angka) harus tetap mirip
MAX_REPEAT_POSITIONS = 64      # batas posisi per signature berulang pada GST
MAX_NEAR_CANDIDATES = 400      # batas statement sisa per sisi untuk near-match


@dataclass(frozen=True)
class Statement:
    start: int                      # baris fisik awal
    end: int                        # baris fisik akhir
    lines: tuple[int, ...]          # baris fisik yang memuat token bermakna
    signature: str                  # token ternormalisasi, digabung
    raw: tuple[str, ...]            # token mentah (tanpa komentar/whitespace)
    canonical: tuple[str, ...]      # token ternormalisasi
    literals: frozenset             # literal string/angka
    informative: int                # jumlah token non-tanda-baca
    is_import: bool = False


# ---------------------------------------------------------------------------
# Tokenisasi dan pembentukan statement
# ---------------------------------------------------------------------------

def _docstring_lines(source: str, tokens) -> set[int]:
    """Perkiraan docstring module/class/function memakai token saja."""
    lines = source.splitlines()
    first_on_line: dict[int, tokenize.TokenInfo] = {}
    for item in tokens:
        if item.type in _IGNORED_TOKENS:
            continue
        first_on_line.setdefault(item.start[0], item)

    found: set[int] = set()
    previous_code_line = None
    for number, text in enumerate(lines, 1):
        stripped = text.strip()
        if not stripped or stripped.startswith("#"):
            continue
        first = first_on_line.get(number)
        if first is not None and first.type == tokenize.STRING and first.start[0] == number:
            indent = len(text) - len(text.lstrip())
            is_doc = previous_code_line is None
            if previous_code_line is not None:
                prev_text = lines[previous_code_line - 1]
                prev_indent = len(prev_text) - len(prev_text.lstrip())
                is_doc = prev_text.strip().endswith(":") and indent > prev_indent
            # String yang menjadi bagian ekspresi (mis. argumen) bukan docstring.
            if is_doc:
                found.update(range(first.start[0], first.end[0] + 1))
        previous_code_line = number
    return found


def _local_declared_symbols(tokens) -> set[str]:
    names = set()
    for index, item in enumerate(tokens[:-1]):
        if item.type == tokenize.NAME and item.string in {"def", "class"}:
            candidate = tokens[index + 1]
            if candidate.type == tokenize.NAME and not keyword.iskeyword(candidate.string):
                names.add(candidate.string)
    return names


def _canonical_tokens(items, local_symbols) -> tuple[str, ...]:
    """Normalisasi identifier; nama API eksternal, atribut, dan literal dipertahankan."""
    values = []
    for index, (kind, value) in enumerate(items):
        if kind == tokenize.NAME and not keyword.iskeyword(value):
            previous = items[index - 1][1] if index else None
            following = items[index + 1][1] if index + 1 < len(items) else None
            if previous in ("def", "class"):
                values.append("<DECL>")
            elif value in local_symbols:
                values.append("<LOCAL_SYMBOL>")
            elif following == "(" or previous == ".":
                values.append(value)
            elif following == "=" and _inside_call(items, index):
                values.append(value)  # keyword argument, mis. random_state=
            else:
                values.append("<ID>")
        else:
            values.append(value)
    return tuple(values)


def _inside_call(items, index) -> bool:
    depth = 0
    for back in range(index - 1, -1, -1):
        value = items[back][1]
        if value in (")", "]", "}"):
            depth += 1
        elif value in ("(", "[", "{"):
            if depth == 0:
                return value == "(" and back > 0 and items[back - 1][0] == tokenize.NAME
            depth -= 1
    return False


def _is_semantic(kind: int, value: str) -> bool:
    if kind in (tokenize.NAME, tokenize.STRING, tokenize.NUMBER):
        return True
    if kind == tokenize.OP:
        return value not in _STRUCTURAL_ONLY_OPERATORS
    return kind != tokenize.ERRORTOKEN


def _import_items(statement_tokens) -> list[tuple[int, str]]:
    """Ubah ``import``/``from ... import`` menjadi satu signature per nama."""
    values = [token.string for token in statement_tokens]
    output: list[tuple[int, str]] = []
    if not values:
        return output
    if values[0] == "from" and "import" in values:
        cut = values.index("import")
        module = "".join(values[1:cut])
        names = statement_tokens[cut + 1:]
    elif values[0] == "import":
        module = ""
        names = statement_tokens[1:]
    else:
        return output

    current: list[str] = []
    current_line: int | None = None
    skip_alias = False
    for token in list(names) + [None]:
        if token is None or (token.type == tokenize.OP and token.string in {",", "(", ")"}):
            if current and current_line is not None:
                output.append((current_line, f"IMPORT|{module}|{''.join(current)}"))
            current, current_line, skip_alias = [], None, False
            continue
        if token.type == tokenize.NAME and token.string == "as":
            skip_alias = True
            continue
        if skip_alias:
            continue
        if token.type == tokenize.NAME or token.string == "." or token.string == "*":
            if current_line is None:
                current_line = token.start[0]
            current.append(token.string)
    return output


def _fallback_statements(source: str) -> tuple[Statement, ...]:
    """Fallback leksikal per baris untuk source yang tidak lengkap/tidak valid."""
    pattern = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?|\"[^\"]*\"|'[^']*'|[^\s\w]")
    result = []
    for number, text in enumerate(source.splitlines(), 1):
        code = text.split("#", 1)[0].strip()
        if not code:
            continue
        raw = tuple(canonical_string(item) if item[:1] in "\"'" else item
                    for item in pattern.findall(code))
        if not any(re.match(r"[\w\"']", item) for item in raw):
            continue
        canonical = tuple(
            "<ID>" if re.fullmatch(r"[A-Za-z_]\w*", item) and not keyword.iskeyword(item)
            and not (index + 1 < len(raw) and raw[index + 1] == "(")
            and not (index and raw[index - 1] == ".") else item
            for index, item in enumerate(raw)
        )
        literals = frozenset(item for item in raw if item[:1] in "\"'" or item[:1].isdigit())
        informative = sum(1 for item in raw if item not in _STRUCTURAL_ONLY_OPERATORS)
        result.append(Statement(number, number, (number,), "\x1f".join(canonical),
                                raw, canonical, literals, informative))
    return tuple(result)


@lru_cache(maxsize=2048)
def _statements(source: str) -> tuple[Statement, ...]:
    """Bentuk daftar statement bermakna. Hasil di-cache per teks source."""
    source = source.replace("\r\n", "\n").replace("\r", "\n")
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return _fallback_statements(source)

    docs = _docstring_lines(source, tokens)
    local_symbols = _local_declared_symbols(tokens)

    groups: list[list[tokenize.TokenInfo]] = []
    current: list[tokenize.TokenInfo] = []
    for token in tokens:
        if token.type == tokenize.NEWLINE or token.type == tokenize.ENDMARKER:
            if current:
                groups.append(current)
            current = []
            continue
        if token.type in _IGNORED_TOKENS:
            continue
        if token.type == tokenize.ERRORTOKEN and token.string.isspace():
            continue
        current.append(token)
    if current:
        groups.append(current)

    result: list[Statement] = []
    for group in groups:
        if group[0].start[0] in docs:
            continue
        imports = _import_items(group)
        if imports:
            for line, signature in imports:
                result.append(Statement(line, line, (line,), signature, (signature,),
                                        (signature,), frozenset(), 4, True))
            continue

        semantic_lines: set[int] = set()
        for token in group:
            if _is_semantic(token.type, token.string):
                semantic_lines.update(range(token.start[0], token.end[0] + 1))
        if not semantic_lines:
            continue
        # Jenis tanda kutip disamakan supaya 'x' dan "x" dianggap baris yang sama.
        values = [canonical_string(token.string) if token.type == tokenize.STRING else token.string
                  for token in group]
        pairs = [(token.type, value) for token, value in zip(group, values)]
        canonical = _canonical_tokens(pairs, local_symbols)
        raw = tuple(values)
        literals = frozenset(
            value for token, value in zip(group, values)
            if token.type in (tokenize.STRING, tokenize.NUMBER)
        )
        informative = sum(1 for value in raw if value not in _STRUCTURAL_ONLY_OPERATORS)
        result.append(Statement(
            start=group[0].start[0],
            end=group[-1].end[0],
            lines=tuple(sorted(semantic_lines)),
            signature="\x1f".join(canonical),
            raw=raw,
            canonical=canonical,
            literals=literals,
            informative=informative,
        ))
    result.sort(key=lambda item: (item.start, item.signature))
    return tuple(result)


def evidence_statements(source: str) -> tuple[Statement, ...]:
    """API publik: statement bermakna beserta rentang baris fisiknya."""
    return _statements(source)


def evidence_line_signatures(source: str) -> list[tuple[int, str]]:
    """(baris awal statement, signature). Dipakai juga oleh fitur model."""
    return [(item.start, item.signature) for item in _statements(source)]


# ---------------------------------------------------------------------------
# Signature umum korpus (boilerplate tugas)
# ---------------------------------------------------------------------------

@lru_cache(maxsize=2048)
def _signature_set(source: str) -> frozenset:
    return frozenset(item.signature for item in _statements(source))


def common_evidence_signatures(sources) -> set[str]:
    """Signature yang muncul di >= max(3, ceil(n/2)) file dianggap template tugas.

    Import tidak pernah dianggap template. Hasil hanya memengaruhi highlight
    dan skor pendukung; prediksi SVM tidak bergantung pada isi batch.
    """
    sources = list(sources)
    if len(sources) < 3:
        return set()
    counts: Counter[str] = Counter()
    for source in sources:
        counts.update(_signature_set(source))
    threshold = max(3, (len(sources) + 1) // 2)
    return {
        signature for signature, count in counts.items()
        if count >= threshold and not signature.startswith("IMPORT|")
    }


# ---------------------------------------------------------------------------
# Penyelarasan
# ---------------------------------------------------------------------------

def _greedy_string_tiling(seq_a, seq_b, min_len=GST_MIN_TILE):
    """Greedy String Tiling (Wise, 1993) dengan indeks posisi untuk kecepatan."""
    positions_b: dict[str, list[int]] = defaultdict(list)
    for index, value in enumerate(seq_b):
        positions_b[value].append(index)
    # Signature yang berulang sangat sering (kode copy-paste berulang) membuat
    # GST kuadratik; posisi awal dibatasi agar waktu tetap terkendali.
    for value, positions in positions_b.items():
        if len(positions) > MAX_REPEAT_POSITIONS:
            positions_b[value] = positions[:MAX_REPEAT_POSITIONS]
    marked_a = [False] * len(seq_a)
    marked_b = [False] * len(seq_b)
    tiles = []
    while True:
        best, found = 0, []
        for i, value in enumerate(seq_a):
            if marked_a[i]:
                continue
            for j in positions_b.get(value, ()):
                if marked_b[j]:
                    continue
                # Lewati awal yang bisa diperpanjang ke kiri: match dari (i-1, j-1)
                # pasti lebih panjang, jadi (i, j) tidak mungkin maksimal.
                if (i and j and not marked_a[i - 1] and not marked_b[j - 1]
                        and seq_a[i - 1] == seq_b[j - 1]):
                    continue
                k = 0
                while (i + k < len(seq_a) and j + k < len(seq_b)
                       and not marked_a[i + k] and not marked_b[j + k]
                       and seq_a[i + k] == seq_b[j + k]):
                    k += 1
                if k > best:
                    best, found = k, [(i, j)]
                elif k == best:
                    found.append((i, j))
        if best < min_len:
            break
        for i, j in found:
            if any(marked_a[i + t] or marked_b[j + t] for t in range(best)):
                continue
            for t in range(best):
                marked_a[i + t] = marked_b[j + t] = True
            tiles.append((i, j, best))
    return tiles, marked_a, marked_b


def _literal_jaccard(a: frozenset, b: frozenset) -> float:
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)


def _near_ratio(left: Statement, right: Statement) -> float:
    """Rasio near-match; 0 jika tidak memenuhi syarat."""
    raw = SequenceMatcher(None, left.raw, right.raw, autojunk=False)
    if raw.real_quick_ratio() >= NEAR_RAW_THRESHOLD and raw.ratio() >= NEAR_RAW_THRESHOLD:
        return raw.ratio()
    if _literal_jaccard(left.literals, right.literals) < NEAR_LITERAL_JACCARD:
        return 0.0
    canon = SequenceMatcher(None, left.canonical, right.canonical, autojunk=False)
    if canon.real_quick_ratio() < NEAR_CANONICAL_THRESHOLD:
        return 0.0
    ratio = canon.ratio()
    return ratio if ratio >= NEAR_CANONICAL_THRESHOLD else 0.0


def _match_type(left: Statement, right: Statement) -> str:
    if left.raw == right.raw:
        return "exact"
    if left.signature == right.signature:
        return "distinctive"
    return "near"


def _pair_record(left: Statement, right: Statement, kind: str, similarity: float) -> dict:
    return {
        "file_a_line": left.start,
        "file_b_line": right.start,
        "file_a_span": [left.start, left.end],
        "file_b_span": [right.start, right.end],
        "file_a_lines": list(left.lines),
        "file_b_lines": list(right.lines),
        "match_type": kind,
        "similarity": round(float(similarity), 2),
    }


def _align(active_a, active_b):
    """Kembalikan list (index_a, index_b, match_type, similarity) untuk statement non-import."""
    seq_a = [item.signature for item in active_a]
    seq_b = [item.signature for item in active_b]
    tiles, marked_a, marked_b = _greedy_string_tiling(seq_a, seq_b)
    matches = []
    for i, j, length in tiles:
        for t in range(length):
            left, right = active_a[i + t], active_b[j + t]
            matches.append((i + t, j + t, _match_type(left, right), 100.0))

    # Statement informatif yang unik di kedua sisi.
    free_a = Counter(seq_a[i] for i in range(len(seq_a)) if not marked_a[i])
    free_b = Counter(seq_b[j] for j in range(len(seq_b)) if not marked_b[j])
    index_b = {seq_b[j]: j for j in range(len(seq_b)) if not marked_b[j]}
    for i, signature in enumerate(seq_a):
        if marked_a[i] or free_a[signature] != 1 or free_b.get(signature) != 1:
            continue
        j = index_b[signature]
        if active_a[i].informative < MIN_INFORMATIVE_TOKENS and not (
            active_a[i].raw == active_b[j].raw and active_a[i].informative >= 2
        ):
            continue
        marked_a[i] = marked_b[j] = True
        matches.append((i, j, _match_type(active_a[i], active_b[j]), 100.0))

    # Near-match pada sisa statement informatif.
    rest_a = [i for i in range(len(active_a)) if not marked_a[i]
              and active_a[i].informative >= MIN_INFORMATIVE_TOKENS]
    rest_b = [j for j in range(len(active_b)) if not marked_b[j]
              and active_b[j].informative >= MIN_INFORMATIVE_TOKENS]
    rest_a, rest_b = rest_a[:MAX_NEAR_CANDIDATES], rest_b[:MAX_NEAR_CANDIDATES]
    candidates = []
    for i in rest_a:
        left = active_a[i]
        for j in rest_b:
            right = active_b[j]
            # Batas atas rasio SequenceMatcher = 2*min/(len_a+len_b); lewati yang mustahil.
            if 2 * min(len(left.raw), len(right.raw)) / (len(left.raw) + len(right.raw)) < NEAR_RAW_THRESHOLD:
                continue
            ratio = _near_ratio(left, right)
            if ratio:
                candidates.append((ratio, i, j))
    for ratio, i, j in sorted(candidates, key=lambda row: (-row[0], row[1], row[2])):
        if marked_a[i] or marked_b[j]:
            continue
        marked_a[i] = marked_b[j] = True
        matches.append((i, j, "near", ratio * 100.0))
    matches += _anchored_string_matches(active_a, active_b, matches)
    return matches


ANCHOR_MIN_RATIO = 0.70  # sebagian besar token mentah tetap sama
ANCHOR_MAX_GAP = 3  # statement berurutan yang hanya beda teks string, diapit kecocokan


def _string_shape(item: Statement) -> tuple[str, ...]:
    """Token ternormalisasi dengan setiap literal string diganti satu penanda."""
    return tuple("<STR>" if value[:1] in "\"'" or value[:2].lower() in ("f\"", "f'", "r\"", "r'", "b\"", "b'")
                 else value for value in item.canonical)


def _anchored_string_matches(active_a, active_b, matches):
    """Statement yang hanya beda teks string, diapit statement yang sudah cocok.

    Contoh: `y = df["final_score"]` vs `y = df["exam_score"]`. Syaratnya ketat agar
    `print("A")` tidak dipasangkan dengan sembarang `print("B")`: statement harus berada
    di celah yang sama panjang di kedua file, di antara dua kecocokan berurutan (atau
    sesudah kecocokan terakhir/sebelum kecocokan pertama), dan bentuknya identik
    setelah string diabaikan. Angka tetap harus sama.
    """
    if not matches:
        return []
    anchors = sorted((i, j) for i, j, _kind, _sim in matches)
    bounds = [(-1, -1)] + anchors + [(len(active_a), len(active_b))]
    extra = []
    for (i0, j0), (i1, j1) in zip(bounds, bounds[1:]):
        if i1 <= i0 or j1 <= j0:
            continue  # urutan silang: bukan celah yang sejajar
        gap_a, gap_b = range(i0 + 1, i1), range(j0 + 1, j1)
        if not gap_a or len(gap_a) != len(gap_b) or len(gap_a) > ANCHOR_MAX_GAP:
            continue  # celah panjang = bagian kode yang memang berbeda, bukan sekadar ganti teks
        if (i0, j0) == (-1, -1) and (i1, j1) == (len(active_a), len(active_b)):
            continue  # tanpa jangkar sama sekali
        for i, j in zip(gap_a, gap_b):
            left, right = active_a[i], active_b[j]
            if left.informative < 2 or _string_shape(left) != _string_shape(right):
                continue
            ratio = SequenceMatcher(None, left.raw, right.raw, autojunk=False).ratio()
            if ratio >= ANCHOR_MIN_RATIO:
                extra.append((i, j, "near", ratio * 100.0))
    return extra


def _align_imports(imports_a, imports_b):
    pending: dict[str, list[int]] = defaultdict(list)
    for j, item in enumerate(imports_b):
        pending[item.signature].append(j)
    matches = []
    for i, item in enumerate(imports_a):
        bucket = pending.get(item.signature)
        if bucket:
            matches.append((i, bucket.pop(0), "exact", 100.0))
    return matches


def _ranges(matches, items_a, items_b) -> list[dict]:
    """Gabungkan statement berurutan (urutan statement, bukan baris fisik)."""
    if not matches:
        return []
    ordered = sorted(matches, key=lambda row: (row[0], row[1]))
    groups = [[ordered[0]]]
    for row in ordered[1:]:
        previous = groups[-1][-1]
        if row[0] == previous[0] + 1 and row[1] == previous[1] + 1 and row[2] == previous[2]:
            groups[-1].append(row)
        else:
            groups.append([row])
    output = []
    for group in groups:
        first_a, last_a = items_a[group[0][0]], items_a[group[-1][0]]
        first_b, last_b = items_b[group[0][1]], items_b[group[-1][1]]
        output.append({
            "file_a": {"start_line": first_a.start, "end_line": last_a.end},
            "file_b": {"start_line": first_b.start, "end_line": last_b.end},
            "match_type": group[0][2],
            "similarity": round(sum(row[3] for row in group) / len(group), 2),
        })
    return output


def matched_line_groups(source_a: str, source_b: str, common_signatures=None) -> dict:
    common = set(common_signatures or ())
    statements_a, statements_b = _statements(source_a), _statements(source_b)

    imports_a = [item for item in statements_a if item.is_import]
    imports_b = [item for item in statements_b if item.is_import]
    body_a = [item for item in statements_a if not item.is_import]
    body_b = [item for item in statements_b if not item.is_import]
    common_items_a = [item for item in body_a if item.signature in common]
    common_items_b = [item for item in body_b if item.signature in common]
    active_a = [item for item in body_a if item.signature not in common]
    active_b = [item for item in body_b if item.signature not in common]

    body_matches = _align(active_a, active_b)
    import_matches = _align_imports(imports_a, imports_b)

    pairs = [_pair_record(active_a[i], active_b[j], kind, sim) for i, j, kind, sim in body_matches]
    pairs += [_pair_record(imports_a[i], imports_b[j], kind, sim) for i, j, kind, sim in import_matches]
    pairs.sort(key=lambda row: (row["file_a_line"], row["file_b_line"]))

    def lines_of(kind, side):
        key = f"file_{side}_lines"
        return sorted({line for row in pairs if row["match_type"] == kind for line in row[key]})

    def all_lines(items):
        return sorted({line for item in items for line in item.lines})

    common_a, common_b = all_lines(common_items_a), all_lines(common_items_b)
    meaningful_a = sorted(set(all_lines(active_a + imports_a)) - set(common_a))
    meaningful_b = sorted(set(all_lines(active_b + imports_b)) - set(common_b))
    used_a = {line for row in pairs for line in row["file_a_lines"]} & set(meaningful_a)
    used_b = {line for row in pairs for line in row["file_b_lines"]} & set(meaningful_b)
    coverage_a = 100.0 * len(used_a) / len(meaningful_a) if meaningful_a else 0.0
    coverage_b = 100.0 * len(used_b) / len(meaningful_b) if meaningful_b else 0.0

    ranges = _ranges(body_matches, active_a, active_b) + _ranges(import_matches, imports_a, imports_b)
    ranges.sort(key=lambda row: (row["file_a"]["start_line"], row["file_b"]["start_line"]))

    return {
        "evidence_version": EVIDENCE_VERSION,
        "exact_a": lines_of("exact", "a"),
        "exact_b": lines_of("exact", "b"),
        "distinctive_a": lines_of("distinctive", "a"),
        "distinctive_b": lines_of("distinctive", "b"),
        "approximate_a": lines_of("near", "a"),
        "approximate_b": lines_of("near", "b"),
        "common_a": common_a,
        "common_b": common_b,
        "coverage_a": coverage_a,
        "coverage_b": coverage_b,
        "line_pairs": pairs,
        "match_ranges": ranges,
        "common_pairs": [],
        "meaningful_lines_a": meaningful_a,
        "meaningful_lines_b": meaningful_b,
    }


# ---------------------------------------------------------------------------
# Utilitas kompatibilitas (dipakai UI dan skrip lama)
# ---------------------------------------------------------------------------

def bag_overlap(source_a: str, source_b: str) -> float:
    a = Counter(sig for _, sig in evidence_line_signatures(source_a))
    b = Counter(sig for _, sig in evidence_line_signatures(source_b))
    shared = sum((a & b).values())
    union = sum((a | b).values())
    return 100.0 * shared / union if union else 0.0


def evidence_distinctive_overlap(source_a: str, source_b: str, common_signatures=None):
    groups = matched_line_groups(source_a, source_b, common_signatures)
    count = len(groups["distinctive_a"]) + len(groups["exact_a"]) + len(groups["approximate_a"])
    total = len(groups["meaningful_lines_a"])
    return (100.0 * count / total if total else 0.0), count


def number_overlap(source_a: str, source_b: str):
    numbers_a = re.findall(r"\b\d+(?:\.\d+)?\b", source_a)
    numbers_b = re.findall(r"\b\d+(?:\.\d+)?\b", source_b)
    ca, cb = Counter(numbers_a), Counter(numbers_b)
    count = sum((ca & cb).values())
    total = max(sum(ca.values()), sum(cb.values()))
    return (100.0 * count / total if total else 0.0), count


def common_signatures(sources):
    return common_evidence_signatures(sources)


def compare(source_a: str, source_b: str):
    """Wrapper kompatibilitas untuk utilitas perbandingan leksikal mandiri."""
    groups = matched_line_groups(source_a, source_b)
    coverage_a = groups["coverage_a"] / 100.0
    coverage_b = groups["coverage_b"] / 100.0
    return {
        "cov": (coverage_a + coverage_b) / 2.0,
        "cov_a": coverage_a,
        "cov_b": coverage_b,
        "blocks": groups["match_ranges"],
        "line_pairs": groups["line_pairs"],
    }
