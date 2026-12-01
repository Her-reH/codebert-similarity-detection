import time as _time
from typing import Any
from pathlib import Path

from PySide6.QtCore import QByteArray, QDate, QEvent, QPoint, QSize, Qt, QTime, Signal
from PySide6.QtGui import QColor, QGuiApplication, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QAbstractItemView,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
)

from database.deadline import MONTH_NAMES

ICONS_PATH = Path(__file__).resolve().parent.parent.parent.parent / "assets" / "icons"

DAY_NAMES = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
SHORT_DAY_NAMES = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]

CELL_WIDTH = 40
CELL_HEIGHT = 38

PICKER_STYLE = """
    QFrame#pickerField {
        background-color: white;
        border: 1px solid #d1d5db;
        border-radius: 8px;
    }

    QFrame#pickerField:hover {
        border: 1px solid #9ca3af;
    }

    QFrame#pickerField:focus,
    QFrame#pickerField[open="true"] {
        border: 1px solid #2563eb;
    }

    QFrame#pickerField[invalid="true"] {
        border: 1px solid #dc2626;
    }

    QLabel#pickerText {
        background: transparent;
        color: #111827;
        font-size: 16px;
    }

    QLabel#pickerIcon {
        background: transparent;
    }
"""

POPUP_STYLE = """
    QFrame#calendarCard {
        background-color: white;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
    }

    QLabel#calendarTitle {
        color: #111827;
        font-size: 16px;
        font-weight: 700;
    }

    QLabel#calendarWeekday {
        color: #6b7280;
        font-size: 13px;
        font-weight: 600;
    }

    QLabel#calendarWeekday[sunday="true"] {
        color: #dc2626;
    }

    QPushButton#calendarNav {
        background-color: transparent;
        border: none;
        border-radius: 8px;
        color: #374151;
        font-size: 20px;
        font-weight: 700;
    }

    QPushButton#calendarNav:hover {
        background-color: #f3f4f6;
    }

    QPushButton#calendarNav:disabled {
        background-color: transparent;
        color: #d1d5db;
    }

    QPushButton#dayCell {
        background-color: transparent;
        border: 1.5px solid transparent;
        border-radius: 8px;
        color: #111827;
        font-size: 15px;
    }

    QPushButton#dayCell:hover {
        background-color: #eff4ff;
    }

    QPushButton#dayCell[sunday="true"] {
        color: #dc2626;
    }

    QPushButton#dayCell[muted="true"] {
        color: #b6bcc8;
    }

    QPushButton#dayCell[today="true"] {
        border: 1.5px solid #2563eb;
        color: #2563eb;
        font-weight: 700;
    }

    QPushButton#dayCell[selected="true"] {
        background-color: #2563eb;
        border: 1.5px solid #2563eb;
        color: white;
        font-weight: 700;
    }

    QPushButton#dayCell:disabled {
        background-color: transparent;
        color: #d1d5db;
    }

    QLabel#timeColumnTitle {
        color: #6b7280;
        font-size: 13px;
        font-weight: 600;
    }

    QLabel#timeColon {
        color: #111827;
        font-size: 18px;
        font-weight: 700;
    }

    QListWidget#timeColumn {
        background-color: transparent;
        border: none;
        outline: 0;
    }

    QListWidget#timeColumn::item {
        border-radius: 8px;
        color: #111827;
        font-size: 15px;
        margin: 1px 2px;
        min-height: 32px;
    }

    QListWidget#timeColumn::item:hover {
        background-color: #eff4ff;
    }

    QListWidget#timeColumn::item:selected {
        background-color: #2563eb;
        color: white;
        font-weight: 700;
    }

    QListWidget#timeColumn QScrollBar:vertical {
        background: transparent;
        border: none;
        width: 6px;
        margin: 2px 0px;
    }

    QListWidget#timeColumn QScrollBar::handle:vertical {
        background: #d1d5db;
        border-radius: 3px;
        min-height: 28px;
    }

    QListWidget#timeColumn QScrollBar::add-line:vertical,
    QListWidget#timeColumn QScrollBar::sub-line:vertical {
        height: 0px;
    }

    QListWidget#timeColumn QScrollBar::add-page:vertical,
    QListWidget#timeColumn QScrollBar::sub-page:vertical {
        background: transparent;
    }

    QFrame#calendarDivider {
        background-color: #e5e7eb;
        border: none;
        max-height: 1px;
        min-height: 1px;
    }

    QPushButton#calendarToday {
        background-color: transparent;
        border: none;
        border-radius: 8px;
        color: #2563eb;
        font-size: 14px;
        font-weight: 700;
        padding: 6px 12px;
    }

    QPushButton#calendarToday:hover {
        background-color: #eff4ff;
    }
"""


