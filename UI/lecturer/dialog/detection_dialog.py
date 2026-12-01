from UI.admin.dialog.themes import (
    DELETE_THEME,
    PRIMARY_THEME,
    WARNING_THEME,
)
from UI.lecturer.dialog.assignment_dialog import ask_confirm, show_notice


# Konfirmasi sebelum memulai perbandingan pertama kali
def ask_start_comparison(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Mulai Perbandingan?"
    theme["confirm_message"] = (
        "Apakah Anda yakin ingin memulai perbandingan source code " "untuk tugas ini?"
    )
    theme["confirm_button"] = "Bandingkan"
    return ask_confirm(parent, theme)


# Konfirmasi sebelum membandingkan ulang (hasil lama akan diganti)
def ask_recompare(parent):
    theme = dict(PRIMARY_THEME)
    theme["confirm_title"] = "Bandingkan Ulang?"
    theme["confirm_message"] = (
        "Hasil deteksi sebelumnya akan diganti dengan hasil perbandingan "
        "yang baru. Apakah Anda yakin ingin melanjutkan?"
    )
    theme["confirm_button"] = "Bandingkan Ulang"
    return ask_confirm(parent, theme)


# Kumpulan pemberitahuan bila halaman hasil atau perbandingan belum bisa dibuka, atau proses gagal
def notify_result_page_unavailable(parent):
    show_notice(
        parent,
        WARNING_THEME,
        "Halaman Belum Tersedia",
        "Halaman hasil deteksi kemiripan masih dalam pengerjaan.",
        "alert",
    )


def notify_comparison_unavailable(parent):
    show_notice(
        parent,
        WARNING_THEME,
        "Proses Belum Tersedia",
        "Proses perbandingan source code masih dalam pengerjaan.",
        "alert",
    )


def notify_comparison_failed(parent, message):
    show_notice(
        parent,
        DELETE_THEME,
        "Perbandingan Gagal",
        message or "Terjadi kesalahan saat proses perbandingan.",
        "alert",
    )