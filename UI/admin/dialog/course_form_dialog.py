from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from UI.admin.dialog.base_dialog import AnimatedDialog, build_dialog_style
from UI.admin.dialog.themes import PRIMARY_THEME
from UI.admin.student_accounts_page import CheckBox
from database.repositories.course_repository import CourseRepository

ICONS_PATH = Path(__file__).resolve().parent.parent.parent.parent / "assets" / "icons"

FORM_STYLE = """
    QLabel#fieldLabel {
        color: #111827;
        font-size: 15px;
        font-weight: 700;
    }

    QLabel#fieldHint {
        color: #6b7280;
        font-size: 13px;
    }

    QLineEdit {
        background-color: white;
        border: 1px solid #d1d5db;
        border-radius: 8px;
        color: #111827;
        font-size: 16px;
        min-height: 24px;
        padding: 9px 14px;
    }

    QLineEdit:focus {
        border: 1px solid #2563eb;
    }

    QLineEdit[invalid="true"], QScrollArea#lecturerList[invalid="true"] {
        border: 1px solid #dc2626;
    }

    QScrollArea#lecturerList {
        background-color: white;
        border: 1px solid #d1d5db;
        border-radius: 8px;
    }

    QWidget#lecturerListBody {
        background-color: white;
    }

    QFrame#lecturerRow {
        background-color: transparent;
        border-radius: 8px;
    }

    QFrame#lecturerRow:hover {
        background-color: #eff4ff;
    }

    QScrollArea#lecturerList QScrollBar:vertical {
        background: transparent;
        width: 8px;
        margin: 6px 2px 6px 0px;
    }

    QScrollArea#lecturerList QScrollBar::handle:vertical {
        background: #d1d5db;
        border-radius: 3px;
        min-height: 24px;
    }

    QScrollArea#lecturerList QScrollBar::add-line:vertical,
    QScrollArea#lecturerList QScrollBar::sub-line:vertical {
        height: 0px;
    }

    QLabel#lecturerName {
        color: #1f2937;
        font-size: 16px;
    }

    QLabel#formError {
        color: #dc2626;
        font-size: 14px;
    }
"""


