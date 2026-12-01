import math
import sqlite3
from pathlib import Path

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from UI.admin.dialog.course_dialog import (
    ask_add_course,
    ask_delete_course,
    ask_save_course,
    notify_course_added,
    notify_course_deleted,
    notify_course_in_use,
    notify_course_updated,
)
from UI.admin.dialog.course_form_dialog import CourseFormDialog
from database.repositories.course_repository import CourseRepository

PAGE_SIZE = 4
ROW_HEIGHT = 64
COLUMN_STRETCH = (3, 4, 3)

ICONS_PATH = Path(__file__).resolve().parent.parent.parent / "assets" / "icons"


def tinted_icon(icon_name, color, size):
    icon_file = ICONS_PATH / icon_name

    if not icon_file.exists():
        return QIcon()

    scale = 2
    source = QIcon(str(icon_file)).pixmap(QSize(size * scale, size * scale))

    result = QPixmap(source.size())
    result.fill(Qt.GlobalColor.transparent)

    painter = QPainter(result)
    painter.drawPixmap(0, 0, source)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    painter.fillRect(result.rect(), QColor(color))
    painter.end()

    result.setDevicePixelRatio(scale)
    return QIcon(result)


# Halaman admin untuk mengelola data mata kuliah dan dosen pengampunya
class CoursesPage(QWidget):
    def __init__(self, user):
        super().__init__()

        self.user = user
        self.repository = CourseRepository()

        self.courses = []
        self.current_page = 1

        self.setup_ui()
        self.load_courses()

    def setup_ui(self):
        content = QWidget()
        content.setObjectName("pageContent")

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        title = QLabel("Daftar Mata Kuliah")
        title.setObjectName("pageTitle")

        description = QLabel("Kelola Data Mata Kuliah")
        description.setObjectName("pageDescription")

        content_layout.addWidget(title)
        content_layout.addSpacing(6)
        content_layout.addWidget(description)
        content_layout.addSpacing(20)
        content_layout.addWidget(self.create_card())
        content_layout.addStretch()

        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.viewport().setAutoFillBackground(False)
        scroll.setWidget(content)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addWidget(scroll)

        self.setStyleSheet(self.build_stylesheet())

    def create_card(self):
        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self.create_card_top())
        layout.addWidget(self.create_table_header())
        layout.addWidget(self.create_rows_container())
        layout.addWidget(self.create_footer())

        return card

    def create_card_top(self):
        top = QFrame()
        top.setObjectName("cardTop")
        top.setFixedHeight(76)

        layout = QHBoxLayout(top)
        layout.setContentsMargins(32, 0, 32, 0)
        layout.setSpacing(16)

        title = QLabel("Daftar Mata Kuliah")
        title.setObjectName("cardTitle")

        self.course_count_label = QLabel("0 mata kuliah")
        self.course_count_label.setObjectName("cardCount")

        add_button = QPushButton("+ Tambah Mata Kuliah")
        add_button.setObjectName("addButton")
        add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        add_button.clicked.connect(self.add_course)

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(self.course_count_label)
        layout.addWidget(add_button)

        return top

    def create_table_header(self):
        header = QFrame()
        header.setObjectName("tableHeader")
        header.setFixedHeight(52)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        for text, stretch in zip(
            ["Mata Kuliah", "Dosen Pengampu", "Aksi"], COLUMN_STRETCH
        ):
            label = QLabel(text)
            label.setObjectName("headerCell")
            layout.addWidget(self.make_cell(label), stretch)

        return header

    def create_rows_container(self):
        self.rows_container = QWidget()
        self.rows_container.setMinimumHeight(PAGE_SIZE * ROW_HEIGHT)

        self.rows_layout = QVBoxLayout(self.rows_container)
        self.rows_layout.setContentsMargins(0, 0, 0, 0)
        self.rows_layout.setSpacing(0)

        return self.rows_container

    def create_footer(self):
        footer = QFrame()
        footer.setObjectName("cardFooter")
        footer.setFixedHeight(72)

        layout = QHBoxLayout(footer)
        layout.setContentsMargins(32, 0, 32, 0)

        self.page_info_label = QLabel("")
        self.page_info_label.setObjectName("pageInfo")

        self.pagination_layout = QHBoxLayout()
        self.pagination_layout.setSpacing(10)

        layout.addWidget(self.page_info_label)
        layout.addStretch()
        layout.addLayout(self.pagination_layout)

        return footer

    def make_cell(self, widget):
        container = QWidget()
        container.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)

        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(widget, 0, Qt.AlignmentFlag.AlignCenter)

        return container

    def create_action_button(self, text, icon_name, color, object_name):
        button = QPushButton(" " + text)
        button.setObjectName(object_name)
        button.setIcon(tinted_icon(icon_name, color, 18))
        button.setIconSize(QSize(18, 18))
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        return button

    def create_actions(self, course):
        edit_button = self.create_action_button(
            "Edit", "edit.svg", "#2563eb", "editButton"
        )
        edit_button.clicked.connect(lambda _=False, c=course: self.edit_course(c))

        delete_button = self.create_action_button(
            "Hapus", "delete.svg", "#dc2626", "deleteButton"
        )
        delete_button.clicked.connect(lambda _=False, c=course: self.delete_course(c))

        holder = QWidget()
        layout = QHBoxLayout(holder)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.addWidget(edit_button)
        layout.addWidget(delete_button)

        return holder

    # Menampilkan maksimal 2 nama dosen, sisanya diringkas
    @staticmethod
    def format_lecturers(lecturer_names, limit=2):
        names = [name for name in str(lecturer_names or "").split("\n") if name]
        if not names:
            return "-"
        if len(names) <= limit:
            return "\n".join(names)
        return "\n".join(names[: limit - 1] + [f"{names[limit - 1]} +{len(names) - limit} lainnya"])

    def create_row(self, course):
        row = QFrame()
        row.setObjectName("tableRow")
        row.setFixedHeight(ROW_HEIGHT)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        name_label = QLabel(str(course["name"]))
        name_label.setObjectName("cellText")

        lecturer_label = QLabel(self.format_lecturers(course["lecturer_names"]))
        lecturer_label.setObjectName("cellText")
        lecturer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lecturer_label.setToolTip(str(course["lecturer_names"] or ""))

        cells = [name_label, lecturer_label, self.create_actions(course)]

        for widget, stretch in zip(cells, COLUMN_STRETCH):
            layout.addWidget(self.make_cell(widget), stretch)

        return row

    def create_empty_state(self):
        label = QLabel("Belum ada data mata kuliah")
        label.setObjectName("emptyText")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setFixedHeight(ROW_HEIGHT * 2)
        return label

    def build_stylesheet(self):
        return """
            QScrollArea#pageScroll {
                background: transparent;
                border: none;
            }

            QWidget#pageContent {
                background: transparent;
            }

            QLabel#pageTitle {
                color: #111827;
                font-size: 32px;
                font-weight: 700;
            }

            QLabel#pageDescription {
                color: #6b7280;
                font-size: 20px;
            }

            QFrame#card {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 16px;
            }

            QFrame#cardTop {
                border: none;
                border-bottom: 1px solid #d1d5db;
            }

            QLabel#cardTitle {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
            }

            QLabel#cardCount {
                color: #6b7280;
                font-size: 18px;
            }

            QPushButton#addButton {
                background-color: #2563eb;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 16px;
                font-weight: 700;
                padding: 10px 20px;
            }

            QPushButton#addButton:hover {
                background-color: #1d4ed8;
            }

            QFrame#tableHeader {
                background-color: #f8fafc;
                border: none;
                border-bottom: 1px solid #d1d5db;
            }

            QLabel#headerCell {
                color: #111827;
                font-size: 15px;
                font-weight: 700;
            }

            QFrame#tableRow {
                border: none;
                border-bottom: 1px solid #e5e7eb;
            }

            QLabel#cellText {
                color: #1f2937;
                font-size: 16px;
            }

            QLabel#emptyText {
                color: #9ca3af;
                font-size: 16px;
            }

            QPushButton#editButton {
                background-color: #f8fbff;
                border: 1px solid #93c5fd;
                border-radius: 8px;
                color: #2563eb;
                font-size: 15px;
                font-weight: 700;
                padding: 6px 14px;
            }

            QPushButton#editButton:hover {
                background-color: #eff6ff;
            }

            QPushButton#deleteButton {
                background-color: #fffafa;
                border: 1px solid #fca5a5;
                border-radius: 8px;
                color: #dc2626;
                font-size: 15px;
                font-weight: 700;
                padding: 6px 14px;
            }

            QPushButton#deleteButton:hover {
                background-color: #fee2e2;
            }

            QFrame#cardFooter {
                border: none;
            }

            QLabel#pageInfo {
                color: #6b7280;
                font-size: 15px;
            }

            QPushButton#pageButton {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                color: #111827;
                font-size: 18px;
                font-weight: 700;
                min-width: 40px;
                max-width: 40px;
                min-height: 40px;
                max-height: 40px;
            }

            QPushButton#pageButton:hover {
                background-color: #f3f4f6;
            }

            QPushButton#pageButton:disabled {
                background-color: #f3f4f6;
                color: #9ca3af;
            }

            QPushButton#pageButtonActive {
                background-color: #eff6ff;
                border: 1px solid #bfdbfe;
                border-radius: 8px;
                color: #2563eb;
                font-size: 18px;
                font-weight: 700;
                min-width: 40px;
                max-width: 40px;
                min-height: 40px;
                max-height: 40px;
            }
        """

    # Mengambil data mata kuliah kampus admin lalu menampilkannya
    def load_courses(self, page=None):
        self.courses = self.repository.find_by_campus(self.user["campus_id"])

        self.course_count_label.setText(f"{len(self.courses)} mata kuliah")

        if page == "last":
            self.current_page = self.total_pages()
        else:
            self.current_page = min(self.current_page, self.total_pages())

        self.render_page()

    def total_pages(self):
        return max(1, math.ceil(len(self.courses) / PAGE_SIZE))

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

    def render_page(self):
        self.clear_layout(self.rows_layout)

        start = (self.current_page - 1) * PAGE_SIZE
        page_courses = self.courses[start : start + PAGE_SIZE]

        for course in page_courses:
            self.rows_layout.addWidget(self.create_row(course))

        if not self.courses:
            self.rows_layout.addWidget(self.create_empty_state())

        self.rows_layout.addStretch()

        self.refresh_pagination(start, len(page_courses))

    def refresh_pagination(self, start, shown_count):
        total = len(self.courses)

        if total == 0:
            self.page_info_label.setText("Belum ada mata kuliah")
        else:
            self.page_info_label.setText(
                f"Menampilkan {start + 1}\u2013{start + shown_count} "
                f"dari {total} mata kuliah"
            )

        self.clear_layout(self.pagination_layout)

        previous_button = QPushButton("<")
        previous_button.setObjectName("pageButton")
        previous_button.setCursor(Qt.CursorShape.PointingHandCursor)
        previous_button.setEnabled(self.current_page > 1)
        previous_button.clicked.connect(lambda: self.go_to_page(self.current_page - 1))
        self.pagination_layout.addWidget(previous_button)

        for page in range(1, self.total_pages() + 1):
            page_button = QPushButton(str(page))
            page_button.setCursor(Qt.CursorShape.PointingHandCursor)

            if page == self.current_page:
                page_button.setObjectName("pageButtonActive")
            else:
                page_button.setObjectName("pageButton")

            page_button.clicked.connect(
                lambda _=False, number=page: self.go_to_page(number)
            )
            self.pagination_layout.addWidget(page_button)

        next_button = QPushButton(">")
        next_button.setObjectName("pageButton")
        next_button.setCursor(Qt.CursorShape.PointingHandCursor)
        next_button.setEnabled(self.current_page < self.total_pages())
        next_button.clicked.connect(lambda: self.go_to_page(self.current_page + 1))
        self.pagination_layout.addWidget(next_button)

    def go_to_page(self, page):
        if page < 1 or page > self.total_pages():
            return

        self.current_page = page
        self.render_page()

    # Membuka form mata kuliah; form muncul lagi bila konfirmasi dibatalkan, isian tetap tersimpan
    def open_form(self, course=None):
        name = None
        lecturer_ids = None

        while True:
            dialog = CourseFormDialog(
                self, self.user["campus_id"], course, name, lecturer_ids
            )
            accepted = dialog.exec() == QDialog.DialogCode.Accepted

            name = dialog.course_name
            lecturer_ids = dialog.lecturer_ids

            dialog.deleteLater()

            if not accepted:
                return None

            if course is None:
                confirmed = ask_add_course(self)
            else:
                confirmed = ask_save_course(self)

            if confirmed:
                return name, lecturer_ids

    # Menambah mata kuliah baru
    def add_course(self):
        result = self.open_form()

        if result is None:
            return

        name, lecturer_ids = result

        self.repository.create(self.user["campus_id"], lecturer_ids, name)

        self.load_courses(page="last")

        notify_course_added(self, name)

    # Mengubah mata kuliah
    def edit_course(self, course):
        result = self.open_form(course)

        if result is None:
            return

        name, lecturer_ids = result

        self.repository.update(course["id"], self.user["campus_id"], lecturer_ids, name)

        self.load_courses()

        notify_course_updated(self, name)

    # Menghapus mata kuliah; gagal bila masih dipakai oleh tugas
    def delete_course(self, course):
        if not ask_delete_course(self, course["name"]):
            return

        try:
            self.repository.delete(course["id"], self.user["campus_id"])
        except sqlite3.IntegrityError:
            notify_course_in_use(self)
            return

        self.load_courses()

        notify_course_deleted(self, course["name"])
