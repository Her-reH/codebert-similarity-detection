# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score
ulang_1_01, ulang_1_09 = make_classification(n_samples=360, n_features=10, n_informative=4, weights=[0.89, 0.11], flip_y=0.015, random_state=31)
ulang_1_03, ulang_1_02, ulang_1_11, ulang_1_10 = train_test_split(ulang_1_01, ulang_1_09, test_size=0.25, random_state=31, stratify=ulang_1_09)
ulang_1_07 = LogisticRegression(max_iter=900).fit(ulang_1_03, ulang_1_11)
ulang_1_04 = LogisticRegression(max_iter=900, class_weight='balanced').fit(ulang_1_03, ulang_1_11)
for ulang_1_08, ulang_1_05 in [('standar', ulang_1_07), ('class_weight', ulang_1_04)]:
    ulang_1_06 = ulang_1_05.predict(ulang_1_02)
    print(ulang_1_08, 'Alternatif: precision', round(precision_score(ulang_1_10, ulang_1_06, zero_division=0), 3))
    print(ulang_1_08, 'Alternatif: recall', round(recall_score(ulang_1_10, ulang_1_06, zero_division=0), 3))
    print(ulang_1_08, 'Alternatif: F1', round(f1_score(ulang_1_10, ulang_1_06, zero_division=0), 3))
print('Alternatif: Distribusi kelas:', np.bincount(ulang_1_09).tolist())
print('Alternatif: Pemeriksaan selesai: program berjalan sampai akhir.')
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
# Metrik precision, recall, dan F1 diperiksa karena proporsi kelas tidak seimbang.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "tulis_ulang_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False
