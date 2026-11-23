"""Rasio kesamaan urutan yang aman untuk input besar.

SequenceMatcher (difflib) dipakai persis seperti sebelumnya selama
len(a) * len(b) <= EXACT_BUDGET. Batas ini di atas pasangan terbesar pada data
latih (1,44 juta) sehingga fitur training/inference untuk kode normal identik.
Di atas batas (file raksasa atau sangat repetitif, yang membuat difflib
kuadratik) dipakai rasio LCS eksak berbasis bit-parallel: 2*LCS/(|a|+|b|).
"""
from __future__ import annotations

from difflib import SequenceMatcher

EXACT_BUDGET = 4_000_000


def lcs_length(sequence_a, sequence_b) -> int:
    if not sequence_a or not sequence_b:
        return 0
    if len(sequence_a) < len(sequence_b):
        sequence_a, sequence_b = sequence_b, sequence_a
    masks: dict = {}
    for index, value in enumerate(sequence_a):
        masks[value] = masks.get(value, 0) | (1 << index)
    state = 0
    for value in sequence_b:
        matches = masks.get(value, 0)
        x = matches | state
        y = (state << 1) | 1
        state = x & ~(x - y)
    return state.bit_count()


def sequence_ratio(sequence_a, sequence_b) -> float:
    if not sequence_a and not sequence_b:
        return 1.0
    if len(sequence_a) * len(sequence_b) <= EXACT_BUDGET:
        return SequenceMatcher(None, sequence_a, sequence_b, autojunk=False).ratio()
    return 2.0 * lcs_length(sequence_a, sequence_b) / (len(sequence_a) + len(sequence_b))
