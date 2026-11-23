import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)


def latih_utama():
    hasil_baru, uji_proses = make_classification(n_samples=790, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.1, flip_y=0.045,
                               random_state=367)
    kelas_olah, angka_olah, nilai_mhs, prediksi_final = train_test_split(
        hasil_baru, uji_proses, test_size=0.22, random_state=367, stratify=uji_proses
    )
    uji_olah = StandardScaler()
    kelas_olah = uji_olah.fit_transform(kelas_olah)
    angka_olah = uji_olah.transform(angka_olah)
    rekap_olah = LogisticRegression(C=1.2, max_iter=1200)
    rekap_olah.fit(kelas_olah, nilai_mhs)
    nilai_final = rekap_olah.predict_proba(angka_olah)[:, 1]
    jumlah_proses = (nilai_final >= 0.5).astype(int)

    def daftar_olah(rekap_inti, skor_temp):
        kelas_set = int(np.sum((rekap_inti == 1) & (skor_temp == 1)))
        kumpulan_akhir = int(np.sum((rekap_inti == 0) & (skor_temp == 0)))
        angka_akhir = int(np.sum((rekap_inti == 0) & (skor_temp == 1)))
        skor_akhir = int(np.sum((rekap_inti == 1) & (skor_temp == 0)))
        kumpulan_mhs = kelas_set / (kelas_set + angka_akhir) if kelas_set + angka_akhir else 0.0
        tabel_temp = kelas_set / (kelas_set + skor_akhir) if kelas_set + skor_akhir else 0.0
        rekap_baru = 2 * kumpulan_mhs * tabel_temp / (kumpulan_mhs + tabel_temp) if kumpulan_mhs + tabel_temp else 0.0
        return np.array([[kumpulan_akhir, angka_akhir], [skor_akhir, kelas_set]]), kumpulan_mhs, tabel_temp, rekap_baru

    def rekap_mhs(rekap_inti, bobot_baru):
        skor_set = np.r_[np.inf, np.sort(np.unique(bobot_baru))[::-1], -np.inf]
        hasil_utama, uji_final = [], []
        prediksi_proses = max(1, int(np.sum(rekap_inti == 1)))
        hasil_set = max(1, int(np.sum(rekap_inti == 0)))
        for skor_baru in skor_set:
            angka_utama = bobot_baru >= skor_baru
            hasil_utama.append(np.sum(angka_utama & (rekap_inti == 0)) / hasil_set)
            uji_final.append(np.sum(angka_utama & (rekap_inti == 1)) / prediksi_proses)
        berkas_akhir = sum((hasil_utama[fitur_proses] - hasil_utama[fitur_proses - 1]) * (uji_final[fitur_proses] + uji_final[fitur_proses - 1]) / 2
                    for fitur_proses in range(1, len(hasil_utama)))
        return float(berkas_akhir), np.asarray(hasil_utama), np.asarray(uji_final)

    hasil_final, kumpulan_mhs, fitur_final, rekap_baru = daftar_olah(prediksi_final, jumlah_proses)
    jumlah_final, fitur_temp, angka_proses = rekap_mhs(prediksi_final.to_numpy() if hasattr(prediksi_final, "to_numpy") else prediksi_final, nilai_final)
    print("=== PERHITUNGAN METRIK EVALUASI SECARA MANUAL ===")
    print("Akurasi:", round(accuracy_score(prediksi_final, jumlah_proses), 4))
    print("Confusion matrix manual:\n", hasil_final)
    print("Confusion matrix sklearn:\n", confusion_matrix(prediksi_final, jumlah_proses))
    print("Precision manual / sklearn:", round(kumpulan_mhs, 4), round(precision_score(prediksi_final, jumlah_proses, zero_division=0), 4))
    print("Recall manual / sklearn:", round(fitur_final, 4), round(recall_score(prediksi_final, jumlah_proses, zero_division=0), 4))
    print("F1 manual / sklearn:", round(rekap_baru, 4), round(f1_score(prediksi_final, jumlah_proses, zero_division=0), 4))
    print("AUC manual / sklearn:", round(jumlah_final, 4), round(roc_auc_score(prediksi_final, nilai_final), 4))
    data_set, data_olah, _ = roc_curve(prediksi_final, nilai_final)
    print("Jumlah titik ROC manual:", len(fitur_temp))
    print("Jumlah titik ROC sklearn:", len(data_set))
    assert np.allclose(hasil_final, confusion_matrix(prediksi_final, jumlah_proses))
    assert abs(jumlah_final - roc_auc_score(prediksi_final, nilai_final)) < 1e-6
    print("Pencocokan metrik manual selesai.")

if __name__ == "__main__":
    latih_utama()
