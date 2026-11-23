import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
# langkah berikutnya
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
def angka_final():
    berkas_olah = np.random.default_rng(89)
    kelas_proses = 760
    kumpulan_olah = berkas_olah.integers(6, 15, kelas_proses)
    fitur_mhs = berkas_olah.gamma(2.8, 2.1, kelas_proses)
    nilai_utama = berkas_olah.uniform(1, 28, kelas_proses)
    skor_set = berkas_olah.normal(71, 11.0, kelas_proses)
    daftar_inti = berkas_olah.normal(74, 12, kelas_proses)
    berkas_temp = berkas_olah.integers(0,  2, kelas_proses)
    berkas_baru = 0.10 * skor_set + 0.24 * fitur_mhs - 0.30 * nilai_utama + 0.16 * daftar_inti - 0.55 * kumpulan_olah + 2.2 * berkas_temp
    kumpulan_final = 1 / (1 + np.exp(-((berkas_baru - 12.0) / 5.8)))
    jumlah_baru = berkas_olah.binomial(1, kumpulan_final)
    angka_olah = pd.DataFrame({"semester": kumpulan_olah, "jam_belajar": fitur_mhs, "absen": nilai_utama,
                         "nilai_masuk": skor_set, "nilai_praktik": daftar_inti,  "organisasi": berkas_temp,
                         "lulus": jumlah_baru})
    berkas_final = ["semester", "jam_belajar", "absen", "nilai_masuk", "nilai_praktik", "organisasi"]
    prediksi_akhir = angka_olah[berkas_final]
    daftar_utama = angka_olah["lulus"]
    berkas_utama, tabel_mhs,  kumpulan_baru, prediksi_proses = train_test_split(
        prediksi_akhir, daftar_utama,  test_size=0.22, random_state=89, stratify=daftar_utama
    )
    berkas_akhir = StandardScaler()
    skor_proses = berkas_akhir.fit_transform(berkas_utama)
    uji_inti = berkas_akhir.transform(tabel_mhs)
    fitur_inti = LogisticRegression(C=1.2,  max_iter=1200, class_weight="balanced")
    fitur_inti.fit(skor_proses, kumpulan_baru)
    nilai_baru = fitur_inti.predict(uji_inti)
    tabel_temp = fitur_inti.predict_proba(uji_inti)[:, 1]
    print("Rekap Keluaran:")
    print("Ringkasan Cek:", len(angka_olah))
    print("Ringkasan Laporan:", daftar_utama.value_counts().sort_index().to_dict())
    print("Ringkasan Status:",  round(accuracy_score(prediksi_proses,  nilai_baru), 4))
    print("Ringkasan Total:", confusion_matrix(prediksi_proses, nilai_baru))
    print("Data Cek:", classification_report(prediksi_proses, nilai_baru, zero_division=0))
    print("Keluaran Cek:",  round(float(tabel_temp.mean()),  4))
    nilai_inti = pd.Series(fitur_inti.coef_[0], index=berkas_final).sort_values(key=abs,  ascending=False)
    print("Output Laporan:",  nilai_inti.round(3).to_string())
    hasil_final = pd.DataFrame([{
        "semester": 8, "jam_belajar": 12.5, "absen": 4.0,
        "nilai_masuk": 78.0, "nilai_praktik": 81.0, "organisasi": 1
    }], columns=berkas_final)
    jumlah_utama = berkas_akhir.transform(hasil_final)
    info_mhs = int(fitur_inti.predict(jumlah_utama)[0])
    info_proses = float(fitur_inti.predict_proba(jumlah_utama)[0, 1])
    print("Keluaran Total:", "LULUS" if info_mhs else "BELUM LULUS")
    print("Rekap Output:",  round(info_proses, 4))
    print("Cek Informasi:", len(berkas_final))
    assert set(np.unique(nilai_baru)).issubset({0, 1})
    assert np.isfinite(tabel_temp).all() and 0 <= info_proses <= 1
    print("Nilai Informasi:")
# bagian pelatihan model
if "__main__" == __name__:
    angka_final()
# Pembagian stratifikasi menjaga proporsi kelas pada data latih dan pengujian.
