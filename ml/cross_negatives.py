# Pasangan negatif lintas soal untuk data latih.
from __future__ import annotations

import random
from collections import defaultdict

LABEL_TIDAK_MIRIP = 0
# Jumlah pasangan negatif lintas soal = 25% dari jumlah pasangan di setiap bagian
DEFAULT_RATIO = 0.25


def file_groups(pairs, groups):
    # Petakan setiap file ke himpunan group tempat file itu muncul.
    mapping = defaultdict(set)
    for (a, b), group in zip(pairs, groups):
        mapping[a].add(group)
        mapping[b].add(group)
    return mapping


# Mengambil pasangan acak dari dua soal berbeda sebagai contoh Tidak Mirip
def cross_assignment_negatives(pairs, groups, index, count, seed=42, existing=None):
    if count <= 0:
        return []
    owner = file_groups(pairs, groups)
    split_files = sorted({key for i in index for key in pairs[i]})
    taken = {frozenset(p) for p in (existing if existing is not None else pairs)}
    rng = random.Random(seed)
    result = []
    attempts = 0
    limit = count * 50
    while len(result) < count and attempts < limit and len(split_files) > 1:
        attempts += 1
        a, b = rng.sample(split_files, 2)
        if owner[a] & owner[b]:
            continue  # masih satu soal, bukan negatif lintas soal
        pair = frozenset((a, b))
        if pair in taken:
            continue
        taken.add(pair)
        first, second = sorted((a, b))
        result.append((first, second, sorted(owner[first])[0]))
    return result
