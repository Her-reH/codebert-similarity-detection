from PySide6.QtWidgets import QDialog

from UI.admin.dialog.confirm_dialog import ConfirmDialog
from UI.admin.dialog.notice_dialog import NoticeDialog
from UI.admin.dialog.themes import (
    DELETE_THEME,
    PRIMARY_THEME,
    SUCCESS_THEME,
)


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


# Kumpulan konfirmasi dan pemberitahuan untuk tambah, ubah, dan hapus tugas
def ask_add_assignment(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Tambah Tugas?"
    theme["confirm_message"] = "Apakah Anda yakin ingin menambahkan data tugas ini?"
    theme["confirm_button"] = "Tambah"

    return ask_confirm(parent, theme)


def ask_save_assignment(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Simpan Perubahan?"
    theme["confirm_message"] = (
        "Apakah Anda yakin ingin menyimpan perubahan data tugas ini?"
    )
    theme["confirm_button"] = "Simpan"

    return ask_confirm(parent, theme)


def ask_delete_assignment(parent, assignment_title):
    theme = dict(DELETE_THEME)
    theme["confirm_title"] = "Hapus Tugas?"
    theme["confirm_message"] = (
        f"Apakah Anda yakin ingin menghapus tugas {assignment_title}? "
        f"Data yang dihapus tidak dapat dikembalikan."
    )
    theme["confirm_button"] = "Hapus"

    return ask_confirm(parent, theme)


def notify_assignment_added(parent, assignment_title):
    show_notice(
        parent,
        SUCCESS_THEME,
        "Tugas Berhasil Ditambahkan",
        f"Tugas {assignment_title} telah ditambahkan.",
    )


def notify_assignment_updated(parent, assignment_title):
    show_notice(
        parent,
        SUCCESS_THEME,
        "Tugas Berhasil Diperbarui",
        f"Data tugas {assignment_title} telah diperbarui.",
    )


def notify_assignment_deleted(parent, assignment_title):
    show_notice(
        parent,
        DELETE_THEME,
        "Tugas Berhasil Dihapus",
        f"Tugas {assignment_title} telah dihapus.",
    )
