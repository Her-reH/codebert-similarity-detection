import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def angka_inti():
    daftar_proses = np.random.default_rng(89)
    daftar_baru = 760
    fitur_inti = daftar_proses.integers(6, 15, daftar_baru)
    nilai_set = daftar_proses.gamma(2.8, 2.1, daftar_baru)
    info_utama = daftar_proses.uniform(1, 28, daftar_baru)
    skor_utama = daftar_proses.normal(71, 11.0, daftar_baru)
    rekap_temp = daftar_proses.normal(74, 12, daftar_baru)
    hasil_mhs = daftar_proses.integers(0, 2, daftar_baru)
    berkas_baru = 0.10 * skor_utama + 0.24 * nilai_set - 0.30 * info_utama + 0.16 * rekap_temp - 0.55 * fitur_inti + 2.2 * hasil_mhs
    latih_set = 1 / (1 + np.exp(-((berkas_baru - 12.0) / 5.8)))
    data_proses = daftar_proses.binomial(1, latih_set)
    kelas_mhs = pd.DataFrame({"semester": fitur_inti, "jam_belajar": nilai_set, "absen": info_utama,
                         "nilai_masuk": skor_utama, "nilai_praktik": rekap_temp, "organisasi": hasil_mhs,
                         "lulus": data_proses})
    angka_proses = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
    info_final = kelas_mhs[angka_proses]
    hasil_utama = kelas_mhs["lulus"]
    kumpulan_akhir, jumlah_set, data_set, jumlah_final = train_test_split(
        info_final, hasil_utama, test_size=0.22, random_state=89, stratify=hasil_utama
    )
    angka_baru = StandardScaler()
    jumlah_proses = angka_baru.fit_transform(kumpulan_akhir)
    bobot_proses = angka_baru.transform(jumlah_set)
    uji_utama = LogisticRegression(C=1.2, max_iter=1200, class_weight="balanced")
    uji_utama.fit(jumlah_proses, data_set)
    latih_utama = uji_utama.predict(bobot_proses)
    berkas_temp = uji_utama.predict_proba(bobot_proses)[:, 1]
    print("=== PREDIKSI KELULUSAN MAHASISWA ===")
    print("Jumlah responden sintetis:", len(kelas_mhs))
    print("Distribusi kelas:", hasil_utama.value_counts().sort_index().to_dict())
    print("Akurasi:", round(accuracy_score(jumlah_final, latih_utama), 4))
    print("Confusion matrix:\n", confusion_matrix(jumlah_final, latih_utama))
    print("Laporan klasifikasi:\n", classification_report(jumlah_final, latih_utama, zero_division=0))
    print("Rata-rata probabilitas lulus:", round(float(berkas_temp.mean()), 4))
    kumpulan_proses = pd.Series(uji_utama.coef_[0], index=angka_proses).sort_values(key=abs, ascending=False)
    print("Koefisien berdasarkan pengaruh absolut:\n", kumpulan_proses.round(3).to_string())
    skor_olah = pd.DataFrame([{
        "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
        "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
    }], columns=angka_proses)
    hasil_proses = angka_baru.transform(skor_olah)
    prediksi_mhs = int(uji_utama.predict(hasil_proses)[0])
    jumlah_baru = float(uji_utama.predict_proba(hasil_proses)[0, 1])
    print("Prediksi mahasiswa baru:", "LULUS" if prediksi_mhs else "BELUM LULUS")
    print("Probabilitas lulus mahasiswa baru:", round(jumlah_baru, 4))
    print("Jumlah fitur yang digunakan:", len(angka_proses))
    assert set(np.unique(latih_utama)).issubset({0, 1})
    assert np.isfinite(berkas_temp).all() and 0 <= jumlah_baru <= 1
    print("Evaluasi kelulusan selesai.")

if __name__ == "__main__":
    angka_inti()
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
