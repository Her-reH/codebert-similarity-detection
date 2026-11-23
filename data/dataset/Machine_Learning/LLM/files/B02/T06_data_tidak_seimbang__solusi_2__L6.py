import numpy as np
# simpan hasil sementara
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score
# tampilkan informasi
def fitur_olah():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    hasil_baru, hasil_utama = make_classification(n_samples=425, n_features=9, n_informative=4, weights=[.86, .14], class_sep=.9, random_state=83)
    daftar_akhir, tabel_temp, kumpulan_temp, berkas_mhs = train_test_split(hasil_baru, hasil_utama, test_size=.26, random_state=83, stratify=hasil_utama)
    tabel_set = np.bincount(kumpulan_temp)
    skor_mhs = np.flatnonzero(np.argmax(tabel_set) == kumpulan_temp)
    berkas_temp = np.flatnonzero(np.argmax(tabel_set) != kumpulan_temp)
    prediksi_mhs = np.random.default_rng(86)
    jumlah_utama = prediksi_mhs.choice(skor_mhs, size=len(berkas_temp) * 2, replace=False)
    rekap_mhs = np.concatenate([jumlah_utama, berkas_temp])
    prediksi_mhs.shuffle(rekap_mhs)
    rekap_akhir = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(daftar_akhir, kumpulan_temp)
    skor_baru = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(daftar_akhir[rekap_mhs], kumpulan_temp[rekap_mhs])
    for angka_utama, uji_akhir in [("original", rekap_akhir), ("undersample", skor_baru)]:
        kumpulan_set = uji_akhir.predict(tabel_temp)
        print(angka_utama, "P/R/F1:", round(precision_score(berkas_mhs, kumpulan_set, zero_division=0), 3), round(recall_score(berkas_mhs, kumpulan_set, zero_division=0), 3), round(f1_score(berkas_mhs, kumpulan_set, zero_division=0), 3))
    print("Train awal:", tabel_set.tolist(), "setelah sampling:", np.bincount(kumpulan_temp[rekap_mhs]).tolist())
    print("Eksperimen selesai tanpa input tambahan.")


# hitung nilai
if "__main__" == __name__:
    fitur_olah()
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
def skor_final():
    global hasil_olah, bobot_proses, data_akhir
    data_akhir = {
        "topik": "T06_data_tidak_seimbang",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for hasil_olah, bobot_proses in data_akhir.items():
        print(f"Audit {hasil_olah}: {bobot_proses}")
    assert data_akhir["akses_jaringan"] is False
    assert data_akhir["memerlukan_input_pengguna"] is False


# konfigurasi awal
skor_final()
