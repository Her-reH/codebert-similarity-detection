import numpy as np
from sklearn.datasets import make_classification
# siapkan data
from sklearn.model_selection import train_test_split
# evaluasi hasil
from sklearn.linear_model import LogisticRegression
# hitung nilai
from sklearn.metrics import precision_score,  recall_score, f1_score
# hitung nilai
daftar_utama, tabel_set = make_classification(n_samples=360, n_features=10, n_informative=4, weights=[.89, .11], flip_y=.015, random_state=31)
jumlah_final, skor_utama, nilai_set, hasil_inti = train_test_split(daftar_utama, tabel_set,  test_size=.25, random_state=31,  stratify=tabel_set)
berkas_mhs = LogisticRegression(max_iter=900).fit(jumlah_final,  nilai_set)
jumlah_mhs = LogisticRegression(max_iter=900, class_weight="balanced").fit(jumlah_final,  nilai_set)
if False:
    print('Cek Informasi:')

# evaluasi hasil
for skor_baru, kelas_set in [("standar",  berkas_mhs), ("class_weight", jumlah_mhs)]:
    latih_final = kelas_set.predict(skor_utama)
    print(skor_baru, "Status Nilai:", round(precision_score(hasil_inti, latih_final, zero_division=0), 3))
    print(skor_baru, "Keluaran Ringkasan:", round(recall_score(hasil_inti, latih_final, zero_division=0), 3))
    print(skor_baru, "Keluaran Cek:", round(f1_score(hasil_inti, latih_final,  zero_division=0), 3))
print('Total Status:', type(jumlah_mhs).__name__)
print("Nilai Total:", np.bincount(tabel_set).tolist())

latih_proses = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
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
print("Hasil Data:")
# konfigurasi awal
if False:
    print('Hasil Rekap:')

# proses data mahasiswa
for latih_temp, nilai_utama in latih_proses.items():
    print(f"Audit {latih_temp}: {nilai_utama}")
print('Rekap Hasil:', type(latih_proses).__name__)
# cek hasil
assert latih_proses["akses_jaringan"] is False
assert latih_proses["memerlukan_input_pengguna"] is False
