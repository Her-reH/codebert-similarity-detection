import math

from PySide6.QtCore import (
    QPointF,
    QRectF,
    Qt,
)
from PySide6.QtGui import QColor, QPainter, QPen, QPolygonF
from PySide6.QtWidgets import (
    QAbstractButton,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from UI.admin.dialog.account_status_dialog import (
    ask_status_change,
    notify_no_selection,
    notify_status_changed,
)
from database.connection import get_connection

PAGE_SIZE = 4
ROW_HEIGHT = 64
COLUMN_STRETCH = (1, 3, 2, 2)


# Kotak centang buatan sendiri agar tampilannya seragam
class CheckBox(QAbstractButton):
    def __init__(self, checked=False):
        super().__init__()
        self.setCheckable(True)
        self.setChecked(checked)
        self.setFixedSize(24, 24)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = QRectF(2, 2, 20, 20)

        if self.isChecked():
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("#2563eb"))
            painter.drawRoundedRect(rect, 3, 3)

            pen = QPen(QColor("white"), 2.4)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawPolyline(
                QPolygonF(
                    [
                        QPointF(7, 12.5),
                        QPointF(10.5, 16),
                        QPointF(17, 8.5),
                    ]
                )
            )
        else:
            painter.setPen(QPen(QColor("#111827"), 1.4))
            painter.setBrush(QColor("white"))
            painter.drawRoundedRect(rect, 3, 3)


