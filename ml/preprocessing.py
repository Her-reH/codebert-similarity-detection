"""Token-only Python source cleaning and identifier normalization.

This module uses Python's lexical tokenizer only. It does not build or inspect
syntax trees and never executes submitted source code.
"""
from __future__ import annotations

import ast
import io
import json
import keyword
import re
import tokenize
import warnings
from pathlib import Path

PREPROCESS_VERSION = "token_normalization_quote"

_TRIVIA = {
    tokenize.ENCODING,
    tokenize.ENDMARKER,
    tokenize.NL,
    tokenize.NEWLINE,
    tokenize.INDENT,
    tokenize.DEDENT,
    tokenize.COMMENT,
}
_ASSIGNMENT_OPERATORS = {
    "=", "+=", "-=", "*=", "/=", "//=", "%=", "**=",
    "&=", "|=", "^=", ">>=", "<<=", "@=", ":=",
}


def canonical_string(token_text: str) -> str:
    """Samakan penulisan literal string: 'abc', "abc", dan \"\"\"abc\"\"\" menjadi satu bentuk.

    Perbedaan jenis tanda kutip hanya soal format, bukan isi, sehingga tidak boleh
    membuat dua baris kode terlihat berbeda. Nilai string dibaca dengan
    ast.literal_eval (tanpa mengeksekusi kode). f-string dan token yang tidak bisa
    dibaca dibiarkan apa adanya.
    """
    prefix = token_text[: len(token_text) - len(token_text.lstrip("rbuRBUfF"))]
    if "f" in prefix.lower():
        return token_text
    try:
        # String lama seperti "\d" memicu SyntaxWarning saat dibaca; isinya tetap valid.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            value = ast.literal_eval(token_text)
    except (ValueError, SyntaxError, MemoryError, RecursionError):
        return token_text
    if isinstance(value, (str, bytes)):
        return repr(value)
    return token_text


def _tokenize(source: str) -> list[tokenize.TokenInfo]:
    return list(tokenize.generate_tokens(io.StringIO(source).readline))


def _docstring_lines(source: str, items: list[tokenize.TokenInfo]) -> set[int]:
    """Approximate module/class/function docstrings from lexical positions.

    Detection is deliberately conservative and token-based. It removes a
    leading module string and a string immediately following a def/class suite
    header. It does not attempt to infer arbitrary expression semantics.
    """
    lines = source.splitlines()
    significant = [item for item in items if item.type not in _TRIVIA]
    found: set[int] = set()

    if significant and significant[0].type == tokenize.STRING and significant[0].start[1] == 0:
        first = significant[0]
        found.update(range(first.start[0], first.end[0] + 1))

    # Kolom token bermakna paling kiri per baris (O(n), menggantikan pencarian
    # O(n) per string yang membuat file besar kubik). Semantik identik.
    first_column: dict[int, int] = {}
    for earlier in significant:
        line_no, column = earlier.start
        if column < first_column.get(line_no, column + 1):
            first_column[line_no] = column

    string_tokens = [item for item in significant if item.type == tokenize.STRING]
    for item in string_tokens:
        if item.start[0] in found:
            continue
        # A docstring must be the first meaningful token on its physical line.
        # This prevents string arguments such as read_csv(path, sep=",") from
        # being mistaken for suite documentation.
        if first_column.get(item.start[0], item.start[1]) < item.start[1]:
            continue
        current_line = item.start[0]
        if current_line < 2 or current_line > len(lines):
            continue
        previous_line = current_line - 1
        while previous_line > 0:
            text = lines[previous_line - 1]
            if text.strip() and not text.lstrip().startswith("#"):
                break
            previous_line -= 1
        if previous_line <= 0:
            continue

        header_text = lines[previous_line - 1].strip()
        doc_indent = len(lines[current_line - 1]) - len(lines[current_line - 1].lstrip())
        header_indent = len(lines[previous_line - 1]) - len(lines[previous_line - 1].lstrip())
        header_ends_suite = header_text.endswith(":")

        # Handle a multi-line def/class header whose closing line is just "):".
        header_start = previous_line
        if header_ends_suite and not re.match(r"^(?:async\s+def|def|class)\b", header_text):
            candidate = previous_line - 1
            while candidate > 0:
                candidate_text = lines[candidate - 1].strip()
                candidate_indent = len(lines[candidate - 1]) - len(lines[candidate - 1].lstrip())
                if re.match(r"^(?:async\s+def|def|class)\b", candidate_text) and candidate_indent == header_indent:
                    header_start = candidate
                    break
                if candidate_text and not candidate_text.startswith(("@", "#")) and candidate_indent < doc_indent:
                    break
                candidate -= 1

        found_header = any(
            re.match(r"^(?:async\s+def|def|class)\b", lines[index - 1].strip())
            for index in range(header_start, previous_line + 1)
        )
        if header_ends_suite and found_header and doc_indent > header_indent:
            found.update(range(item.start[0], item.end[0] + 1))

    return found


