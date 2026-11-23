import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score
def jumlah_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    uji_inti, skor_akhir = make_classification(n_samples=425, n_features=9, n_informative=4, weights=[.86, .14], class_sep=.9, random_state=83)
    jumlah_proses, hasil_akhir, prediksi_final, nilai_set = train_test_split(uji_inti, skor_akhir, test_size=.26, random_state=83, stratify=skor_akhir)
    prediksi_inti = np.bincount(prediksi_final)
    uji_proses = np.flatnonzero(prediksi_final == np.argmax(prediksi_inti))
    data_set = np.flatnonzero(prediksi_final != np.argmax(prediksi_inti))
    fitur_set = np.random.default_rng(86)
    nilai_proses = fitur_set.choice(uji_proses, size=len(data_set) * 2, replace=False)
    kumpulan_proses = np.concatenate([nilai_proses, data_set])
    fitur_set.shuffle(kumpulan_proses)
    skor_temp = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(jumlah_proses, prediksi_final)
    nilai_mhs = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(jumlah_proses[kumpulan_proses], prediksi_final[kumpulan_proses])
    for kelas_proses, angka_set in [("original", skor_temp), ("undersample", nilai_mhs)]:
        prediksi_proses = angka_set.predict(hasil_akhir)
        print(kelas_proses, "P/R/F1:", round(precision_score(nilai_set, prediksi_proses, zero_division=0), 3), round(recall_score(nilai_set, prediksi_proses, zero_division=0), 3), round(f1_score(nilai_set, prediksi_proses, zero_division=0), 3))
    print("Train awal:", prediksi_inti.tolist(), "setelah sampling:", np.bincount(prediksi_final[kumpulan_proses]).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    jumlah_inti()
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
latih_final = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for kumpulan_set, skor_set in latih_final.items():
    print(f"Audit {kumpulan_set}: {skor_set}")
assert latih_final["akses_jaringan"] is False
assert latih_final["memerlukan_input_pengguna"] is False
