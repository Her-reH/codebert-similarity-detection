from pathlib import Path

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from UI.student.dialog.submission_dialog import (
    ask_submit,
    notify_deadline_ended,
    notify_invalid_file,
    notify_submitted,
)
from database.deadline import format_deadline as format_deadline_text
from database.repositories.submission_repository import (
    ALLOWED_EXTENSIONS,
    DeadlineEndedError,
    SubmissionRepository,
)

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


# Halaman unggah file tugas mahasiswa
class SubmissionPage(QWidget):
    back_requested = Signal()
    submitted = Signal()

    def __init__(self, user, student):
        super().__init__()
        self.user = user
        self.student = student
        self.repository = SubmissionRepository()
        self.task = None
        self.selected_path = None
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(36, 16, 36, 32)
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
        title = QLabel("Kumpulkan Tugas")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Silakan upload tugas mata kuliah.")
        subtitle.setObjectName("pageSubtitle")
        layout.addLayout(back_row)
        layout.addSpacing(16)
        layout.addWidget(title)
        layout.addSpacing(8)
        layout.addWidget(subtitle)
        layout.addSpacing(24)
        layout.addWidget(self.create_info_card())
        layout.addSpacing(20)
        layout.addWidget(self.create_upload_card())
        layout.addStretch()
        self.setStyleSheet(self.build_stylesheet())

    def create_info_card(self):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(0)
        self.course_chip = QLabel()
        self.course_chip.setObjectName("courseChip")
        self.course_chip.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        chip_row = QHBoxLayout()
        chip_row.addWidget(self.course_chip)
        chip_row.addStretch()
        self.task_title = QLabel()
        self.task_title.setObjectName("taskTitle")
        self.task_title.setWordWrap(True)
        self.task_description = QLabel()
        self.task_description.setObjectName("taskDescription")
        self.task_description.setWordWrap(True)
        divider = QFrame()
        divider.setObjectName("divider")
        divider.setFixedHeight(1)
        calendar_icon = QLabel()
        calendar_icon.setPixmap(tinted_pixmap("calendar.svg", "#6b7280", 34))
        calendar_icon.setFixedSize(34, 34)
        caption = QLabel("Deadline")
        caption.setObjectName("deadlineCaption")
        self.deadline_label = QLabel()
        self.deadline_label.setObjectName("deadlineDate")
        deadline_column = QVBoxLayout()
        deadline_column.setSpacing(2)
        deadline_column.addWidget(caption)
        deadline_column.addWidget(self.deadline_label)
        footer = QHBoxLayout()
        footer.setSpacing(12)
        footer.addWidget(calendar_icon)
        footer.addLayout(deadline_column)
        footer.addStretch()
        layout.addLayout(chip_row)
        layout.addSpacing(12)
        layout.addWidget(self.task_title)
        layout.addSpacing(8)
        layout.addWidget(self.task_description)
        layout.addSpacing(30)
        layout.addWidget(divider)
        layout.addSpacing(18)
        layout.addLayout(footer)
        return card

    def create_upload_card(self):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(0)
        heading = QLabel("Upload Tugas")
        heading.setObjectName("cardTitle")
        hint = QLabel("Pilih file tugas yang ingin dikumpulkan")
        hint.setObjectName("cardHint")
        self.existing_label = QLabel()
        self.existing_label.setObjectName("existingNote")
        self.existing_label.setWordWrap(True)
        layout.addWidget(heading)
        layout.addSpacing(4)
        layout.addWidget(hint)
        layout.addWidget(self.existing_label)
        layout.addSpacing(16)
        layout.addWidget(self.create_drop_zone())
        layout.addSpacing(16)
        layout.addWidget(self.create_file_row())
        layout.addSpacing(16)
        self.submit_button = QPushButton("  Kumpulkan")
        self.submit_button.setObjectName("submitButton")
        self.submit_button.setIcon(
            tinted_icon("upload.svg", "#ffffff", 28, ICON_OFFSET_Y)
        )
        self.submit_button.setIconSize(QSize(28, 28))
        self.submit_button.setFixedHeight(40)
        self.submit_button.setMinimumWidth(307)
        self.submit_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.submit_button.clicked.connect(self.handle_submit)
        submit_row = QHBoxLayout()
        submit_row.addStretch()
        submit_row.addWidget(self.submit_button)
        layout.addLayout(submit_row)
        return card

    def create_drop_zone(self):
        zone = QFrame()
        zone.setObjectName("dropZone")
        layout = QVBoxLayout(zone)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(12)
        layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        icon = QLabel()
        icon.setPixmap(tinted_pixmap("upload.svg", "#2563eb", 60))
        icon.setFixedSize(60, 60)
        formats = QLabel("Format yang didukung: .py atau .ipynb.")
        formats.setObjectName("formatText")
        formats.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        choose_button = QPushButton("Pilih File")
        choose_button.setObjectName("chooseButton")
        choose_button.setFixedSize(106, 38)
        choose_button.setCursor(Qt.CursorShape.PointingHandCursor)
        choose_button.clicked.connect(self.choose_file)
        layout.addWidget(icon, 0, Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(formats)
        layout.addWidget(choose_button, 0, Qt.AlignmentFlag.AlignHCenter)
        return zone

    def create_file_row(self):
        self.file_row = QFrame()
        self.file_row.setObjectName("fileRow")
        layout = QHBoxLayout(self.file_row)
        layout.setContentsMargins(14, 8, 16, 8)
        layout.setSpacing(32)
        icon = QLabel()
        icon.setPixmap(tinted_pixmap("file.svg", "#2563eb", 24))
        icon.setFixedSize(24, 24)
        self.file_name_label = QLabel()
        self.file_name_label.setObjectName("fileName")
        layout.addWidget(icon)
        layout.addWidget(self.file_name_label, 1)
        self.file_row.hide()
        return self.file_row

    # Mengisi halaman dengan data tugas yang dipilih
    def open(self, task):
        self.task = task
        self.selected_path = None
        self.course_chip.setText(task["course_name"])
        self.task_title.setText(task["title"])
        self.task_description.setText(" ".join((task["description"] or "").split()))
        self.deadline_label.setText(format_deadline(task["deadline"]))
        self.file_row.hide()
        self.submit_button.setEnabled(False)
        current = self.repository.find_submission(task["id"], self.student["id"])
        if current:
            self.existing_label.setText(
                f"File saat ini: {current['file_name']}. Pilih file baru untuk menggantinya."
            )
            self.existing_label.show()
        else:
            self.existing_label.hide()

    # Membuka dialog pilih file, hanya .py dan .ipynb
    def choose_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Pilih File Tugas", "", "Source Code (*.py *.ipynb)"
        )
        if path:
            self.set_selected(path)

    # Memvalidasi format file yang dipilih
    def set_selected(self, path):
        if Path(path).suffix.lower() not in ALLOWED_EXTENSIONS:
            notify_invalid_file(
                self, "Format file yang didukung hanya .py atau .ipynb."
            )
            return
        self.selected_path = path
        self.file_name_label.setText(Path(path).name)
        self.file_row.show()
        self.submit_button.setEnabled(True)

    # Mengumpulkan tugas setelah konfirmasi
    def handle_submit(self):
        if not self.task or not self.selected_path:
            return
        is_resubmit = self.existing_label.isVisibleTo(self)
        if not ask_submit(self, is_resubmit):
            return
        try:
            self.repository.save(
                self.task["id"],
                self.student["id"],
                self.user["campus_id"],
                self.selected_path,
            )
        except DeadlineEndedError:
            notify_deadline_ended(self)
            return
        except ValueError as error:
            notify_invalid_file(self, str(error))
            return
        notify_submitted(self, self.task["title"])
        self.submitted.emit()

    def build_stylesheet(self):
        return """
            QLabel#pageTitle {
                color: #111827;
                font-size: 32px;
                font-weight: 700;
            }
            QLabel#pageSubtitle {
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
            QFrame#card QLabel#courseChip {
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
                font-size: 17px;
            }
            QFrame#divider {
                background-color: #d1d5db;
                border: none;
            }
            QLabel#deadlineCaption {
                color: #6b7280;
                font-size: 18px;
            }
            QLabel#deadlineDate {
                color: #111827;
                font-size: 21px;
                font-weight: 700;
            }
            QLabel#cardTitle {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
            }
            QLabel#cardHint {
                color: #6b7280;
                font-size: 18px;
            }
            QLabel#existingNote {
                color: #2563eb;
                font-size: 15px;
                font-weight: 600;
                padding-top: 6px;
            }
            QFrame#dropZone {
                background-color: #f8fafc;
                border: 1px dashed #9ca3af;
                border-radius: 10px;
            }
            QFrame#dropZone QLabel {
                border: none;
                background: transparent;
            }
            QLabel#formatText {
                color: #6b7280;
                font-size: 18px;
            }
            QPushButton#chooseButton {
                background-color: white;
                border: 1px solid #2563eb;
                border-radius: 8px;
                color: #2563eb;
                font-size: 16px;
                font-weight: 700;
            }
            QPushButton#chooseButton:hover {
                background-color: #eff4ff;
            }
            QFrame#fileRow {
                background-color: #f9fafb;
                border: 1px solid #9ca3af;
                border-radius: 8px;
            }
            QFrame#fileRow QLabel {
                border: none;
                background: transparent;
            }
            QLabel#fileName {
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
            QPushButton#submitButton:disabled {
                background-color: #e5e7eb;
                color: #9ca3af;
            }
        """
