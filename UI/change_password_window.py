from pathlib import Path

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QToolButton,
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon, QColor, QPalette, QPainter

from services.password_change_service import PasswordChangeService


# Halaman ganti password: dipakai saat login pertama dan setelah pemulihan password
class ChangePasswordWindow(QMainWindow):
    ICON_COLOR = "#6b7280"
    PLACEHOLDER_COLOR = "#98a2b3"

    # on_success dipanggil setelah password tersimpan; reset_token terisi bila datang dari link pemulihan
    def __init__(self, user, on_success, reset_token=None):
        super().__init__()

        self.user = dict(user)
        self.on_success = on_success
        self.reset_token = reset_token

        self.setWindowTitle("Ganti Password")
        self.setMinimumSize(1000, 650)

        self.icons_path = Path(__file__).resolve().parent.parent / "assets" / "icons"
        self.password_change_service = PasswordChangeService()

        self.setup_ui()
        self.update_password_rules()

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
        card.setFixedSize(650, 680)
        card.setObjectName("passwordCard")

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(48, 40, 48, 40)
        card_layout.setSpacing(0)

        title = QLabel("Ganti Password")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title_font = QFont()
        title_font.setPointSize(25)
        title_font.setBold(True)
        title.setFont(title_font)

        subtitle = QLabel("Silakan buat password baru untuk melanjutkan")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setObjectName("subtitle")

        card_layout.addWidget(title)
        card_layout.addSpacing(12)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(28)

        password_label = QLabel("Password Baru")
        password_label.setObjectName("inputLabel")

        self.new_password_input = QLineEdit()
        self.new_password_input.setPlaceholderText("Masukkan password baru")
        self.new_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.new_password_input.setFixedHeight(52)

        self.new_password_button = QToolButton(self.new_password_input)
        self.new_password_button.setObjectName("togglePasswordButton")
        self.new_password_button.setIcon(self.tinted_icon("see.svg", self.ICON_COLOR))
        self.new_password_button.setIconSize(QSize(22, 22))
        self.new_password_button.setFixedSize(36, 36)
        self.new_password_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.new_password_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.new_password_button.clicked.connect(
            lambda: self.toggle_password(
                self.new_password_input, self.new_password_button
            )
        )

        password_layout = QHBoxLayout(self.new_password_input)
        password_layout.setContentsMargins(0, 0, 8, 0)
        password_layout.addStretch()
        password_layout.addWidget(self.new_password_button, 0, Qt.AlignmentFlag.AlignVCenter)

        self.new_password_input.textChanged.connect(self.update_password_rules)

        card_layout.addWidget(password_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.new_password_input)
        card_layout.addSpacing(16)

        self.rule_labels = {}

        self.add_rule(card_layout, "length", "Minimal 8 karakter")

        self.add_rule(card_layout, "uppercase", "Memiliki huruf besar")

        self.add_rule(card_layout, "lowercase", "Memiliki huruf kecil")

        self.add_rule(card_layout, "number", "Memiliki angka")

        self.add_rule(card_layout, "special", "Memiliki karakter khusus")

        card_layout.addSpacing(18)

        confirmation_label = QLabel("Konfirmasi Password")
        confirmation_label.setObjectName("inputLabel")

        self.confirmation_input = QLineEdit()
        self.confirmation_input.setPlaceholderText("Konfirmasi password baru")
        self.confirmation_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirmation_input.setFixedHeight(52)

        self.confirmation_button = QToolButton(self.confirmation_input)
        self.confirmation_button.setObjectName("togglePasswordButton")
        self.confirmation_button.setIcon(self.tinted_icon("see.svg", self.ICON_COLOR))
        self.confirmation_button.setIconSize(QSize(22, 22))
        self.confirmation_button.setFixedSize(36, 36)
        self.confirmation_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.confirmation_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.confirmation_button.clicked.connect(
            lambda: self.toggle_password(
                self.confirmation_input, self.confirmation_button
            )
        )

        confirmation_layout = QHBoxLayout(self.confirmation_input)
        confirmation_layout.setContentsMargins(0, 0, 8, 0)
        confirmation_layout.addStretch()
        confirmation_layout.addWidget(self.confirmation_button, 0, Qt.AlignmentFlag.AlignVCenter)

        self.confirmation_input.textChanged.connect(self.update_confirmation)

        card_layout.addWidget(confirmation_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.confirmation_input)
        card_layout.addSpacing(12)

        self.error_label = QLabel("")
        self.error_label.setObjectName("errorLabel")
        self.error_label.setFixedHeight(24)

        card_layout.addWidget(self.error_label)
        card_layout.addSpacing(16)

        self.save_button = QPushButton("Simpan Password")
        self.save_button.setFixedHeight(52)
        self.save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_button.setObjectName("saveButton")
        self.save_button.setEnabled(False)
        self.save_button.clicked.connect(self.handle_save_password)

        card_layout.addWidget(self.save_button)
        card_layout.addStretch()

        card.setLayout(card_layout)

        central_layout.addWidget(card)
        central_widget.setLayout(central_layout)

        for field in (self.new_password_input, self.confirmation_input):
            palette = field.palette()
            palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(self.PLACEHOLDER_COLOR))
            field.setPalette(palette)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f6f8;
            }

            QWidget#passwordCard {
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

            QLabel#ruleLabel {
                color: #6b7280;
                font-size: 14px;
            }

            QLabel#ruleValid {
                color: #16a34a;
                font-size: 14px;
                font-weight: 600;
            }

            QLabel#ruleInvalid {
                color: #dc2626;
                font-size: 14px;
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

            QPushButton#saveButton {
                background-color: #2f66e9;
                color: white;
                border: none;
                border-radius: 9px;
                font-size: 18px;
                font-weight: 600;
            }

            QPushButton#saveButton:hover {
                background-color: #2458d6;
            }

            QPushButton#saveButton:pressed {
                background-color: #1d4ed8;
            }

            QPushButton#saveButton:disabled {
                background-color: #cbd5e1;
                color: #64748b;
            }
        """)

    # Menambah satu baris ketentuan password beserta indikatornya
    def add_rule(self, layout, rule_key, text):
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(8)

        indicator = QLabel("✕")
        indicator.setObjectName("ruleInvalid")
        indicator.setFixedWidth(18)

        label = QLabel(text)
        label.setObjectName("ruleLabel")

        row.addWidget(indicator)
        row.addWidget(label)
        row.addStretch()

        layout.addLayout(row)
        layout.addSpacing(6)

        self.rule_labels[rule_key] = (indicator, label)

    # Memperbarui tanda centang setiap ketentuan sesuai password yang diketik
    def update_password_rules(self):
        password = self.new_password_input.text()

        rules = self.password_change_service.validate_password(password)

        for rule_key, is_valid in rules.items():
            indicator, label = self.rule_labels[rule_key]

            if is_valid:
                indicator.setText("✓")
                indicator.setObjectName("ruleValid")
            else:
                indicator.setText("✕")
                indicator.setObjectName("ruleInvalid")

            indicator.style().unpolish(indicator)
            indicator.style().polish(indicator)

        self.update_save_button()

    def update_confirmation(self):
        self.update_save_button()

    # Tombol simpan aktif hanya bila password valid dan konfirmasinya sama
    def update_save_button(self):
        password = self.new_password_input.text()
        confirmation = self.confirmation_input.text()

        password_valid = self.password_change_service.is_password_valid(password)

        confirmation_valid = bool(
            confirmation
        ) and self.password_change_service.is_confirmation_valid(password, confirmation)

        self.save_button.setEnabled(password_valid and confirmation_valid)

    def toggle_password(self, field, button):
        if field.echoMode() == QLineEdit.EchoMode.Password:
            field.setEchoMode(QLineEdit.EchoMode.Normal)
            button.setIcon(self.tinted_icon("unsee.svg", self.ICON_COLOR))
        else:
            field.setEchoMode(QLineEdit.EchoMode.Password)
            button.setIcon(self.tinted_icon("see.svg", self.ICON_COLOR))

    # Menyimpan password baru (dicek ulang sebelum dikirim ke service)
    def handle_save_password(self):
        new_password = self.new_password_input.text()
        confirmation = self.confirmation_input.text()

        if not self.password_change_service.is_password_valid(new_password):
            self.show_error("Password belum memenuhi seluruh ketentuan.")
            return

        if new_password != confirmation:
            self.show_error("Konfirmasi password tidak sesuai.")
            return

        success, message = self.password_change_service.change_password(
            self.user["id"], new_password, self.reset_token
        )

        if not success:
            self.show_error(message)
            return

        self.user["is_first_login"] = 0

        self.on_success(self.user)
        self.close()

    def show_error(self, message):
        self.error_label.setText(message)
