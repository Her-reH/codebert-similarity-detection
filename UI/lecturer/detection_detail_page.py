from html import escape

from PySide6.QtCore import QThread, QSize, Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from UI.admin.dialog.themes import WARNING_THEME
from UI.lecturer.dialog.assignment_dialog import show_notice
from UI.lecturer.submission_detail_page import ICON_OFFSET_Y, tinted_icon
from database.repositories.submission_repository import SubmissionRepository
from ml.labels import VERY_SIMILAR, label_name
from ml.linecover import common_evidence_signatures, matched_line_groups
from ml.preprocessing import read_source

HIGHLIGHT = "#fef3c7"
COMMON_HIGHLIGHT = "#eef0f3"
CODE_HEIGHT = 520


# Thread untuk menyiapkan data detail agar tampilan tidak membeku
class DetailWorker(QThread):
    loaded = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, request_id, result, storage_dir, parent=None):
        super().__init__(parent)
        self.request_id = request_id
        self.result = result
        self.storage_dir = storage_dir

    # Membaca kedua file, menghitung kode umum kelas, lalu mencari baris yang cocok
    def run(self):
        try:
            repository = SubmissionRepository(self.storage_dir)
            code_a = read_source(repository.stored_file(self.result["path_a"]))
            code_b = read_source(repository.stored_file(self.result["path_b"]))
            paths = repository.files_for_assignment(self.result["assignment_id"])
            sources = [read_source(path) for path in paths if path.is_file()]
            common = common_evidence_signatures(sources)
            detail = build_detail(code_a, code_b, common)
        except Exception as error:
            self.failed.emit(self.request_id, str(error))
            return
        self.loaded.emit(self.request_id, detail)


def build_detail(code_a, code_b, common=None):
    # Baris yang disorot = baris yang punya padanan di berkas pasangan (bukan template umum).
    groups = matched_line_groups(code_a, code_b, common or set())
    marked_a, marked_b = set(), set()
    for pair in groups["line_pairs"]:  # seluruh rentang statement, termasuk baris penutup ) } ]
        marked_a.update(range(pair["file_a_span"][0], pair["file_a_span"][1] + 1))
        marked_b.update(range(pair["file_b_span"][0], pair["file_b_span"][1] + 1))
    return {
        "kode_a": code_a, "kode_b": code_b, "baris_a": marked_a, "baris_b": marked_b,
        # Pola umum yang dipakai banyak mahasiswa: tidak dihitung dalam nilai kemiripan.
        "umum_a": set(groups["common_a"]) - marked_a, "umum_b": set(groups["common_b"]) - marked_b,
    }