def _imported_identifiers(items: list[tokenize.TokenInfo]) -> set[str]:
    """Collect names appearing in import statements so external names stay intact."""
    protected: set[str] = set()
    in_import = False
    depth = 0
    for item in items:
        if item.type in {tokenize.NEWLINE, tokenize.ENDMARKER} and depth == 0:
            in_import = False
            continue
        if item.type == tokenize.NAME and item.string in {"import", "from"}:
            # Start at `from`; remain active through its matching `import`.
            if item.string == "from" or not in_import:
                in_import = True
        if in_import and item.type == tokenize.NAME and not keyword.iskeyword(item.string):
            protected.add(item.string)
        if item.type == tokenize.OP:
            if item.string in "([{":
                depth += 1
            elif item.string in ")]}" and depth:
                depth -= 1
    return protected


def _local_bindings(items: list[tokenize.TokenInfo]) -> tuple[set[str], set[str]]:
    """Infer likely local bindings using lexical patterns, not syntax parsing."""
    significant = [item for item in items if item.type not in _TRIVIA]
    bindings: set[str] = set()
    function_names: set[str] = set()
    paren_depths: list[int] = []
    paren_depth = 0
    for item in significant:
        paren_depths.append(paren_depth)
        if item.type == tokenize.OP:
            if item.string in "([{":
                paren_depth += 1
            elif item.string in ")]}" and paren_depth:
                paren_depth -= 1

    for index, item in enumerate(significant):
        if item.type != tokenize.NAME or keyword.iskeyword(item.string):
            continue
        previous = significant[index - 1] if index else None
        following = significant[index + 1] if index + 1 < len(significant) else None
        previous_value = previous.string if previous else ""
        following_value = following.string if following else ""

        if previous_value in {"def", "class"}:
            bindings.add(item.string)
            if previous_value == "def":
                function_names.add(item.string)
            continue

        if previous_value in {"global", "nonlocal", "as"}:
            # Import aliases are preserved separately by _imported_identifiers.
            bindings.add(item.string)
            continue

        if following_value in _ASSIGNMENT_OPERATORS:
            # Names used as keyword arguments inside calls are labels, not locals.
            if paren_depths[index] > 0 and following_value == "=":
                continue
            if previous_value != ".":
                bindings.add(item.string)
            continue

        # Loop/comprehension targets: for item, index in ...
        if previous_value == "for":
            bindings.add(item.string)
            continue
        if previous_value == ",":
            cursor = index - 1
            while cursor >= 0 and significant[cursor].string not in {"for", "in", ";", ":"}:
                if significant[cursor].string in {"=", "("}:
                    break
                cursor -= 1
            if cursor >= 0 and significant[cursor].string == "for":
                bindings.add(item.string)

        # Function parameters: first identifier in each comma-separated
        # parameter segment directly inside a def's parentheses.
        if paren_depths[index] == 1:
            cursor = index - 1
            segment_start = cursor < 0 or significant[cursor].string in {"(", ","}
            if segment_start:
                # Confirm this parenthesis belongs to a function declaration.
                open_index = index - 1
                while open_index >= 0 and significant[open_index].string != "(":
                    open_index -= 1
                if open_index > 0 and significant[open_index - 1].type == tokenize.NAME:
                    def_index = open_index - 2
                    if def_index >= 0 and significant[def_index].string == "def":
                        bindings.add(item.string)

    # Add simple destructuring assignment targets before an assignment operator.
    for index, item in enumerate(significant):
        if item.type != tokenize.OP or item.string not in _ASSIGNMENT_OPERATORS:
            continue
        if item.string == "=" and paren_depths[index] > 0:
            continue
        cursor = index - 1
        while cursor >= 0:
            candidate = significant[cursor]
            if candidate.type == tokenize.NAME and not keyword.iskeyword(candidate.string):
                if cursor == 0 or significant[cursor - 1].string in {"(", "[", "{", ",", ";"}:
                    bindings.add(candidate.string)
            if candidate.string in {"=", ";", ":"}:
                break
            if candidate.type == tokenize.NEWLINE:
                break
            cursor -= 1

    return bindings, function_names


