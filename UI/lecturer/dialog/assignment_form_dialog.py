from datetime import timedelta

from PySide6.QtCore import QDate, Qt, QTime
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
)

from UI.admin.dialog.base_dialog import AnimatedDialog, build_dialog_style
from UI.admin.dialog.themes import PRIMARY_THEME
from UI.lecturer.dialog.deadline_picker_dialog import DateField, TimeField, build_picker_style
from database import deadline as deadline_rules
from database.repositories.assignment_repository import AssignmentRepository

MAX_TITLE_LENGTH = 100
MAX_DESCRIPTION_LENGTH = 1000

FORM_STYLE = """
    QLabel#fieldLabel {
        color: #111827;
        font-size: 15px;
        font-weight: 700;
    }

    QLineEdit, QPlainTextEdit {
        background-color: white;
        border: 1px solid #d1d5db;
        border-radius: 8px;
        color: #111827;
        font-size: 16px;
        padding: 9px 14px;
    }

    QLineEdit {
        min-height: 24px;
    }

    QLineEdit:focus, QPlainTextEdit:focus {
        border: 1px solid #2563eb;
    }

    QLineEdit[invalid="true"],
    QPlainTextEdit[invalid="true"] {
        border: 1px solid #dc2626;
    }

    QLabel#formError {
        color: #dc2626;
        font-size: 14px;
    }
"""


