"""Group-aware pair splitting helpers retained for reproducible experiments."""
from __future__ import annotations

import posixpath


def _norm_path(value):
    return str(value or "").replace("\\", "/").strip("/")


def _pair_group_roots(pairs):
    """Map every source path to a namespaced assignment/group key.

    Explicit group identifiers are namespaced by their source directory. Files with
    missing identifiers fall back to one holdout group per source directory.
    """
    if hasattr(pairs, "to_dict"):
        records = pairs.to_dict("records")
    else:
        records = list(pairs)
    file_groups = {}
    original_keys = {}
    for row in records:
        original_first = row.get("File_1", row.get("file_1", row.get("source_a", "")))
        original_second = row.get("File_2", row.get("file_2", row.get("source_b", "")))
        first = _norm_path(original_first)
        second = _norm_path(original_second)
        if not first or not second:
            raise ValueError("Pair dataset memiliki referensi file kosong.")
        namespace_a = posixpath.dirname(first)
        namespace_b = posixpath.dirname(second)
        group = row.get("Group", row.get("group"))
        group_missing = group is None or str(group).strip() == "" or str(group).lower() == "nan"
        if not group_missing:
            if namespace_a != namespace_b:
                raise ValueError(f"Pasangan melintasi namespace sumber: {first}, {second}")
            key = f"{namespace_a}::{str(group).strip()}"
        else:
            if namespace_a != namespace_b:
                raise ValueError(f"Pasangan tanpa Group melintasi namespace sumber: {first}, {second}")
            key = f"{namespace_a}::__unassigned_source__"
        for name, original in ((first, original_first), (second, original_second)):
            previous = file_groups.get(name)
            if previous is not None and previous != key:
                raise ValueError(f"File {name} memiliki Group yang konflik: {previous} vs {key}")
            file_groups[name] = key
            original_keys[str(original)] = key
    file_groups.update(original_keys)
    return file_groups
