# Penjaga input kiriman mahasiswa dan dukungan kode template dosen.
from __future__ import annotations

from dataclasses import dataclass, field

# Batas ukuran file; file yang lebih besar ditolak dan perlu diperiksa manual
MAX_CHARS = 300_000        # ~6.000 baris kode normal; lebih besar ditinjau manual
MAX_LINES = 8_000
# File dengan statement kurang dari 5 ditandai pendek
MIN_STATEMENTS = 5         # di bawah ini kemiripan tidak dapat disimpulkan dengan aman
MAX_CONTROL_RATIO = 0.005  # proporsi karakter kontrol yang masih dianggap teks

# Alasan penolakan kiriman yang ditampilkan ke dosen
REASONS = {
    "kosong": "File kosong atau hanya berisi spasi.",
    "tanpa_kode": "File tidak berisi kode (hanya komentar/docstring).",
    "biner": "File bukan teks (terdeteksi karakter biner).",
    "terlalu_besar": f"File melebihi batas ukuran ({MAX_CHARS:,} karakter / {MAX_LINES:,} baris); periksa manual.",
    "hanya_template": "Setelah kode template dosen dikeluarkan, tidak ada kode tersisa.",
    "tidak_terbaca": "File tidak dapat dibaca.",
}


class SubmissionIssue(ValueError):
    # Kiriman tidak dapat dinilai; ``code`` adalah kunci di REASONS.

    def __init__(self, code, detail=None):
        self.code = code
        message = REASONS.get(code, code)
        super().__init__(f"{message} {detail}".strip() if detail else message)


# Hasil validasi satu kiriman: teks asli untuk tampilan dan teks analisis untuk model
@dataclass
class CheckedSource:
    text: str                      # source ternormalisasi (dipakai untuk bukti/tampilan)
    analysis_text: str             # source setelah template dikeluarkan (dipakai model)
    statements: int
    short: bool
    template_lines_removed: int = 0
    notes: list = field(default_factory=list)
    corpus_lines_removed: int = 0
    whole_class: bool = False


# Menyeragamkan teks: buang BOM dan samakan karakter baris baru
def normalize_source(text) -> str:
    if text is None:
        raise SubmissionIssue("kosong")
    if isinstance(text, bytes):
        text = decode_bytes(text)
    text = str(text)
    if text.startswith("﻿"):
        text = text[1:]
    return text.replace("\r\n", "\n").replace("\r", "\n")


# Membaca isi file dengan beberapa encoding; file berisi byte nol dianggap biner
def decode_bytes(raw: bytes) -> str:
    if b"\x00" in raw[:8192]:
        raise SubmissionIssue("biner")
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1")


def _control_ratio(text: str) -> float:
    if not text:
        return 0.0
    sample = text[:200_000]
    bad = sum(1 for ch in sample if ord(ch) < 32 and ch not in "\t\n\f\v")
    return bad / len(sample)



# Membuat daftar statement dari kode template dosen
def template_signatures(template_sources) -> frozenset:
    from ml.linecover import evidence_statements

    signatures = set()
    for source in template_sources or ():
        try:
            text = normalize_source(source)
        except SubmissionIssue:
            continue
        for item in evidence_statements(text):
            # Statement informatif dicocokkan setelah normalisasi identifier
            # (mahasiswa sering mengganti nama variabel di kerangka). Statement
            # pendek/generik hanya dicocokkan bila tokennya persis sama, agar kode
            # mahasiswa yang kebetulan berbentuk "x = y" tidak ikut terhapus.
            if item.is_import or item.informative >= 3:
                signatures.add(item.signature)
            else:
                signatures.add(RAW_PREFIX + "\x1f".join(item.raw))
    return frozenset(signatures)


RAW_PREFIX = "RAW|"


def _matches_template(item, signatures) -> bool:
    return item.signature in signatures or (RAW_PREFIX + "\x1f".join(item.raw)) in signatures


# Menghapus baris yang sama dengan template dosen sebelum dianalisis
def strip_template(source: str, signatures) -> tuple[str, int]:
    if not signatures:
        return source, 0
    from ml.linecover import evidence_statements

    lines = source.split("\n")
    drop: set[int] = set()
    for item in evidence_statements(source):
        if _matches_template(item, signatures):
            if item.is_import:
                # Satu baris bisa memuat beberapa nama import; buang baris hanya bila
                # semua nama pada baris itu berasal dari template.
                continue
            drop.update(range(item.start, item.end + 1))
    import_lines: dict[int, list[bool]] = {}
    for item in evidence_statements(source):
        if item.is_import:
            import_lines.setdefault(item.start, []).append(item.signature in signatures)
    for line, flags in import_lines.items():
        if flags and all(flags):
            drop.add(line)
    kept = [text for number, text in enumerate(lines, 1) if number not in drop]
    return "\n".join(kept), len(drop)



# Validasi kiriman: tidak kosong, bukan biner, tidak terlalu besar, dan berisi kode
def check_source(text, template_sigs=None) -> CheckedSource:
    from ml.linecover import evidence_statements

    text = normalize_source(text)
    if not text.strip():
        raise SubmissionIssue("kosong")
    if "\x00" in text or _control_ratio(text) > MAX_CONTROL_RATIO:
        raise SubmissionIssue("biner")
    if len(text) > MAX_CHARS or text.count("\n") + 1 > MAX_LINES:
        raise SubmissionIssue("terlalu_besar")

    statements = evidence_statements(text)
    if not statements:
        raise SubmissionIssue("tanpa_kode")

    analysis_text, removed = strip_template(text, template_sigs)
    notes = []
    if removed:
        analysis_statements = evidence_statements(analysis_text)
        if not analysis_statements:
            raise SubmissionIssue("hanya_template")
        notes.append(f"{removed} baris template dosen dikeluarkan dari analisis.")
    else:
        analysis_statements = statements

    body = [item for item in analysis_statements if not item.is_import]
    short = len(body) < MIN_STATEMENTS
    if short:
        notes.append(f"Hanya {len(body)} statement kode (di luar import/template).")
    return CheckedSource(text, analysis_text, len(body), short, removed, notes)


# Penyaringan kode umum kelas baru dipakai bila ada minimal 4 kiriman
MIN_BATCH_FOR_CORPUS_FILTER = 4
WHOLE_CLASS_NOTE = (
    "Hampir seluruh kode file ini sama dengan mayoritas kelas; analisis memakai "
    "kode utuh. Periksa kemungkinan kebocoran jawaban ke banyak mahasiswa."
)


# Mengeluarkan baris yang dipakai mayoritas kelas dari teks analisis
def apply_corpus_filter(checked: CheckedSource, common_signatures, batch_size: int) -> CheckedSource:
    if batch_size < MIN_BATCH_FOR_CORPUS_FILTER or not common_signatures:
        return checked
    from ml.linecover import evidence_statements

    stripped, removed = strip_template(checked.analysis_text, common_signatures)
    if not removed:
        return checked
    body = [item for item in evidence_statements(stripped) if not item.is_import]
    if not body:
        checked.notes.append(WHOLE_CLASS_NOTE)
        checked.whole_class = True
        return checked
    checked.analysis_text = stripped
    checked.corpus_lines_removed = removed
    return checked
