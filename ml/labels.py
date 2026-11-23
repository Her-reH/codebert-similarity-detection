
"""Central label mapping and score policy shared by inference and the UI."""

NOT_SIMILAR = 0
SIMILAR = 1
VERY_SIMILAR = 2

LABEL_NAMES = {
    NOT_SIMILAR: "Tidak Mirip",
    SIMILAR: "Mirip",
    VERY_SIMILAR: "Sangat Mirip",
}


# Rentang baca Nilai Kemiripan (persentase baris yang terdeteksi mirip).
# Kategori tetap ditentukan SVM; rentang ini hanya pemeriksa konsistensi.
BAND_TIDAK_MIRIP_BELOW = 30.0   # nilai < 30%        -> Tidak Mirip
BAND_SANGAT_MIRIP_FROM = 80.0   # nilai >= 80%       -> Sangat Mirip (30-79% -> Mirip)


def value_band(score):
    """Kategori menurut rentang Nilai Kemiripan: <30 Tidak Mirip, 30-79 Mirip, >=80 Sangat Mirip."""
    value = float(score)
    if value < BAND_TIDAK_MIRIP_BELOW:
        return NOT_SIMILAR
    if value < BAND_SANGAT_MIRIP_FROM:
        return SIMILAR
    return VERY_SIMILAR


def band_review_note(label, score):
    """Catatan tinjauan bila kategori SVM berbeda dengan rentang Nilai Kemiripan. Label tidak diubah."""
    band = value_band(score)
    if band == int(label):
        return None
    ranges = {NOT_SIMILAR: "di bawah 30%", SIMILAR: "30% hingga 79%", VERY_SIMILAR: "80% ke atas"}
    return (f"Nilai kemiripan {float(score):.2f}% termasuk rentang {LABEL_NAMES[band]} "
            f"({ranges[band]}), sedangkan kategori dari SVM adalah {LABEL_NAMES[int(label)]}. "
            "Periksa manual.")


def label_name(label):
    try:
        value = int(label)
    except (TypeError, ValueError):
        return "Tidak Diketahui"
    return LABEL_NAMES.get(value, "Tidak Diketahui")


def validate_label(label):
    try:
        value = int(label)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            f"Label harus berupa integer 0, 1, atau 2: {label!r}"
        ) from exc

    if value not in LABEL_NAMES:
        raise ValueError(f"Label di luar rentang 0, 1, 2: {value}")

    return value


REVIEW_LOW_COVERAGE = 30.0
REVIEW_HIGH_COVERAGE = 50.0


SHORT_SUBMISSION_NOTE = (
    "Salah satu file sangat pendek; kemiripan pada kode sependek ini sering "
    "terjadi secara wajar. Jangan disimpulkan tanpa pemeriksaan manual."
)


def evidence_review_flag(label, coverage_a, coverage_b, short=False):
    """Peringatan tinjauan manual. TIDAK mengubah kategori hasil SVM.

    Dipakai bila prediksi SVM dan bukti baris saling bertentangan, supaya dosen
    tahu pasangan mana yang perlu dibaca langsung.
    """
    label = validate_label(label)
    if short and label != NOT_SIMILAR:
        return SHORT_SUBMISSION_NOTE
    minimum = min(float(coverage_a), float(coverage_b))
    if label == VERY_SIMILAR and minimum < REVIEW_LOW_COVERAGE:
        return (
            "SVM memprediksi Sangat Mirip, tetapi cakupan baris salah satu file "
            f"di bawah {REVIEW_LOW_COVERAGE:.0f}%. Periksa manual: kemiripan bisa "
            "berupa struktur/semantik tanpa salinan baris."
        )
    if label == NOT_SIMILAR and minimum >= REVIEW_HIGH_COVERAGE:
        return (
            "SVM memprediksi Tidak Mirip, tetapi minimal "
            f"{REVIEW_HIGH_COVERAGE:.0f}% baris bermakna kedua file cocok. Periksa manual."
        )
    return None


# ---------------------------------------------------------------------------
# Jaring pengaman struktural (hanya menaikkan Tidak Mirip -> Mirip)
# ---------------------------------------------------------------------------
# Dikalibrasi pada data latih HF (593 pasangan negatif dan 799 positif dengan
# minimal 10 statement, termasuk augmentasi serangan): tuduhan palsu 1,2%
# (seluruhnya solusi independen algoritma klasik yang strukturnya konvergen),
# plagiat tertangkap 79%. Tidak dikalibrasi pada folder uji.
ESCALATION_MIN_LCS = 0.45          # LCS urutan statement (fitur line_lcs_similarity)
ESCALATION_MIN_COVERAGE_MAX = 60.0  # cakupan GST sisi terbesar (%)
ESCALATION_MIN_COVERAGE_MIN = 50.0  # cakupan GST sisi terkecil (%)
ESCALATION_MIN_STATEMENTS = 10      # kedua file minimal 10 statement non-import


