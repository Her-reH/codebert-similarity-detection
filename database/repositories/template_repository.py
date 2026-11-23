"""Penyimpanan kode template/starter dosen per tugas (tanpa migrasi database).

File disimpan di data/templates/assignment_<id>/<nama file>. Satu tugas boleh
memiliki beberapa file template (mis. kerangka .py dan notebook).
"""
import shutil
from pathlib import Path

from database.connection import BASE_DIR

ALLOWED_EXTENSIONS = (".py", ".ipynb")
TEMPLATE_DIR = BASE_DIR / "data" / "templates"


class TemplateRepository:
    def __init__(self, storage_dir=None):
        self.storage_dir = Path(storage_dir) if storage_dir else TEMPLATE_DIR

    def folder(self, assignment_id):
        return self.storage_dir / f"assignment_{int(assignment_id)}"

    def list_files(self, assignment_id):
        folder = self.folder(assignment_id)
        if not folder.is_dir():
            return []
        return sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in ALLOWED_EXTENSIONS)

    def add(self, assignment_id, source_path):
        from ml.preprocessing import read_source
        from ml.submission_guard import check_source

        source_path = Path(source_path)
        if source_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ValueError("Template harus berupa file .py atau .ipynb.")
        check_source(read_source(source_path))  # tolak file kosong/biner/rusak
        folder = self.folder(assignment_id)
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / source_path.name
        shutil.copyfile(source_path, target)
        return target

    def clear(self, assignment_id):
        folder = self.folder(assignment_id)
        if folder.is_dir():
            shutil.rmtree(folder)

    def read_sources(self, assignment_id):
        from ml.preprocessing import read_source

        sources = []
        for path in self.list_files(assignment_id):
            try:
                sources.append(read_source(path))
            except ValueError:
                continue
        return sources
