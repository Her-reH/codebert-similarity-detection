# Penulisan ulang: nama lokal dan teks keluaran diubah; logika serta parameter sumber dipertahankan.
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score

def ulang_2_06():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    ulang_2_01, ulang_2_16 = make_classification(n_samples=425, n_features=9, n_informative=4, weights=[0.86, 0.14], class_sep=0.9, random_state=83)
    ulang_2_05, ulang_2_13, ulang_2_17, ulang_2_18 = train_test_split(ulang_2_01, ulang_2_16, test_size=0.26, random_state=83, stratify=ulang_2_16)
    ulang_2_04 = np.bincount(ulang_2_17)
    ulang_2_07 = np.flatnonzero(ulang_2_17 == np.argmax(ulang_2_04))
    ulang_2_08 = np.flatnonzero(ulang_2_17 != np.argmax(ulang_2_04))
    ulang_2_14 = np.random.default_rng(86)
    ulang_2_02 = ulang_2_14.choice(ulang_2_07, size=len(ulang_2_08) * 2, replace=False)
    ulang_2_15 = np.concatenate([ulang_2_02, ulang_2_08])
    ulang_2_14.shuffle(ulang_2_15)
    ulang_2_10 = RandomForestClassifier(n_estimators=120, class_weight='balanced', random_state=83).fit(ulang_2_05, ulang_2_17)
    ulang_2_12 = RandomForestClassifier(n_estimators=120, class_weight='balanced', random_state=83).fit(ulang_2_05[ulang_2_15], ulang_2_17[ulang_2_15])
    for ulang_2_09, ulang_2_03 in [('original', ulang_2_10), ('undersample', ulang_2_12)]:
        ulang_2_11 = ulang_2_03.predict(ulang_2_13)
        print(ulang_2_09, 'Alternatif: P/R/F1:', round(precision_score(ulang_2_18, ulang_2_11, zero_division=0), 3), round(recall_score(ulang_2_18, ulang_2_11, zero_division=0), 3), round(f1_score(ulang_2_18, ulang_2_11, zero_division=0), 3))
    print('Alternatif: Train awal:', ulang_2_04.tolist(), 'Alternatif: setelah sampling:', np.bincount(ulang_2_17[ulang_2_15]).tolist())
    print('Alternatif: Eksperimen selesai tanpa input tambahan.')
if __name__ == '__main__':
    ulang_2_06()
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
# Metrik precision, recall, dan F1 diperiksa karena proporsi kelas tidak seimbang.

# Rekap eksperimen untuk pemeriksaan dataset.
rekap_alternatif = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "tulis_ulang_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_alternatif.items():
    print(f"Audit alternatif {keterangan}: {nilai}")
assert rekap_alternatif["akses_jaringan"] is False
assert rekap_alternatif["memerlukan_input_pengguna"] is False
