from pathlib import Path

from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QPixmap, QPainter
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget,
    QFrame,
)

from database.connection import get_connection
from UI.admin.student_accounts_page import StudentAccountsPage
from UI.admin.lecturer_accounts_page import LecturerAccountsPage
from UI.admin.courses_page import CoursesPage


# Dashboard admin dengan tiga menu: akun mahasiswa, akun dosen, dan data mata kuliah
class AdminDashboard(QMainWindow):
    PAGE_TITLES = ["Akun Mahasiswa", "Akun Dosen", "Data Mata Kuliah"]
    PAGE_ICONS = ["student.svg", "lecturer.svg", "book.svg"]

    def __init__(self, user, logout_callback):
        super().__init__()

        self.user = user
        self.logout_callback = logout_callback

        self.icons_path = (
            Path(__file__).resolve().parent.parent.parent / "assets" / "icons"
        )

        self.setWindowTitle("Dashboard Admin")
        self.setMinimumSize(1100, 700)

        self.setup_ui()

    # Mengambil nama admin untuk ditampilkan di bagian atas
    def get_admin_name(self):
        connection = get_connection()

        try:
            row = connection.execute(
                """
                SELECT name
                FROM admins
                WHERE user_id = ?
                """,
                (self.user["id"],),
            ).fetchone()
        finally:
            connection.close()

        return row["name"] if row else "Nama Admin"

    def tinted_pixmap(self, icon_name, color, size):
        scale = 2
        source = QIcon(str(self.icons_path / icon_name)).pixmap(
            QSize(size * scale, size * scale)
        )

        result = QPixmap(source.size())
        result.fill(Qt.GlobalColor.transparent)

        painter = QPainter(result)
        painter.drawPixmap(0, 0, source)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        painter.fillRect(result.rect(), color)
        painter.end()

        result.setDevicePixelRatio(scale)
        return result

    def tinted_icon(self, icon_name, color, size):
        return QIcon(self.tinted_pixmap(icon_name, color, size))

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        main_layout.addWidget(self.create_sidebar())
        main_layout.addWidget(self.create_content(), 1)

        central_widget.setLayout(main_layout)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f7f8fa;
            }

            QWidget {
                color: #111827;
            }

            QFrame#sidebar {
                background-color: white;
                border-right: 1px solid #d1d5db;
            }

            QLabel#adminTitle {
                color: #111827;
                font-size: 20px;
                font-weight: 700;
            }

            QLabel#adminName {
                color: #111827;
                font-size: 14px;
                font-weight: 600;
            }

            QFrame#divider {
                background-color: #d1d5db;
                border: none;
                min-height: 1px;
                max-height: 1px;
            }

            QLabel#menuLabel {
                color: #9ca3af;
                font-size: 14px;
                font-weight: 600;
            }

            QPushButton#menuButton {
                background-color: transparent;
                border: none;
                border-radius: 10px;
                color: #1f2937;
                font-size: 16px;
                font-weight: 600;
                text-align: left;
                padding: 14px 16px;
            }

            QPushButton#menuButton:hover {
                background-color: #f3f4f6;
            }

            QPushButton#menuButton:checked {
                background-color: #eff4ff;
                color: #2563eb;
                font-weight: 700;
            }

            QFrame#header {
                background-color: white;
                border-bottom: 1px solid #d1d5db;
            }

            QLabel#headerTitle {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
            }

            QPushButton#headerLogoutButton {
                background-color: #fef2f2;
                border: 1px solid #fecaca;
                border-radius: 10px;
                color: #dc2626;
                font-size: 16px;
                font-weight: 500;
                padding: 10px 28px;
            }

            QPushButton#headerLogoutButton:hover {
                background-color: #fee2e2;
            }

            QWidget#pageContainer {
                background-color: #f7f8fa;
            }
        """)

    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(280)

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        top = QWidget()
        top_layout = QVBoxLayout()
        top_layout.setContentsMargins(16, 24, 16, 18)
        top_layout.setSpacing(14)

        admin_row = QHBoxLayout()
        admin_row.setContentsMargins(0, 0, 0, 0)
        admin_row.setSpacing(18)

        admin_icon = QLabel()
        admin_icon.setPixmap(self.tinted_pixmap("user.svg", "#2563eb", 32))

        admin_title = QLabel("Admin")
        admin_title.setObjectName("adminTitle")

        admin_row.addWidget(admin_icon)
        admin_row.addWidget(admin_title)
        admin_row.addStretch()

        admin_name = QLabel(self.get_admin_name())
        admin_name.setObjectName("adminName")

        top_layout.addLayout(admin_row)
        top_layout.addWidget(admin_name)
        top.setLayout(top_layout)

        layout.addWidget(top)

        divider = QFrame()
        divider.setObjectName("divider")
        divider.setFixedHeight(1)
        layout.addWidget(divider)

        menu_area = QWidget()
        menu_layout = QVBoxLayout()
        menu_layout.setContentsMargins(4, 24, 4, 24)
        menu_layout.setSpacing(10)

        menu_label = QLabel("MENU")
        menu_label.setObjectName("menuLabel")
        menu_label.setContentsMargins(12, 0, 0, 0)

        menu_layout.addWidget(menu_label)
        menu_layout.addSpacing(10)

        self.menu_buttons = []
        for index, (title, icon) in enumerate(zip(self.PAGE_TITLES, self.PAGE_ICONS)):
            button = self.create_menu_button(title, icon)
            button.clicked.connect(lambda _=False, i=index: self.show_page(i))
            self.menu_buttons.append(button)
            menu_layout.addWidget(button)

        self.menu_buttons[0].setChecked(True)

        menu_layout.addStretch()
        menu_area.setLayout(menu_layout)

        layout.addWidget(menu_area, 1)

        sidebar.setLayout(layout)
        return sidebar

    def create_menu_button(self, text, icon_name):
        button = QPushButton("  " + text)
        button.setObjectName("menuButton")
        button.setCheckable(True)

        icon = QIcon()
        gray = self.tinted_pixmap(icon_name, "#374151", 26)
        blue = self.tinted_pixmap(icon_name, "#2563eb", 26)
        icon.addPixmap(gray, QIcon.Mode.Normal, QIcon.State.Off)
        icon.addPixmap(blue, QIcon.Mode.Normal, QIcon.State.On)

        button.setIcon(icon)
        button.setIconSize(QSize(26, 26))
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        return button

    def create_content(self):
        content = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        header = self.create_header()

        self.page_container = QWidget()
        self.page_container.setObjectName("pageContainer")

        page_layout = QVBoxLayout()
        page_layout.setContentsMargins(32, 32, 32, 32)

        self.stack = QStackedWidget()

        self.student_page = StudentAccountsPage(self.user)
        self.lecturer_page = LecturerAccountsPage(self.user)
        self.course_page = CoursesPage(self.user)

        self.stack.addWidget(self.student_page)
        self.stack.addWidget(self.lecturer_page)
        self.stack.addWidget(self.course_page)

        page_layout.addWidget(self.stack)
        self.page_container.setLayout(page_layout)

        content_layout.addWidget(header)
        content_layout.addWidget(self.page_container, 1)

        content.setLayout(content_layout)
        return content

    def create_header(self):
        header = QFrame()
        header.setObjectName("header")
        header.setFixedHeight(88)

        layout = QHBoxLayout()
        layout.setContentsMargins(32, 0, 24, 0)
        layout.setSpacing(18)

        self.header_icon = QLabel()
        self.header_icon.setPixmap(
            self.tinted_pixmap(self.PAGE_ICONS[0], "#111827", 36)
        )

        self.header_title = QLabel(self.PAGE_TITLES[0])
        self.header_title.setObjectName("headerTitle")

        layout.addWidget(self.header_icon)
        layout.addWidget(self.header_title)
        layout.addStretch()

        logout_button = QPushButton("Logout")
        logout_button.setObjectName("headerLogoutButton")
        logout_button.setIcon(self.tinted_icon("logout.svg", "#dc2626", 22))
        logout_button.setIconSize(QSize(22, 22))
        logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_button.clicked.connect(self.handle_logout)

        layout.addWidget(logout_button)

        header.setLayout(layout)
        return header

    # Berpindah halaman sesuai menu yang dipilih
    def show_page(self, index):
        self.stack.setCurrentIndex(index)

        for i, button in enumerate(self.menu_buttons):
            button.setChecked(i == index)

        self.header_title.setText(self.PAGE_TITLES[index])
        self.header_icon.setPixmap(
            self.tinted_pixmap(self.PAGE_ICONS[index], "#111827", 36)
        )

    def handle_logout(self):
        self.logout_callback()

    def closeEvent(self, event):
        event.accept()