def build_picker_style():
    return PICKER_STYLE


def icon_pixmap(name, color, size):
    svg = (ICONS_PATH / name).read_text(encoding="utf-8")
    svg = svg.replace("#000000", color)

    ratio = 2
    pixmap = QPixmap(size * ratio, size * ratio)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    QSvgRenderer(QByteArray(svg.encode("utf-8"))).render(painter)
    painter.end()

    pixmap.setDevicePixelRatio(ratio)
    return pixmap


def repolish(widget):
    widget.style().unpolish(widget)
    widget.style().polish(widget)


def format_long_date(date):
    return (
        f"{DAY_NAMES[date.dayOfWeek() - 1]}, "
        f"{date.day()} {MONTH_NAMES[date.month() - 1]} {date.year()}"
    )


def place_below(popup, field):
    margin = popup.MARGIN
    below = field.mapToGlobal(QPoint(0, field.height()))
    position = QPoint(below.x() - margin, below.y() + 4 - margin)

    screen = field.screen() or QGuiApplication.primaryScreen()
    available = screen.availableGeometry()

    if position.y() + popup.height() > available.bottom():
        above = field.mapToGlobal(QPoint(0, 0))
        position.setY(above.y() - popup.height() + margin - 4)

    position.setX(
        max(available.left(), min(position.x(), available.right() - popup.width()))
    )
    position.setY(max(available.top(), position.y()))

    popup.move(position)


