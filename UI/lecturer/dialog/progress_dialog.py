from PySide6.QtCore import QEasingCurve, QPropertyAnimation, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QWidget

from UI.admin.dialog.base_dialog import AnimatedDialog, build_dialog_style
from UI.admin.dialog.themes import PRIMARY_THEME

PROGRESS_STYLE = """
    QLabel#progressPercent {
        color: #2563eb;
        font-size: 18px;
        font-weight: 700;
    }

    QProgressBar#progressBar {
        background-color: #e5e7eb;
        border: none;
        border-radius: 5px;
        min-height: 10px;
        max-height: 10px;
    }

    QProgressBar#progressBar::chunk {
        background-color: #2563eb;
        border-radius: 5px;
    }
"""


# Ikon lingkaran berputar sebagai tanda proses sedang berjalan
class Spinner(QWidget):
    def __init__(self):
        super().__init__()

        self.angle = 0
        self.setFixedSize(76, 76)

        self.timer = QTimer(self)
        self.timer.setInterval(16)
        self.timer.timeout.connect(self.rotate)

    def showEvent(self, event):
        super().showEvent(event)
        self.timer.start()

    def hideEvent(self, event):
        super().hideEvent(event)
        self.timer.stop()

    def rotate(self):
        self.angle = (self.angle + 6) % 360
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = QRectF(8, 8, self.width() - 16, self.height() - 16)

        track = QPen(QColor("#dbeafe"), 6)
        painter.setPen(track)
        painter.drawEllipse(rect)

        arc = QPen(QColor("#2563eb"), 6)
        arc.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(arc)

        painter.drawArc(rect, int(-self.angle * 16), -100 * 16)


# Pop-up progress selama proses perbandingan berjalan
class ProgressDialog(AnimatedDialog):
    WIDTH = 480

    def __init__(self, parent, title="Memproses Perbandingan"):
        super().__init__(parent)

        layout = self.card_layout
        layout.setContentsMargins(32, 32, 32, 30)
        layout.setSpacing(0)

        self.spinner = Spinner()

        title_label = QLabel(title)
        title_label.setObjectName("dialogTitle")
        title_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        title_label.setWordWrap(True)

        self.message_label = QLabel("Menyiapkan model...")
        self.message_label.setObjectName("dialogMessage")
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.message_label.setWordWrap(True)

        self.bar = QProgressBar()
        self.bar.setObjectName("progressBar")
        self.bar.setRange(0, 100)
        self.bar.setValue(0)
        self.bar.setTextVisible(False)

        self.percent_label = QLabel("0%")
        self.percent_label.setObjectName("progressPercent")

        bar_layout = QHBoxLayout()
        bar_layout.setSpacing(14)
        bar_layout.addWidget(self.bar, 1)
        bar_layout.addWidget(self.percent_label)

        layout.addWidget(self.spinner, 0, Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(18)
        layout.addWidget(title_label)
        layout.addSpacing(8)
        layout.addWidget(self.message_label)
        layout.addSpacing(26)
        layout.addLayout(bar_layout)

        self.bar_animation = None
        self.setStyleSheet(build_dialog_style(PRIMARY_THEME) + PROGRESS_STYLE)

    # Memperbarui persentase dan teks tahap proses
    def set_progress(self, percent, text=None):
        percent = max(0, min(100, int(percent)))

        if text:
            self.message_label.setText(text)

        self.percent_label.setText(f"{percent}%")

        animation = QPropertyAnimation(self.bar, b"value", self)
        animation.setDuration(250)
        animation.setStartValue(self.bar.value())
        animation.setEndValue(percent)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.start()
        self.bar_animation = animation

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            event.ignore()
            return

        super().keyPressEvent(event)

    # Pop-up tidak bisa ditutup manual selama proses berjalan
    def reject(self):
        pass
