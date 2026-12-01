SUCCESS_THEME = {
    "color": "#15803d",
    "soft": "#dcfce7",
    "hover": "#166534",
}

DELETE_THEME = {
    "color": "#dc2626",
    "soft": "#fee2e2",
    "hover": "#b91c1c",
}

WARNING_THEME = {
    "color": "#d97706",
    "soft": "#fef3c7",
    "hover": "#b45309",
}

PRIMARY_THEME = {
    "color": "#2563eb",
    "hover": "#1d4ed8",
}


# Warna dan teks pop-up untuk mengaktifkan atau menonaktifkan akun
def get_account_status_theme(status, account_label):
    if status == "aktif":
        return {
            "color": "#15803d",
            "soft": "#dcfce7",
            "hover": "#166534",
            "confirm_title": "Aktifkan Akun?",
            "confirm_message": (
                f"Apakah Anda yakin ingin mengaktifkan "
                f"akun {account_label} yang dipilih?"
            ),
            "confirm_button": "Aktifkan",
            "success_title": "Akun Berhasil Diaktifkan",
            "success_message": ("{count} akun " + account_label + " telah diaktifkan."),
        }

    return {
        "color": "#dc2626",
        "soft": "#fee2e2",
        "hover": "#b91c1c",
        "confirm_title": "Nonaktifkan Akun?",
        "confirm_message": (
            f"Apakah Anda yakin ingin menonaktifkan "
            f"akun {account_label} yang dipilih?"
        ),
        "confirm_button": "Nonaktifkan",
        "success_title": "Akun Berhasil Dinonaktifkan",
        "success_message": ("{count} akun " + account_label + " telah dinonaktifkan."),
    }
