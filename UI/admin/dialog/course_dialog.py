from PySide6.QtWidgets import QDialog

from UI.admin.dialog.confirm_dialog import ConfirmDialog
from UI.admin.dialog.notice_dialog import NoticeDialog
from UI.admin.dialog.themes import (
    DELETE_THEME,
    PRIMARY_THEME,
    SUCCESS_THEME,
    WARNING_THEME,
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


# Kumpulan konfirmasi dan pemberitahuan untuk tambah, ubah, dan hapus mata kuliah
def ask_add_course(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Tambah Mata Kuliah?"
    theme["confirm_message"] = (
        "Apakah Anda yakin ingin menambahkan data mata kuliah ini?"
    )
    theme["confirm_button"] = "Tambah"

    return ask_confirm(parent, theme)


def ask_save_course(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Simpan Perubahan?"
    theme["confirm_message"] = (
        "Apakah Anda yakin ingin menyimpan perubahan data mata kuliah ini?"
    )
    theme["confirm_button"] = "Simpan"

    return ask_confirm(parent, theme)


def ask_delete_course(parent, course_name):
    theme = dict(DELETE_THEME)
    theme["confirm_title"] = "Hapus Mata Kuliah?"
    theme["confirm_message"] = (
        f"Apakah Anda yakin ingin menghapus mata kuliah "
        f"{course_name}? Data yang dihapus tidak dapat dikembalikan."
    )
    theme["confirm_button"] = "Hapus"

    return ask_confirm(parent, theme)


def notify_course_added(parent, course_name):
    show_notice(
        parent,
        SUCCESS_THEME,
        "Mata Kuliah Berhasil Ditambahkan",
        f"Mata kuliah {course_name} telah ditambahkan.",
    )


def notify_course_updated(parent, course_name):
    show_notice(
        parent,
        SUCCESS_THEME,
        "Mata Kuliah Berhasil Diperbarui",
        f"Data mata kuliah {course_name} telah diperbarui.",
    )


def notify_course_deleted(parent, course_name):
    show_notice(
        parent,
        DELETE_THEME,
        "Mata Kuliah Berhasil Dihapus",
        f"Mata kuliah {course_name} telah dihapus.",
    )


# Peringatan bila mata kuliah tidak bisa dihapus karena masih dipakai
def notify_course_in_use(parent):
    show_notice(
        parent,
        WARNING_THEME,
        "Mata Kuliah Tidak Dapat Dihapus",
        "Mata kuliah ini masih memiliki data tugas.",
        "alert",
    )