def _fallback_cleaning(source: str) -> str:
    """Conservative lexical fallback for incomplete or malformed submissions."""
    pieces = re.findall(r"[A-Za-z_][A-Za-z_0-9]*|\d+(?:\.\d+)?|[^\s]", source)
    if not pieces:
        return ""
    output: list[str] = []
    for index, value in enumerate(pieces):
        if value.startswith("#"):
            continue
        previous = pieces[index - 1] if index else ""
        following = pieces[index + 1] if index + 1 < len(pieces) else ""
        if value.isidentifier() and not keyword.iskeyword(value):
            if previous not in {".", "import", "from", "as"} and following != "=":
                value = "<ID>"
        output.append(value)
    return " ".join(output)


def preprocess(source: str) -> str:
    """Remove comments/docstrings and normalize local names with lexical tokens.

    External imports, API/attribute names, keyword-argument labels, keywords,
    and literal values are retained. This is intentionally conservative: it
    does not attempt scope-perfect binding resolution.
    """
    if not isinstance(source, str):
        raise TypeError("Source code harus berupa string.")
    normalized_source = source.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized_source.strip():
        raise ValueError("Source code kosong.")

    try:
        items = _tokenize(normalized_source)
    except (tokenize.TokenError, IndentationError):
        cleaned = _fallback_cleaning(normalized_source)
        if not cleaned:
            raise ValueError("Tidak ada token kode setelah preprocessing.")
        return cleaned

    docs = _docstring_lines(normalized_source, items)
    imported = _imported_identifiers(items)
    bindings, function_names = _local_bindings(items)
    local_names = [
        item.string for item in items
        if item.type == tokenize.NAME
        and item.string in bindings
        and item.string not in imported
        and item.string not in {"self", "cls"}
        and not keyword.iskeyword(item.string)
    ]
    mapping: dict[str, str] = {}
    for name in local_names:
        if name not in mapping:
            mapping[name] = f"local_identifier_{len(mapping)}"

    # Also normalize calls to locally declared methods on self/cls/super.
    significant = [item for item in items if item.type not in _TRIVIA]
    significant_positions = {id(item): index for index, item in enumerate(significant)}

    output: list[str] = []
    for item in items:
        if item.type in _TRIVIA or item.start[0] in docs:
            continue
        if item.type == tokenize.ERRORTOKEN and item.string.isspace():
            continue
        value = item.string
        if item.type == tokenize.STRING:
            value = canonical_string(value)
        elif item.type == tokenize.NAME and value in mapping:
            value = mapping[value]
        elif item.type == tokenize.NAME and value in function_names:
            index = significant_positions.get(id(item), -1)
            previous = significant[index - 1].string if index > 0 else ""
            before_previous = significant[index - 2].string if index > 1 else ""
            if previous == "." and before_previous in {"self", "cls"}:
                value = mapping.get(value, value)
        output.append(value)

    cleaned = " ".join(output).strip()
    if not cleaned:
        raise ValueError("Tidak ada token kode setelah preprocessing.")
    return cleaned


def read_source(path) -> str:
    """Read .py or .ipynb source without executing notebook cells."""
    source_path = Path(path)
    if not source_path.is_file():
        raise FileNotFoundError(f"File source code tidak ditemukan: {source_path}")
    from ml.submission_guard import SubmissionIssue, decode_bytes

    try:
        data = source_path.read_bytes()
    except OSError as exc:
        raise SubmissionIssue("tidak_terbaca", f"({source_path.name}: {exc})") from exc
    raw = decode_bytes(data)
    if source_path.suffix.lower() != ".ipynb":
        return raw
    try:
        notebook = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SubmissionIssue("tidak_terbaca", f"(notebook {source_path.name} bukan JSON valid)") from exc
    if not isinstance(notebook, dict):
        raise SubmissionIssue("tidak_terbaca", f"(struktur notebook {source_path.name} tidak dikenal)")
    cells: list[str] = []
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        cell_source = cell.get("source", "")
        text = "".join(cell_source) if isinstance(cell_source, list) else str(cell_source)
        # Magic/shell command notebook (%..., !...) bukan kode Python.
        lines = [line for line in text.split("\n") if not line.lstrip().startswith(("%", "!"))]
        cells.append("\n".join(lines))
    return "\n\n".join(cells)
