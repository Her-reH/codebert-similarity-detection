from database.connection import get_connection


class UserRepository:
    def find_by_login_id(self, login_id):
        connection = get_connection()

        user = connection.execute(
            """
            SELECT
                users.id,
                users.login_id,
                users.password_hash,
                users.role,
                users.campus_id,
                users.account_status,
                users.failed_login_attempts,
                users.blocked_until,
                users.is_first_login,
                users.recovery_email,
                students.nim,
                students.name
            FROM users
            LEFT JOIN students
                ON students.user_id = users.id
            WHERE users.login_id = ?
            """,
            (login_id,),
        ).fetchone()

        connection.close()

        return user

    def update_failed_attempts(self, user_id, attempts):
        connection = get_connection()

        connection.execute(
            """
            UPDATE users
            SET failed_login_attempts = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (attempts, user_id),
        )

        connection.commit()
        connection.close()

    def reset_failed_attempts(self, user_id):
        connection = get_connection()

        connection.execute(
            """
            UPDATE users
            SET failed_login_attempts = 0,
                blocked_until = NULL,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (user_id,),
        )

        connection.commit()
        connection.close()

    def block_user(self, user_id, blocked_until):
        connection = get_connection()

        connection.execute(
            """
            UPDATE users
            SET failed_login_attempts = 5,
                blocked_until = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (blocked_until, user_id),
        )

        connection.commit()
        connection.close()

    def update_password(self, user_id, password_hash):
        connection = get_connection()

        connection.execute(
            """
            UPDATE users
            SET password_hash = ?,
                is_first_login = 0,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (password_hash, user_id),
        )

        connection.commit()
        connection.close()
