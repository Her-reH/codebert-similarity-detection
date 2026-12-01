from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse
import threading

from PySide6.QtCore import QObject, Signal

from services.password_recovery_service import PasswordRecoveryService

PAGE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  body {{ margin: 0; min-height: 100vh; display: flex; align-items: center;
         justify-content: center; background: #f4f6f8;
         font-family: Segoe UI, Arial, sans-serif; color: #172033; }}
  .card {{ background: white; border-radius: 20px; padding: 40px 48px;
          max-width: 440px; text-align: center; }}
  h1 {{ margin: 0 0 12px; font-size: 24px; color: {color}; }}
  p {{ margin: 0; color: #6b7280; line-height: 1.5; }}
</style>
</head>
<body>
<div class="card"><h1>{title}</h1><p>{message}</p></div>
<script>history.replaceState(null, "", "/");</script>
</body>
</html>
"""


# Server lokal kecil untuk menerima klik link pemulihan password dari email
class ResetLinkServer(QObject):
    verified = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.service = PasswordRecoveryService()

        self._server = None
        self._thread = None

    # Menyalakan server di 127.0.0.1 dengan port acak yang kosong
    def start(self):
        if self._server is None:
            server = ThreadingHTTPServer(("127.0.0.1", 0), self._make_handler())
            server.daemon_threads = True

            self._server = server
            self._thread = threading.Thread(target=server.serve_forever, daemon=True)
            self._thread.start()

        return f"http://127.0.0.1:{self._server.server_address[1]}"

    # Mematikan server saat jendela pemulihan ditutup
    def stop(self):
        server, self._server = self._server, None

        if server is None:
            return

        server.shutdown()
        server.server_close()

        if self._thread is not None:
            self._thread.join(timeout=2)
            self._thread = None

    # Memeriksa token dari link; bila valid, aplikasi diberi tahu untuk membuka halaman ganti password
    def handle_token(self, token):
        success, message, user = self.service.verify_reset_token(token)

        if success:
            self.verified.emit({"user": user, "token": token})

        return success, message

    def _make_handler(self):
        owner = self

        class Handler(BaseHTTPRequestHandler):
            # Hanya alamat /reset?token=... yang dilayani
            def do_GET(self):
                parsed = urlparse(self.path)

                if parsed.path != "/reset":
                    self._send(404, "Halaman tidak ditemukan", "", "#dc2626")
                    return

                token = parse_qs(parsed.query).get("token", [""])[0]

                success, message = owner.handle_token(token)

                if success:
                    self._send(
                        200,
                        "Verifikasi berhasil",
                        "Silakan kembali ke aplikasi untuk mengganti password. "
                        "Halaman ini boleh ditutup.",
                        "#16a34a",
                    )
                else:
                    self._send(
                        400,
                        "Link tidak valid",
                        f"{message} Silakan minta link baru dari aplikasi.",
                        "#dc2626",
                    )

            # Mengirim halaman hasil verifikasi ke browser
            def _send(self, status, title, message, color):
                body = PAGE.format(
                    title=escape(title),
                    message=escape(message),
                    color=color,
                ).encode("utf-8")

                self.send_response(status)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("Referrer-Policy", "no-referrer")
                self.end_headers()
                self.wfile.write(body)

            # Log server dimatikan agar konsol tetap bersih
            def log_message(self, format, *args):
                pass

        return Handler
