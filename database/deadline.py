from datetime import datetime

MONTH_NAMES = [
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]

# Format deadline yang disimpan di database
STORED_FORMAT = "%Y-%m-%d %H:%M"
# Jam bawaan bila deadline hanya berisi tanggal
DEFAULT_TIME = "23:59"


# Melengkapi deadline yang hanya berisi tanggal dengan jam 23:59
def normalize(deadline):
    text = (deadline or "").strip()
    if len(text) == 10:
        text = f"{text} {DEFAULT_TIME}"
    return text[:16]


def now_text(now=None):
    return (now or datetime.now()).strftime(STORED_FORMAT)


# Tugas masih aktif bila deadline belum lewat (perbandingan teks berformat tetap)
def is_active(deadline, now=None):
    return normalize(deadline) >= now_text(now)


# Memisahkan deadline menjadi bagian tanggal dan jam
def split(deadline):
    text = normalize(deadline)
    return text[:10], text[11:16]


def join(date_text, time_text):
    return f"{date_text} {time_text}"


def format_deadline(deadline):
    date_text, time_text = split(deadline)
    year, month, day = date_text.split("-")
    return f"{int(day)} {MONTH_NAMES[int(month) - 1]} {year}, {time_text.replace(':', '.')}"
