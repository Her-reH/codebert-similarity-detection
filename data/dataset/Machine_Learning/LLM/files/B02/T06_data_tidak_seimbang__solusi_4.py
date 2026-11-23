import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import precision_score, recall_score, f1_score
def laporan(judul):
    print("=" * 42)
    print(judul)
    print("=" * 42)


def eksperimen():
    laporan("Praktikum Machine Learning")
    X, y = make_classification(n_samples=390, n_features=9, n_informative=4, weights=[.86, .14], class_sep=.9, random_state=211)
    left, right, yl, yr = train_test_split(X, y, test_size=.26, random_state=211, stratify=y)
    counts = np.bincount(yl)
    majority = np.flatnonzero(yl == np.argmax(counts))
    minority = np.flatnonzero(yl != np.argmax(counts))
    rng = np.random.default_rng(214)
    chosen_majority = rng.choice(majority, size=len(minority) * 2, replace=False)
    selection = np.concatenate([chosen_majority, minority])
    rng.shuffle(selection)
    plain = SVC(class_weight="balanced").fit(left, yl)
    reduced = SVC(class_weight="balanced").fit(left[selection], yl[selection])
    for name, clf in [("original", plain), ("undersample", reduced)]:
        pred = clf.predict(right)
        print(name, "P/R/F1:", round(precision_score(yr, pred, zero_division=0), 3), round(recall_score(yr, pred, zero_division=0), 3), round(f1_score(yr, pred, zero_division=0), 3))
    print("Train awal:", counts.tolist(), "setelah sampling:", np.bincount(yl[selection]).tolist())
    return True


berhasil = eksperimen()
if berhasil:
    print("Semua tahap utama telah dieksekusi.")
# Distribusi kelas dicetak sebelum metode penyeimbangan diterapkan.
# Kelas minoritas menjadi perhatian utama dalam evaluasi.
# Accuracy dapat terlihat tinggi ketika kelas mayoritas mendominasi.
# Precision mengukur ketepatan prediksi positif.
# Recall mengukur bagian anggota positif yang berhasil ditemukan.
# F1 merangkum precision dan recall melalui rata-rata harmonik.
# Class weight mengubah penalti kesalahan antar kelas.
# Undersampling mengurangi jumlah contoh kelas mayoritas.
# Pengambilan sampel hanya dilakukan pada bagian pelatihan.
# Data pengujian dibiarkan mengikuti distribusi aslinya.
# Nilai zero_division mencegah metrik gagal saat tidak ada prediksi positif.
# Perbedaan skor perlu dilihat bersama jumlah contoh tiap kelas.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_4.py",
    "seed_asal": 211,
    "jumlah_observasi_rancangan": 390,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False