# Halaman detail kemiripan dua source code yang dibandingkan berdampingan
class DetectionDetailPage(QWidget):
    back_requested = Signal()

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.repository = SubmissionRepository()
        self._request_id = 0
        self._active_worker = None
        self._pending_result = None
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
        title = QLabel("Detail Kemiripan")
        title.setObjectName("pageTitle")
        layout.addLayout(back_row)
        layout.addSpacing(14)
        layout.addWidget(title)
        layout.addSpacing(16)
        self.body = QVBoxLayout()
        self.body.setSpacing(20)
        layout.addLayout(self.body)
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

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item is None:
                continue
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

    # Membuka detail satu pasangan; datanya disiapkan di thread terpisah
    def open(self, result):
        self._request_id += 1
        request_id = self._request_id
        self._pending_result = dict(result)
        self.clear_layout(self.body)
        loading = QLabel("Memuat detail dan menandai baris yang cocok…")
        loading.setObjectName("noteText")
        loading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body.addWidget(loading)

        worker = DetailWorker(
            request_id,
            self._pending_result,
            self.repository.storage_dir,
            self,
        )
        worker.loaded.connect(self._detail_loaded)
        worker.failed.connect(self._detail_failed)
        worker.finished.connect(worker.deleteLater)
        self._active_worker = worker
        worker.start()
        return True

    # Data detail siap: tampilkan ringkasan dan kode berdampingan
    def _detail_loaded(self, request_id, detail):
        if request_id != self._request_id or self._pending_result is None:
            return
        result = self._pending_result
        self._active_worker = None
        self.clear_layout(self.body)
        self.body.addWidget(self.create_summary_card(result, detail))
        self.body.addWidget(self.create_code_card(result, detail))

    # Menampilkan pesan bila detail gagal dimuat
    def _detail_failed(self, request_id, message):
        if request_id != self._request_id:
            return
        self._active_worker = None
        self.clear_layout(self.body)
        show_notice(
            self,
            WARNING_THEME,
            "Gagal Memuat Detail",
            f"Detail pasangan tidak dapat dibuat: {message}",
            "alert",
        )

    def create_card(self, title):
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 18, 24, 20)
        layout.setSpacing(12)
        heading = QLabel(title)
        heading.setObjectName("cardTitle")
        layout.addWidget(heading)
        return card, layout

    def caption_value(self, caption, value):
        column = QVBoxLayout()
        column.setSpacing(6)
        caption_label = QLabel(caption)
        caption_label.setObjectName("infoCaption")
        value_label = QLabel(value)
        value_label.setObjectName("infoValue")
        value_label.setWordWrap(True)
        column.addWidget(caption_label)
        column.addWidget(value_label)
        column.addStretch()
        return column

    def create_badge(self, label):
        suffix = "Very" if label == VERY_SIMILAR else "Similar"
        badge = QFrame()
        badge.setObjectName(f"badge{suffix}")
        layout = QHBoxLayout(badge)
        layout.setContentsMargins(12, 4, 12, 4)
        text = QLabel(label_name(label))
        text.setObjectName(f"badgeText{suffix}")
        layout.addWidget(text, 0, Qt.AlignmentFlag.AlignVCenter)
        return badge

    def create_summary_card(self, result, detail=None):
        card, layout = self.create_card("Ringkasan Pasangan")
        row = QHBoxLayout()
        row.setSpacing(24)
        row.addLayout(
            self.caption_value(
                "Mahasiswa 1", f"{result['name_a']}\n{result['nim_a']} \u2022 {result['file_a']}"
            ),
            1,
        )
        row.addLayout(
            self.caption_value(
                "Mahasiswa 2", f"{result['name_b']}\n{result['nim_b']} \u2022 {result['file_b']}"
            ),
            1,
        )
        row.addLayout(
            self.caption_value("Nilai Kemiripan", f"{result['similarity_score']:.2f}%"), 1
        )
        badge_column = QVBoxLayout()
        badge_column.setSpacing(6)
        caption = QLabel("Kategori")
        caption.setObjectName("infoCaption")
        badge_column.addWidget(caption)
        badge_column.addWidget(
            self.create_badge(result["svm_label"]), 0, Qt.AlignmentFlag.AlignLeft
        )
        badge_column.addStretch()
        row.addLayout(badge_column, 1)
        layout.addLayout(row)

        # Catatan hanya muncul bila kategori tidak sesuai rentang nilai kemiripan
        # (<30% Tidak Mirip, 30-79% Mirip, >=80% Sangat Mirip).
        note = result.get("decision_note")
        if note:
            note_label = QLabel(f"Catatan: {note}")
            note_label.setObjectName("reviewNote")
            note_label.setWordWrap(True)
            layout.addWidget(note_label)
        return card

    # Mengubah kode menjadi HTML dengan sorotan warna per baris
    def code_html(self, code, marked, common=()):
        marked, common = set(marked), set(common)
        lines = []
        for number, line in enumerate(code.expandtabs(4).splitlines(), start=1):
            color = HIGHLIGHT if number in marked else COMMON_HIGHLIGHT if number in common else None
            background = f"background-color:{color};" if color else ""
            shown = str(number).rjust(4).replace(" ", "&nbsp;")
            text = escape(line).replace(" ", "&nbsp;") or "&nbsp;"
            lines.append(
                f'<p style="margin:0;{background}">'
                f'<span style="color:#6b7280">{shown}&nbsp;&nbsp;</span>{text}</p>'
            )
        return "".join(lines)

    def create_code_view(self, code, marked, common=()):
        view = QTextEdit()
        view.setObjectName("codeView")
        view.setReadOnly(True)
        view.setMinimumWidth(0)
        view.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)
        view.setFixedHeight(CODE_HEIGHT)
        view.setHtml(self.code_html(code, marked, common))
        return view

    def create_code_card(self, result, detail):
        card, layout = self.create_card("Perbandingan Kode")
        legend = QLabel(
            "Baris yang disorot kuning memiliki padanan di berkas pasangannya. "
            "Baris abu-abu adalah pola umum yang dipakai banyak mahasiswa, tidak dihitung dalam nilai kemiripan."
        )
        legend.setObjectName("noteText")
        legend.setWordWrap(True)
        layout.addWidget(legend)
        layout.addSpacing(4)
        row = QHBoxLayout()
        row.setSpacing(24)
        for name, file_name, code, marked, common in (
            (result["name_a"], result["file_a"], detail["kode_a"], detail["baris_a"], detail.get("umum_a", ())),
            (result["name_b"], result["file_b"], detail["kode_b"], detail["baris_b"], detail.get("umum_b", ())),
        ):
            column = QVBoxLayout()
            column.setSpacing(10)
            heading = QLabel(f"{name} \u2022 {file_name}")
            heading.setObjectName("infoValue")
            column.addWidget(heading)
            column.addWidget(self.create_code_view(code, marked, common))
            row.addLayout(column, 1)
        layout.addLayout(row)
        return card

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
            QLabel#cardTitle {
                color: #111827;
                font-size: 22px;
                font-weight: 700;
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
            QFrame#card QLabel#reviewNote {
                background-color: #fffbeb;
                border: 1px solid #fcd34d;
                border-radius: 8px;
                color: #92400e;
                font-size: 15px;
                padding: 8px 12px;
            }
            QLabel#noteText {
                color: #6b7280;
                font-size: 15px;
            }
            QTextEdit#codeView {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 12px;
                padding: 8px;
                color: #111827;
                font-family: Consolas, "Courier New", monospace;
                font-size: 13px;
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
        """
