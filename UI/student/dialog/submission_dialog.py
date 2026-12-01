from PySide6.QtWidgets import QDialog

from UI.admin.dialog.confirm_dialog import ConfirmDialog
from UI.admin.dialog.notice_dialog import NoticeDialog
from UI.admin.dialog.themes import PRIMARY_THEME, SUCCESS_THEME, WARNING_THEME


# Menampilkan pop-up pemberitahuan
def show_notice(parent, theme, title, message, symbol="check"):
    dialog = NoticeDialog(parent, theme, title, message, symbol)
    dialog.exec()
    dialog.deleteLater()


# Menampilkan pop-up konfirmasi, hasilnya True bila pengguna setuju
def ask_confirm(parent, theme):
    dialog = ConfirmDialog(parent, theme)
    accepted = dialog.exec() == QDialog.DialogCode.Accepted
    dialog.deleteLater()
    return accepted


# Konfirmasi pengumpulan; pesannya berbeda untuk pengumpulan ulang
def ask_submit(parent, is_resubmit):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Kumpulkan Ulang?" if is_resubmit else "Kumpulkan Tugas?"
    theme["confirm_message"] = (
        "Tugas sebelumnya akan diganti dengan file yang baru. "
        "Apakah Anda yakin ingin melanjutkan?"
        if is_resubmit
        else "Apakah Anda yakin ingin mengumpulkan tugas ini?"
    )
    theme["confirm_button"] = "Kumpulkan"
    return ask_confirm(parent, theme)


def notify_submitted(parent, title):
    show_notice(
        parent,
        SUCCESS_THEME,
        "Tugas Berhasil Dikumpulkan",
        f"Tugas {title} telah dikumpulkan.",
    )


def notify_invalid_file(parent, message):
    show_notice(parent, WARNING_THEME, "File Tidak Valid", message, "alert")


def notify_deadline_ended(parent):
    show_notice(
        parent,
        WARNING_THEME,
        "Deadline Berakhir",
        "Batas waktu pengumpulan tugas ini sudah berakhir.",
        "alert",
    )
