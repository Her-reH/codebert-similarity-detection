from pathlib import Path

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from UI.student.submission_page import SubmissionPage
from database.deadline import format_deadline as format_deadline_text
from database.repositories.student_task_repository import StudentTaskRepository

ICONS_PATH = Path(__file__).resolve().parent.parent.parent / "assets" / "icons"
ICON_OFFSET_Y = 1
MONTH_NAMES = [
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]
COLUMNS = 2
DESCRIPTION_LIMIT = 150
STATUS_STYLES = {
    "submitted": ("Terkumpul", "check.svg", "#15803d"),
    "pending": ("Belum Terkumpul", "alert.svg", "#c2410c"),
    "ended": ("Berakhir", "close.svg", "#6b7280"),
}


def tinted_pixmap(icon_name, color, size, offset_y=0):
    icon_file = ICONS_PATH / icon_name
    scale = 2
    result = QPixmap(QSize(size * scale, size * scale))
    result.fill(Qt.GlobalColor.transparent)
    if not icon_file.exists():
        return result
    source = QIcon(str(icon_file)).pixmap(QSize(size * scale, size * scale))
    painter = QPainter(result)
    painter.drawPixmap(0, offset_y * scale, source)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    painter.fillRect(result.rect(), QColor(color))
    painter.end()
    result.setDevicePixelRatio(scale)
    return result


def tinted_icon(icon_name, color, size, offset_y=0):
    return QIcon(tinted_pixmap(icon_name, color, size, offset_y))


def format_deadline(deadline):
    return format_deadline_text(deadline)


def shorten(text, limit):
    text = " ".join((text or "").split())
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "…"


