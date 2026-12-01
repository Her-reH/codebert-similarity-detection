from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QColor, QPalette
from services.email_service import EmailService
from services.password_recovery_service import PasswordRecoveryService
from UI.change_password_window import ChangePasswordWindow
from UI.recovery_worker import TaskWorker
from UI.reset_link_server import ResetLinkServer


# Halaman pemulihan password lewat link yang dikirim ke email
class PasswordRecoveryWindow(QMainWindow):
    PLACEHOLDER_COLOR = "#98a2b3"

    def __init__(self, login_window):
        super().__init__()

        self.login_window = login_window
        self.email_service = EmailService()
        self.password_recovery_service = PasswordRecoveryService()

        self.link_server = ResetLinkServer(self)
        self.link_server.verified.connect(self.open_change_password)

        self.worker = None
        self.change_password_window = None
        self.link_sent = False
        self.last_login_id = ""
        self.cooldown_remaining = 0

        self.cooldown_timer = QTimer(self)
        self.cooldown_timer.setInterval(1000)
        self.cooldown_timer.timeout.connect(self.tick_cooldown)

        self.setWindowTitle("Pemulihan Password")
        self.setMinimumSize(1000, 650)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        central_layout = QVBoxLayout()
        central_layout.setContentsMargins(0, 0, 0, 0)
        central_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QWidget()
        card.setFixedSize(650, 540)
        card.setObjectName("recoveryCard")

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(48, 40, 48, 40)
        card_layout.setSpacing(0)

        title = QLabel("Pemulihan Password")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_font = QFont()
        title_font.setPointSize(25)
        title_font.setBold(True)
        title.setFont(title_font)

        subtitle = QLabel(
            "Masukkan Nomor Induk untuk mendapatkan link pemulihan password"
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)
        subtitle.setObjectName("subtitle")

        card_layout.addWidget(title)
        card_layout.addSpacing(12)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(32)

        login_label = QLabel("Nomor Induk")
        login_label.setObjectName("inputLabel")

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Masukkan Nomor Induk")
        self.login_input.setFixedHeight(52)
        self.login_input.returnPressed.connect(self.handle_send_link)
        self.login_input.textChanged.connect(self.on_login_changed)

        card_layout.addWidget(login_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.login_input)
        card_layout.addSpacing(12)

        self.message_label = QLabel("")
        self.message_label.setObjectName("messageLabel")
        self.message_label.setWordWrap(True)
        self.message_label.setFixedHeight(66)
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        card_layout.addWidget(self.message_label)
        card_layout.addSpacing(12)

        self.send_button = QPushButton("Kirim Link")
        self.send_button.setFixedHeight(52)
        self.send_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.send_button.setObjectName("sendButton")
        self.send_button.clicked.connect(self.handle_send_link)

        card_layout.addWidget(self.send_button)
        card_layout.addSpacing(16)

        self.back_button = QPushButton("Kembali ke Login")
        self.back_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.back_button.setObjectName("backButton")
        self.back_button.clicked.connect(self.back_to_login)

        card_layout.addWidget(self.back_button)
        card_layout.addStretch()

        card.setLayout(card_layout)

        central_layout.addWidget(card)
        central_widget.setLayout(central_layout)

        palette = self.login_input.palette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(self.PLACEHOLDER_COLOR))
        self.login_input.setPalette(palette)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f6f8;
            }

            QWidget#recoveryCard {
                background-color: white;
                border-radius: 24px;
            }

            QLabel {
                color: #172033;
            }

            QLabel#subtitle {
                color: #6b7280;
                font-size: 16px;
            }

            QLabel#inputLabel {
                color: #344054;
                font-size: 16px;
                font-weight: 600;
            }

            QLabel#messageLabel {
                color: #6b7280;
                font-size: 14px;
            }

            QLineEdit {
                background-color: white;
                border: 2px solid #cbd5e1;
                border-radius: 10px;
                padding-left: 16px;
                color: #172033;
                font-size: 16px;
            }

            QLineEdit:hover {
                border: 2px solid #94a3b8;
            }

            QLineEdit:focus {
                border: 2px solid #2f66e9;
            }

            QPushButton#sendButton {
                background-color: #2f66e9;
                color: white;
                border: none;
                border-radius: 9px;
                font-size: 18px;
                font-weight: 600;
            }

            QPushButton#sendButton:hover {
                background-color: #2458d6;
            }

            QPushButton#sendButton:pressed {
                background-color: #1d4ed8;
            }

            QPushButton#sendButton:disabled {
                background-color: #cbd5e1;
                color: #64748b;
            }

            QPushButton#backButton {
                background-color: transparent;
                border: none;
                color: #2463eb;
                font-size: 16px;
            }

            QPushButton#backButton:hover {
                color: #1749b8;
            }
        """)

    # Menekan tombol Kirim Link
    def handle_send_link(self):
        if self.worker is not None or self.cooldown_remaining > 0:
            return

        login_id = self.login_input.text().strip()

        if not login_id:
            self.show_message("Nomor induk wajib diisi.", "#dc2626")
            return

        try:

            base_url = self.link_server.start()
        except OSError:
            self.show_message(
                "Layanan pemulihan tidak dapat dijalankan di komputer ini.",
                "#dc2626",
            )
            return

        self.send_button.setEnabled(False)
        self.show_message("Mengirim link...", "#6b7280")

        self.worker = TaskWorker(lambda: self.send_link_task(login_id, base_url), self)
        self.worker.succeeded.connect(self.on_send_finished)
        self.worker.failed.connect(self.on_send_failed)
        self.worker.finished.connect(self.on_worker_finished)
        self.worker.start()

    # Isi tugas di thread: cari akun, buat token, lalu kirim email
    def send_link_task(self, login_id, base_url):
        service = self.password_recovery_service

        user = service.find_user_by_login_id(login_id)

        if not user:
            return {"status": "error", "message": "Nomor induk tidak terdaftar."}

        if user["account_status"] != "aktif":
            return {
                "status": "error",
                "message": "Akun tidak aktif. Hubungi admin.",
            }

        email = (user["recovery_email"] or "").strip()

        if not email or email.lower().endswith("@example.com"):
            return {
                "status": "error",
                "message": "Email pemulihan akun ini belum diatur. Hubungi admin.",
            }

        success, message, token = service.create_reset_token(user["id"])

        if not success:
            return {"status": "error", "message": message}

        link = f"{base_url}/reset?token={token}"

        success, message = self.email_service.send_reset_link_email(
            email, link, PasswordRecoveryService.TOKEN_DURATION_MINUTES
        )

        if not success:
            service.discard_active_token(user["id"])
            return {"status": "error", "message": message}

        return {
            "status": "sent",
            "login_id": login_id,
            "email": service.mask_email(email),
        }

    # Email terkirim: tampilkan email tersamar dan mulai hitung mundur
    def on_send_finished(self, result):
        if result["status"] == "error":
            self.send_button.setEnabled(True)
            self.show_message(result["message"], "#dc2626")
            return

        self.link_sent = True
        self.last_login_id = result["login_id"]

        self.show_message(
            f"Link pemulihan dikirim ke {result['email']}. Buka email di "
            "komputer ini dan jangan tutup jendela ini sampai selesai. "
            f"Link berlaku {PasswordRecoveryService.TOKEN_DURATION_MINUTES} menit.",
            "#16a34a",
        )

        self.start_cooldown(PasswordRecoveryService.RESEND_COOLDOWN_SECONDS)

    def on_send_failed(self, error):
        self.send_button.setEnabled(True)
        self.show_message("Terjadi kesalahan. Silakan coba lagi.", "#dc2626")

    def on_worker_finished(self):
        if self.worker is not None:
            self.worker.deleteLater()
        self.worker = None

    # Dipanggil saat link di email diklik dan tokennya valid
    def open_change_password(self, payload):
        if (
            self.change_password_window is not None
            and self.change_password_window.isVisible()
        ):
            self.bring_to_front(self.change_password_window)
            return

        self.cooldown_timer.stop()

        self.change_password_window = ChangePasswordWindow(
            payload["user"], self.back_to_login, payload["token"]
        )

        self.change_password_window.showMaximized()
        self.bring_to_front(self.change_password_window)
        self.hide()

    def bring_to_front(self, window):
        window.raise_()
        window.activateWindow()

        QApplication.alert(window)

    # Hitung mundur dibatalkan bila login id diganti
    def on_login_changed(self, text):
        if self.cooldown_remaining > 0 and text.strip() != self.last_login_id:
            self.cooldown_timer.stop()
            self.cooldown_remaining = 0
            self.update_send_button()

    # Memulai hitung mundur kirim ulang
    def start_cooldown(self, seconds):
        self.cooldown_remaining = seconds
        self.update_send_button()
        self.cooldown_timer.start()

    # Mengurangi hitung mundur setiap detik
    def tick_cooldown(self):
        self.cooldown_remaining -= 1

        if self.cooldown_remaining <= 0:
            self.cooldown_remaining = 0
            self.cooldown_timer.stop()

        self.update_send_button()

    # Teks tombol menampilkan sisa detik selama hitung mundur
    def update_send_button(self):
        base_text = "Kirim Ulang Link" if self.link_sent else "Kirim Link"

        if self.cooldown_remaining > 0:
            self.send_button.setText(f"{base_text} ({self.cooldown_remaining})")
            self.send_button.setEnabled(False)
            return

        self.send_button.setText(base_text)
        self.send_button.setEnabled(True)

    def show_message(self, message, color):
        self.message_label.setText(message)
        self.message_label.setStyleSheet(f"color: {color}; font-size: 14px;")

    # Kembali ke halaman login dan mematikan server lokal
    def back_to_login(self, user=None):
        self.cooldown_timer.stop()
        self.link_server.stop()
        self.close()
        self.login_window.showMaximized()

    # Saat jendela ditutup, server dimatikan dan thread pengiriman ditunggu selesai
    def closeEvent(self, event):
        self.link_server.stop()

        if self.worker is not None:
            self.worker.wait(20000)

        super().closeEvent(event)
