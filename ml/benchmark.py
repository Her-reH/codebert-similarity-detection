"""Benchmark folder tugas (mis. uji1) dengan ground truth dari labels.csv.

Format labels.csv (UTF-8, header wajib):

    file_a,file_b,label
    mhs_01.py,mhs_02.py,2
    mhs_03.py,mhs_04.py,1

Label boleh angka (0/1/2) atau nama ("Tidak Mirip", "Mirip", "Sangat Mirip").
Urutan file_a/file_b tidak berpengaruh. Pasangan yang TIDAK tercantum dianggap
0 (Tidak Mirip) dan jumlahnya dilaporkan; gunakan strict=True bila setiap
pasangan wajib diberi label eksplisit. Untuk 30 file (435 pasangan) cukup
cantumkan pasangan positif, asalkan pasangan lain memang sudah diperiksa.
"""
from __future__ import annotations

import csv
from itertools import combinations
from pathlib import Path

from ml.labels import LABEL_NAMES

SUPPORTED_SUFFIXES = {".py", ".ipynb"}
_NAME_TO_LABEL = {name.lower(): label for label, name in LABEL_NAMES.items()}


def _parse_label(value, row_number) -> int:
    text = str(value).strip()
    if text in {"0", "1", "2"}:
        return int(text)
    if text.lower() in _NAME_TO_LABEL:
        return _NAME_TO_LABEL[text.lower()]
    raise ValueError(f"Label tidak valid pada baris {row_number}: {value!r}")


def list_sources(folder) -> list[Path]:
    folder = Path(folder)
    files = sorted(
        path for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES
    )
    if len(files) < 2:
        raise ValueError(f"Minimal 2 file source diperlukan di {folder}.")
    return files


def load_pair_labels(labels_csv, file_names, strict=False):
    """Kembalikan (dict pasangan->label, jumlah pasangan default 0)."""
    names = set(file_names)
    labels: dict[frozenset, int] = {}
    with Path(labels_csv).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"file_a", "file_b", "label"}
        if not reader.fieldnames or not required <= {name.strip() for name in reader.fieldnames}:
            raise ValueError("labels.csv wajib memiliki kolom file_a,file_b,label.")
        for row_number, row in enumerate(reader, start=2):
            left, right = row["file_a"].strip(), row["file_b"].strip()
            if left == right:
                raise ValueError(f"Pasangan file sama pada baris {row_number}.")
            for name in (left, right):
                if name not in names:
                    raise ValueError(f"File {name!r} pada baris {row_number} tidak ada di folder.")
            key = frozenset((left, right))
            if key in labels:
                raise ValueError(f"Pasangan duplikat pada baris {row_number}: {left}, {right}.")
            labels[key] = _parse_label(row["label"], row_number)

    all_pairs = [frozenset(pair) for pair in combinations(sorted(names), 2)]
    missing = [pair for pair in all_pairs if pair not in labels]
    if strict and missing:
        example = ", ".join(sorted(missing[0]))
        raise ValueError(f"{len(missing)} pasangan belum berlabel (contoh: {example}).")
    for pair in missing:
        labels[pair] = 0
    return labels, len(missing)