# Halaman admin untuk mengaktifkan atau menonaktifkan akun dosen
class LecturerAccountsPage(QWidget):
    def __init__(self, user):
        super().__init__()

        self.user = user

        self.lecturers = []
        self.selected_lecturers = set()
        self.row_checkboxes = {}
        self.current_page = 1

        self.setup_ui()
        self.load_lecturers()

    def setup_ui(self):
        content = QWidget()
        content.setObjectName("pageContent")

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        title = QLabel("Daftar Akun Dosen")
        title.setObjectName("pageTitle")

        description = QLabel("Kelola Status Akun Dosen")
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
        layout.addWidget(self.create_toolbar())
        layout.addWidget(self.create_table_header())
        layout.addWidget(self.create_rows_container())
        layout.addWidget(self.create_footer())

        return card

    def create_card_top(self):
        top = QFrame()
        top.setObjectName("cardTop")
        top.setFixedHeight(64)

        layout = QHBoxLayout(top)
        layout.setContentsMargins(32, 0, 32, 0)

        title = QLabel("Daftar Akun Dosen")
        title.setObjectName("cardTitle")

        self.account_count_label = QLabel("0 akun")
        self.account_count_label.setObjectName("cardCount")

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(self.account_count_label)

        return top

    def create_toolbar(self):
        toolbar = QFrame()
        toolbar.setObjectName("toolbar")
        toolbar.setFixedHeight(64)

        layout = QHBoxLayout(toolbar)
        layout.setContentsMargins(32, 0, 32, 0)
        layout.setSpacing(18)

        self.select_all_button = QPushButton("Pilih Semua")
        self.select_all_button.setObjectName("selectAllButton")
        self.select_all_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.select_all_button.setMinimumWidth(160)
        self.select_all_button.clicked.connect(self.toggle_select_all)

        self.selected_count_label = QLabel("0 akun dipilih")
        self.selected_count_label.setObjectName("selectedCount")
        self.selected_count_label.setMinimumWidth(140)

        self.activate_button = QPushButton("Aktifkan")
        self.activate_button.setObjectName("activateButton")
        self.activate_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.activate_button.clicked.connect(
            lambda: self.update_selected_status("aktif")
        )

        self.deactivate_button = QPushButton("Nonaktifkan")
        self.deactivate_button.setObjectName("deactivateButton")
        self.deactivate_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.deactivate_button.clicked.connect(
            lambda: self.update_selected_status("nonaktif")
        )

        layout.addWidget(self.select_all_button)
        layout.addWidget(self.selected_count_label)
        layout.addStretch()
        layout.addWidget(self.activate_button)
        layout.addWidget(self.deactivate_button)

        return toolbar

    def create_table_header(self):
        header = QFrame()
        header.setObjectName("tableHeader")
        header.setFixedHeight(52)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        for text, stretch in zip(["", "Dosen", "NID", "Status"], COLUMN_STRETCH):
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

    def create_row(self, lecturer):
        row = QFrame()
        row.setObjectName("tableRow")
        row.setFixedHeight(ROW_HEIGHT)

        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        user_id = lecturer["user_id"]

        checkbox = CheckBox(user_id in self.selected_lecturers)
        checkbox.clicked.connect(
            lambda checked, uid=user_id: self.set_lecturer_selected(uid, checked)
        )
        self.row_checkboxes[user_id] = checkbox

        name_label = QLabel(lecturer["name"])
        name_label.setObjectName("cellText")

        nim_label = QLabel(str(lecturer["nid"]))
        nim_label.setObjectName("cellText")

        status_label = self.create_status_label(lecturer["account_status"])

        cells = [checkbox, name_label, nim_label, status_label]

        for widget, stretch in zip(cells, COLUMN_STRETCH):
            layout.addWidget(self.make_cell(widget), stretch)

        return row

    def create_status_label(self, status):
        is_active = status == "aktif"
        suffix = "Active" if is_active else "Inactive"

        badge = QFrame()
        badge.setObjectName(f"status{suffix}")

        layout = QHBoxLayout(badge)
        layout.setContentsMargins(12, 6, 14, 6)
        layout.setSpacing(8)

        dot = QLabel()
        dot.setObjectName(f"statusDot{suffix}")
        dot.setFixedSize(7, 7)

        text = QLabel(self.get_status_text(status))
        text.setObjectName(f"statusText{suffix}")

        dot_holder = QWidget()
        dot_holder_layout = QVBoxLayout(dot_holder)
        dot_holder_layout.setContentsMargins(0, 3, 0, 0)
        dot_holder_layout.setSpacing(0)
        dot_holder_layout.addWidget(dot, 0, Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(dot_holder, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(text, 0, Qt.AlignmentFlag.AlignVCenter)

        return badge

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

            QFrame#toolbar {
                border: none;
                border-bottom: 1px solid #d1d5db;
            }

            QPushButton#selectAllButton {
                background-color: white;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                color: #1f2937;
                font-size: 15px;
                font-weight: 700;
                padding: 9px 22px;
            }

            QPushButton#selectAllButton:hover {
                background-color: #f9fafb;
            }

            QLabel#selectedCount {
                color: #6b7280;
                font-size: 15px;
                font-weight: 600;
            }

            QPushButton#activateButton {
                background-color: #f0fdf4;
                border: 1px solid #86efac;
                border-radius: 8px;
                color: #15803d;
                font-size: 15px;
                font-weight: 700;
                padding: 9px 24px;
            }

            QPushButton#activateButton:hover {
                background-color: #dcfce7;
            }

            QPushButton#deactivateButton {
                background-color: #fef2f2;
                border: 1px solid #fca5a5;
                border-radius: 8px;
                color: #dc2626;
                font-size: 15px;
                font-weight: 700;
                padding: 9px 24px;
            }

            QPushButton#deactivateButton:hover {
                background-color: #fee2e2;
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

            QFrame#statusActive {
                background-color: #f0fdf4;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
            }

            QFrame#statusInactive {
                background-color: #fef2f2;
                border: 1px solid #fecaca;
                border-radius: 8px;
            }

            QLabel#statusDotActive {
                background-color: #15803d;
                border: none;
                border-radius: 3px;
            }

            QLabel#statusDotInactive {
                background-color: #dc2626;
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

            QLabel#statusTextInactive {
                background: transparent;
                border: none;
                color: #dc2626;
                font-size: 15px;
                font-weight: 700;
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

    # Mengambil semua akun dosen di kampus admin
    def load_lecturers(self):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT
                    lecturers.user_id,
                    lecturers.nid,
                    lecturers.name,
                    users.account_status
                FROM lecturers
                INNER JOIN users
                    ON lecturers.user_id = users.id
                WHERE users.role = 'lecturer'
                AND users.campus_id = ?
                ORDER BY lecturers.nid
                """,
                (self.user["campus_id"],),
            ).fetchall()
        finally:
            connection.close()

        self.lecturers = rows
        self.selected_lecturers.clear()
        self.current_page = min(self.current_page, self.total_pages())

        self.account_count_label.setText(f"{len(self.lecturers)} akun")

        self.render_page()

    def total_pages(self):
        return max(1, math.ceil(len(self.lecturers) / PAGE_SIZE))

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

    def render_page(self):
        self.clear_layout(self.rows_layout)
        self.row_checkboxes = {}

        start = (self.current_page - 1) * PAGE_SIZE
        page_lecturers = self.lecturers[start : start + PAGE_SIZE]

        for lecturer in page_lecturers:
            self.rows_layout.addWidget(self.create_row(lecturer))

        self.rows_layout.addStretch()

        self.refresh_pagination(start, len(page_lecturers))
        self.update_selection_state()

    def refresh_pagination(self, start, shown_count):
        total = len(self.lecturers)

        if total == 0:
            self.page_info_label.setText("Belum ada akun")
        else:
            self.page_info_label.setText(
                f"Menampilkan {start + 1}\u2013{start + shown_count} "
                f"dari {total} akun"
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

    # Menyimpan atau menghapus pilihan satu akun dosen
    def set_lecturer_selected(self, user_id, selected):
        if selected:
            self.selected_lecturers.add(user_id)
        else:
            self.selected_lecturers.discard(user_id)

        self.update_selection_state()

    # Memilih atau membatalkan pilihan semua akun
    def toggle_select_all(self):
        if self.lecturers and len(self.selected_lecturers) == len(self.lecturers):
            self.selected_lecturers.clear()
        else:
            self.selected_lecturers = {
                lecturer["user_id"] for lecturer in self.lecturers
            }

        for user_id, checkbox in self.row_checkboxes.items():
            checkbox.setChecked(user_id in self.selected_lecturers)

        self.update_selection_state()

    # Memperbarui teks jumlah akun yang dipilih
    def update_selection_state(self):
        selected_count = len(self.selected_lecturers)

        self.selected_count_label.setText(f"{selected_count} akun dipilih")

        if self.lecturers and selected_count == len(self.lecturers):
            self.select_all_button.setText("Batalkan Semua")
        else:
            self.select_all_button.setText("Pilih Semua")

    def confirm_status_change(self, status):
        return ask_status_change(self, status, "dosen")

    def show_success(self, status, count):
        notify_status_changed(self, status, count, "dosen")

    def show_no_selection(self):
        notify_no_selection(self, "dosen")

    # Mengubah status semua akun yang dipilih setelah konfirmasi
    def update_selected_status(self, status):
        if not self.selected_lecturers:
            self.show_no_selection()
            return

        if not self.confirm_status_change(status):
            return

        updated_count = len(self.selected_lecturers)

        connection = get_connection()

        try:
            placeholders = ",".join("?" for _ in self.selected_lecturers)

            query = f"""
                UPDATE users
                SET
                    account_status = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id IN ({placeholders})
                AND role = 'lecturer'
                AND campus_id = ?
            """

            parameters = [status, *self.selected_lecturers, self.user["campus_id"]]

            connection.execute(query, parameters)
            connection.commit()
        finally:
            connection.close()

        self.load_lecturers()
        self.show_success(status, updated_count)

    def get_status_text(self, status):
        if status == "aktif":
            return "Aktif"

        return "Nonaktif"
