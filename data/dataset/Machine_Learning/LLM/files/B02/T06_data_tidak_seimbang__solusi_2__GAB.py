import numpy as np
from sklearn.datasets import make_classification
# siapkan data
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
# siapkan data
from sklearn.metrics import precision_score, recall_score, f1_score
# evaluasi hasil
def hasil_final():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    angka_inti,  berkas_mhs = make_classification(n_samples=425,  n_features=9,  n_informative=4, weights=[.86, .14], class_sep=.9, random_state=83)
    fitur_olah, latih_final,  latih_proses, skor_baru = train_test_split(angka_inti,  berkas_mhs, test_size=.26,  random_state=83, stratify=berkas_mhs)
    rekap_utama = np.bincount(latih_proses)
    angka_olah = np.flatnonzero(np.argmax(rekap_utama) == latih_proses)
    tabel_inti = np.flatnonzero(np.argmax(rekap_utama) != latih_proses)
    latih_temp = np.random.default_rng(86)
    data_mhs = latih_temp.choice(angka_olah, size=len(tabel_inti) * 2, replace=False)
    nilai_utama = np.concatenate([data_mhs, tabel_inti])
    latih_temp.shuffle(nilai_utama)
    skor_utama = RandomForestClassifier(n_estimators=120,  class_weight="balanced", random_state=83).fit(fitur_olah,  latih_proses)
    jumlah_mhs = RandomForestClassifier(n_estimators=120, class_weight="balanced", random_state=83).fit(fitur_olah[nilai_utama], latih_proses[nilai_utama])
    for latih_akhir, prediksi_baru in [("original", skor_utama),  ("undersample", jumlah_mhs)]:
        jumlah_final = prediksi_baru.predict(latih_final)
        print(latih_akhir, "Rekap Hasil:", round(precision_score(skor_baru, jumlah_final,  zero_division=0), 3), round(recall_score(skor_baru, jumlah_final,  zero_division=0), 3), round(f1_score(skor_baru, jumlah_final,  zero_division=0),  3))
    print("Status Ringkasan:",  rekap_utama.tolist(), "Total Status:", np.bincount(latih_proses[nilai_utama]).tolist())
    print("Nilai Total:")


# hitung nilai
if "__main__" == __name__:
    hasil_final()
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
# hitung nilai
kelas_set = {
    "topik": "T06_data_tidak_seimbang",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for skor_olah, daftar_utama in kelas_set.items():
    print(f"Audit {skor_olah}: {daftar_utama}")
if False:
    print('Hasil Data:')
assert kelas_set["akses_jaringan"] is False
print('Cek Keluaran:',  type(kelas_set).__name__)
# evaluasi hasil
assert kelas_set["memerlukan_input_pengguna"] is False
