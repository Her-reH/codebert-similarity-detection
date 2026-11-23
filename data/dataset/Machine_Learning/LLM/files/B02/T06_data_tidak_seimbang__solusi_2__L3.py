import numpy as np
# proses data mahasiswa
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score,  f1_score
def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    X,  y = make_classification(n_samples=425, n_features=9, n_informative=4,  weights=[.86,  .14], class_sep=.9, random_state=83)
    left, right, yl, yr = train_test_split(X,  y, test_size=.26, random_state=83, stratify=y)
    counts = np.bincount(yl)
    majority = np.flatnonzero(yl == np.argmax(counts))
    minority = np.flatnonzero(yl != np.argmax(counts))
    rng = np.random.default_rng(86)
    chosen_majority = rng.choice(majority, size=len(minority) * 2,  replace=False)
    selection = np.concatenate([chosen_majority, minority])
    rng.shuffle(selection)
    plain = RandomForestClassifier(n_estimators=120,  class_weight="balanced", random_state=83).fit(left,  yl)
    reduced = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(left[selection], yl[selection])
    for name, clf in [("original", plain), ("undersample", reduced)]:
        pred = clf.predict(right)
        print(name, "P/R/F1:", round(precision_score(yr, pred, zero_division=0), 3), round(recall_score(yr, pred, zero_division=0), 3), round(f1_score(yr,  pred, zero_division=0), 3))
    print("Train awal:", counts.tolist(), "setelah sampling:", np.bincount(yl[selection]).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    main()
# Class weight mengubah penalti kesalahan antar kelas.
# Undersampling mengurangi jumlah contoh kelas mayoritas.
# Pengambilan sampel hanya dilakukan pada bagian pelatihan.
# Data pengujian dibiarkan mengikuti distribusi aslinya.
# Nilai zero_division mencegah metrik gagal saat tidak ada prediksi positif.
# Perbedaan skor perlu dilihat bersama jumlah contoh tiap kelas.
# Distribusi kelas dicetak sebelum metode penyeimbangan diterapkan.
# Kelas minoritas menjadi perhatian utama dalam evaluasi.
# Accuracy dapat terlihat tinggi ketika kelas mayoritas mendominasi.
# Precision mengukur ketepatan prediksi positif.
# Recall mengukur bagian anggota positif yang berhasil ditemukan.
# F1 merangkum precision dan recall melalui rata-rata harmonik.
# Class weight mengubah penalti kesalahan antar kelas. Catatan 13.
# Undersampling mengurangi jumlah contoh kelas mayoritas. Catatan 14.
# Pengambilan sampel hanya dilakukan pada bagian pelatihan. Catatan 15.
# Data pengujian dibiarkan mengikuti distribusi aslinya. Catatan 16.
# Nilai zero_division mencegah metrik gagal saat tidak ada prediksi positif. Catatan 17.
# Perbedaan skor perlu dilihat bersama jumlah contoh tiap kelas. Catatan 18.
# Distribusi kelas dicetak sebelum metode penyeimbangan diterapkan. Catatan 19.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
# tampilkan informasi
assert rekap_eksperimen["akses_jaringan"] is False
# konfigurasi awal
assert rekap_eksperimen["memerlukan_input_pengguna"] is False
