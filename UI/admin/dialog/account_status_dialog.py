from PySide6.QtWidgets import QDialog

from UI.admin.dialog.confirm_dialog import ConfirmDialog
from UI.admin.dialog.notice_dialog import NoticeDialog
from UI.admin.dialog.themes import WARNING_THEME, get_account_status_theme


# Konfirmasi sebelum mengubah status akun
def ask_status_change(parent, status, account_label):
    theme = get_account_status_theme(status, account_label)

    dialog = ConfirmDialog(parent, theme)
    accepted = dialog.exec() == QDialog.DialogCode.Accepted
    dialog.deleteLater()

    return accepted


# Pemberitahuan setelah status akun berhasil diubah
def notify_status_changed(parent, status, count, account_label):
    theme = get_account_status_theme(status, account_label)

    dialog = NoticeDialog(
        parent,
        theme,
        theme["success_title"],
        theme["success_message"].format(count=count),
    )
    dialog.exec()
    dialog.deleteLater()


# Peringatan bila belum ada akun yang dipilih
def notify_no_selection(parent, account_label):
    dialog = NoticeDialog(
        parent,
        WARNING_THEME,
        "Belum Ada Akun Dipilih",
        f"Pilih minimal satu akun {account_label} terlebih dahulu.",
        "alert",
    )
    dialog.exec()
    dialog.deleteLater()
