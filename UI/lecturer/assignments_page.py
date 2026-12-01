import math
from pathlib import Path

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListView,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from UI.lecturer.dialog.assignment_dialog import (
    ask_add_assignment,
    ask_delete_assignment,
    ask_save_assignment,
    notify_assignment_added,
    notify_assignment_deleted,
    notify_assignment_updated,
)
from UI.lecturer.dialog.assignment_form_dialog import AssignmentFormDialog
from database.deadline import format_deadline as format_deadline_text
from database.repositories.assignment_repository import AssignmentRepository

PAGE_SIZE = 4
ROW_HEIGHT = 64
COLUMN_STRETCH = (3, 3, 2)
ACTION_WIDTH = 330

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

ICONS_PATH = Path(__file__).resolve().parent.parent.parent / "assets" / "icons"

ICON_OFFSET_Y = 1


def tinted_icon(icon_name, color, size):
    icon_file = ICONS_PATH / icon_name

    if not icon_file.exists():
        return QIcon()

    scale = 2
    source = QIcon(str(icon_file)).pixmap(QSize(size * scale, size * scale))

    result = QPixmap(source.size())
    result.fill(Qt.GlobalColor.transparent)

    painter = QPainter(result)
    painter.drawPixmap(0, ICON_OFFSET_Y * scale, source)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    painter.fillRect(result.rect(), QColor(color))
    painter.end()

    result.setDevicePixelRatio(scale)
    return QIcon(result)


def format_deadline(deadline):
    return format_deadline_text(deadline)


# Label yang otomatis memotong teks panjang dengan tanda elipsis
class ElidedLabel(QLabel):
    def __init__(self, text):
        super().__init__(text)

        self.full_text = text
        self.setToolTip(text)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumWidth(20)
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(self.font())
        painter.setPen(self.palette().color(self.foregroundRole()))

        elided = self.fontMetrics().elidedText(
            self.full_text, Qt.TextElideMode.ElideRight, self.width()
        )
        painter.drawText(self.rect(), self.alignment(), elided)


