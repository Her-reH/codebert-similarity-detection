import csv
import math
import re

from PySide6.QtCore import QSize, Qt, Signal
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
from UI.lecturer.submission_detail_page import (
    ICON_OFFSET_Y,
    format_deadline,
    tinted_icon,
)
from database.repositories.detection_repository import DetectionRepository
from ml.labels import SIMILAR, VERY_SIMILAR, label_name

PAGE_SIZE = 4
ROW_HEIGHT = 66
COLUMN_STRETCH = (3, 3, 3, 3, 2)
CSV_HEADER = [
    "No",
    "NIM Mahasiswa 1",
    "Mahasiswa 1",
    "File Mahasiswa 1",
    "NIM Mahasiswa 2",
    "Mahasiswa 2",
    "File Mahasiswa 2",
    "Nilai Kemiripan (%)",
    "Kategori",
    "Catatan",
]


# Halaman hasil deteksi satu tugas
class DetectionResultPage(QWidget):
    back_requested = Signal()
    detail_requested = Signal(object)
    
    # Dibuat dinamis lewat setattr; dideklarasikan agar dikenali type checker
    course_value: QLabel
    count_value: QLabel
    deadline_value: QLabel
    total_value: QLabel
    very_similar_value: QLabel
    similar_value: QLabel

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.repository = DetectionRepository()
        self.assignment = None
        self.results = []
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
        title = QLabel("Hasil Deteksi Kemiripan")
        title.setObjectName("pageTitle")
        layout.addLayout(back_row)
        layout.addSpacing(14)
        layout.addWidget(title)
        layout.addSpacing(16)
        layout.addWidget(self.create_info_card())
        layout.addSpacing(20)
        layout.addLayout(self.create_stat_row())
        layout.addSpacing(20)
        layout.addWidget(self.create_table_card())
        layout.addStretch()
        scroll = QScrollArea()
        scroll.setObjectName("pageScroll")
        scroll.setWidgetResizable(True)
        self.page_scroll = scroll
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.viewport().setAutoFillBackground(False)
        scroll.setWidget(content)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
        self.setStyleSheet(self.build_stylesheet())

    def create_caption_value(self, caption):
        column = QVBoxLayout()
        column.setSpacing(6)
        caption_label = QLabel(caption)
        caption_label.setObjectName("infoCaption")
        value_label = QLabel("-")
        value_label.setObjectName("infoValue")
        column.addWidget(caption_label)
        column.addWidget(value_label)
        return column, value_label

    def create_info_card(self):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 18, 24, 20)
        layout.setSpacing(10)
        heading = QLabel("Klasifikasi Data")
        heading.setObjectName("cardTitle")
        layout.addWidget(heading)
        row = QHBoxLayout()
        row.setSpacing(56)
        for caption, attribute in (
            ("Mata Kuliah", "course_value"),
            ("Jumlah Source Code", "count_value"),
            ("Deadline", "deadline_value"),
        ):
            column, value_label = self.create_caption_value(caption)
            setattr(self, attribute, value_label)
            row.addLayout(column)
        row.addStretch()
        layout.addLayout(row)
        return card

    def create_stat_row(self):
        row = QHBoxLayout()
        row.setSpacing(24)
        for caption, attribute in (
            ("Total Pasangan", "total_value"),
            ("Sangat Mirip", "very_similar_value"),
            ("Mirip", "similar_value"),
        ):
            card = QFrame()
            card.setObjectName("card")
            layout = QVBoxLayout(card)
            layout.setContentsMargins(24, 18, 24, 18)
            layout.setSpacing(6)
            caption_label = QLabel(caption)
            caption_label.setObjectName("infoCaption")
            value_label = QLabel("0")
            value_label.setObjectName("infoValue")
            layout.addWidget(caption_label)
            layout.addWidget(value_label)
            setattr(self, attribute, value_label)
            row.addWidget(card, 1)
        return row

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
        title = QLabel("Daftar Hasil Deteksi")
        title.setObjectName("cardTitle")
        self.download_button = QPushButton("  Download Hasil")
        self.download_button.setObjectName("primaryButton")
        self.download_button.setIcon(
            tinted_icon("download.svg", "#ffffff", 20, ICON_OFFSET_Y)
        )
        self.download_button.setIconSize(QSize(20, 20))
        self.download_button.setFixedHeight(44)
        self.download_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.download_button.clicked.connect(self.download)
        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(self.download_button)
        return top

    def create_table_header(self):
        header = QFrame()
        header.setObjectName("tableHeader")
        header.setFixedHeight(52)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)
        for text, stretch in zip(
            ["Mahasiswa 1", "Mahasiswa 2", "Nilai Kemiripan", "Kategori", "Aksi"],
            COLUMN_STRETCH,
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

    def create_category_badge(self, label):
        suffix = "Very" if label == VERY_SIMILAR else "Similar"
        badge = QFrame()
        badge.setObjectName(f"badge{suffix}")
        layout = QHBoxLayout(badge)
        layout.setContentsMargins(12, 4, 12, 4)
        text = QLabel(label_name(label))
        text.setObjectName(f"badgeText{suffix}")
        layout.addWidget(text, 0, Qt.AlignmentFlag.AlignVCenter)
        return badge

    def create_row(self, result):
        row = QFrame()
        row.setObjectName("tableRow")
        row.setFixedHeight(ROW_HEIGHT)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)
        first = QLabel(str(result["name_a"]))
        first.setObjectName("cellText")
        second = QLabel(str(result["name_b"]))
        second.setObjectName("cellText")
        score = QLabel(f"{result['similarity_score']:.2f}%")
        score.setObjectName("cellScore")
        category_badge = self.create_category_badge(result["svm_label"])
        detail = QPushButton("Detail")
        detail.setObjectName("detailButton")
        detail.setFixedSize(84, 34)
        detail.setCursor(Qt.CursorShape.PointingHandCursor)
        detail.clicked.connect(
            lambda _=False, item=result: self.detail_requested.emit(item)
        )
        for widget, stretch in zip(
            (first, second, score, category_badge, detail),
            COLUMN_STRETCH,
        ):
            layout.addWidget(self.make_cell(widget), stretch)
        return row

    def create_empty_state(self):
        label = QLabel("Tidak ada pasangan yang terdeteksi mirip")
        label.setObjectName("emptyText")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setFixedHeight(ROW_HEIGHT * 2)
        return label

    # Membuka halaman hasil untuk tugas yang dipilih
    def open(self, assignment, course_name):
        self.assignment = assignment
        self.course_value.setText(course_name)
        self.deadline_value.setText(format_deadline(assignment["deadline"]))
        self.current_page = 1
        self.page_scroll.verticalScrollBar().setValue(0)
        self.refresh()

    # Memuat ulang ringkasan dan tabel dari database
    def refresh(self):
        if self.assignment is None:
            return
        assignment_id = self.assignment["id"]
        counts = self.repository.count_by_label(assignment_id)
        self.count_value.setText(
            f"{self.repository.count_submissions(assignment_id)} Source Code"
        )
        self.total_value.setText(str(self.repository.count_results(assignment_id)))
        self.very_similar_value.setText(str(counts[VERY_SIMILAR]))
        self.similar_value.setText(str(counts[SIMILAR]))
        # Tabel hanya menampilkan pasangan mirip dan sangat mirip, urut dari nilai tertinggi
        self.results = self.repository.find_main_results(assignment_id)
        # Tombol unduh aktif selama ada hasil, termasuk bila semua pasangan tidak mirip
        self.download_button.setEnabled(self.repository.count_results(assignment_id) > 0)
        self.current_page = min(self.current_page, self.total_pages())
        self.render_page()

    def total_pages(self):
        return max(1, math.ceil(len(self.results) / PAGE_SIZE))

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item is None:
                continue
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

    def render_page(self):
        self.clear_layout(self.rows_layout)
        start = (self.current_page - 1) * PAGE_SIZE
        page_results = self.results[start : start + PAGE_SIZE]
        for result in page_results:
            self.rows_layout.addWidget(self.create_row(result))
        if not self.results:
            self.rows_layout.addWidget(self.create_empty_state())
        self.rows_layout.addStretch()
        self.refresh_pagination(start, len(page_results))

    def create_page_button(self, text, enabled, target, active=False):
        button = QPushButton(text)
        button.setObjectName("pageButtonActive" if active else "pageButton")
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.setEnabled(enabled)
        button.clicked.connect(lambda _=False, page=target: self.go_to_page(page))
        return button

    def refresh_pagination(self, start, shown_count):
        total = len(self.results)
        if total == 0:
            self.page_info_label.setText("Belum ada hasil")
        else:
            self.page_info_label.setText(
                f"Menampilkan {start + 1}\u2013{start + shown_count} dari {total} hasil"
            )
        self.clear_layout(self.pagination_layout)
        self.pagination_layout.addWidget(
            self.create_page_button("<", self.current_page > 1, self.current_page - 1)
        )
        for page in range(1, self.total_pages() + 1):
            self.pagination_layout.addWidget(
                self.create_page_button(
                    str(page), True, page, active=page == self.current_page
                )
            )
        self.pagination_layout.addWidget(
            self.create_page_button(
                ">", self.current_page < self.total_pages(), self.current_page + 1
            )
        )

    def go_to_page(self, page):
        if page < 1 or page > self.total_pages():
            return
        self.current_page = page
        self.render_page()

    def default_file_name(self):
        title = self.assignment["title"] if self.assignment else ""
        slug = re.sub(r"[^A-Za-z0-9]+", "_", str(title)).strip("_")
        return f"hasil_deteksi_{slug or 'tugas'}.csv"

    # Menyimpan semua pasangan ke file CSV
    def download(self):
        if self.assignment is None:
            return
        # CSV memuat semua pasangan (tidak mirip, mirip, sangat mirip), bukan hanya yang tampil di tabel
        all_results = self.repository.find_results(self.assignment["id"])
        if not all_results:
            return
        target, _ = QFileDialog.getSaveFileName(
            self, "Simpan Hasil Deteksi", self.default_file_name(), "CSV (*.csv)"
        )
        if not target:
            return
        try:
            with open(target, "w", newline="", encoding="utf-8-sig") as handle:
                writer = csv.writer(handle)
                writer.writerow(CSV_HEADER)
                for number, result in enumerate(all_results, start=1):
                    writer.writerow(
                        [
                            number,
                            result["nim_a"],
                            result["name_a"],
                            result["file_a"],
                            result["nim_b"],
                            result["name_b"],
                            result["file_b"],
                            f"{result['similarity_score']:.2f}",
                            label_name(result["svm_label"]),
                            result["decision_note"] or "",
                        ]
                    )
        except OSError:
            show_notice(
                self,
                WARNING_THEME,
                "Gagal Mengunduh",
                "Hasil deteksi tidak dapat disimpan ke lokasi tersebut.",
                "alert",
            )
            return
        show_notice(
            self,
            SUCCESS_THEME,
            "Hasil Berhasil Diunduh",
            "Hasil deteksi telah disimpan dalam bentuk file CSV.",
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
            QPushButton#primaryButton:disabled {
                background-color: #93c5fd;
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
            QLabel#cellScore {
                color: #111827;
                font-size: 16px;
                font-weight: 700;
            }
            QLabel#emptyText {
                color: #9ca3af;
                font-size: 16px;
            }
            QFrame#badgeVery {
                background-color: #fee2e2;
                border: 1px solid #fecaca;
                border-radius: 8px;
            }
            QFrame#badgeSimilar {
                background-color: #fff7ed;
                border: 1px solid #fed7aa;
                border-radius: 8px;
            }
            QLabel#badgeTextVery {
                color: #dc2626;
                font-size: 15px;
                font-weight: 700;
            }
            QLabel#badgeTextSimilar {
                color: #c2410c;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#detailButton {
                background-color: #eff6ff;
                border: 1px solid #bfdbfe;
                border-radius: 8px;
                color: #2563eb;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#detailButton:hover {
                background-color: #dbeafe;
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