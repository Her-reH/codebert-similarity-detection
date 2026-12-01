from pathlib import Path

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListView,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from UI.lecturer.dialog.detection_dialog import (
    ask_recompare,
    ask_start_comparison,
    notify_comparison_failed,
)
from UI.lecturer.detection_worker import DetectionWorker
from UI.lecturer.dialog.progress_dialog import ProgressDialog
from database.repositories.assignment_repository import AssignmentRepository
from database.repositories.detection_repository import DetectionRepository
from services.detection_service import DetectionService

ICONS_PATH = Path(__file__).resolve().parent.parent.parent / "assets" / "icons"

ICON_OFFSET_Y = 1

MIN_SUBMISSIONS = 2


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


# Halaman dosen untuk memilih tugas dan menjalankan deteksi kemiripan
class DetectionPage(QWidget):
    result_requested = Signal(object, str)

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.assignment_repository = AssignmentRepository()
        self.detection_repository = DetectionRepository()
        self.courses = []
        self.assignments = []
        self.submission_count = 0
        self.has_result = False
        self.service = None
        self.worker = None
        self.progress_dialog = None
        self.setup_ui()
        self.load_courses()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        title = QLabel("Deteksi Kemiripan")
        title.setObjectName("pageTitle")
        description = QLabel(
            "Pilih mata kuliah dan tugas untuk menjalankan proses "
            "perbandingan tugas pemrograman mahasiswa"
        )
        description.setObjectName("pageDescription")
        description.setWordWrap(True)
        layout.addWidget(title)
        layout.addSpacing(6)
        layout.addWidget(description)
        layout.addSpacing(24)
        layout.addWidget(self.create_selector_card())
        layout.addSpacing(20)
        layout.addLayout(self.create_info_row())
        layout.addSpacing(20)
        layout.addWidget(self.create_action_card())
        layout.addStretch()
        self.setStyleSheet(self.build_stylesheet())

    def create_combo(self):
        combo = QComboBox()
        combo.setObjectName("filterCombo")
        combo.setView(QListView())
        combo.setCursor(Qt.CursorShape.PointingHandCursor)
        combo.setFixedHeight(48)
        return combo

    def create_selector_card(self):
        card = QFrame()
        card.setObjectName("card")
        row = QHBoxLayout(card)
        row.setContentsMargins(24, 20, 24, 24)
        row.setSpacing(24)
        self.course_combo = self.create_combo()
        self.course_combo.currentIndexChanged.connect(self.handle_course_changed)
        self.assignment_combo = self.create_combo()
        self.assignment_combo.currentIndexChanged.connect(
            self.handle_assignment_changed
        )
        for label_text, combo in (
            ("Mata Kuliah", self.course_combo),
            ("Tugas", self.assignment_combo),
        ):
            column = QVBoxLayout()
            column.setSpacing(8)
            label = QLabel(label_text)
            label.setObjectName("sectionLabel")
            column.addWidget(label)
            column.addWidget(combo)
            row.addLayout(column, 1)
        return card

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
        row.setSpacing(20)
        title_card, self.title_value = self.create_info_card("Judul Tugas")
        count_card, self.count_value = self.create_info_card("Pengumpulan")
        result_card, self.result_value = self.create_info_card("Hasil Deteksi")
        row.addWidget(title_card, 5)
        row.addWidget(count_card, 4)
        row.addWidget(result_card, 3)
        return row

    def create_action_card(self):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(6)
        self.action_title = QLabel("")
        self.action_title.setObjectName("cardTitle")
        self.action_hint = QLabel("")
        self.action_hint.setObjectName("cardHint")
        self.action_hint.setWordWrap(True)
        self.view_button = self.create_button(
            "Lihat Hasil Deteksi", "see.svg", "primaryButton"
        )
        self.view_button.clicked.connect(self.handle_view_result)
        self.recompare_button = self.create_button(
            "Bandingkan Ulang", "refresh.svg", "outlineButton"
        )
        self.recompare_button.clicked.connect(self.handle_recompare)
        self.start_button = self.create_button(
            "Mulai Perbandingan", "play.svg", "primaryButton"
        )
        self.start_button.clicked.connect(self.handle_start)
        buttons = QHBoxLayout()
        buttons.setSpacing(12)
        buttons.addWidget(self.view_button)
        buttons.addWidget(self.recompare_button)
        buttons.addWidget(self.start_button)
        buttons.addStretch()
        layout.addWidget(self.action_title)
        layout.addWidget(self.action_hint)
        layout.addSpacing(12)
        layout.addLayout(buttons)
        return card

    def create_button(self, text, icon_name, object_name):
        button = QPushButton("  " + text)
        button.setObjectName(object_name)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.setFixedHeight(46)
        button.setIconSize(QSize(20, 20))
        button.setProperty("icon_name", icon_name)
        color = "#ffffff" if object_name == "primaryButton" else "#2563eb"
        button.setIcon(tinted_icon(icon_name, color, 20))
        return button

    # Mengisi pilihan mata kuliah yang diampu dosen
    def load_courses(self):
        lecturer = self.assignment_repository.find_lecturer_by_user(self.user["id"])
        if lecturer is None:
            self.courses = []
        else:
            self.courses = self.assignment_repository.find_courses_by_lecturer(
                lecturer["id"], self.user["campus_id"]
            )
        self.course_combo.blockSignals(True)
        self.course_combo.clear()
        for course in self.courses:
            self.course_combo.addItem(course["name"], course["id"])
        if not self.courses:
            self.course_combo.addItem("Belum ada mata kuliah yang diampu")
        self.course_combo.setEnabled(bool(self.courses))
        self.course_combo.blockSignals(False)
        self.load_assignments()

    # Mengisi pilihan tugas dari mata kuliah yang dipilih
    def load_assignments(self):
        course_id = self.course_combo.currentData()
        self.assignments = (
            self.assignment_repository.find_by_course(course_id)
            if course_id is not None
            else []
        )
        self.assignment_combo.blockSignals(True)
        self.assignment_combo.clear()
        for assignment in self.assignments:
            self.assignment_combo.addItem(assignment["title"], assignment["id"])
        if not self.assignments:
            self.assignment_combo.addItem("Belum ada tugas")
        self.assignment_combo.setEnabled(bool(self.assignments))
        self.assignment_combo.blockSignals(False)
        self.refresh_info()

    def selected_assignment(self):
        assignment_id = self.assignment_combo.currentData()
        for assignment in self.assignments:
            if assignment["id"] == assignment_id:
                return assignment
        return None

    def refresh(self):
        course_id = self.course_combo.currentData()
        assignment_id = self.assignment_combo.currentData()
        self.load_courses()
        index = self.course_combo.findData(course_id)
        if course_id is not None and index >= 0:
            if index != self.course_combo.currentIndex():
                self.course_combo.setCurrentIndex(index)
        index = self.assignment_combo.findData(assignment_id)
        if assignment_id is not None and index >= 0:
            if index != self.assignment_combo.currentIndex():
                self.assignment_combo.setCurrentIndex(index)

    # Menampilkan jumlah source code dan status hasil deteksi tugas terpilih
    def refresh_info(self):
        assignment = self.selected_assignment()
        if assignment is None:
            self.submission_count = 0
            self.has_result = False
            self.title_value.setText("-")
            self.count_value.setText("-")
            self.set_result_status(None)
            self.show_actions(None)
            return
        self.submission_count = self.detection_repository.count_submissions(
            assignment["id"]
        )
        self.has_result = self.detection_repository.has_result(assignment["id"])
        self.title_value.setText(assignment["title"])
        self.count_value.setText(f"{self.submission_count} Source Code")
        self.set_result_status(self.has_result)
        self.show_actions(True)

    def set_result_status(self, available):
        if available is None:
            text, state = "-", "none"
        elif available:
            text, state = "Tersedia", "yes"
        else:
            text, state = "Belum Tersedia", "no"
        self.result_value.setText(text)
        self.result_value.setProperty("state", state)
        self.result_value.style().unpolish(self.result_value)
        self.result_value.style().polish(self.result_value)

    # Menentukan tombol yang tampil sesuai kondisi tugas
    def show_actions(self, has_assignment):
        for button in (
            self.view_button,
            self.recompare_button,
            self.start_button,
        ):
            button.hide()
        if not has_assignment:
            self.action_title.setText("Belum Ada Tugas")
            self.action_hint.setText(
                "Pilih mata kuliah yang memiliki tugas untuk memulai "
                "proses perbandingan"
            )
            return
        enough = self.submission_count >= MIN_SUBMISSIONS
        if self.has_result:
            self.action_title.setText("Hasil Deteksi Tersedia")
            self.action_hint.setText("Pilih tindakan yang ingin dilakukan")
            self.view_button.show()
            self.recompare_button.show()
            self.recompare_button.setEnabled(enough)
            return
        self.action_title.setText("Mulai Perbandingan")
        self.start_button.show()
        self.start_button.setEnabled(enough)
        if enough:
            self.action_hint.setText(
                "Jalankan proses deteksi untuk menghasilkan hasil."
            )
        else:
            self.action_hint.setText(
                f"Minimal {MIN_SUBMISSIONS} source code diperlukan "
                "untuk menjalankan perbandingan"
            )

    def handle_course_changed(self):
        self.load_assignments()

    def handle_assignment_changed(self):
        self.refresh_info()

    # Membuka halaman hasil deteksi
    def handle_view_result(self):
        assignment = self.selected_assignment()
        if assignment is not None:
            self.result_requested.emit(assignment, self.course_combo.currentText())

    # Mulai perbandingan pertama kali setelah konfirmasi
    def handle_start(self):
        if ask_start_comparison(self):
            self.run_comparison()

    # Membandingkan ulang setelah konfirmasi; embedding diambil dari cache sehingga lebih cepat
    def handle_recompare(self):
        if ask_recompare(self):
            self.run_comparison()

    # Menjalankan deteksi di thread terpisah sambil menampilkan pop-up progress
    def run_comparison(self):
        assignment = self.selected_assignment()
        if assignment is None or self.worker is not None:
            return
        if self.service is None:
            self.service = DetectionService()
        self.progress_dialog = ProgressDialog(self)
        self.progress_dialog.show()
        self.worker = DetectionWorker(self.service, assignment["id"], self)
        self.worker.progress.connect(self.handle_progress)
        self.worker.succeeded.connect(self.handle_comparison_succeeded)
        self.worker.failed.connect(self.handle_comparison_failed)
        self.worker.finished.connect(self.cleanup_worker)
        self.worker.start()

    # Meneruskan persentase progress ke pop-up
    def handle_progress(self, percent, text):
        if self.progress_dialog is not None:
            self.progress_dialog.set_progress(percent, text)

    # Deteksi selesai: tutup progress lalu langsung buka halaman hasil
    def handle_comparison_succeeded(self, _total):
        self.close_progress()
        self.refresh_info()
        self.handle_view_result()

    # Deteksi gagal: tampilkan pesan error
    def handle_comparison_failed(self, message):
        self.close_progress()
        notify_comparison_failed(self, message)

    def close_progress(self):
        if self.progress_dialog is not None:
            dialog = self.progress_dialog
            self.progress_dialog = None
            dialog.finished.connect(dialog.deleteLater)
            dialog.accept()

    # Membersihkan thread setelah selesai
    def cleanup_worker(self):
        if self.worker is not None:
            self.worker.deleteLater()
            self.worker = None

    def build_stylesheet(self):
        dropdown_path = (ICONS_PATH / "dropdown.svg").as_posix()
        return """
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
            QLabel#infoValue[state="yes"] {
                color: #15803d;
            }
            QLabel#infoValue[state="no"] {
                color: #b45309;
            }
            QLabel#cardTitle {
                color: #111827;
                font-size: 24px;
                font-weight: 700;
            }
            QLabel#cardHint {
                color: #6b7280;
                font-size: 17px;
            }
            QComboBox#filterCombo {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                color: #111827;
                font-size: 17px;
                padding: 0px 18px;
            }
            QComboBox#filterCombo:hover,
            QComboBox#filterCombo:focus {
                border: 1px solid #2563eb;
            }
            QComboBox#filterCombo:disabled {
                background-color: #f3f4f6;
                color: #9ca3af;
            }
            QComboBox#filterCombo::drop-down {
                border: none;
                width: 52px;
            }
            QComboBox#filterCombo::down-arrow {
                image: url(DROPDOWN_PATH);
                width: 18px;
                height: 18px;
            }
            QComboBox#filterCombo QAbstractItemView {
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
            QComboBox#filterCombo QAbstractItemView::item {
                border-radius: 10px;
                margin: 2px 0px;
                min-height: 40px;
                padding: 0px 14px;
            }
            QComboBox#filterCombo QAbstractItemView::item:hover,
            QComboBox#filterCombo QAbstractItemView::item:selected {
                background-color: #eff4ff;
                color: #2563eb;
                font-weight: 700;
            }
            QPushButton#primaryButton {
                background-color: #2563eb;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 16px;
                font-weight: 700;
                padding: 0px 22px;
            }
            QPushButton#primaryButton:hover {
                background-color: #1d4ed8;
            }
            QPushButton#outlineButton {
                background-color: white;
                border: 1px solid #2563eb;
                border-radius: 8px;
                color: #2563eb;
                font-size: 16px;
                font-weight: 700;
                padding: 0px 22px;
            }
            QPushButton#outlineButton:hover {
                background-color: #eff4ff;
            }
            QPushButton#primaryButton:disabled,
            QPushButton#outlineButton:disabled {
                background-color: #e5e7eb;
                border: 1px solid #e5e7eb;
                color: #9ca3af;
            }
        """.replace("DROPDOWN_PATH", dropdown_path)
