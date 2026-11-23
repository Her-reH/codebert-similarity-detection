from datetime import datetime, timedelta, timezone

from database.repositories.user_repository import UserRepository
from services.password_service import PasswordService


class AuthService:
    MAX_FAILED_ATTEMPTS = 5
    BLOCK_DURATION_HOURS = 24

    def __init__(self):
        self.user_repository = UserRepository()
        self.password_service = PasswordService()

    def validate_login_input(self, login_id, password):
        if not login_id.strip():
            return False, "Login Id wajib diisi."

        if not password:
            return False, "Password wajib diisi."

        return True, ""

    def authenticate(self, login_id, password):
        login_id = login_id.strip()

        is_valid, message = self.validate_login_input(login_id, password)

        if not is_valid:
            return False, message, None

        user = self.user_repository.find_by_login_id(login_id)

        if not user:
            return False, "Login Id atau password tidak sesuai.", None

        if user["account_status"] != "aktif":
            return False, "Akun tidak aktif. Silakan hubungi admin.", None

        if self.is_blocked(user["blocked_until"]):
            remaining = self.get_remaining_block_time(user["blocked_until"])
            return False, f"Akun diblokir. Coba lagi dalam {remaining}.", None

        password_valid = self.password_service.verify_password(
            password, user["password_hash"]
        )

        if not password_valid:
            return self.handle_failed_login(user)

        self.user_repository.reset_failed_attempts(user["id"])

        return True, "Login berhasil.", user

    def handle_failed_login(self, user):
        attempts = user["failed_login_attempts"] + 1

        if attempts >= self.MAX_FAILED_ATTEMPTS:
            blocked_until = datetime.now(timezone.utc) + timedelta(
                hours=self.BLOCK_DURATION_HOURS
            )

            self.user_repository.block_user(user["id"], blocked_until.isoformat())

            return False, "Login diblokir selama 24 jam.", None

        self.user_repository.update_failed_attempts(user["id"], attempts)

        remaining_attempts = self.MAX_FAILED_ATTEMPTS - attempts

        return (
            False,
            f"Login Id atau password tidak sesuai. "
            f"Sisa percobaan: {remaining_attempts}.",
            None,
        )

    def is_blocked(self, blocked_until):
        if not blocked_until:
            return False

        blocked_time = datetime.fromisoformat(blocked_until)
        current_time = datetime.now(timezone.utc)

        return current_time < blocked_time

    def get_remaining_block_time(self, blocked_until):
        blocked_time = datetime.fromisoformat(blocked_until)
        remaining = blocked_time - datetime.now(timezone.utc)

        total_seconds = max(0, int(remaining.total_seconds()))

        hours, remainder = divmod(total_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        return f"{hours} jam {minutes} menit"
