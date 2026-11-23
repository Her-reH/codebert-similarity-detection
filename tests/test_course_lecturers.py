"""Relasi banyak-ke-banyak mata kuliah dan dosen pengampu, termasuk migrasi database lama."""
import sqlite3
import tempfile
from contextlib import closing
import unittest
from pathlib import Path
from unittest import mock

import database.connection as connection_module
from database.init_db import create_tables
from database.repositories.assignment_repository import AssignmentRepository
from database.repositories.course_repository import CourseRepository
from database.seed_db import seed_database


class CourseLecturerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.db_path = Path(self.tmp.name) / "database.db"
        self.patcher = mock.patch.object(connection_module, "DATABASE_PATH", self.db_path)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        self.tmp.cleanup()

    def lecturer_ids(self, *nids):
        with closing(sqlite3.connect(self.db_path)) as conn:
            marks = ", ".join("?" for _ in nids)
            rows = conn.execute(f"SELECT nid, id FROM lecturers WHERE nid IN ({marks})", nids).fetchall()
        found = {str(nid): lecturer_id for nid, lecturer_id in rows}
        return [found[nid] for nid in nids]

    def test_course_can_have_many_lecturers_and_lecturer_many_courses(self):
        create_tables()
        seed_database()
        repo = CourseRepository()
        campus_id = 1
        dosen_1, dosen_2 = self.lecturer_ids("22220001", "22220002")

        repo.create(campus_id, [dosen_1, dosen_2], "Deep Learning")
        course = next(c for c in repo.find_by_campus(campus_id) if c["name"] == "Deep Learning")
        self.assertEqual(sorted(repo.find_lecturer_ids(course["id"])), sorted([dosen_1, dosen_2]))
        self.assertEqual(len(course["lecturer_names"].split("\n")), 2)

        # Dosen 1 sekarang mengampu Machine Learning dan Deep Learning.
        names = {c["name"] for c in AssignmentRepository().find_courses_by_lecturer(dosen_1, campus_id)}
        self.assertTrue({"Machine Learning", "Deep Learning"} <= names)

        repo.update(course["id"], campus_id, [dosen_2], "Deep Learning")
        self.assertEqual(repo.find_lecturer_ids(course["id"]), [dosen_2])
        names = {c["name"] for c in AssignmentRepository().find_courses_by_lecturer(dosen_1, campus_id)}
        self.assertNotIn("Deep Learning", names)

        repo.delete(course["id"], campus_id)
        with closing(sqlite3.connect(self.db_path)) as conn:
            left = conn.execute("SELECT COUNT(*) FROM course_lecturers WHERE course_id = ?",
                                (course["id"],)).fetchone()[0]
        self.assertEqual(left, 0)

    def test_old_database_with_lecturer_id_is_migrated(self):
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.executescript("""
                CREATE TABLE campuses (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE);
                CREATE TABLE lecturers (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL UNIQUE,
                                        nid INTEGER NOT NULL UNIQUE, name TEXT NOT NULL);
                CREATE TABLE courses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, campus_id INTEGER NOT NULL,
                    lecturer_id INTEGER NOT NULL, name TEXT NOT NULL COLLATE NOCASE,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE (campus_id, name));
                INSERT INTO campuses (name) VALUES ('Ancol');
                INSERT INTO lecturers (user_id, nid, name) VALUES (1, 22220001, 'Dosen Ancol 1');
                INSERT INTO courses (campus_id, lecturer_id, name) VALUES (1, 1, 'Machine Learning');
            """)
        create_tables()
        with closing(sqlite3.connect(self.db_path)) as conn:
            columns = {row[1] for row in conn.execute("PRAGMA table_info(courses)")}
            links = conn.execute("SELECT course_id, lecturer_id FROM course_lecturers").fetchall()
            course = conn.execute("SELECT id, name FROM courses").fetchone()
        self.assertNotIn("lecturer_id", columns)
        self.assertEqual(links, [(1, 1)])
        self.assertEqual(course, (1, "Machine Learning"))
        # Menjalankan ulang tidak mengubah apa pun.
        create_tables()


if __name__ == "__main__":
    unittest.main()
