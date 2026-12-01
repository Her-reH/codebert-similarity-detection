# Small source variants generated with Python tokenization only.
from __future__ import annotations

import io
import keyword
import tokenize
from dataclasses import dataclass


# Satu variasi kode beserta nama jenis perubahannya
@dataclass(frozen=True)
class SourceVariant:
    source: str
    changed: bool


# Mengganti nama variabel buatan pengguna dengan nama lain (simulasi penyamaran)
def _rename_identifiers(source: str) -> str:
    protected = {
        "np", "pd", "plt", "sns", "torch", "nn", "F", "self", "cls",
        "print", "len", "range", "sum", "min", "max", "abs", "all", "any",
        "enumerate", "zip", "list", "dict", "set", "tuple", "int", "float",
        "str", "bool", "super", "open", "isinstance", "type",
    }
    try:
        items = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError):
        return source

    replacements: dict[str, str] = {}
    output = []
    import_lines = set()
    in_import = False
    current_line = None
    for token in items:
        if token.start[0] != current_line:
            current_line = token.start[0]
            in_import = False
        if token.type == tokenize.NAME and token.string in {"import", "from"}:
            in_import = True
        if in_import:
            import_lines.add(token.start[0])
    for index, item in enumerate(items):
        replacement = item.string
        if item.type == tokenize.NAME and not keyword.iskeyword(item.string) and item.start[0] not in import_lines:
            previous = items[index - 1].string if index else None
            following = items[index + 1].string if index + 1 < len(items) else None
            if item.string not in protected and following != "(" and previous != ".":
                if item.string not in replacements:
                    replacements[item.string] = f"renamed_{len(replacements) + 1}"
                replacement = replacements[item.string]
        output.append(item._replace(string=replacement))
    return tokenize.untokenize(output)


def create_variants(source: str):
    if not isinstance(source, str):
        raise TypeError("Source code harus berupa string.")

    # Formatting-only variants are created without changing token values.
    syntax = source.replace("\r\n", "\n").replace("\r", "\n")
    if syntax == source:
        syntax = source.rstrip() + "\n\n"

    formatted = "\n".join(line.rstrip() for line in syntax.splitlines())
    if formatted == source:
        formatted = source.replace("\n\n", "\n")
    if formatted and not formatted.endswith("\n"):
        formatted += "\n"

    identifier = _rename_identifiers(source)
    addition = source + ("\n" if source and not source.endswith("\n") else "") + \
        '# Additional diagnostic output\nprint("Source analysis completed")\n'

    return {
        "syntax": SourceVariant(syntax, syntax != source),
        "format": SourceVariant(formatted, formatted != source),
        "identifier": SourceVariant(identifier, identifier != source),
        "addition": SourceVariant(addition, addition != source),
    }
