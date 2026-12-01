# Load labeled pairs and resolve original source files without altering datasets.
from __future__ import annotations

import csv
import zipfile
from pathlib import Path


# Nama kolom yang diterima untuk file A, file B, dan label
PAIR_COLUMNS = {
    "file_1": ("file_1", "file1", "source_a", "path_a", "file_a"),
    "file_2": ("file_2", "file2", "source_b", "path_b", "file_b"),
    "label": ("label", "label_3class", "human_label"),
}


def _column_name(columns, aliases, required=True):
    normalized = {str(name).strip().lower(): name for name in columns}
    for alias in aliases:
        if alias in normalized:
            return normalized[alias]
    if required:
        raise ValueError(f"Kolom dataset tidak ditemukan. Diperlukan salah satu: {aliases}")
    return None


# Membaca CSV pasangan berlabel menjadi daftar baris
def load_pair_rows(csv_path):
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(path)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV pasangan tidak memiliki header.")
        col_a = _column_name(reader.fieldnames, PAIR_COLUMNS["file_1"])
        col_b = _column_name(reader.fieldnames, PAIR_COLUMNS["file_2"])
        col_label = _column_name(reader.fieldnames, PAIR_COLUMNS["label"])
        col_group = _column_name(reader.fieldnames, ("group", "assignment", "task_id"), False)
        rows = []
        for index, row in enumerate(reader, start=2):
            rows.append({
                "file_1": str(row.get(col_a, "")).strip(),
                "file_2": str(row.get(col_b, "")).strip(),
                "label": row.get(col_label),
                "group": row.get(col_group) if col_group else None,
                "row_number": index,
                "raw": row,
            })
    return rows


# Membaca isi file source code dari folder dataset atau dari file zip
class SourceResolver:
    def __init__(self, source_root=None, source_archive=None, archive_prefix=None):
        self.source_root = Path(source_root).resolve() if source_root else None
        self.source_archive = Path(source_archive) if source_archive else None
        self.archive_prefix = archive_prefix.strip("/") if archive_prefix else None
        self._zip: zipfile.ZipFile | None = None
        self._members: set[str] | None = None
        if self.source_archive:
            if not self.source_archive.is_file():
                raise FileNotFoundError(self.source_archive)
            archive = zipfile.ZipFile(self.source_archive, "r")
            self._zip = archive
            self._members = {name for name in archive.namelist() if not name.endswith("/")}

    def close(self):
        if self._zip:
            self._zip.close()
            self._zip = None

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def read(self, reference):
        ref = str(reference or "").replace("\\", "/").lstrip("./")
        if not ref:
            raise ValueError("Referensi source code kosong.")
        if self.source_root:
            candidate = (self.source_root / ref).resolve()
            if self.source_root == candidate or self.source_root in candidate.parents:
                if candidate.is_file():
                    return candidate.read_text(encoding="utf-8-sig", errors="replace")
        if self._zip is not None:
            archive = self._zip
            members = self._members
            if members is None:
                raise RuntimeError("Indeks anggota ZIP belum tersedia.")
            candidates = []
            if self.archive_prefix:
                candidates.append(f"{self.archive_prefix}/{ref}")
            candidates.extend((
                f"Machine_Learning/huggingface/{ref}",
                f"Machine_Learning/kaggle/{ref}",
                ref,
            ))
            member = next((name for name in candidates if name in members), None)
            if member is None:
                suffix = "/" + ref
                matches = [name for name in members if name.endswith(suffix)]
                if len(matches) == 1:
                    member = matches[0]
            if member is None:
                raise FileNotFoundError(f"Source tidak ditemukan di archive: {ref}")
            raw = archive.read(member)
            if member.lower().endswith(".ipynb"):
                import json
                notebook = json.loads(raw.decode("utf-8-sig", errors="replace"))
                cells = []
                for cell in notebook.get("cells", []):
                    if cell.get("cell_type") == "code":
                        text = cell.get("source", "")
                        cells.append("".join(text) if isinstance(text, list) else str(text))
                return "\n\n".join(cells)
            return raw.decode("utf-8-sig", errors="replace")
        raise FileNotFoundError(
            f"Tidak dapat membaca {ref}. Berikan --source-root atau --source-archive."
        )
