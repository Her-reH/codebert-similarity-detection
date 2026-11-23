"""Pasangan negatif lintas soal untuk data latih.

Data latih Tidak Mirip sebagian besar berupa dua solusi berbeda untuk soal yang
sama, sehingga masih punya banyak kesamaan (import, nama variabel, pola umum).
Pasangan yang jauh lebih berbeda (cosine mendekati nol atau negatif, kesamaan
leksikal hampir nol) jarang muncul. Di wilayah fitur itu SVM RBF tidak punya
contoh Tidak Mirip, sehingga prediksinya bisa melenceng ke Mirip.

Modul ini menambah pasangan dua file dari soal (group) yang berbeda dengan label
Tidak Mirip. File diambil hanya dari split yang sama, jadi pembagian
train/validation/test tetap terjaga. Pengambilan acak dikunci seed.
"""
from __future__ import annotations

import random
from collections import defaultdict

LABEL_TIDAK_MIRIP = 0
DEFAULT_RATIO = 0.25


def file_groups(pairs, groups):
    """Petakan setiap file ke himpunan group tempat file itu muncul."""
    mapping = defaultdict(set)
    for (a, b), group in zip(pairs, groups):
        mapping[a].add(group)
        mapping[b].add(group)
    return mapping


def cross_assignment_negatives(pairs, groups, index, count, seed=42, existing=None):
    """Ambil `count` pasangan file lintas group dari pasangan pada `index`.

    Mengembalikan list (file_a, file_b, group). Group pasangan baru mengikuti
    group file pertama agar GroupKFold tetap mengelompokkan per soal.
    """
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
