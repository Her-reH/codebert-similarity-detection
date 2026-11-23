# konfigurasi awal
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
# bagian pelatihan model
from sklearn.preprocessing import StandardScaler
# cek hasil
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def jumlah_inti():
    uji_proses = np.random.default_rng(89)
    kumpulan_temp = 760
    uji_inti = uji_proses.integers(6, 15, kumpulan_temp)
    skor_utama = uji_proses.gamma(2.8, 2.1, kumpulan_temp)
    data_baru = uji_proses.uniform(1, 28, kumpulan_temp)
    nilai_akhir = uji_proses.normal(71, 11.0, kumpulan_temp)
    tabel_olah = uji_proses.normal(74, 12, kumpulan_temp)
    fitur_akhir = uji_proses.integers(0, 2, kumpulan_temp)
    angka_akhir = 0.10 * nilai_akhir + 0.24 * skor_utama - 0.30 * data_baru + 0.16 * tabel_olah - 0.55 * uji_inti + 2.2 * fitur_akhir
    angka_olah = 1 / (1 + np.exp(-((angka_akhir - 12.0) / 5.8)))
    hasil_mhs = uji_proses.binomial(1, angka_olah)
    bobot_final = pd.DataFrame({"semester": uji_inti, "jam_belajar": skor_utama, "absen": data_baru,
                         "nilai_masuk": nilai_akhir, "nilai_praktik": tabel_olah, "organisasi": fitur_akhir,
                         "lulus": hasil_mhs})
    prediksi_set = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
    prediksi_utama = bobot_final[prediksi_set]
    kumpulan_inti = bobot_final["lulus"]
    kumpulan_mhs, uji_utama, daftar_proses, rekap_final = train_test_split(
        prediksi_utama, kumpulan_inti, test_size=0.22, random_state=89, stratify=kumpulan_inti
    )
    bobot_akhir = StandardScaler()
    data_temp = bobot_akhir.fit_transform(kumpulan_mhs)
    daftar_mhs = bobot_akhir.transform(uji_utama)
    skor_proses = LogisticRegression(C=1.2, max_iter=1200, class_weight="balanced")
    skor_proses.fit(data_temp, daftar_proses)
    latih_set = skor_proses.predict(daftar_mhs)
    latih_temp = skor_proses.predict_proba(daftar_mhs)[:, 1]
    print("=== PREDIKSI KELULUSAN MAHASISWA ===")
    print("Jumlah responden sintetis:", len(bobot_final))
    print("Distribusi kelas:", kumpulan_inti.value_counts().sort_index().to_dict())
    print("Akurasi:", round(accuracy_score(rekap_final, latih_set), 4))
    print("Confusion matrix:\n", confusion_matrix(rekap_final, latih_set))
    print("Laporan klasifikasi:\n", classification_report(rekap_final, latih_set, zero_division=0))
    print("Rata-rata probabilitas lulus:", round(float(latih_temp.mean()), 4))
    bobot_olah = pd.Series(skor_proses.coef_[0], index=prediksi_set).sort_values(key=abs, ascending=False)
    print("Koefisien berdasarkan pengaruh absolut:\n", bobot_olah.round(3).to_string())
    uji_akhir = pd.DataFrame([{
        "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
        "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
    }], columns=prediksi_set)
    hasil_akhir = bobot_akhir.transform(uji_akhir)
    data_mhs = int(skor_proses.predict(hasil_akhir)[0])
    bobot_proses = float(skor_proses.predict_proba(hasil_akhir)[0, 1])
    print("Prediksi mahasiswa baru:", "LULUS" if data_mhs else "BELUM LULUS")
    print("Probabilitas lulus mahasiswa baru:", round(bobot_proses, 4))
    print("Jumlah fitur yang digunakan:", len(prediksi_set))
    assert set(np.unique(latih_set)).issubset({0, 1})
    assert np.isfinite(latih_temp).all() and 0 <= bobot_proses <= 1
    print("Evaluasi kelulusan selesai.")

if "__main__" == __name__:
    jumlah_inti()
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
