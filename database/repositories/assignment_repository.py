from datetime import date

from database.connection import get_connection
from database.deadline import is_active as deadline_is_active


class AssignmentRepository:
    @staticmethod
    def today():
        return date.today()

    @staticmethod
    def is_active(deadline):
        return deadline_is_active(deadline)

    def find_lecturer_by_user(self, user_id):
        connection = get_connection()

        try:
            row = connection.execute(
                """
                SELECT id, name
                FROM lecturers
                WHERE user_id = ?
                """,
                (user_id,),
            ).fetchone()
        finally:
            connection.close()

        return row

    def find_courses_by_lecturer(self, lecturer_id, campus_id):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT courses.id, courses.name
                FROM courses
                INNER JOIN course_lecturers
                    ON course_lecturers.course_id = courses.id
                WHERE course_lecturers.lecturer_id = ?
                AND courses.campus_id = ?
                ORDER BY courses.name
                """,
                (lecturer_id, campus_id),
            ).fetchall()
        finally:
            connection.close()

        return rows

    def find_by_course(self, course_id):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT
                    id,
                    course_id,
                    title,
                    description,
                    deadline
                FROM assignments
                WHERE course_id = ?
                ORDER BY id
                """,
                (course_id,),
            ).fetchall()
        finally:
            connection.close()

        return rows

    def title_exists(self, course_id, title, exclude_assignment_id=None):
        connection = get_connection()

        try:
            row = connection.execute(
                """
                SELECT id
                FROM assignments
                WHERE course_id = ?
                AND title = ?
                AND id != ?
                """,
                (course_id, title, exclude_assignment_id or 0),
            ).fetchone()
        finally:
            connection.close()

        return row is not None

    def create(self, course_id, title, description, deadline):
        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT INTO assignments (
                    course_id,
                    title,
                    description,
                    deadline
                )
                VALUES (?, ?, ?, ?)
                """,
                (course_id, title, description, deadline),
            )

            connection.commit()
        finally:
            connection.close()

    def update(self, assignment_id, course_id, title, description, deadline):
        connection = get_connection()

        try:
            connection.execute(
                """
                UPDATE assignments
                SET title = ?,
                    description = ?,
                    deadline = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                AND course_id = ?
                """,
                (title, description, deadline, assignment_id, course_id),
            )

            connection.commit()
        finally:
            connection.close()

    def delete(self, assignment_id, course_id):
        connection = get_connection()

        try:
            connection.execute(
                """
                DELETE FROM assignments
                WHERE id = ?
                AND course_id = ?
                """,
                (assignment_id, course_id),
            )

            connection.commit()
        finally:
            connection.close()
