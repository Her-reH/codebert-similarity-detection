from database.connection import get_connection


class CourseRepository:
    # Daftar mata kuliah di satu kampus beserta dosen pengampunya
    def find_by_campus(self, campus_id):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT
                    courses.id,
                    courses.name,
                    (
                        SELECT GROUP_CONCAT(name, char(10))
                        FROM (
                            SELECT lecturers.name
                            FROM course_lecturers
                            INNER JOIN lecturers
                                ON course_lecturers.lecturer_id = lecturers.id
                            WHERE course_lecturers.course_id = courses.id
                            ORDER BY lecturers.name
                        )
                    ) AS lecturer_names
                FROM courses
                WHERE courses.campus_id = ?
                ORDER BY courses.id
                """,
                (campus_id,),
            ).fetchall()
        finally:
            connection.close()

        return rows

    # Id dosen yang mengampu satu mata kuliah
    def find_lecturer_ids(self, course_id):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT lecturer_id
                FROM course_lecturers
                WHERE course_id = ?
                """,
                (course_id,),
            ).fetchall()
        finally:
            connection.close()

        return [row["lecturer_id"] for row in rows]

    # Dosen aktif di kampus, ditambah dosen nonaktif yang masih tercatat sebagai pengampu
    def find_lecturers_by_campus(self, campus_id, current_lecturer_ids=()):
        current_ids = list(current_lecturer_ids or [])
        marks = ", ".join("?" for _ in current_ids) or "NULL"
        connection = get_connection()

        try:
            rows = connection.execute(
                f"""
                SELECT
                    lecturers.id,
                    lecturers.nid,
                    lecturers.name
                FROM lecturers
                INNER JOIN users
                    ON lecturers.user_id = users.id
                WHERE users.campus_id = ?
                AND (
                    users.account_status = 'aktif'
                    OR lecturers.id IN ({marks})
                )
                ORDER BY lecturers.name
                """,
                (campus_id, *current_ids),
            ).fetchall()
        finally:
            connection.close()

        return rows

    # Mengecek nama mata kuliah ganda dalam satu kampus
    def name_exists(self, campus_id, name, exclude_course_id=None):
        connection = get_connection()

        try:
            row = connection.execute(
                """
                SELECT id
                FROM courses
                WHERE campus_id = ?
                AND name = ?
                AND id != ?
                """,
                (campus_id, name, exclude_course_id or 0),
            ).fetchone()
        finally:
            connection.close()

        return row is not None

    # Mengganti daftar dosen pengampu satu mata kuliah (dihapus lalu diisi ulang)
    @staticmethod
    def _save_lecturers(connection, course_id, lecturer_ids):
        connection.execute(
            "DELETE FROM course_lecturers WHERE course_id = ?",
            (course_id,),
        )
        connection.executemany(
            """
            INSERT INTO course_lecturers (course_id, lecturer_id)
            VALUES (?, ?)
            """,
            [(course_id, lecturer_id) for lecturer_id in dict.fromkeys(lecturer_ids)],
        )

    # Menambah mata kuliah beserta dosen pengampunya dalam satu transaksi
    def create(self, campus_id, lecturer_ids, name):
        connection = get_connection()

        try:
            cursor = connection.execute(
                """
                INSERT INTO courses (
                    campus_id,
                    name
                )
                VALUES (?, ?)
                """,
                (campus_id, name),
            )
            self._save_lecturers(connection, cursor.lastrowid, lecturer_ids)

            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    # Mengubah nama mata kuliah dan dosen pengampunya
    def update(self, course_id, campus_id, lecturer_ids, name):
        connection = get_connection()

        try:
            cursor = connection.execute(
                """
                UPDATE courses
                SET name = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                AND campus_id = ?
                """,
                (name, course_id, campus_id),
            )

            if cursor.rowcount:
                self._save_lecturers(connection, course_id, lecturer_ids)

            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    # Menghapus mata kuliah
    def delete(self, course_id, campus_id):
        connection = get_connection()

        try:
            connection.execute(
                """
                DELETE FROM courses
                WHERE id = ?
                AND campus_id = ?
                """,
                (course_id, campus_id),
            )

            connection.commit()
        finally:
            connection.close()
