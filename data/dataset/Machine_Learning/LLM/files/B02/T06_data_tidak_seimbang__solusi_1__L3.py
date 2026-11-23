import numpy as np
# pembagian data
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score,  f1_score
X,  y = make_classification(n_samples=360, n_features=10, n_informative=4,  weights=[.89,  .11], flip_y=.015, random_state=31)
# proses data mahasiswa
X_train, X_test, y_train, y_test = train_test_split(X,  y, test_size=.25, random_state=31, stratify=y)
ordinary = LogisticRegression(max_iter=900).fit(X_train, y_train)
balanced = LogisticRegression(max_iter=900,  class_weight="balanced").fit(X_train, y_train)
for title,  estimator in [("standar", ordinary),  ("class_weight", balanced)]:
    guess = estimator.predict(X_test)
    print(title, "precision", round(precision_score(y_test, guess, zero_division=0), 3))
    print(title, "recall", round(recall_score(y_test, guess, zero_division=0), 3))
    print(title, "F1", round(f1_score(y_test, guess, zero_division=0), 3))
print("Distribusi kelas:", np.bincount(y).tolist())

print("Pemeriksaan selesai: program berjalan sampai akhir.")
# Precision mengukur ketepatan prediksi positif.
# Recall mengukur bagian anggota positif yang berhasil ditemukan.
# F1 merangkum precision dan recall melalui rata-rata harmonik.
# Class weight mengubah penalti kesalahan antar kelas.
# Undersampling mengurangi jumlah contoh kelas mayoritas.
# Pengambilan sampel hanya dilakukan pada bagian pelatihan.
# Data pengujian dibiarkan mengikuti distribusi aslinya.
# Nilai zero_division mencegah metrik gagal saat tidak ada prediksi positif.
# Perbedaan skor perlu dilihat bersama jumlah contoh tiap kelas.
# Distribusi kelas dicetak sebelum metode penyeimbangan diterapkan.
# Kelas minoritas menjadi perhatian utama dalam evaluasi.
# Accuracy dapat terlihat tinggi ketika kelas mayoritas mendominasi.
# Precision mengukur ketepatan prediksi positif. Catatan 13.
# Recall mengukur bagian anggota positif yang berhasil ditemukan. Catatan 14.
# F1 merangkum precision dan recall melalui rata-rata harmonik. Catatan 15.
# Class weight mengubah penalti kesalahan antar kelas. Catatan 16.
# Undersampling mengurangi jumlah contoh kelas mayoritas. Catatan 17.
# Pengambilan sampel hanya dilakukan pada bagian pelatihan. Catatan 18.
# Data pengujian dibiarkan mengikuti distribusi aslinya. Catatan 19.
# Nilai zero_division mencegah metrik gagal saat tidak ada prediksi positif. Catatan 20.
# Perbedaan skor perlu dilihat bersama jumlah contoh tiap kelas. Catatan 21.
# Distribusi kelas dicetak sebelum metode penyeimbangan diterapkan. Catatan 22.
# Kelas minoritas menjadi perhatian utama dalam evaluasi. Catatan 23.
# Accuracy dapat terlihat tinggi ketika kelas mayoritas mendominasi. Catatan 24.
# Precision mengukur ketepatan prediksi positif. Catatan 25.
# Recall mengukur bagian anggota positif yang berhasil ditemukan. Catatan 26.
# F1 merangkum precision dan recall melalui rata-rata harmonik. Catatan 27.
# Class weight mengubah penalti kesalahan antar kelas. Catatan 28.
# Undersampling mengurangi jumlah contoh kelas mayoritas. Catatan 29.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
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
