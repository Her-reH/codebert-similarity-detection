import hashlib
import hmac
import secrets


class PasswordService:
    ITERATIONS = 600_000
    SALT_LENGTH = 16

    def hash_password(self, password):
        salt = secrets.token_bytes(self.SALT_LENGTH)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), salt, self.ITERATIONS
        )

        return f"{salt.hex()}:{password_hash.hex()}"

    def verify_password(self, password, stored_password):
        try:
            salt_hex, password_hash_hex = stored_password.split(":")

            salt = bytes.fromhex(salt_hex)

            password_hash = hashlib.pbkdf2_hmac(
                "sha256", password.encode("utf-8"), salt, self.ITERATIONS
            )

            return hmac.compare_digest(password_hash.hex(), password_hash_hex)
        except (ValueError, TypeError):
            return False
