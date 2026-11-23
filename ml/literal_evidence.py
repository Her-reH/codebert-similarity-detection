"""Literal langka yang dipakai bersama (string/angka khas yang hanya muncul di sedikit kiriman).

Prinsip MOSS: yang menjadi bukti adalah kekhasan yang dibagi berdua, bukan hal
yang dipakai seluruh kelas. Literal yang diberikan dosen di soal (nama kolom,
jumlah data) muncul di banyak kiriman sehingga otomatis tidak dianggap langka.
"""
from __future__ import annotations

import io
import tokenize
from collections import Counter
from functools import lru_cache

TRIVIAL = {"0", "1", "2", "-1", "True", "False", "None"}


@lru_cache(maxsize=2048)
def distinctive_literals(source: str) -> frozenset:
    found = set()
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type not in (tokenize.STRING, tokenize.NUMBER):
                continue
            value = token.string
            if token.type == tokenize.STRING:
                body = value.lstrip("rbfuRBFU")
                for quote in ('"""', "'''", '"', "'"):
                    if body.startswith(quote) and body.endswith(quote) and len(body) >= 2 * len(quote):
                        value = body[len(quote):-len(quote)]
                        break
            if value not in TRIVIAL and len(value) > 1:
                found.add(value)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        pass
    return frozenset(found)


class LiteralContext:
    """Frekuensi dokumen literal dalam satu kelas."""

    def __init__(self, sources):
        sources = list(sources)
        self.size = len(sources)
        self.df = Counter(x for source in sources for x in distinctive_literals(source))
        self.limit = max(2, int(0.1 * self.size))

    def rare(self, source):
        return {x for x in distinctive_literals(source) if self.df.get(x, 0) <= self.limit}

    def shared(self, source_a, source_b):
        """Kembalikan (jumlah literal langka bersama, Jaccard, contoh literal)."""
        a, b = self.rare(source_a), self.rare(source_b)
        common, union = a & b, a | b
        return len(common), (len(common) / len(union) if union else 0.0), sorted(common)[:6]
