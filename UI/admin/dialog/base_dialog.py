from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QParallelAnimationGroup,
    QPoint,
    QPointF,
    QPropertyAnimation,
    Qt,
)
from PySide6.QtGui import QColor, QPainter, QPen, QPolygonF
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QGraphicsOpacityEffect,
    QVBoxLayout,
    QWidget,
)

DIALOG_STYLE = """
    QFrame#dialogCard {
        background-color: white;
        border: 1px solid #e5e7eb;
        border-radius: 14px;
    }

    QLabel#dialogTitle {
        color: #111827;
        font-size: 26px;
        font-weight: 700;
    }

    QLabel#dialogMessage {
        color: #6b7280;
        font-size: 18px;
    }

    QPushButton#dialogCancel {
        background-color: white;
        border: 1px solid #d1d5db;
        border-radius: 8px;
        color: #374151;
        font-size: 16px;
        font-weight: 700;
        padding: 12px 38px;
    }

    QPushButton#dialogCancel:hover {
        background-color: #f9fafb;
    }

    QPushButton#dialogConfirm {
        background-color: CONFIRM_BG;
        border: none;
        border-radius: 8px;
        color: white;
        font-size: 16px;
        font-weight: 700;
        padding: 12px 38px;
    }

    QPushButton#dialogConfirm:hover {
        background-color: CONFIRM_HOVER;
    }
"""


def build_dialog_style(theme):
    return DIALOG_STYLE.replace("CONFIRM_BG", theme["color"]).replace(
        "CONFIRM_HOVER", theme["hover"]
    )


# Lapisan gelap transparan di belakang pop-up
class DimOverlay(QWidget):
    def __init__(self, window):
        super().__init__(window)

        self.setGeometry(window.rect())

        self.effect = QGraphicsOpacityEffect(self)
        self.effect.setOpacity(0)
        self.setGraphicsEffect(self.effect)

        self.animation = None

        self.show()
        self.raise_()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(15, 23, 42))

    # Animasi memudar lapisan gelap
    def fade_to(self, value, duration, on_finished=None):
        animation = QPropertyAnimation(self.effect, b"opacity", self)
        animation.setDuration(duration)
        animation.setStartValue(self.effect.opacity())
        animation.setEndValue(value)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        if on_finished is not None:
            animation.finished.connect(on_finished)

        animation.start()
        self.animation = animation


# Ikon bulat (centang atau tanda seru) dengan animasi membesar
class StatusIcon(QWidget):
    def __init__(self, color, soft_color, symbol="check"):
        super().__init__()

        self.color = color
        self.soft_color = soft_color
        self.symbol = symbol
        self.icon_scale = 0.4
        self.animation = None

        self.setFixedSize(76, 76)

    def get_icon_scale(self):
        return self.icon_scale

    def set_icon_scale(self, value):
        self.icon_scale = value
        self.update()

    scale = Property(float, get_icon_scale, set_icon_scale)

    def pop(self):
        animation = QPropertyAnimation(self, b"scale", self)
        animation.setDuration(420)
        animation.setStartValue(0.4)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.Type.OutBack)
        animation.start()
        self.animation = animation

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.translate(self.width() / 2, self.height() / 2)
        painter.scale(self.icon_scale, self.icon_scale)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(self.soft_color))
        painter.drawEllipse(QPointF(0, 0), 32, 32)

        painter.setBrush(QColor(self.color))
        painter.drawEllipse(QPointF(0, 0), 22, 22)

        pen = QPen(QColor("white"), 3.6)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        if self.symbol == "alert":
            painter.drawLine(QPointF(0, -9), QPointF(0, 2))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("white"))
            painter.drawEllipse(QPointF(0, 8.5), 2.4, 2.4)
        else:
            painter.drawPolyline(
                QPolygonF(
                    [
                        QPointF(-8, 0.5),
                        QPointF(-2.5, 6),
                        QPointF(8.5, -6),
                    ]
                )
            )


# Dasar pop-up dengan animasi muncul dan hilang, dipakai semua dialog
class AnimatedDialog(QDialog):
    WIDTH = 560

    def __init__(self, parent):
        super().__init__(parent)

        self.setModal(True)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedWidth(self.WIDTH)
        self.setWindowOpacity(0)

        self.overlay = None
        self.is_closing = False
        self.has_animated_in = False
        self.show_animation = None
        self.close_animation = None

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)

        card = QFrame()
        card.setObjectName("dialogCard")
        outer_layout.addWidget(card)

        self.card_layout = QVBoxLayout(card)

    def showEvent(self, event):
        super().showEvent(event)

        if self.has_animated_in:
            return

        self.has_animated_in = True

        final_position = self.pos()
        parent = self.parentWidget()

        if parent is not None:
            parent_window = parent.window()

            geometry = self.frameGeometry()
            geometry.moveCenter(parent_window.frameGeometry().center())
            final_position = geometry.topLeft()

            self.overlay = DimOverlay(parent_window)
            self.overlay.fade_to(0.45, 200)

        self.move(final_position + QPoint(0, 32))

        move_animation = QPropertyAnimation(self, b"pos")
        move_animation.setDuration(300)
        move_animation.setStartValue(final_position + QPoint(0, 32))
        move_animation.setEndValue(final_position)
        move_animation.setEasingCurve(QEasingCurve.Type.OutBack)

        fade_animation = QPropertyAnimation(self, b"windowOpacity")
        fade_animation.setDuration(200)
        fade_animation.setStartValue(0.0)
        fade_animation.setEndValue(1.0)

        group = QParallelAnimationGroup(self)
        group.addAnimation(move_animation)
        group.addAnimation(fade_animation)
        group.start()

        self.show_animation = group

    # Animasi saat pop-up ditutup sebelum benar-benar selesai
    def done(self, result):
        if self.is_closing:
            return

        self.is_closing = True

        if self.overlay is not None:
            self.overlay.fade_to(0, 160, self.overlay.deleteLater)

        fade_animation = QPropertyAnimation(self, b"windowOpacity", self)
        fade_animation.setDuration(150)
        fade_animation.setStartValue(self.windowOpacity())
        fade_animation.setEndValue(0.0)
        fade_animation.finished.connect(lambda: QDialog.done(self, result))
        fade_animation.start()

        self.close_animation = fade_animation
