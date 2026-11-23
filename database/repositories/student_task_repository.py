from datetime import date

from database.connection import get_connection
from database.deadline import is_active as deadline_is_active
from database.deadline import normalize as normalize_deadline


class StudentTaskRepository:
    @staticmethod
    def today():
        return date.today().isoformat()

    def find_student_by_user(self, user_id):
        connection = get_connection()

        try:
            row = connection.execute(
                """
                SELECT id, nim, name
                FROM students
                WHERE user_id = ?
                """,
                (user_id,),
            ).fetchone()
        finally:
            connection.close()

        return row

    def find_tasks(self, campus_id, student_id):
        """Tugas dari semua mata kuliah di kampus mahasiswa.

        Urutan: tugas yang masih aktif lebih dulu (deadline terdekat),
        lalu tugas yang sudah berakhir.
        """
        connection = get_connection()

        try:
            has_submissions = (
                connection.execute(
                    "SELECT 1 FROM sqlite_master "
                    "WHERE type = 'table' AND name = 'submissions'"
                ).fetchone()
                is not None
            )

            if has_submissions:
                submitted_sql = (
                    "EXISTS (SELECT 1 FROM submissions "
                    "WHERE submissions.assignment_id = assignments.id "
                    "AND submissions.student_id = ?)"
                )
                params = (student_id, campus_id)
            else:
                submitted_sql = "0"
                params = (campus_id,)

            rows = connection.execute(
                f"""
                SELECT
                    assignments.id,
                    assignments.title,
                    assignments.description,
                    assignments.deadline,
                    courses.name AS course_name,
                    {submitted_sql} AS is_submitted
                FROM assignments
                INNER JOIN courses
                    ON assignments.course_id = courses.id
                WHERE courses.campus_id = ?
                """,
                params,
            ).fetchall()
        finally:
            connection.close()

        tasks = []
        for row in rows:
            task = dict(row)
            task["is_active"] = deadline_is_active(task["deadline"])
            task["is_submitted"] = bool(task["is_submitted"])
            tasks.append(task)

        tasks.sort(
            key=lambda t: (
                not t["is_active"],
                normalize_deadline(t["deadline"]),
                t["id"],
            )
        )

        return tasks
