from __future__ import annotations

import re
from collections import Counter
from typing import Any

from ml.labels import NOT_SIMILAR, SIMILAR, VERY_SIMILAR

LABEL_STRATEGY = "hf_levels"
_LEVEL_PATTERN = re.compile(r"level([1-6])", flags=re.IGNORECASE)
_LEVEL_LOOKUP = {str(level): level for level in range(1, 7)}
_AMBIGUOUS_KIND_PREFIXES = ("panjang-salin-",)


def _parse_binary_label(raw_label: Any, row_number: Any) -> int:
    """Parse the source CSV's binary label without passing None to int()."""
    if raw_label is None:
        raise ValueError(
            f"Label biner sumber kosong pada baris {row_number}."
        )

    label_text = str(raw_label).strip()
    if label_text == "0":
        return NOT_SIMILAR
    if label_text == "1":
        return 1

    raise ValueError(
        f"Label biner sumber harus 0 atau 1 pada baris {row_number}; "
        f"ditemukan {label_text!r}."
    )


def derive_training_rows(rows: list[dict]) -> tuple[list[dict], dict]:
    """Map binary labels + Kind metadata to 0/1/2 without editing the CSV.

    Policy:
      - source Label=0 -> 0 (independent / not similar)
      - positive pairs whose highest transformation level is 1-3 -> 2
      - positive pairs whose highest transformation level is 4-6 -> 1
      - length-dependent copy categories are excluded because copied extent
        changes overall similarity independently of transformation level.
    """
    selected: list[dict] = []
    excluded: Counter[str] = Counter()
    class_counts: Counter[int] = Counter()
    level_counts: Counter[int] = Counter()

    for row in rows:
        raw = row.get("raw") or {}
        raw_label = row.get("label")
        binary_label = _parse_binary_label(raw_label, row.get("row_number"))

        if binary_label == NOT_SIMILAR:
            mapped_label = NOT_SIMILAR
            level_basis: list[int] = []
            policy_reason = "original_independent_label_0"
        else:
            kind_value = raw.get("Kind", raw.get("kind", ""))
            kind = str(kind_value).strip().lower()
            if any(kind.startswith(prefix) for prefix in _AMBIGUOUS_KIND_PREFIXES):
                excluded["copy_extent_unspecified_or_variable"] += 1
                continue

            level_matches = _LEVEL_PATTERN.findall(kind)
            level_basis = [
                _LEVEL_LOOKUP[match]
                for match in level_matches
                if match in _LEVEL_LOOKUP
            ]
            if not level_basis:
                excluded["positive_kind_without_level"] += 1
                continue

            highest_level = max(level_basis)
            mapped_label = VERY_SIMILAR if highest_level <= 3 else SIMILAR
            level_counts[highest_level] += 1
            policy_reason = f"highest_transformation_level_{highest_level}"

        prepared = dict(row)
        prepared["label"] = mapped_label
        prepared["derived_label_reason"] = policy_reason
        prepared["transformation_levels"] = level_basis
        selected.append(prepared)
        class_counts[mapped_label] += 1

    expected_classes = {NOT_SIMILAR, SIMILAR, VERY_SIMILAR}
    if set(class_counts) != expected_classes:
        raise ValueError(
            "Derivasi label tidak menghasilkan ketiga kelas. "
            f"Distribusi={dict(class_counts)}, excluded={dict(excluded)}"
        )

    summary = {
        "strategy": LABEL_STRATEGY,
        "source_dataset": {
            "title": "Python Plagiarism Code Dataset",
            "url": "https://huggingface.co/datasets/nop12/python_plagiarism_code_dataset",
            "used_fields": ["Label", "Kind", "Group"],
        },
        "original_rows": len(rows),
        "included_rows": len(selected),
        "excluded_rows": sum(excluded.values()),
        "excluded_reasons": dict(excluded),
        "label_distribution": {
            str(key): value for key, value in sorted(class_counts.items())
        },
        "transformation_level_distribution": {
            str(key): value for key, value in sorted(level_counts.items())
        },
        "mapping": {
            "0": "Tidak Mirip: original binary Label=0",
            "2": "Sangat Mirip: positive pair with highest Kind level 1-3",
            "1": "Mirip: positive pair with highest Kind level 4-6",
        },
        "mixed_level_rule": "Use the highest numbered transformation level in Kind.",
        "exclusion_rule": (
            "Exclude Kind categories beginning with 'panjang-salin-' because copied extent "
            "(full/partial/added) changes overall similarity independently of transformation level."
        ),
        "ground_truth_note": (
            "Three classes are operationally derived from the dataset's documented transformation "
            "levels; they are not native three-class labels supplied by the source CSV."
        ),
    }
    return selected, summary