def structural_escalation(svm_label, line_lcs, coverage_a, coverage_b, statements_a, statements_b):
    """Kembalikan (label_akhir, catatan). Tidak pernah menurunkan label SVM."""
    svm_label = validate_label(svm_label)
    if svm_label != NOT_SIMILAR:
        return svm_label, None
    high, low = max(coverage_a, coverage_b), min(coverage_a, coverage_b)
    if (line_lcs >= ESCALATION_MIN_LCS and high >= ESCALATION_MIN_COVERAGE_MAX
            and low >= ESCALATION_MIN_COVERAGE_MIN
            and min(statements_a, statements_b) >= ESCALATION_MIN_STATEMENTS):
        note = (
            "Dinaikkan dari Tidak Mirip (prediksi SVM) ke Mirip oleh bukti struktural: "
            f"LCS urutan statement {line_lcs:.2f}, cakupan baris {coverage_a:.0f}%/{coverage_b:.0f}%. "
            "Pola ini khas salinan yang disamarkan atau disalin sebagian. Periksa manual."
        )
        return SIMILAR, note
    return svm_label, None


# Jalur kedua: literal langka bersama (reimplementasi dengan konstanta/skema yang sama).
# Diukur pada folder uji versi lama dan audit: 0 dari 424 pasangan negatif terkena.
LITERAL_MIN_SHARED = 6
LITERAL_MIN_JACCARD = 0.25
LITERAL_MIN_LCS = 0.30
LITERAL_MIN_BATCH = 4


def literal_escalation(svm_label, shared_count, shared_jaccard, line_lcs, batch_size, examples=()):
    """Naikkan Tidak Mirip -> Mirip bila banyak literal khas hanya dipakai pasangan ini."""
    svm_label = validate_label(svm_label)
    if svm_label != NOT_SIMILAR or batch_size < LITERAL_MIN_BATCH:
        return svm_label, None
    if (shared_count >= LITERAL_MIN_SHARED and shared_jaccard >= LITERAL_MIN_JACCARD
            and line_lcs >= LITERAL_MIN_LCS):
        sample = ", ".join(repr(x) for x in list(examples)[:5])
        note = (
            "Dinaikkan dari Tidak Mirip (prediksi SVM) ke Mirip: kedua file memakai "
            f"{shared_count} literal khas yang tidak dipakai kiriman lain (mis. {sample}) "
            f"dengan urutan langkah serupa (LCS {line_lcs:.2f}). Pola ini khas kode yang "
            "ditulis ulang dari sumber yang sama. Periksa manual."
        )
        return SIMILAR, note
    return svm_label, None


# Jalur ketiga (naik ke Sangat Mirip): klon tipe 1/2 (Roy & Cordy, 2007).
# Setelah komentar/spasi dibuang dan setiap identifier, string, serta angka diganti
# penanda umum, urutan token kedua file IDENTIK. Artinya struktur dan logika sama
# persis; yang berbeda hanya nama, teks, atau angka. Diukur pada folder uji versi lama:
# semua pasangan berlabel Sangat Mirip = 1,00; Mirip maksimal 0,954; Tidak Mirip maksimal 0,765.
CLONE_MIN_RATIO = 0.99
CLONE_MIN_TOKENS = 100


def _clone_tokens(source):
    import io
    import keyword
    import tokenize

    skip = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT,
            tokenize.ENCODING, tokenize.ENDMARKER}
    out = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(source).readline):
            if tok.type in skip:
                continue
            if tok.type == tokenize.STRING:
                out.append("S")
            elif tok.type == tokenize.NUMBER:
                out.append("N")
            elif tok.type == tokenize.NAME and not keyword.iskeyword(tok.string):
                out.append("I")
            else:
                out.append(tok.string)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return out


def clone_token_ratio(source_a, source_b):
    """Kesamaan urutan token setelah identifier/string/angka diabstraksi (0..1), plus panjang minimum."""
    from difflib import SequenceMatcher

    a, b = _clone_tokens(source_a), _clone_tokens(source_b)
    if not a or not b:
        return 0.0, 0
    return SequenceMatcher(None, a, b, autojunk=False).ratio(), min(len(a), len(b))


def clone_escalation(label, source_a, source_b):
    """Naikkan Mirip -> Sangat Mirip bila kedua file klon tipe 1/2. Tidak pernah menurunkan label."""
    label = validate_label(label)
    if label != SIMILAR:
        return label, None
    ratio, tokens = clone_token_ratio(source_a, source_b)
    if ratio >= CLONE_MIN_RATIO and tokens >= CLONE_MIN_TOKENS:
        note = (
            "Dinaikkan dari Mirip ke Sangat Mirip: setelah nama variabel, teks string, dan angka "
            f"diabaikan, struktur kedua file identik (kesamaan token {ratio:.2f}). Perbedaannya hanya "
            "pada nama atau teks, logika dan urutan langkahnya sama persis. Periksa manual."
        )
        return VERY_SIMILAR, note
    return label, None