# Form tambah atau ubah tugas (judul, deskripsi, tanggal, dan jam deadline)
class AssignmentFormDialog(AnimatedDialog):
    def __init__(self, parent, course, assignment=None, values=None):
        super().__init__(parent)

        self.course = course
        self.assignment = assignment
        self.repository = AssignmentRepository()

        self.assignment_title = ""
        self.assignment_description = ""
        self.assignment_deadline = ""

        is_edit = assignment is not None

        if values is not None:
            title, description, deadline = values
        elif is_edit:
            title = assignment["title"]
            description = assignment["description"]
            deadline = assignment["deadline"]
        else:
            title = ""
            description = ""
            deadline = deadline_rules.join(
                (self.repository.today() + timedelta(days=7)).isoformat(),
                deadline_rules.DEFAULT_TIME,
            )

        layout = self.card_layout
        layout.setContentsMargins(32, 32, 32, 28)
        layout.setSpacing(0)

        title_label = QLabel("Edit Tugas" if is_edit else "Tambah Tugas")
        title_label.setObjectName("dialogTitle")

        title_field_label = QLabel("Judul Tugas")
        title_field_label.setObjectName("fieldLabel")

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Masukkan judul tugas")
        self.title_input.setMaxLength(MAX_TITLE_LENGTH)

        description_field_label = QLabel("Deskripsi")
        description_field_label.setObjectName("fieldLabel")

        self.description_input = QPlainTextEdit()
        self.description_input.setPlaceholderText("Masukkan deskripsi tugas")
        self.description_input.setFixedHeight(110)
        self.description_input.setTabChangesFocus(True)

        deadline_field_label = QLabel("Deadline")
        deadline_field_label.setObjectName("fieldLabel")

        deadline_date_text, deadline_time_text = deadline_rules.split(deadline)
        self.original_deadline = deadline_rules.normalize(deadline) if is_edit else ""
        self.deadline_input = self.create_deadline_input(deadline_date_text)
        self.time_input = self.create_time_input(deadline_time_text)

        deadline_row = QHBoxLayout()
        deadline_row.setSpacing(12)
        deadline_row.addWidget(self.deadline_input, 1)
        deadline_row.addWidget(self.time_input)

        self.error_label = QLabel("")
        self.error_label.setObjectName("formError")
        self.error_label.setWordWrap(True)
        self.error_label.hide()

        cancel_button = QPushButton("Batal")
        cancel_button.setObjectName("dialogCancel")
        cancel_button.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_button.setAutoDefault(False)
        cancel_button.clicked.connect(self.reject)

        save_button = QPushButton("Simpan" if is_edit else "Tambah")
        save_button.setObjectName("dialogConfirm")
        save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        save_button.setAutoDefault(False)
        save_button.clicked.connect(self.handle_save)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(save_button)

        layout.addWidget(title_label)
        layout.addSpacing(6)
        layout.addWidget(title_field_label)
        layout.addSpacing(8)
        layout.addWidget(self.title_input)
        layout.addSpacing(18)
        layout.addWidget(description_field_label)
        layout.addSpacing(8)
        layout.addWidget(self.description_input)
        layout.addSpacing(18)
        layout.addWidget(deadline_field_label)
        layout.addSpacing(8)
        layout.addLayout(deadline_row)
        layout.addSpacing(10)
        layout.addWidget(self.error_label)
        layout.addSpacing(16)
        layout.addLayout(button_layout)

        self.setStyleSheet(
            build_dialog_style(PRIMARY_THEME) + FORM_STYLE + build_picker_style()
        )

        self.title_input.setText(title)
        self.description_input.setPlainText(description)

        self.title_input.textChanged.connect(self.clear_error)
        self.description_input.textChanged.connect(self.clear_error)
        self.deadline_input.dateChanged.connect(self.clear_error)
        self.time_input.timeChanged.connect(self.clear_error)

    def create_deadline_input(self, deadline_date_text):
        today = self.repository.today()
        today_date = QDate(today.year, today.month, today.day)
        deadline_date = QDate.fromString(deadline_date_text, Qt.DateFormat.ISODate)

        date_input = DateField(today_date, deadline_date)
        date_input.setMinimumDate(min(today_date, deadline_date))

        return date_input

    def create_time_input(self, time_text):
        hour, minute = (int(part) for part in time_text.split(":"))

        time_input = TimeField(QTime(hour, minute))
        time_input.setFixedWidth(170)

        return time_input

    def set_invalid(self, widget, invalid):
        widget.setProperty("invalid", invalid)
        widget.style().unpolish(widget)
        widget.style().polish(widget)

    def clear_error(self):
        self.error_label.hide()
        self.set_invalid(self.title_input, False)
        self.set_invalid(self.description_input, False)
        self.set_invalid(self.deadline_input, False)
        self.set_invalid(self.time_input, False)

    def show_error(self, message, widget):
        self.error_label.setText(message)
        self.error_label.show()
        self.set_invalid(widget, True)
        widget.setFocus()

    # Validasi isian sebelum disimpan
    def handle_save(self):
        title = " ".join(self.title_input.text().split())
        description = self.description_input.toPlainText().strip()
        deadline = deadline_rules.join(
            self.deadline_input.date().toString(Qt.DateFormat.ISODate),
            self.time_input.time().toString("HH:mm"),
        )

        if not title:
            self.show_error("Judul tugas wajib diisi.", self.title_input)
            return

        if not description:
            self.show_error("Deskripsi tugas wajib diisi.", self.description_input)
            return

        if len(description) > MAX_DESCRIPTION_LENGTH:
            self.show_error(
                f"Deskripsi maksimal {MAX_DESCRIPTION_LENGTH} karakter.",
                self.description_input,
            )
            return

        deadline_changed = deadline != self.original_deadline
        if deadline_changed and deadline < deadline_rules.now_text():
            self.show_error(
                "Waktu deadline sudah lewat. Pilih tanggal atau jam yang akan datang.",
                self.time_input,
            )
            return

        assignment_id = self.assignment["id"] if self.assignment else None

        if self.repository.title_exists(self.course["id"], title, assignment_id):
            self.show_error(
                "Tugas dengan judul tersebut sudah ada pada mata kuliah ini.",
                self.title_input,
            )
            return

        self.assignment_title = title
        self.assignment_description = description
        self.assignment_deadline = deadline
        self.accept()
