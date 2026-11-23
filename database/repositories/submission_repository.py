import shutil
from pathlib import Path

from database.deadline import is_active as deadline_is_active
from database.connection import BASE_DIR, get_connection
from database.init_db import SUBMISSIONS_SQL
from database.repositories.student_task_repository import StudentTaskRepository

ALLOWED_EXTENSIONS = (".py", ".ipynb")
STORAGE_DIR = BASE_DIR / "data" / "submissions"


class DeadlineEndedError(ValueError):
    pass


class SubmissionRepository:
    def __init__(self, storage_dir=None):
        self.storage_dir = Path(storage_dir) if storage_dir else STORAGE_DIR

    def ensure_table(self, connection):
        connection.execute(SUBMISSIONS_SQL)

    def find_submission(self, assignment_id, student_id):
        connection = get_connection()
        try:
            self.ensure_table(connection)
            return connection.execute(
                "SELECT * FROM submissions "
                "WHERE assignment_id = ? AND student_id = ?",
                (assignment_id, student_id),
            ).fetchone()
        finally:
            connection.close()

    def files_for_assignment(self, assignment_id):
        connection = get_connection()
        try:
            rows = connection.execute(
                "SELECT file_path FROM submissions WHERE assignment_id = ? ORDER BY id",
                (assignment_id,),
            ).fetchall()
        finally:
            connection.close()
        return [self.stored_file(row["file_path"]) for row in rows]

    def find_students(self, assignment_id, campus_id):
        connection = get_connection()
        try:
            self.ensure_table(connection)
            rows = connection.execute(
                """
                SELECT
                    students.id,
                    students.nim,
                    students.name,
                    submissions.file_name,
                    submissions.file_path,
                    submissions.id IS NOT NULL AS is_submitted
                FROM students
                INNER JOIN users ON users.id = students.user_id
                LEFT JOIN submissions
                    ON submissions.student_id = students.id
                    AND submissions.assignment_id = ?
                WHERE users.campus_id = ?
                AND (users.account_status = 'aktif' OR submissions.id IS NOT NULL)
                ORDER BY is_submitted ASC, students.nim
                """,
                (assignment_id, campus_id),
            ).fetchall()
        finally:
            connection.close()
        return rows

    def stored_file(self, file_path):
        return self.storage_dir / file_path

    def find_task(self, assignment_id, campus_id):
        connection = get_connection()
        try:
            row = connection.execute(
                """
                SELECT assignments.id, assignments.title, assignments.deadline
                FROM assignments
                INNER JOIN courses ON assignments.course_id = courses.id
                WHERE assignments.id = ? AND courses.campus_id = ?
                """,
                (assignment_id, campus_id),
            ).fetchone()
        finally:
            connection.close()
        return row

    def save(self, assignment_id, student_id, campus_id, source_path):
        source = Path(source_path)
        if source.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ValueError("Format file yang didukung hanya .py atau .ipynb.")
        if not source.is_file():
            raise ValueError("File tidak ditemukan. Silakan pilih file kembali.")
        task = self.find_task(assignment_id, campus_id)
        if task is None:
            raise ValueError("Tugas tidak ditemukan.")
        if not deadline_is_active(task["deadline"]):
            raise DeadlineEndedError("Batas waktu pengumpulan tugas telah berakhir.")
        relative_path = f"{assignment_id}/{student_id}_{source.name}"
        target = self.storage_dir / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        connection = get_connection()
        try:
            self.ensure_table(connection)
            previous = connection.execute(
                "SELECT file_path FROM submissions "
                "WHERE assignment_id = ? AND student_id = ?",
                (assignment_id, student_id),
            ).fetchone()
            connection.execute(
                """
                INSERT INTO submissions
                    (assignment_id, student_id, file_name, file_path)
                VALUES (?, ?, ?, ?)
                ON CONFLICT (assignment_id, student_id) DO UPDATE SET
                    file_name = excluded.file_name,
                    file_path = excluded.file_path,
                    submitted_at = CURRENT_TIMESTAMP
                """,
                (assignment_id, student_id, source.name, relative_path),
            )
            connection.commit()
        finally:
            connection.close()
        if previous and previous["file_path"] != relative_path:
            (self.storage_dir / previous["file_path"]).unlink(missing_ok=True)