# Dashboard mahasiswa: daftar tugas dari semua mata kuliah di kampusnya
class StudentDashboard(QMainWindow):
    def __init__(self, user, logout_callback):
        super().__init__()
        self.user = dict(user)
        self.logout_callback = logout_callback
        self.repository = StudentTaskRepository()
        self.student = self.repository.find_student_by_user(self.user["id"])
        self.setWindowTitle("Dashboard Mahasiswa")
        self.setMinimumSize(1000, 650)
        self.setup_ui()
        self.load_tasks()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addWidget(self.create_topbar())
        self.stack = QStackedWidget()
        self.stack.addWidget(self.create_content())
        self.stack.addWidget(self.create_submission_view())
        main_layout.addWidget(self.stack, 1)
        self.setStyleSheet(self.build_stylesheet())

    def create_topbar(self):
        topbar = QFrame()
        topbar.setObjectName("topbar")
        topbar.setFixedHeight(88)
        layout = QHBoxLayout(topbar)
        layout.setContentsMargins(36, 0, 24, 0)
        layout.setSpacing(18)
        brand_icon = QLabel()
        brand_icon.setPixmap(tinted_pixmap("task.svg", "#111827", 36))
        brand_title = QLabel("Tugas Mahasiswa")
        brand_title.setObjectName("brandTitle")
        layout.addWidget(brand_icon)
        layout.addWidget(brand_title)
        layout.addStretch()
        name = self.student["name"] if self.student else "Nama Mahasiswa"
        nim = self.student["nim"] if self.student else self.user.get("login_id", "-")
        user_layout = QVBoxLayout()
        user_layout.setSpacing(2)
        user_layout.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        user_name = QLabel(str(name))
        user_name.setObjectName("userName")
        user_name.setAlignment(Qt.AlignmentFlag.AlignRight)
        user_id = QLabel(f"NIM : {nim}")
        user_id.setObjectName("userId")
        user_id.setAlignment(Qt.AlignmentFlag.AlignRight)
        user_layout.addWidget(user_name)
        user_layout.addWidget(user_id)
        layout.addLayout(user_layout)
        logout_button = QPushButton("  Logout")
        logout_button.setObjectName("logoutButton")
        logout_button.setIcon(tinted_icon("logout.svg", "#dc2626", 22))
        logout_button.setIconSize(QSize(22, 22))
        logout_button.setFixedHeight(54)
        logout_button.setMinimumWidth(140)
        logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_button.clicked.connect(self.handle_logout)
        layout.addWidget(logout_button)
        return topbar

    def create_content(self):
        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        content = QWidget()
        content.setObjectName("pageContent")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(36, 40, 36, 48)
        layout.setSpacing(0)
        title = QLabel("Daftar Tugas")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Pilih tugas yang akan dikumpulkan")
        subtitle.setObjectName("pageSubtitle")
        self.grid = QGridLayout()
        self.grid.setHorizontalSpacing(24)
        self.grid.setVerticalSpacing(24)
        for column in range(COLUMNS):
            self.grid.setColumnStretch(column, 1)
        layout.addWidget(title)
        layout.addSpacing(8)
        layout.addWidget(subtitle)
        layout.addSpacing(32)
        layout.addLayout(self.grid)
        layout.addStretch()
        scroll.setWidget(content)
        return scroll

    def create_submission_view(self):
        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.submission_page = SubmissionPage(self.user, self.student)
        self.submission_page.setObjectName("pageContent")
        self.submission_page.back_requested.connect(self.show_list)
        self.submission_page.submitted.connect(self.handle_submitted)
        scroll.setWidget(self.submission_page)
        return scroll

    def show_list(self):
        self.stack.setCurrentIndex(0)

    # Setelah berhasil mengumpulkan, kembali ke daftar dan status diperbarui
    def handle_submitted(self):
        self.load_tasks()
        self.show_list()

    # Memuat ulang daftar tugas: kartu lama dihapus lalu dibuat ulang
    def load_tasks(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item is None:
                break
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
        tasks = (
            self.repository.find_tasks(self.user["campus_id"], self.student["id"])
            if self.student
            else []
        )
        if not tasks:
            self.grid.addWidget(self.create_empty_state(), 0, 0, 1, COLUMNS)
            return
        for index, task in enumerate(tasks):
            self.grid.addWidget(
                self.create_task_card(task),
                index // COLUMNS,
                index % COLUMNS,
                Qt.AlignmentFlag.AlignTop,
            )
        self.grid.setRowStretch((len(tasks) - 1) // COLUMNS + 1, 1)

    def create_empty_state(self):
        card = QFrame()
        card.setObjectName("taskCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(32, 56, 32, 56)
        message = QLabel("Belum ada tugas yang diberikan")
        message.setObjectName("emptyText")
        message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(message)
        return card

    # Status tugas: terkumpul, belum terkumpul, atau berakhir
    def task_status(self, task):
        if task["is_submitted"]:
            return "submitted"
        return "pending" if task["is_active"] else "ended"

    def create_status_badge(self, status):
        text, icon_name, color = STATUS_STYLES[status]
        badge = QFrame()
        badge.setObjectName(f"badge_{status}")
        badge.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        layout = QHBoxLayout(badge)
        layout.setContentsMargins(12, 6, 16, 6)
        layout.setSpacing(8)
        icon = QLabel()
        icon.setPixmap(tinted_pixmap(icon_name, color, 18))
        icon.setFixedSize(18, 18)
        label = QLabel(text)
        label.setObjectName(f"badgeText_{status}")
        layout.addWidget(icon)
        layout.addWidget(label)
        return badge

    def create_task_card(self, task):
        status = self.task_status(task)
        card = QFrame()
        card.setObjectName("taskCard")
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(0)
        course_chip = QLabel(task["course_name"])
        course_chip.setObjectName("courseChip")
        course_chip.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        chip_row = QHBoxLayout()
        chip_row.setContentsMargins(0, 0, 0, 0)
        chip_row.addWidget(course_chip)
        chip_row.addStretch()
        title = QLabel(task["title"])
        title.setObjectName("taskTitle")
        title.setWordWrap(True)
        description = QLabel(shorten(task["description"], DESCRIPTION_LIMIT))
        description.setObjectName("taskDescription")
        description.setWordWrap(True)
        badge_row = QHBoxLayout()
        badge_row.setContentsMargins(0, 0, 0, 0)
        badge_row.addWidget(self.create_status_badge(status))
        badge_row.addStretch()
        divider = QFrame()
        divider.setObjectName("cardDivider")
        divider.setFixedHeight(1)
        layout.addLayout(chip_row)
        layout.addSpacing(12)
        layout.addWidget(title)
        layout.addSpacing(8)
        layout.addWidget(description)
        layout.addSpacing(14)
        layout.addLayout(badge_row)
        layout.addSpacing(18)
        layout.addWidget(divider)
        layout.addSpacing(16)
        layout.addLayout(self.create_footer(task))
        return card

    def create_footer(self, task):
        footer = QHBoxLayout()
        footer.setContentsMargins(0, 0, 0, 0)
        footer.setSpacing(12)
        calendar_icon = QLabel()
        calendar_icon.setPixmap(tinted_pixmap("calendar.svg", "#6b7280", 30))
        calendar_icon.setFixedSize(30, 30)
        caption = QLabel("Deadline")
        caption.setObjectName("deadlineCaption")
        date_label = QLabel(format_deadline(task["deadline"]))
        date_label.setObjectName("deadlineDate")
        date_layout = QVBoxLayout()
        date_layout.setContentsMargins(0, 0, 0, 0)
        date_layout.setSpacing(2)
        date_layout.addWidget(caption)
        date_layout.addWidget(date_label)
        if task["is_active"]:
            button = QPushButton("  Kumpulkan")
            button.setObjectName("submitButton")
            button.setIcon(tinted_icon("upload.svg", "#ffffff", 22, ICON_OFFSET_Y))
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.clicked.connect(lambda _=False, t=task: self.handle_submit(t))
        else:
            button = QPushButton("  Berakhir")
            button.setObjectName("endedButton")
            button.setIcon(tinted_icon("close.svg", "#9ca3af", 22, ICON_OFFSET_Y))
            button.setEnabled(False)
        button.setIconSize(QSize(22, 22))
        button.setFixedHeight(46)
        button.setMinimumWidth(160)
        footer.addWidget(calendar_icon)
        footer.addLayout(date_layout, 1)
        footer.addWidget(button, 1)
        return footer

    # Membuka halaman pengumpulan untuk tugas yang dipilih
    def handle_submit(self, task):
        self.submission_page.open(task)
        self.stack.setCurrentIndex(1)

    def handle_logout(self):
        self.close()
        if self.logout_callback:
            self.logout_callback()

    def build_stylesheet(self):
        return """
            QMainWindow {
                background-color: #f7f8fa;
            }
            QWidget {
                color: #111827;
            }
            QFrame#topbar {
                background-color: white;
                border-bottom: 1px solid #d1d5db;
            }
            QLabel#brandTitle {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
            }
            QLabel#userName {
                color: #111827;
                font-size: 19px;
                font-weight: 700;
            }
            QLabel#userId {
                color: #6b7280;
                font-size: 15px;
            }
            QPushButton#logoutButton {
                background-color: #fef2f2;
                border: 1px solid #fecaca;
                border-radius: 10px;
                color: #dc2626;
                font-size: 16px;
                font-weight: 500;
                padding: 0px 28px;
            }
            QPushButton#logoutButton:hover {
                background-color: #fee2e2;
            }
            QScrollArea#pageScroll,
            QWidget#pageContent {
                background-color: #f7f8fa;
                border: none;
            }
            QLabel#pageTitle {
                color: #111827;
                font-size: 32px;
                font-weight: 700;
            }
            QLabel#pageSubtitle {
                color: #6b7280;
                font-size: 20px;
            }
            QFrame#taskCard {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 16px;
            }
            QFrame#taskCard QLabel {
                border: none;
                background: transparent;
            }
            QFrame#taskCard QLabel#courseChip {
                background-color: #eff4ff;
                border-radius: 8px;
                color: #2563eb;
                font-size: 17px;
                font-weight: 700;
                padding: 6px 12px;
            }
            QLabel#taskTitle {
                color: #111827;
                font-size: 21px;
                font-weight: 700;
            }
            QLabel#taskDescription {
                color: #6b7280;
                font-size: 16px;
            }
            QFrame#badge_submitted {
                background-color: #f0fdf4;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
            }
            QFrame#badge_pending {
                background-color: #fff7ed;
                border: 1px solid #fed7aa;
                border-radius: 8px;
            }
            QFrame#badge_ended {
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 8px;
            }
            QFrame#badge_submitted QLabel,
            QFrame#badge_pending QLabel,
            QFrame#badge_ended QLabel {
                border: none;
                background: transparent;
            }
            QLabel#badgeText_submitted {
                color: #15803d;
                font-size: 15px;
                font-weight: 700;
            }
            QLabel#badgeText_pending {
                color: #c2410c;
                font-size: 15px;
                font-weight: 700;
            }
            QLabel#badgeText_ended {
                color: #6b7280;
                font-size: 15px;
                font-weight: 700;
            }
            QFrame#cardDivider {
                background-color: #d1d5db;
                border: none;
            }
            QLabel#deadlineCaption {
                color: #6b7280;
                font-size: 14px;
            }
            QLabel#deadlineDate {
                color: #111827;
                font-size: 16px;
                font-weight: 700;
            }
            QPushButton#submitButton {
                background-color: #2563eb;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 17px;
                font-weight: 700;
            }
            QPushButton#submitButton:hover {
                background-color: #1d4ed8;
            }
            QPushButton#endedButton {
                background-color: #f3f4f6;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                color: #9ca3af;
                font-size: 17px;
                font-weight: 700;
            }
            QLabel#emptyText {
                color: #9ca3af;
                font-size: 16px;
            }
        """
