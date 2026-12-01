from datetime import datetime, timedelta, timezone
import hashlib
import secrets

from database.connection import get_connection


class PasswordRecoveryService:
    # Link pemulihan berlaku 5 menit; permintaan link baru dibatasi tiap 60 detik
    TOKEN_DURATION_MINUTES = 5
    RESEND_COOLDOWN_SECONDS = 60

    INVALID_LINK_MESSAGE = "Link tidak valid atau sudah kedaluwarsa."

    # Mencari akun dan email pemulihan berdasarkan login id
    def find_user_by_login_id(self, login_id):
        login_id = login_id.strip()

        connection = get_connection()

        user = connection.execute(
            """
            SELECT
                id,
                login_id,
                role,
                campus_id,
                account_status,
                recovery_email
            FROM users
            WHERE login_id = ?
            """,
            (login_id,),
        ).fetchone()

        connection.close()

        return user

    def create_reset_token(self, user_id):
        remaining = self.get_cooldown_remaining(user_id)

        if remaining > 0:
            return (
                False,
                f"Terlalu sering meminta link. Coba lagi dalam {remaining} detik.",
                None,
            )

        token = secrets.token_urlsafe(32)

        now = datetime.now(timezone.utc)
        expires_at = now + timedelta(minutes=self.TOKEN_DURATION_MINUTES)

        connection = get_connection()

        connection.execute(
            """
            UPDATE password_reset_tokens
            SET used_at = ?
            WHERE user_id = ?
              AND used_at IS NULL
            """,
            (now.isoformat(), user_id),
        )

        # Yang disimpan ke database hanya hash token
        connection.execute(
            """
            INSERT INTO password_reset_tokens (
                user_id,
                token_hash,
                expires_at,
                created_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                user_id,
                self.hash_token(token),
                expires_at.isoformat(),
                now.isoformat(),
            ),
        )

        connection.commit()
        connection.close()

        return True, "", token

    # Menghitung sisa jeda (detik) sebelum boleh meminta link lagi
    def get_cooldown_remaining(self, user_id):
        connection = get_connection()

        last = connection.execute(
            """
            SELECT created_at
            FROM password_reset_tokens
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (user_id,),
        ).fetchone()

        connection.close()

        if not last:
            return 0

        created_at = self._parse_time(last["created_at"])
        elapsed = (datetime.now(timezone.utc) - created_at).total_seconds()

        return max(0, int(self.RESEND_COOLDOWN_SECONDS - elapsed))

    # Memeriksa token dari link: harus ada, belum dipakai, belum kedaluwarsa, akun aktif
    def verify_reset_token(self, token):
        token = (token or "").strip()

        if not token:
            return False, self.INVALID_LINK_MESSAGE, None

        connection = get_connection()

        row = connection.execute(
            """
            SELECT
                password_reset_tokens.id AS token_id,
                password_reset_tokens.expires_at,
                users.id,
                users.login_id,
                users.role,
                users.campus_id,
                users.account_status,
                users.recovery_email
            FROM password_reset_tokens
            JOIN users
                ON users.id = password_reset_tokens.user_id
            WHERE password_reset_tokens.token_hash = ?
              AND password_reset_tokens.used_at IS NULL
            """,
            (self.hash_token(token),),
        ).fetchone()

        if not row:
            connection.close()
            return False, self.INVALID_LINK_MESSAGE, None

        now = datetime.now(timezone.utc)

        if now >= self._parse_time(row["expires_at"]):
            connection.execute(
                """
                UPDATE password_reset_tokens
                SET used_at = ?
                WHERE id = ?
                """,
                (now.isoformat(), row["token_id"]),
            )
            connection.commit()
            connection.close()
            return False, self.INVALID_LINK_MESSAGE, None

        connection.close()

        if row["account_status"] != "aktif":
            return False, self.INVALID_LINK_MESSAGE, None

        user = {
            "id": row["id"],
            "login_id": row["login_id"],
            "role": row["role"],
            "campus_id": row["campus_id"],
            "account_status": row["account_status"],
            "recovery_email": row["recovery_email"],
        }

        return True, "", user

    # Menghapus token yang belum dipakai, misalnya saat jendela pemulihan ditutup
    def discard_active_token(self, user_id):
        connection = get_connection()

        connection.execute(
            """
            DELETE FROM password_reset_tokens
            WHERE user_id = ?
              AND used_at IS NULL
            """,
            (user_id,),
        )

        connection.commit()
        connection.close()

    # Menyamarkan email untuk ditampilkan, contoh: h***y@gmail.com
    def mask_email(self, email):
        name, _, domain = email.partition("@")

        if len(name) <= 2:
            return f"{name[:1]}***@{domain}"

        return f"{name[0]}***{name[-1]}@{domain}"

    # Hash SHA-256 token sebelum disimpan atau dicocokkan
    def hash_token(self, token):
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def _parse_time(self, value):
        parsed = datetime.fromisoformat(value.replace(" ", "T"))

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed
