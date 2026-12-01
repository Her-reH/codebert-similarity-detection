from datetime import datetime, timezone

from database.connection import get_connection
from services.password_service import PasswordService
from services.password_recovery_service import PasswordRecoveryService


class PasswordChangeService:
    def __init__(self):
        self.password_service = PasswordService()
        self.password_recovery_service = PasswordRecoveryService()

    # Aturan password: minimal 8 karakter, huruf besar, huruf kecil, angka, dan simbol
    def validate_password(self, password):
        return {
            "length": len(password) >= 8,
            "uppercase": any(char.isupper() for char in password),
            "lowercase": any(char.islower() for char in password),
            "number": any(char.isdigit() for char in password),
            "special": any(not char.isalnum() for char in password),
        }

    def is_password_valid(self, password):
        rules = self.validate_password(password)
        return all(rules.values())

    def is_confirmation_valid(self, password, confirmation):
        return password == confirmation

    # Mengganti password, baik saat login pertama maupun lewat link pemulihan
    def change_password(self, user_id, new_password, reset_token=None):
        if not self.is_password_valid(new_password):
            return False, "Password belum memenuhi seluruh ketentuan."

        is_recovery = reset_token is not None

        if is_recovery:
            success, message, token_user = (
                self.password_recovery_service.verify_reset_token(reset_token)
            )

            if not success or token_user is None:
                return False, message
            if token_user["id"] != user_id:
                return False, self.password_recovery_service.INVALID_LINK_MESSAGE

        password_hash = self.password_service.hash_password(new_password)

        connection = get_connection()

        try:
            if is_recovery:
                connection.execute(
                    """
                    UPDATE users
                    SET password_hash = ?,
                        is_first_login = 0,
                        failed_login_attempts = 0,
                        blocked_until = NULL,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                    """,
                    (password_hash, user_id),
                )

                connection.execute(
                    """
                    UPDATE password_reset_tokens
                    SET used_at = ?
                    WHERE user_id = ?
                      AND used_at IS NULL
                    """,
                    (datetime.now(timezone.utc).isoformat(), user_id),
                )
            else:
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
        finally:
            connection.close()

        return True, "Password berhasil diperbarui."