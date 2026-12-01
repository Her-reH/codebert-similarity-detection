from pathlib import Path

from database.connection import get_connection
from database.repositories.detection_repository import DetectionRepository
from database.repositories.submission_repository import SubmissionRepository
from database.repositories.template_repository import TemplateRepository
from ml.detector import SimilarityDetector
from ml.preprocessing import read_source
from ml.submission_guard import SubmissionIssue

# Deteksi baru bisa dijalankan bila minimal ada 2 source code
MIN_SUBMISSIONS = 2


# Penghubung antara halaman dosen, database, dan modul deteksi (ml)
class DetectionService:
    def __init__(self, detector=None):
        self.detector = detector or SimilarityDetector()
        self.submission_repository = SubmissionRepository()
        self.detection_repository = DetectionRepository()
        self.template_repository = TemplateRepository()
        # [(nama file, alasan)] kiriman yang tidak dapat dinilai pada run terakhir.
        self.last_skipped = []

    # Membaca semua file kiriman untuk satu tugas; file yang hilang atau rusak dilewati
    def _load_items(self, assignment_id):
        connection = get_connection()
        try:
            rows = connection.execute(
                "SELECT id, file_path FROM submissions "
                "WHERE assignment_id = ? ORDER BY id",
                (assignment_id,),
            ).fetchall()
        finally:
            connection.close()
        items, names, skipped = [], {}, []
        for row in rows:
            path = self.submission_repository.stored_file(row["file_path"])
            names[row["id"]] = Path(row["file_path"]).name
            if not path.is_file():
                skipped.append((names[row["id"]], "File kiriman tidak ditemukan di penyimpanan."))
                continue
            try:
                items.append((row["id"], read_source(path)))
            except (SubmissionIssue, ValueError, OSError) as error:
                skipped.append((names[row["id"]], str(error)))
        return items, names, skipped

    # Menjalankan deteksi untuk satu tugas lalu menyimpan hasilnya ke database
    def run(self, assignment_id, progress=None):
        items, names, skipped = self._load_items(assignment_id)
        if len(items) < MIN_SUBMISSIONS:
            detail = "; ".join(f"{name}: {reason}" for name, reason in skipped)
            raise ValueError(
                "Source code yang dapat dinilai kurang dari 2 file." + (f" {detail}" if detail else "")
            )
        # Template dari dosen (kode awal) ikut dikirim agar bagian template tidak dihitung mirip
        templates = self.template_repository.read_sources(assignment_id)
        results = self.detector.compare(items, progress, template_sources=templates or None)
        skipped += [(names.get(sid, str(sid)), message) for sid, _code, message in self.detector.last_skipped]
        self.last_skipped = skipped
        self.detection_repository.save_results(assignment_id, results)
        return len(results)

    # Menghitung ulang detail satu pasangan untuk halaman detail kemiripan
    def detail(self, path_a, path_b, assignment_id=None):
        code_a = read_source(self.submission_repository.stored_file(path_a))
        code_b = read_source(self.submission_repository.stored_file(path_b))
        templates = self.template_repository.read_sources(assignment_id) if assignment_id else None
        result = self.detector.detail(code_a, code_b, template_sources=templates or None)
        result["kode_a"] = code_a
        result["kode_b"] = code_b
        return result
