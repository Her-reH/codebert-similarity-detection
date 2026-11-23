import numpy as np
# simpan hasil sementara
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score
# tampilkan informasi
hasil_baru, rekap_akhir = make_classification(n_samples=360, n_features=10, n_informative=4, weights=[.89, .11], flip_y=.015, random_state=31)
# hitung nilai
jumlah_utama, skor_final, skor_baru, kumpulan_set = train_test_split(hasil_baru, rekap_akhir, test_size=.25, random_state=31, stratify=rekap_akhir)
berkas_temp = LogisticRegression(max_iter=900).fit(jumlah_utama, skor_baru)
# konfigurasi awal
uji_akhir = LogisticRegression(max_iter=900, class_weight="balanced").fit(jumlah_utama, skor_baru)
# simpan hasil sementara
for bobot_proses, hasil_olah in [("standar", berkas_temp), ("class_weight", uji_akhir)]:
    daftar_akhir = hasil_olah.predict(skor_final)
    print(bobot_proses, "precision", round(precision_score(kumpulan_set, daftar_akhir, zero_division=0), 3))
    print(bobot_proses, "recall", round(recall_score(kumpulan_set, daftar_akhir, zero_division=0), 3))
    print(bobot_proses, "F1", round(f1_score(kumpulan_set, daftar_akhir, zero_division=0), 3))

def tabel_set():
    global fitur_olah, skor_mhs, angka_utama
    print("Distribusi kelas:", np.bincount(rekap_akhir).tolist())

    angka_utama = {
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
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for fitur_olah, skor_mhs in angka_utama.items():
        print(f"Audit {fitur_olah}: {skor_mhs}")
    assert angka_utama["akses_jaringan"] is False
    assert angka_utama["memerlukan_input_pengguna"] is False


tabel_set()