# Halaman dosen untuk mengelola tugas per mata kuliah
class AssignmentsPage(QWidget):
    detail_requested = Signal(object, str)

    def __init__(self, user):
        super().__init__()

        self.user = user
        self.repository = AssignmentRepository()

        self.lecturer_id = None
        self.courses = []
        self.assignments = []
        self.current_page = 1

        self.setup_ui()
        self.load_courses()

    def setup_ui(self):
        content = QWidget()
        content.setObjectName("pageContent")

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        title = QLabel("Daftar Tugas")
        title.setObjectName("pageTitle")

        description = QLabel("Kelola Tugas Pemrograman Mahasiswa")
        description.setObjectName("pageDescription")

        section_label = QLabel("Mata Kuliah")
        section_label.setObjectName("sectionLabel")

        self.course_combo = QComboBox()
        self.course_combo.setObjectName("courseCombo")
        self.course_combo.setView(QListView())
        self.course_combo.setCursor(Qt.CursorShape.PointingHandCursor)
        self.course_combo.setFixedHeight(52)
        self.course_combo.currentIndexChanged.connect(self.handle_course_changed)

        content_layout.addWidget(title)
        content_layout.addSpacing(6)
        content_layout.addWidget(description)
        content_layout.addSpacing(24)
        content_layout.addWidget(section_label)
        content_layout.addSpacing(10)
        content_layout.addWidget(self.course_combo)
        content_layout.addSpacing(24)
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

        self.card_title_label = ElidedLabel("Tugas")
        self.card_title_label.setObjectName("cardTitle")
        self.card_title_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.card_title_label.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
        )

        self.count_label = QLabel("0 tugas")
        self.count_label.setObjectName("cardCount")

        self.add_button = QPushButton("+ Tambah Tugas")
        self.add_button.setObjectName("addButton")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.clicked.connect(self.add_assignment)

        layout.addWidget(self.card_title_label, 1)
        layout.addWidget(self.count_label)
        layout.addWidget(self.add_button)

        return top

    def create_table_header(self):
        header = QFrame()
        header.setObjectName("tableHeader")
        header.setFixedHeight(52)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        for text, stretch in zip(["Judul Tugas", "Deadline", "Status"], COLUMN_STRETCH):
            label = QLabel(text)
            label.setObjectName("headerCell")
            layout.addWidget(self.make_cell(label), stretch)

        action_label = QLabel("Aksi")
        action_label.setObjectName("headerCell")
        layout.addWidget(self.make_cell(action_label, fixed_width=ACTION_WIDTH))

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

    def make_cell(self, widget, fill=False, fixed_width=None):
        container = QWidget()

        if fixed_width is None:
            container.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        else:
            container.setFixedWidth(fixed_width)

        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)

        if fill:
            layout.setContentsMargins(8, 0, 8, 0)
            layout.addWidget(widget)
        else:
            layout.addWidget(widget, 0, Qt.AlignmentFlag.AlignCenter)

        return container

    def create_status_badge(self, is_active):
        suffix = "Active" if is_active else "Ended"

        badge = QFrame()
        badge.setObjectName(f"status{suffix}")

        layout = QHBoxLayout(badge)
        layout.setContentsMargins(12, 6, 14, 6)
        layout.setSpacing(8)

        dot = QLabel()
        dot.setObjectName(f"statusDot{suffix}")
        dot.setFixedSize(7, 7)

        text = QLabel("Aktif" if is_active else "Berakhir")
        text.setObjectName(f"statusText{suffix}")

        dot_holder = QWidget()
        dot_holder_layout = QVBoxLayout(dot_holder)
        dot_holder_layout.setContentsMargins(0, 3, 0, 0)
        dot_holder_layout.setSpacing(0)
        dot_holder_layout.addWidget(dot, 0, Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(dot_holder, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(text, 0, Qt.AlignmentFlag.AlignVCenter)

        return badge

    def create_action_button(self, text, icon_name, color, object_name):
        button = QPushButton(" " + text)
        button.setObjectName(object_name)
        button.setIcon(tinted_icon(icon_name, color, 18))
        button.setIconSize(QSize(18, 18))
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        return button

    def create_actions(self, assignment, is_active):
        holder = QWidget()
        layout = QHBoxLayout(holder)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        view_button = self.create_action_button(
            "Lihat", "see.svg", "#374151", "viewButton"
        )
        view_button.clicked.connect(
            lambda _=False, a=assignment: self.view_assignment(a)
        )
        layout.addWidget(view_button)

        if is_active:
            edit_button = self.create_action_button(
                "Edit", "edit.svg", "#2563eb", "editButton"
            )
            edit_button.clicked.connect(
                lambda _=False, a=assignment: self.edit_assignment(a)
            )
            layout.addWidget(edit_button)

        delete_button = self.create_action_button(
            "Hapus", "delete.svg", "#dc2626", "deleteButton"
        )
        delete_button.clicked.connect(
            lambda _=False, a=assignment: self.delete_assignment(a)
        )
        layout.addWidget(delete_button)

        return holder

    def create_row(self, assignment):
        is_active = self.repository.is_active(assignment["deadline"])

        row = QFrame()
        row.setObjectName("tableRow")
        row.setFixedHeight(ROW_HEIGHT)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        title_label = ElidedLabel(str(assignment["title"]))
        title_label.setObjectName("cellText")

        deadline_label = QLabel(format_deadline(assignment["deadline"]))
        deadline_label.setObjectName("cellText")

        layout.addWidget(self.make_cell(title_label, fill=True), COLUMN_STRETCH[0])
        layout.addWidget(self.make_cell(deadline_label), COLUMN_STRETCH[1])
        layout.addWidget(
            self.make_cell(self.create_status_badge(is_active)), COLUMN_STRETCH[2]
        )
        layout.addWidget(
            self.make_cell(
                self.create_actions(assignment, is_active), fixed_width=ACTION_WIDTH
            )
        )

        return row

    def create_empty_state(self):
        label = QLabel("Belum ada tugas untuk mata kuliah ini")
        label.setObjectName("emptyText")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setFixedHeight(ROW_HEIGHT * 2)
        return label

    def build_stylesheet(self):
        dropdown_path = (ICONS_PATH / "dropdown.svg").as_posix()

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

            QLabel#sectionLabel {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
            }

            QComboBox#courseCombo {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                color: #111827;
                font-size: 17px;
                padding: 0px 18px;
            }

            QComboBox#courseCombo:hover,
            QComboBox#courseCombo:focus {
                border: 1px solid #2563eb;
            }

            QComboBox#courseCombo:disabled {
                background-color: #f3f4f6;
                color: #9ca3af;
            }

            QComboBox#courseCombo::drop-down {
                border: none;
                width: 52px;
            }

            QComboBox#courseCombo::down-arrow {
                image: url(DROPDOWN_PATH);
                width: 18px;
                height: 18px;
            }

            QComboBox#courseCombo QAbstractItemView {
                background-color: white;
                border: 1px solid #d1d5db;
                color: #1f2937;
                font-size: 16px;
                font-weight: 600;
                outline: 0;
                padding: 6px;
                selection-background-color: #eff4ff;
                selection-color: #2563eb;
            }

            QComboBox#courseCombo QAbstractItemView::item {
                border-radius: 10px;
                margin: 2px 0px;
                min-height: 40px;
                padding: 0px 14px;
            }

            QComboBox#courseCombo QAbstractItemView::item:hover,
            QComboBox#courseCombo QAbstractItemView::item:selected {
                background-color: #eff4ff;
                color: #2563eb;
                font-weight: 700;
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

            QPushButton#addButton:disabled {
                background-color: #93c5fd;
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

            QFrame#statusActive {
                background-color: #f0fdf4;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
            }

            QFrame#statusEnded {
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 8px;
            }

            QLabel#statusDotActive {
                background-color: #15803d;
                border: none;
                border-radius: 3px;
            }

            QLabel#statusDotEnded {
                background-color: #6b7280;
                border: none;
                border-radius: 3px;
            }

            QLabel#statusTextActive {
                background: transparent;
                border: none;
                color: #15803d;
                font-size: 15px;
                font-weight: 700;
            }

            QLabel#statusTextEnded {
                background: transparent;
                border: none;
                color: #6b7280;
                font-size: 15px;
                font-weight: 700;
            }

            QPushButton#viewButton {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                color: #374151;
                font-size: 15px;
                font-weight: 700;
                padding: 6px 14px;
            }

            QPushButton#viewButton:hover {
                background-color: #f3f4f6;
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
        """.replace("DROPDOWN_PATH", dropdown_path)

    # Mengisi pilihan mata kuliah yang diampu dosen
    def load_courses(self):
        lecturer = self.repository.find_lecturer_by_user(self.user["id"])

        if lecturer is None:
            self.lecturer_id = None
            self.courses = []
        else:
            self.lecturer_id = lecturer["id"]
            self.courses = self.repository.find_courses_by_lecturer(
                lecturer["id"], self.user["campus_id"]
            )

        self.course_combo.blockSignals(True)
        self.course_combo.clear()

        for course in self.courses:
            self.course_combo.addItem(course["name"], course["id"])

        if not self.courses:
            self.course_combo.addItem("Belum ada mata kuliah yang diampu")

        self.course_combo.setEnabled(bool(self.courses))
        self.add_button.setEnabled(bool(self.courses))
        self.course_combo.blockSignals(False)

        self.load_assignments()

    def selected_course(self):
        course_id = self.course_combo.currentData()

        for course in self.courses:
            if course["id"] == course_id:
                return course

        return None

    def handle_course_changed(self):
        self.current_page = 1
        self.load_assignments()

    # Mengambil tugas dari mata kuliah yang dipilih
    def load_assignments(self, page=None):
        course = self.selected_course()

        if course is None:
            self.assignments = []
            self.card_title_label.full_text = "Tugas"
        else:
            self.assignments = self.repository.find_by_course(course["id"])
            self.card_title_label.full_text = f"Tugas {course['name']}"

        self.card_title_label.setToolTip(self.card_title_label.full_text)
        self.card_title_label.update()
        self.count_label.setText(f"{len(self.assignments)} tugas")

        if page == "last":
            self.current_page = self.total_pages()
        else:
            self.current_page = min(self.current_page, self.total_pages())

        self.render_page()

    def total_pages(self):
        return max(1, math.ceil(len(self.assignments) / PAGE_SIZE))

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

    def render_page(self):
        self.clear_layout(self.rows_layout)

        start = (self.current_page - 1) * PAGE_SIZE
        page_assignments = self.assignments[start : start + PAGE_SIZE]

        for assignment in page_assignments:
            self.rows_layout.addWidget(self.create_row(assignment))

        if not self.assignments:
            self.rows_layout.addWidget(self.create_empty_state())

        self.rows_layout.addStretch()

        self.refresh_pagination(start, len(page_assignments))

    def refresh_pagination(self, start, shown_count):
        total = len(self.assignments)

        if total == 0:
            self.page_info_label.setText("Belum ada tugas")
        else:
            self.page_info_label.setText(
                f"Menampilkan {start + 1}\u2013{start + shown_count} "
                f"dari {total} tugas"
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

    # Membuka form tugas; form muncul lagi bila konfirmasi dibatalkan, isian tetap tersimpan
    def open_form(self, assignment=None):
        course = self.selected_course()
        values = None

        while True:
            dialog = AssignmentFormDialog(self, course, assignment, values)
            accepted = dialog.exec() == QDialog.DialogCode.Accepted

            values = (
                dialog.assignment_title,
                dialog.assignment_description,
                dialog.assignment_deadline,
            )

            dialog.deleteLater()

            if not accepted:
                return None

            if assignment is None:
                confirmed = ask_add_assignment(self)
            else:
                confirmed = ask_save_assignment(self)

            if confirmed:
                return values

    # Menambah tugas baru
    def add_assignment(self):
        course = self.selected_course()

        if course is None:
            return

        result = self.open_form()

        if result is None:
            return

        title, description, deadline = result

        self.repository.create(course["id"], title, description, deadline)

        self.load_assignments(page="last")

        notify_assignment_added(self, title)

    # Mengubah tugas
    def edit_assignment(self, assignment):
        course = self.selected_course()

        if course is None:
            return

        result = self.open_form(assignment)

        if result is None:
            return

        title, description, deadline = result

        self.repository.update(
            assignment["id"], course["id"], title, description, deadline
        )

        self.load_assignments()

        notify_assignment_updated(self, title)

    # Menghapus tugas setelah konfirmasi
    def delete_assignment(self, assignment):
        course = self.selected_course()

        if course is None:
            return

        if not ask_delete_assignment(self, assignment["title"]):
            return

        self.repository.delete(assignment["id"], course["id"])

        self.load_assignments()

        notify_assignment_deleted(self, assignment["title"])

    # Membuka detail pengumpulan tugas
    def view_assignment(self, assignment):
        course = self.selected_course()
        self.detail_requested.emit(dict(assignment), course["name"] if course else "-")
