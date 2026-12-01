from PySide6.QtCore import QRect, Qt, QTimer
from PySide6.QtWidgets import QLabel, QPushButton

from UI.admin.dialog.base_dialog import (
    AnimatedDialog,
    StatusIcon,
    build_dialog_style,
)


# Pop-up pemberitahuan hasil aksi dengan satu tombol tutup
class NoticeDialog(AnimatedDialog):
    WIDTH = 440
    TEXT_LINES = 2

    def __init__(self, parent, theme, title, message, symbol="check"):
        super().__init__(parent)

        layout = self.card_layout
        layout.setContentsMargins(32, 32, 32, 28)
        layout.setSpacing(0)

        self.icon = StatusIcon(theme["color"], theme["soft"], symbol)

        title_label = QLabel(title)
        title_label.setObjectName("dialogTitle")
        title_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        title_label.setWordWrap(True)

        message_label = QLabel(message)
        message_label.setObjectName("dialogMessage")
        message_label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        message_label.setWordWrap(True)

        close_button = QPushButton("Tutup")
        close_button.setObjectName("dialogConfirm")
        close_button.setCursor(Qt.CursorShape.PointingHandCursor)
        close_button.setDefault(True)
        close_button.clicked.connect(self.accept)

        layout.addWidget(self.icon, 0, Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(16)
        layout.addWidget(title_label)
        layout.addSpacing(8)
        layout.addWidget(message_label)
        layout.addSpacing(26)
        layout.addWidget(close_button)

        self.setStyleSheet(build_dialog_style(theme))

        # Judul dan pesan diberi tinggi tetap (minimal dua baris) supaya semua
        # notifikasi berukuran sama walaupun panjang teksnya berbeda.
        text_width = self.WIDTH - 64 - 2
        fit_height(title_label, text_width, self.TEXT_LINES)
        fit_height(message_label, text_width, self.TEXT_LINES)

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(140, self.icon.pop)


def fit_height(label, width, lines):
    label.ensurePolished()
    metrics = label.fontMetrics()
    text_rect = metrics.boundingRect(
        QRect(0, 0, width, 10000),
        int(Qt.TextFlag.TextWordWrap | Qt.AlignmentFlag.AlignHCenter),
        label.text(),
    )
    line_height = metrics.lineSpacing()
    text_lines = max(1, round(text_rect.height() / line_height))
    label.setFixedHeight(max(text_lines, lines) * line_height + 4)