# Pop-up kalender untuk memilih tanggal deadline
class CalendarPopup(QFrame):
    dateSelected = Signal(QDate)

    MARGIN = 14

    def __init__(self, parent):
        super().__init__(
            parent,
            Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint,
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet(POPUP_STYLE)

        self.year = 2000
        self.month = 1
        self.minimum = QDate(1900, 1, 1)
        self.selected = QDate.currentDate()
        self.today = QDate.currentDate()
        self.cell_dates = []
        self.hidden_at = 0.0

        outer = QVBoxLayout(self)
        outer.setContentsMargins(self.MARGIN, self.MARGIN, self.MARGIN, self.MARGIN)

        card = QFrame()
        card.setObjectName("calendarCard")
        outer.addWidget(card)

        shadow = QGraphicsDropShadowEffect(card)
        shadow.setBlurRadius(28)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(15, 23, 42, 55))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 8)
        layout.setSpacing(6)

        self.prev_button = self.create_nav_button("<")
        self.prev_button.clicked.connect(lambda: self.shift_month(-1))

        self.next_button = self.create_nav_button(">")
        self.next_button.clicked.connect(lambda: self.shift_month(1))

        self.title_label = QLabel()
        self.title_label.setObjectName("calendarTitle")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        header = QHBoxLayout()
        header.setContentsMargins(0, 0, 0, 0)
        header.addWidget(self.prev_button)
        header.addWidget(self.title_label, 1)
        header.addWidget(self.next_button)
        layout.addLayout(header)

        weekdays = QHBoxLayout()
        weekdays.setContentsMargins(0, 4, 0, 0)
        weekdays.setSpacing(2)
        for index, name in enumerate(SHORT_DAY_NAMES):
            label = QLabel(name)
            label.setObjectName("calendarWeekday")
            label.setProperty("sunday", index == 6)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setFixedSize(CELL_WIDTH, 24)
            weekdays.addWidget(label)
        layout.addLayout(weekdays)

        grid = QGridLayout()
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(2)

        self.cells = []
        for index in range(42):
            button = QPushButton()
            button.setObjectName("dayCell")
            button.setFixedSize(CELL_WIDTH, CELL_HEIGHT)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            button.clicked.connect(lambda checked=False, i=index: self.pick(i))
            grid.addWidget(button, index // 7, index % 7)
            self.cells.append(button)
        layout.addLayout(grid)

        divider = QFrame()
        divider.setObjectName("calendarDivider")
        layout.addSpacing(4)
        layout.addWidget(divider)

        today_button = QPushButton("Hari ini")
        today_button.setObjectName("calendarToday")
        today_button.setCursor(Qt.CursorShape.PointingHandCursor)
        today_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        today_button.clicked.connect(self.pick_today)

        footer = QHBoxLayout()
        footer.setContentsMargins(0, 0, 0, 0)
        footer.addWidget(today_button)
        footer.addStretch()
        layout.addLayout(footer)

    def create_nav_button(self, text):
        button = QPushButton(text)
        button.setObjectName("calendarNav")
        button.setFixedSize(36, 36)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        return button

    # Pindah ke bulan sebelumnya atau berikutnya
    def shift_month(self, step):
        month_index = self.year * 12 + (self.month - 1) + step
        self.year, self.month = divmod(month_index, 12)
        self.month += 1
        self.refresh()

    # Menggambar ulang tanggal-tanggal di kalender; tanggal sebelum batas minimum dinonaktifkan
    def refresh(self):
        first = QDate(self.year, self.month, 1)
        start = first.addDays(-(first.dayOfWeek() - 1))

        self.title_label.setText(f"{MONTH_NAMES[self.month - 1]} {self.year}")
        self.prev_button.setEnabled(
            first > QDate(self.minimum.year(), self.minimum.month(), 1)
        )

        self.cell_dates = []
        for index, button in enumerate(self.cells):
            date = start.addDays(index)
            self.cell_dates.append(date)

            button.setText(str(date.day()))
            button.setEnabled(date >= self.minimum)
            button.setProperty("muted", date.month() != self.month)
            button.setProperty("sunday", date.dayOfWeek() == 7)
            button.setProperty("today", date == self.today)
            button.setProperty("selected", date == self.selected)
            repolish(button)

    def pick(self, index):
        self.dateSelected.emit(self.cell_dates[index])
        self.close()

    def pick_today(self):
        if self.today >= self.minimum:
            self.dateSelected.emit(self.today)
        self.close()

    def hideEvent(self, event):
        self.hidden_at = _time.monotonic()
        super().hideEvent(event)

    def popup_below(self, field, selected, minimum, today):
        self.selected = selected
        self.minimum = minimum
        self.today = today
        self.year = selected.year()
        self.month = selected.month()
        self.refresh()

        self.adjustSize()
        place_below(self, field)
        self.show()


# Dasar kolom input yang membuka pop-up saat diklik
class PopupField(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.popup: Any = None

        self.setObjectName("pickerField")
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(46)

        self.text_label = QLabel()
        self.text_label.setObjectName("pickerText")
        self.text_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        self.icon_label = QLabel()
        self.icon_label.setObjectName("pickerIcon")
        self.icon_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 0, 14, 0)
        layout.addWidget(self.text_label, 1)
        layout.addWidget(self.icon_label)

    def attach_popup(self, popup):
        self.popup = popup
        popup.installEventFilter(self)

    def set_open(self, is_open):
        self.setProperty("open", is_open)
        repolish(self)

    def eventFilter(self, watched, event):
        if watched is self.popup:
            if event.type() == QEvent.Type.Show:
                self.set_open(True)
            elif event.type() == QEvent.Type.Hide:
                self.set_open(False)
        return super().eventFilter(watched, event)

    def show_popup(self):
        raise NotImplementedError

    def open_popup(self):
        if _time.monotonic() - self.popup.hidden_at < 0.2:
            return
        self.show_popup()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.setFocus()
            self.open_popup()
        super().mousePressEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Down):
            self.open_popup()
            return
        super().keyPressEvent(event)


