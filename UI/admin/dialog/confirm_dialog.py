from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton

from UI.admin.dialog.base_dialog import AnimatedDialog, build_dialog_style


# Pop-up konfirmasi dengan tombol Batal dan tombol aksi
class ConfirmDialog(AnimatedDialog):
    def __init__(self, parent, theme):
        super().__init__(parent)

        layout = self.card_layout
        layout.setContentsMargins(32, 32, 32, 28)
        layout.setSpacing(10)

        title_label = QLabel(theme["confirm_title"])
        title_label.setObjectName("dialogTitle")

        message_label = QLabel(theme["confirm_message"])
        message_label.setObjectName("dialogMessage")
        message_label.setWordWrap(True)

        cancel_button = QPushButton("Batal")
        cancel_button.setObjectName("dialogCancel")
        cancel_button.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_button.clicked.connect(self.reject)

        confirm_button = QPushButton(theme["confirm_button"])
        confirm_button.setObjectName("dialogConfirm")
        confirm_button.setCursor(Qt.CursorShape.PointingHandCursor)
        confirm_button.clicked.connect(self.accept)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(confirm_button)

        layout.addWidget(title_label)
        layout.addWidget(message_label)
        layout.addSpacing(22)
        layout.addLayout(button_layout)

        self.setStyleSheet(build_dialog_style(theme))
