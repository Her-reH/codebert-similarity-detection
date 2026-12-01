import smtplib
import ssl
import sys

from email.message import EmailMessage

from config.settings import (
    SMTP_HOST,
    SMTP_PORT,
    SMTP_USERNAME,
    SMTP_PASSWORD,
    SMTP_FROM_EMAIL,
)


class EmailService:
    TIMEOUT_SECONDS = 15

    # Mengirim email berisi link pemulihan password lewat SMTP
    def send_reset_link_email(self, recipient, link, minutes):
        if not SMTP_HOST:
            return False, "SMTP belum dikonfigurasi."

        if not SMTP_USERNAME:
            return False, "Email pengirim belum dikonfigurasi."

        if not SMTP_PASSWORD:
            return False, "Password email belum dikonfigurasi."

        message = EmailMessage()
        message["Subject"] = "Link Pemulihan Password"
        message["From"] = SMTP_FROM_EMAIL
        message["To"] = recipient

        message.set_content(f"""Pemulihan Password

Gunakan link berikut untuk mengganti password akun Anda:

{link}

Link berlaku selama {minutes} menit dan hanya bisa dipakai sekali.

Buka link ini di komputer yang sama dengan aplikasi, dan jangan tutup
jendela Pemulihan Password di aplikasi sampai proses selesai.

Apabila Anda tidak meminta pemulihan password, abaikan email ini.
""")

        try:
            with self._connect() as server:
                server.login(SMTP_USERNAME, SMTP_PASSWORD)

                server.send_message(message)

            return True, "Email berhasil dikirim."

        except smtplib.SMTPAuthenticationError as error:
            self._log(error)
            return False, "Autentikasi email gagal."

        except smtplib.SMTPException as error:
            self._log(error)
            return False, "Email gagal dikirim."

        except OSError as error:
            self._log(error)
            return False, "Tidak dapat terhubung ke server email."

    def _log(self, error):
        print(f"[EmailService] {type(error).__name__}: {error}", file=sys.stderr)

    # Port 465 memakai SSL langsung, port lain memakai STARTTLS
    def _connect(self):
        context = ssl.create_default_context()

        if SMTP_PORT == 465:
            return smtplib.SMTP_SSL(
                SMTP_HOST, SMTP_PORT, timeout=self.TIMEOUT_SECONDS, context=context
            )

        server = smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=self.TIMEOUT_SECONDS)
        server.starttls(context=context)

        return server