# Form tambah atau ubah mata kuliah beserta pilihan dosen pengampu
class CourseFormDialog(AnimatedDialog):
    def __init__(self, parent, campus_id, course=None, name=None, lecturer_ids=None):
        super().__init__(parent)

        self.campus_id = campus_id
        self.course = course
        self.repository = CourseRepository()

        self.course_name = ""
        self.lecturer_ids = []

        is_edit = course is not None

        layout = self.card_layout
        layout.setContentsMargins(32, 32, 32, 28)
        layout.setSpacing(0)

        title_label = QLabel("Edit Mata Kuliah" if is_edit else "Tambah Mata Kuliah")
        title_label.setObjectName("dialogTitle")

        description_label = QLabel("Masukkan data mata kuliah dan pilih dosen pengampu")
        description_label.setObjectName("dialogMessage")
        description_label.setWordWrap(True)

        name_label = QLabel("Nama Mata Kuliah")
        name_label.setObjectName("fieldLabel")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Masukkan nama mata kuliah")
        self.name_input.setMaxLength(100)

        lecturer_label = QLabel("Dosen Pengampu")
        lecturer_label.setObjectName("fieldLabel")

        lecturer_hint = QLabel("Centang satu atau lebih dosen pengampu")
        lecturer_hint.setObjectName("fieldHint")

        self.lecturer_checks = []

        self.lecturer_body = QWidget()
        self.lecturer_body.setObjectName("lecturerListBody")
        self.lecturer_rows = QVBoxLayout(self.lecturer_body)
        self.lecturer_rows.setContentsMargins(6, 6, 6, 6)
        self.lecturer_rows.setSpacing(2)

        self.lecturer_list = QScrollArea()
        self.lecturer_list.setObjectName("lecturerList")
        self.lecturer_list.setWidgetResizable(True)
        self.lecturer_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.lecturer_list.setFixedHeight(224)  # lima dosen terlihat, sisanya digulir
        self.lecturer_list.setWidget(self.lecturer_body)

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
        save_button.setDefault(True)
        save_button.clicked.connect(self.handle_save)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(save_button)

        layout.addWidget(title_label)
        layout.addSpacing(6)
        layout.addWidget(description_label)
        layout.addSpacing(22)
        layout.addWidget(name_label)
        layout.addSpacing(8)
        layout.addWidget(self.name_input)
        layout.addSpacing(18)
        layout.addWidget(lecturer_label)
        layout.addSpacing(4)
        layout.addWidget(lecturer_hint)
        layout.addSpacing(8)
        layout.addWidget(self.lecturer_list)
        layout.addSpacing(10)
        layout.addWidget(self.error_label)
        layout.addSpacing(16)
        layout.addLayout(button_layout)

        self.setStyleSheet(build_dialog_style(PRIMARY_THEME) + FORM_STYLE)

        if name is None and is_edit:
            name = course["name"]

        if lecturer_ids is None and is_edit:
            lecturer_ids = self.repository.find_lecturer_ids(course["id"])

        self.load_lecturers(lecturer_ids or [])

        if name:
            self.name_input.setText(name)

        self.name_input.textChanged.connect(self.clear_error)

    # Menampilkan daftar dosen di kampus admin sebagai pilihan centang
    def load_lecturers(self, selected_ids):
        selected = set(selected_ids)
        current_ids = self.repository.find_lecturer_ids(self.course["id"]) if self.course else []
        lecturers = self.repository.find_lecturers_by_campus(self.campus_id, current_ids)

        for lecturer in lecturers:
            row = QFrame()
            row.setObjectName("lecturerRow")
            row.setCursor(Qt.CursorShape.PointingHandCursor)
            row.setFixedHeight(40)

            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(8, 0, 8, 0)
            row_layout.setSpacing(10)

            checkbox = CheckBox(lecturer["id"] in selected)
            checkbox.clicked.connect(self.clear_error)

            name_label = QLabel(lecturer["name"])
            name_label.setObjectName("lecturerName")

            row_layout.addWidget(checkbox)
            row_layout.addWidget(name_label, 1)

            # Klik pada nama atau area baris juga mengubah centang.
            row.mousePressEvent = lambda _event, box=checkbox: self.toggle(box)

            self.lecturer_rows.addWidget(row)
            self.lecturer_checks.append((lecturer["id"], checkbox))

        self.lecturer_rows.addStretch()

    def toggle(self, checkbox):
        checkbox.setChecked(not checkbox.isChecked())
        self.clear_error()

    # Id dosen yang dicentang
    def checked_lecturer_ids(self):
        return [lecturer_id for lecturer_id, box in self.lecturer_checks if box.isChecked()]

    def set_invalid(self, widget, invalid):
        widget.setProperty("invalid", invalid)
        widget.style().unpolish(widget)
        widget.style().polish(widget)

    def clear_error(self, *_args):
        self.error_label.hide()
        self.set_invalid(self.name_input, False)
        self.set_invalid(self.lecturer_list, False)

    def show_error(self, message, widget):
        self.error_label.setText(message)
        self.error_label.show()
        self.set_invalid(widget, True)
        widget.setFocus()

    # Validasi: nama wajib diisi, minimal satu dosen, dan nama tidak boleh ganda
    def handle_save(self):
        name = " ".join(self.name_input.text().split())
        lecturer_ids = self.checked_lecturer_ids()

        if not name:
            self.show_error("Nama mata kuliah wajib diisi.", self.name_input)
            return

        if not lecturer_ids:
            self.show_error("Pilih minimal satu dosen pengampu.", self.lecturer_list)
            return

        course_id = self.course["id"] if self.course else None

        if self.repository.name_exists(self.campus_id, name, course_id):
            self.show_error(
                "Mata kuliah dengan nama tersebut sudah ada.", self.name_input
            )
            return

        self.course_name = name
        self.lecturer_ids = lecturer_ids
        self.accept()
