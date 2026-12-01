from pathlib import Path
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGraphicsDropShadowEffect,
    QToolButton,
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon, QColor, QPalette, QPainter
from services.auth_service import AuthService
from services.session_service import SessionService
from UI.change_password_window import ChangePasswordWindow
from UI.password_recovery_window import PasswordRecoveryWindow
from UI.student.dashboard import StudentDashboard
from UI.lecturer.dashboard import LecturerDashboard
from UI.admin.dashboard import AdminDashboard


# Jendela login, titik awal semua peran (mahasiswa, dosen, admin)
class LoginWindow(QMainWindow):
    ICON_COLOR = "#6b7280"
    PLACEHOLDER_COLOR = "#98a2b3"

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Aplikasi Deteksi Kemiripan Source Code")
        self.setMinimumSize(1000, 650)

        self.icons_path = Path(__file__).resolve().parent.parent / "assets" / "icons"
        self.auth_service = AuthService()
        self.session_service = SessionService()
        self.dashboard_window = None
        self.change_password_window = None
        self.password_recovery_window = None

        self.setup_ui()

    def tinted_icon(self, filename, color, size=24):
        pixmap = QIcon(str(self.icons_path / filename)).pixmap(
            QSize(size * 2, size * 2)
        )

        painter = QPainter(pixmap)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        painter.fillRect(pixmap.rect(), QColor(color))
        painter.end()

        return QIcon(pixmap)

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        central_layout = QVBoxLayout()
        central_layout.setContentsMargins(0, 0, 0, 0)
        central_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QWidget()
        card.setFixedSize(650, 600)
        card.setObjectName("loginCard")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setOffset(0, 8)
        shadow.setColor(QColor(0, 0, 0, 60))

        card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(48, 38, 48, 38)
        card_layout.setSpacing(0)

        title = QLabel("Aplikasi Deteksi Kemiripan\nSource Code")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_font = QFont()
        title_font.setPointSize(25)
        title_font.setBold(True)
        title.setFont(title_font)

        subtitle = QLabel("Silakan masuk untuk melanjutkan")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setObjectName("subtitle")

        card_layout.addWidget(title)
        card_layout.addSpacing(12)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(28)

        login_label = QLabel("Login Id")
        login_label.setObjectName("inputLabel")

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText("Masukkan ID login")
        self.login_input.setFixedHeight(52)

        self.login_input.textChanged.connect(self.clear_login_error)
        self.login_input.returnPressed.connect(self.handle_login)

        card_layout.addWidget(login_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.login_input)
        card_layout.addSpacing(28)

        password_label = QLabel("Password")
        password_label.setObjectName("inputLabel")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Masukkan password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFixedHeight(52)

        self.password_input.textChanged.connect(self.clear_login_error)
        self.password_input.returnPressed.connect(self.handle_login)

        self.toggle_password_button = QToolButton(self.password_input)
        self.toggle_password_button.setObjectName("togglePasswordButton")
        self.toggle_password_button.setIcon(
            self.tinted_icon("see.svg", self.ICON_COLOR)
        )
        self.toggle_password_button.setIconSize(QSize(22, 22))
        self.toggle_password_button.setFixedSize(36, 36)
        self.toggle_password_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggle_password_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.toggle_password_button.clicked.connect(self.toggle_password)

        password_layout = QHBoxLayout(self.password_input)
        password_layout.setContentsMargins(0, 0, 8, 0)
        password_layout.addStretch()
        password_layout.addWidget(self.toggle_password_button, 0, Qt.AlignmentFlag.AlignVCenter)

        card_layout.addWidget(password_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.password_input)
        card_layout.addSpacing(12)

        self.error_label = QLabel("")
        self.error_label.setObjectName("errorLabel")
        self.error_label.setWordWrap(True)
        self.error_label.setFixedHeight(24)
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        card_layout.addWidget(self.error_label)
        card_layout.addSpacing(20)

        self.login_button = QPushButton("Login")
        self.login_button.setFixedHeight(52)
        self.login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_button.setObjectName("loginButton")
        self.login_button.clicked.connect(self.handle_login)

        card_layout.addWidget(self.login_button)
        card_layout.addSpacing(28)

        self.forgot_password_button = QPushButton("Lupa password?")
        self.forgot_password_button.clicked.connect(self.open_password_recovery)
        self.forgot_password_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.forgot_password_button.setObjectName("forgotPasswordButton")

        card_layout.addWidget(self.forgot_password_button)
        card_layout.addStretch()

        card.setLayout(card_layout)

        central_layout.addWidget(card)
        central_widget.setLayout(central_layout)

        for field in (self.login_input, self.password_input):
            palette = field.palette()
            palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(self.PLACEHOLDER_COLOR))
            field.setPalette(palette)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f6f8;
            }

            QWidget#loginCard {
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

            QLabel#errorLabel {
                color: #dc2626;
                font-size: 14px;
            }

            QLineEdit {
                background-color: white;
                border: 2px solid #cbd5e1;
                border-radius: 10px;
                padding-left: 16px;
                padding-right: 52px;
                color: #172033;
                font-size: 16px;
                selection-background-color: #2f66e9;
                selection-color: white;
            }

            QLineEdit:hover {
                border: 2px solid #94a3b8;
            }

            QLineEdit:focus {
                border: 2px solid #2f66e9;
            }

            QLineEdit#errorInput {
                border: 2px solid #dc2626;
            }

            QToolButton#togglePasswordButton {
                background-color: transparent;
                border: none;
                border-radius: 8px;
                padding: 0;
                margin: 0;
            }

            QToolButton#togglePasswordButton:hover {
                background-color: #eef2ff;
            }

            QToolButton#togglePasswordButton:pressed {
                background-color: #dbe4ff;
            }

            QPushButton#loginButton {
                background-color: #2f66e9;
                color: white;
                border: none;
                border-radius: 9px;
                font-size: 18px;
                font-weight: 600;
            }

            QPushButton#loginButton:hover {
                background-color: #2458d6;
            }

            QPushButton#loginButton:pressed {
                background-color: #1d4ed8;
            }

            QPushButton#forgotPasswordButton {
                background-color: transparent;
                border: none;
                color: #2463eb;
                font-size: 17px;
            }

            QPushButton#forgotPasswordButton:hover {
                color: #1749b8;
            }
        """)

    def toggle_password(self):
        if self.password_input.echoMode() == QLineEdit.EchoMode.Password:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_password_button.setIcon(
                self.tinted_icon("unsee.svg", self.ICON_COLOR)
            )
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_password_button.setIcon(
                self.tinted_icon("see.svg", self.ICON_COLOR)
            )

    # Proses login saat tombol ditekan
    def handle_login(self):
        login_id = self.login_input.text()
        password = self.password_input.text()

        success, message, user = self.auth_service.authenticate(login_id, password)

        if not success:
            self.show_login_error(message)
            return

        self.clear_login_error()
        self.session_service.login(user)

        self.open_dashboard(user)

    # Menampilkan pesan error dan menandai kolom yang masih kosong
    def show_login_error(self, message):
        self.error_label.setText(message)

        if not self.login_input.text().strip():
            self.login_input.setObjectName("errorInput")
            self.login_input.style().unpolish(self.login_input)
            self.login_input.style().polish(self.login_input)

        if not self.password_input.text():
            self.password_input.setObjectName("errorInput")
            self.password_input.style().unpolish(self.password_input)
            self.password_input.style().polish(self.password_input)

    def clear_login_error(self):
        self.error_label.clear()

        self.login_input.setObjectName("")
        self.password_input.setObjectName("")

        self.login_input.style().unpolish(self.login_input)
        self.login_input.style().polish(self.login_input)

        self.password_input.style().unpolish(self.password_input)
        self.password_input.style().polish(self.password_input)

    # Akun yang baru pertama kali login wajib ganti password dulu
    def open_dashboard(self, user):
        if user["is_first_login"] == 1:
            self.open_change_password(user)
            return

        self.open_role_dashboard(user)

    # Membuka dashboard sesuai peran pengguna
    def open_role_dashboard(self, user):
        role = user["role"]
        if role == "student":
            self.dashboard_window = StudentDashboard(user, self.logout)
        elif role == "lecturer":
            self.dashboard_window = LecturerDashboard(user, self.logout)
        elif role == "admin":
            self.dashboard_window = AdminDashboard(user, self.logout)
        else:
            self.show_login_error("Role pengguna tidak dikenali.")
            return
        self.dashboard_window.showMaximized()
        self.hide()

    # Logout: hapus sesi, kosongkan form, lalu tampilkan kembali jendela login
    def logout(self):
        self.session_service.logout()

        self.login_input.clear()
        self.password_input.clear()
        self.clear_login_error()

        self.showMaximized()

        if self.dashboard_window:
            self.dashboard_window.close()
            self.dashboard_window = None

    # Membuka halaman ganti password; setelah berhasil langsung masuk ke dashboard
    def open_change_password(self, user):
        self.change_password_window = ChangePasswordWindow(
            user, self.open_role_dashboard
        )
        self.change_password_window.showMaximized()

    # Membuka halaman pemulihan password
    def open_password_recovery(self):
        self.password_recovery_window = PasswordRecoveryWindow(self)
        self.password_recovery_window.showMaximized()
        self.hide()
