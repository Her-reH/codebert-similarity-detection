"""Catatan rentang 30/80 tersimpan di detection_results dan kolom lama dibuang saat migrasi."""
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest import mock

import database.connection as connection_module
from database.init_db import create_tables


class DetectionNoteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.db_path = Path(self.tmp.name) / "database.db"
        self.patcher = mock.patch.object(connection_module, "DATABASE_PATH", self.db_path)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        self.tmp.cleanup()

    def test_old_columns_dropped_and_note_kept(self):
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.executescript("""
                CREATE TABLE detection_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, assignment_id INTEGER NOT NULL,
                    submission_a_id INTEGER NOT NULL, submission_b_id INTEGER NOT NULL,
                    similarity_score REAL NOT NULL, cosine_similarity REAL, svm_probability REAL,
                    svm_label INTEGER NOT NULL, raw_svm_label INTEGER, decision_note TEXT,
                    detected_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
                INSERT INTO detection_results (assignment_id, submission_a_id, submission_b_id,
                    similarity_score, svm_label, raw_svm_label, decision_note)
                VALUES (1, 1, 2, 85.0, 1, 1, 'catatan');
            """)
        create_tables()
        with closing(sqlite3.connect(self.db_path)) as conn:
            columns = [row[1] for row in conn.execute("PRAGMA table_info(detection_results)")]
            note = conn.execute("SELECT decision_note FROM detection_results").fetchone()[0]
        self.assertNotIn("svm_probability", columns)
        self.assertNotIn("raw_svm_label", columns)
        self.assertIn("decision_note", columns)
        self.assertEqual(note, "catatan")


if __name__ == "__main__":
    unittest.main()
