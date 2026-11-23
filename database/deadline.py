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

STORED_FORMAT = "%Y-%m-%d %H:%M"
DEFAULT_TIME = "23:59"


def normalize(deadline):
    text = (deadline or "").strip()
    if len(text) == 10:
        text = f"{text} {DEFAULT_TIME}"
    return text[:16]


def now_text(now=None):
    return (now or datetime.now()).strftime(STORED_FORMAT)


def is_active(deadline, now=None):
    return normalize(deadline) >= now_text(now)


def split(deadline):
    text = normalize(deadline)
    return text[:10], text[11:16]


def join(date_text, time_text):
    return f"{date_text} {time_text}"


def format_deadline(deadline):
    date_text, time_text = split(deadline)
    year, month, day = date_text.split("-")
    return f"{int(day)} {MONTH_NAMES[int(month) - 1]} {year}, {time_text.replace(':', '.')}"