# Kolom tanggal deadline
class DateField(PopupField):
    dateChanged = Signal(QDate)

    def __init__(self, today, date=None, parent=None):
        super().__init__(parent)

        self._today = today
        self._minimum = today
        self._date = date or today

        self.icon_label.setPixmap(icon_pixmap("calendar.svg", "#374151", 20))

        popup = CalendarPopup(self)
        popup.dateSelected.connect(self.setDate)
        self.attach_popup(popup)

        self.refresh_text()

    def date(self):
        return self._date

    def setDate(self, date):
        if date == self._date:
            return
        self._date = date
        self.refresh_text()
        self.dateChanged.emit(date)

    def setMinimumDate(self, date):
        self._minimum = date

    def refresh_text(self):
        self.text_label.setText(format_long_date(self._date))

    def show_popup(self):
        self.popup.popup_below(self, self._date, self._minimum, self._today)


# Pop-up pilihan jam dan menit
class TimePopup(QFrame):
    timeSelected = Signal(QTime)

    MARGIN = 14
    ROW_HEIGHT = 36
    VISIBLE_ROWS = 6

    def __init__(self, parent):
        super().__init__(
            parent,
            Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint,
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet(POPUP_STYLE)

        self.hidden_at = 0.0
        self.loading = False

        outer = QVBoxLayout(self)
        outer.setContentsMargins(self.MARGIN, self.MARGIN, self.MARGIN, self.MARGIN)

        card = QFrame()
        card.setObjectName("calendarCard")
        outer.addWidget(card)

        shadow = QGraphicsDropShadowEffect(card)
        shadow.setBlurRadius(28)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(15, 23, 42, 55))
        card.setGraphicsEffect(shadow)

        self.hour_list = self.create_column(range(24))
        self.minute_list = self.create_column(range(60))

        self.hour_list.currentRowChanged.connect(self.emit_time)
        self.minute_list.currentRowChanged.connect(self.emit_time)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(4)
        layout.addLayout(self.build_column("Jam", self.hour_list))

        colon = QLabel(":")
        colon.setObjectName("timeColon")
        colon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(colon, 0, Qt.AlignmentFlag.AlignVCenter)

        layout.addLayout(self.build_column("Menit", self.minute_list))

    def create_column(self, values):
        column = QListWidget()
        column.setObjectName("timeColumn")
        column.setFixedSize(76, self.ROW_HEIGHT * self.VISIBLE_ROWS)
        column.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        column.setCursor(Qt.CursorShape.PointingHandCursor)
        column.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        column.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        column.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)

        for value in values:
            item = QListWidgetItem(f"{value:02d}")
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item.setSizeHint(QSize(60, self.ROW_HEIGHT))
            column.addItem(item)

        return column

    def build_column(self, title, column):
        label = QLabel(title)
        label.setObjectName("timeColumnTitle")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        box = QVBoxLayout()
        box.setSpacing(6)
        box.addWidget(label)
        box.addWidget(column)
        return box

    def emit_time(self, _row):
        if self.loading:
            return
        hour = self.hour_list.currentRow()
        minute = self.minute_list.currentRow()
        if hour >= 0 and minute >= 0:
            self.timeSelected.emit(QTime(hour, minute))

    def hideEvent(self, event):
        self.hidden_at = _time.monotonic()
        super().hideEvent(event)

    def popup_below(self, field, time):
        self.loading = True
        self.hour_list.setCurrentRow(time.hour())
        self.minute_list.setCurrentRow(time.minute())
        self.loading = False

        self.adjustSize()
        place_below(self, field)
        self.show()

        for column in (self.hour_list, self.minute_list):
            column.scrollToItem(
                column.currentItem(), QAbstractItemView.ScrollHint.PositionAtCenter
            )


# Kolom jam deadline
class TimeField(PopupField):
    timeChanged = Signal(QTime)

    def __init__(self, time=None, parent=None):
        super().__init__(parent)

        self._time = time or QTime(23, 59)

        self.icon_label.setPixmap(icon_pixmap("clock.svg", "#374151", 20))

        popup = TimePopup(self)
        popup.timeSelected.connect(self.setTime)
        self.attach_popup(popup)

        self.refresh_text()

    def time(self):
        return self._time

    def setTime(self, time):
        if time == self._time:
            return
        self._time = time
        self.refresh_text()
        self.timeChanged.emit(time)

    def refresh_text(self):
        self.text_label.setText(self._time.toString("HH:mm"))

    def show_popup(self):
        self.popup.popup_below(self, self._time)