# ---------------------------------------------------------------------------
# hf_levels_copy_extent: sertakan pasangan "panjang-salin-*" (salin penuh/sebagian/tambah)
# ---------------------------------------------------------------------------
LABEL_STRATEGY_COPY_EXTENT = "hf_levels_copy_extent"
_COPY_PREFIX = "panjang-salin-"


def _copy_kind_label(kind: str):
    """Label untuk Kind panjang-salin-<penuh|sebagian|tambah>-levelN."""
    levels = [int(x) for x in _LEVEL_PATTERN.findall(kind)]
    if not levels:
        return None, None
    level = max(levels)
    if "-sebagian-" in kind:
        return SIMILAR, f"partial_copy_level_{level}"
    return (VERY_SIMILAR if level <= 3 else SIMILAR), f"full_or_padded_copy_level_{level}"


def derive_training_rows_copy_extent(rows: list[dict]) -> tuple[list[dict], dict]:
    """hf_levels + pasangan salin dengan cakupan bervariasi, diberi label terdokumentasi.

    * salin penuh / salin + tambah kode, level N -> aturan level (1-3 Sangat Mirip, 4-6 Mirip)
    * salin sebagian, level berapa pun        -> Mirip
    * salin vs salin (dua turunan satu sumber) -> Mirip bila salah satunya salinan
      sebagian, selain itu aturan level atas level tertinggi kedua turunan
    """
    base_rows = []
    copy_rows = []
    for row in rows:
        kind = str((row.get("raw") or {}).get("Kind", "")).strip().lower()
        (copy_rows if kind.startswith(_COPY_PREFIX) else base_rows).append(row)
    selected, summary = derive_training_rows(base_rows)

    # Level setiap turunan terhadap file asli, dari baris salin-<jenis>-levelN.
    derived_level: dict[str, tuple[int, bool]] = {}
    for row in copy_rows:
        kind = str(row["raw"].get("Kind", "")).strip().lower()
        levels = [int(x) for x in _LEVEL_PATTERN.findall(kind)]
        if not levels:
            continue
        for path in (row["file_1"], row["file_2"]):
            if not path.endswith("_orig.py"):
                derived_level[path] = (max(levels), "-sebagian-" in kind)

    added: Counter[str] = Counter()
    class_counts: Counter[int] = Counter(int(r["label"]) for r in selected)
    unresolved = 0
    for row in copy_rows:
        kind = str(row["raw"].get("Kind", "")).strip().lower()
        if kind == "panjang-salin-vs-salin":
            a = derived_level.get(row["file_1"])
            b = derived_level.get(row["file_2"])
            if a is None or b is None:
                unresolved += 1
                continue
            level, partial = max(a[0], b[0]), a[1] or b[1]
            label = SIMILAR if partial or level > 3 else VERY_SIMILAR
            reason = f"two_derived_copies_level_{level}{'_partial' if partial else ''}"
        else:
            label, reason = _copy_kind_label(kind)
            if label is None:
                unresolved += 1
                continue
        prepared = dict(row)
        prepared["label"] = label
        prepared["derived_label_reason"] = reason
        selected.append(prepared)
        added[str(reason).split("_level")[0]] += 1
        class_counts[label] += 1

    summary = dict(summary)
    summary.update({
        "strategy": LABEL_STRATEGY_COPY_EXTENT,
        "included_rows": len(selected),
        "excluded_rows": unresolved,
        "excluded_reasons": {"copy_pair_without_resolvable_level": unresolved} if unresolved else {},
        "copy_extent_rows_added": dict(added),
        "label_distribution": {str(k): v for k, v in sorted(class_counts.items())},
        "copy_extent_rules": {
            "penuh/tambah levelN": "1-3 Sangat Mirip, 4-6 Mirip",
            "sebagian levelN": "Mirip",
            "salin-vs-salin": "Mirip jika salah satu salinan sebagian, selain itu aturan level tertinggi",
        },
        "exclusion_rule": "Tidak ada pengecualian kategori; semua jenis salin diberi label terdokumentasi.",
    })
    return selected, summary
