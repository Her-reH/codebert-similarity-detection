# Reproducible pair-level splitting that keeps assignment/source groups intact.
from __future__ import annotations

import numpy as np
from sklearn.model_selection import GroupShuffleSplit


# Membagi data 70/15/15 per grup soal, sehingga satu soal tidak muncul di dua bagian
def group_aware_split(labels, groups, seed=42, attempts=300):
    labels = np.asarray(labels, dtype=int)
    groups = np.asarray(groups, dtype=object)
    if len(labels) != len(groups) or len(labels) < 6:
        raise ValueError("Jumlah pasangan tidak cukup atau panjang labels/groups berbeda.")
    unique_groups = np.unique(groups)
    if len(unique_groups) < 3:
        raise ValueError("Diperlukan minimal 3 group independen untuk train/validation/test.")
    required = {0, 1, 2}
    best = None
    best_score = float("inf")
    for offset in range(attempts):
        random_state = seed + offset
        outer = GroupShuffleSplit(n_splits=1, test_size=0.30, random_state=random_state)
        train_idx, hold_idx = next(outer.split(np.zeros(len(labels)), labels, groups))
        hold_groups = groups[hold_idx]
        if len(np.unique(hold_groups)) < 2:
            continue
        inner = GroupShuffleSplit(n_splits=1, test_size=0.50,
                                  random_state=random_state + 10007)
        validation_rel, test_rel = next(
            inner.split(np.zeros(len(hold_idx)), labels[hold_idx], hold_groups)
        )
        val_idx, test_idx = hold_idx[validation_rel], hold_idx[test_rel]
        splits = (train_idx, val_idx, test_idx)
        classes = [set(np.unique(labels[idx]).tolist()) for idx in splits]
        missing = sum(len(required - observed) for observed in classes)
        fractions = [len(idx) / len(labels) for idx in splits]
        score = missing * 100 + sum(abs(a - b) for a, b in zip(fractions, (0.70, 0.15, 0.15)))
        if score < best_score:
            best, best_score = splits, score
        if missing == 0:
            break
    if best is None:
        raise ValueError("Group-aware split gagal membentuk partisi independen.")
    train_idx, validation_idx, test_idx = best
    # Explicit leakage guard: every assignment/source group may occur in one split only.
    group_sets = [set(groups[idx]) for idx in best]
    if (group_sets[0] & group_sets[1] or group_sets[0] & group_sets[2]
            or group_sets[1] & group_sets[2]):
        raise RuntimeError("Data leakage terdeteksi: group muncul pada lebih dari satu split.")
    if best_score >= 100:
        distribution = {name: sorted(set(labels[idx].tolist()))
                        for name, idx in (("train", train_idx), ("validation", validation_idx), ("test", test_idx))}
        raise ValueError(
            "Tidak ditemukan split group-aware yang memuat semua kelas 0, 1, 2 "
            f"pada train, validation, dan test. Distribusi split terbaik: {distribution}"
        )
    return train_idx, validation_idx, test_idx
