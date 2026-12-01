import math
import shutil
from pathlib import Path

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from UI.admin.dialog.themes import SUCCESS_THEME, WARNING_THEME
from UI.lecturer.dialog.assignment_dialog import show_notice
from database.deadline import format_deadline as format_deadline_text
from database.repositories.assignment_repository import AssignmentRepository
from database.repositories.submission_repository import SubmissionRepository

PAGE_SIZE = 4
ROW_HEIGHT = 66
COLUMN_STRETCH = (3, 3, 2, 3)
ICON_OFFSET_Y = 1
ICONS_PATH = Path(__file__).resolve().parent.parent.parent / "assets" / "icons"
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


# Halaman detail pengumpulan: daftar mahasiswa dan status pengumpulan satu tugas
class SubmissionDetailPage(QWidget):
    back_requested = Signal()

    # Dibuat dinamis lewat setattr; dideklarasikan agar dikenali type checker
    course_value: QLabel
    deadline_value: QLabel
    status_value: QLabel

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.repository = SubmissionRepository()
        self.assignment = None
        self.students = []
        self.current_page = 1
        self.setup_ui()

    def setup_ui(self):
        content = QWidget()
        content.setObjectName("pageContent")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        back_button = QPushButton("  Kembali")
        back_button.setObjectName("backButton")
        back_button.setIcon(tinted_icon("back.svg", "#ffffff", 22, ICON_OFFSET_Y))
        back_button.setIconSize(QSize(22, 22))
        back_button.setFixedSize(131, 34)
        back_button.setCursor(Qt.CursorShape.PointingHandCursor)
        back_button.clicked.connect(self.back_requested.emit)
        back_row = QHBoxLayout()
        back_row.addWidget(back_button)
        back_row.addStretch()
        title = QLabel("Daftar Tugas")
        title.setObjectName("pageTitle")
        description = QLabel("Kelola Tugas Pemrograman Mahasiswa")
        description.setObjectName("pageDescription")
        layout.addLayout(back_row)
        layout.addSpacing(14)
        layout.addWidget(title)
        layout.addSpacing(6)
        layout.addWidget(description)
        layout.addSpacing(24)
        layout.addLayout(self.create_info_row())
        layout.addSpacing(16)
        layout.addWidget(self.create_summary_card())
        layout.addSpacing(20)
        layout.addWidget(self.create_table_card())
        layout.addStretch()
        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.viewport().setAutoFillBackground(False)
        scroll.setWidget(content)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
        self.setStyleSheet(self.build_stylesheet())

    def create_info_card(self, caption):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 18, 24, 18)
        layout.setSpacing(6)
        caption_label = QLabel(caption)
        caption_label.setObjectName("infoCaption")
        value_label = QLabel("-")
        value_label.setObjectName("infoValue")
        layout.addWidget(caption_label)
        layout.addWidget(value_label)
        return card, value_label

    def create_info_row(self):
        row = QHBoxLayout()
        row.setSpacing(24)
        for caption, attribute in (
            ("Mata Kuliah", "course_value"),
            ("Deadline", "deadline_value"),
            ("Status", "status_value"),
        ):
            card, value_label = self.create_info_card(caption)
            setattr(self, attribute, value_label)
            row.addWidget(card, 1)
        return row

    def create_summary_card(self):
        card = QFrame()
        card.setObjectName("card")
        card.setFixedHeight(84)
        layout = QHBoxLayout(card)
        layout.setContentsMargins(24, 0, 32, 0)
        layout.setSpacing(18)
        icon = QLabel()
        icon.setPixmap(tinted_pixmap("group.svg", "#2563eb", 40))
        icon.setFixedSize(40, 40)
        heading = QLabel("Pengumpulan Mahasiswa")
        heading.setObjectName("summaryTitle")
        hint = QLabel("Jumlah mahasiswa yang telah mengumpulkan Tugas")
        hint.setObjectName("summaryHint")
        text_column = QVBoxLayout()
        text_column.setSpacing(2)
        text_column.addStretch()
        text_column.addWidget(heading)
        text_column.addWidget(hint)
        text_column.addStretch()
        self.summary_value = QLabel("0 / 0")
        self.summary_value.setObjectName("summaryValue")
        layout.addWidget(icon)
        layout.addLayout(text_column)
        layout.addStretch()
        layout.addWidget(self.summary_value)
        return card

    def create_table_card(self):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.create_card_top())
        layout.addWidget(self.create_table_header())
        self.rows_container = QWidget()
        self.rows_container.setMinimumHeight(PAGE_SIZE * ROW_HEIGHT)
        self.rows_layout = QVBoxLayout(self.rows_container)
        self.rows_layout.setContentsMargins(0, 0, 0, 0)
        self.rows_layout.setSpacing(0)
        layout.addWidget(self.rows_container)
        layout.addWidget(self.create_footer())
        return card

    def create_card_top(self):
        top = QFrame()
        top.setObjectName("cardTop")
        top.setFixedHeight(76)
        layout = QHBoxLayout(top)
        layout.setContentsMargins(32, 0, 32, 0)
        title = QLabel("Daftar Mahasiswa")
        title.setObjectName("cardTitle")
        self.count_label = QLabel("0 mahasiswa")
        self.count_label.setObjectName("cardCount")
        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(self.count_label)
        return top

    def create_table_header(self):
        header = QFrame()
        header.setObjectName("tableHeader")
        header.setFixedHeight(52)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)
        for text, stretch in zip(
            ["Mahasiswa", "NIM", "Status", "Aksi"], COLUMN_STRETCH
        ):
            label = QLabel(text)
            label.setObjectName("headerCell")
            layout.addWidget(self.make_cell(label), stretch)
        return header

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

    def create_status_badge(self, is_submitted):
        suffix = "Done" if is_submitted else "Pending"
        badge = QFrame()
        badge.setObjectName(f"status{suffix}")
        layout = QHBoxLayout(badge)
        layout.setContentsMargins(10, 4, 12, 4)
        layout.setSpacing(6)
        dot = QLabel()
        dot.setObjectName(f"statusDot{suffix}")
        dot.setFixedSize(6, 6)
        text = QLabel("Terkumpul" if is_submitted else "Belum Kumpul")
        text.setObjectName(f"statusText{suffix}")
        layout.addWidget(dot, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(text, 0, Qt.AlignmentFlag.AlignVCenter)
        return badge

    def create_download_button(self, student):
        button = QPushButton(" Download Tugas")
        button.setObjectName("downloadButton")
        button.setIcon(tinted_icon("download.svg", "#2563eb", 18, ICON_OFFSET_Y))
        button.setIconSize(QSize(18, 18))
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.clicked.connect(lambda _=False, s=student: self.download(s))
        return button

    def create_row(self, student):
        is_submitted = bool(student["is_submitted"])
        row = QFrame()
        row.setObjectName("tableRow")
        row.setFixedHeight(ROW_HEIGHT)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)
        name_label = QLabel(str(student["name"]))
        name_label.setObjectName("cellText")
        nim_label = QLabel(str(student["nim"]))
        nim_label.setObjectName("cellText")
        action = self.create_download_button(student) if is_submitted else QLabel("")
        for widget, stretch in zip(
            (name_label, nim_label, self.create_status_badge(is_submitted), action),
            COLUMN_STRETCH,
        ):
            layout.addWidget(self.make_cell(widget), stretch)
        return row

    def create_empty_state(self):
        label = QLabel("Belum ada mahasiswa pada kampus ini")
        label.setObjectName("emptyText")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setFixedHeight(ROW_HEIGHT * 2)
        return label

    # Mengisi halaman dengan data tugas yang dipilih
    def open(self, assignment, course_name):
        self.assignment = assignment
        self.course_name = course_name
        is_active = AssignmentRepository.is_active(assignment["deadline"])
        self.course_value.setText(course_name)
        self.deadline_value.setText(format_deadline(assignment["deadline"]))
        self.status_value.setText("Aktif" if is_active else "Berakhir")
        self.current_page = 1
        self.refresh()

    # Mengambil daftar mahasiswa beserta status pengumpulannya
    def refresh(self):
        if self.assignment is None:
            return
        self.students = self.repository.find_students(
            self.assignment["id"], self.user["campus_id"]
        )
        submitted = sum(1 for s in self.students if s["is_submitted"])
        self.summary_value.setText(f"{submitted} / {len(self.students)}")
        self.count_label.setText(f"{len(self.students)} mahasiswa")
        self.current_page = min(self.current_page, self.total_pages())
        self.render_page()

    def total_pages(self):
        return max(1, math.ceil(len(self.students) / PAGE_SIZE))

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

    def render_page(self):
        self.clear_layout(self.rows_layout)
        start = (self.current_page - 1) * PAGE_SIZE
        page_students = self.students[start : start + PAGE_SIZE]
        for student in page_students:
            self.rows_layout.addWidget(self.create_row(student))
        if not self.students:
            self.rows_layout.addWidget(self.create_empty_state())
        self.rows_layout.addStretch()
        self.refresh_pagination(start, len(page_students))

    def refresh_pagination(self, start, shown_count):
        total = len(self.students)
        if total == 0:
            self.page_info_label.setText("Belum ada mahasiswa")
        else:
            self.page_info_label.setText(
                f"Menampilkan {start + 1}\u2013{start + shown_count} dari {total} mahasiswa"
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
            page_button.setObjectName(
                "pageButtonActive" if page == self.current_page else "pageButton"
            )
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

    # Menyalin file tugas mahasiswa ke lokasi yang dipilih dosen
    def download(self, student):
        source = self.repository.stored_file(student["file_path"])
        if not source.is_file():
            show_notice(
                self,
                WARNING_THEME,
                "File Tidak Ditemukan",
                "File tugas mahasiswa ini tidak ditemukan di penyimpanan.",
                "alert",
            )
            return
        target, _ = QFileDialog.getSaveFileName(
            self, "Simpan Tugas", student["file_name"], "Source Code (*.py *.ipynb)"
        )
        if not target:
            return
        try:
            shutil.copy2(source, target)
        except OSError:
            show_notice(
                self,
                WARNING_THEME,
                "Gagal Mengunduh",
                "File tugas tidak dapat disimpan ke lokasi tersebut.",
                "alert",
            )
            return
        show_notice(
            self,
            SUCCESS_THEME,
            "Tugas Berhasil Diunduh",
            f"Tugas {student['name']} telah disimpan.",
        )

    def build_stylesheet(self):
        return """
            QScrollArea#pageScroll {
                background: transparent;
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
            QPushButton#backButton {
                background-color: #2563eb;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#backButton:hover {
                background-color: #1d4ed8;
            }
            QFrame#card {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 16px;
            }
            QFrame#card QLabel {
                border: none;
                background: transparent;
            }
            QLabel#infoCaption {
                color: #6b7280;
                font-size: 16px;
            }
            QLabel#infoValue {
                color: #111827;
                font-size: 18px;
                font-weight: 700;
            }
            QLabel#summaryTitle {
                color: #111827;
                font-size: 17px;
                font-weight: 700;
            }
            QLabel#summaryHint {
                color: #6b7280;
                font-size: 16px;
            }
            QLabel#summaryValue {
                color: #111827;
                font-size: 28px;
                font-weight: 700;
            }
            QFrame#cardTop {
                border: none;
                border-bottom: 1px solid #d1d5db;
                border-radius: 0px;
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
            QFrame#tableHeader {
                background-color: #f8fafc;
                border: none;
                border-bottom: 1px solid #d1d5db;
                border-radius: 0px;
            }
            QLabel#headerCell {
                color: #111827;
                font-size: 15px;
                font-weight: 700;
            }
            QFrame#tableRow {
                border: none;
                border-bottom: 1px solid #e5e7eb;
                border-radius: 0px;
            }
            QLabel#cellText {
                color: #1f2937;
                font-size: 16px;
            }
            QLabel#emptyText {
                color: #9ca3af;
                font-size: 16px;
            }
            QFrame#statusDone {
                background-color: #f0fdf4;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
            }
            QFrame#statusPending {
                background-color: #fff7ed;
                border: 1px solid #fed7aa;
                border-radius: 8px;
            }
            QFrame#card QLabel#statusDotDone {
                background-color: #15803d;
                border: none;
                border-radius: 3px;
            }
            QFrame#card QLabel#statusDotPending {
                background-color: #c2410c;
                border: none;
                border-radius: 3px;
            }
            QLabel#statusTextDone {
                color: #15803d;
                font-size: 15px;
                font-weight: 700;
            }
            QLabel#statusTextPending {
                color: #c2410c;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#downloadButton {
                background-color: #f8fbff;
                border: 1px solid #93c5fd;
                border-radius: 8px;
                color: #2563eb;
                font-size: 15px;
                font-weight: 700;
                padding: 6px 14px;
            }
            QPushButton#downloadButton:hover {
                background-color: #eff6ff;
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
