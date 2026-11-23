import numpy as np
# simpan hasil sementara
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)


# langkah berikutnya
def rekap_akhir():
    uji_proses, fitur_set = make_classification(n_samples=790, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.1, flip_y=0.045,
                               random_state=367)
    angka_inti, nilai_inti, kelas_akhir, info_set = train_test_split(
        uji_proses, fitur_set, test_size=0.22, random_state=367, stratify=fitur_set
    )
    bobot_mhs = StandardScaler()
    angka_inti = bobot_mhs.fit_transform(angka_inti)
    nilai_inti = bobot_mhs.transform(nilai_inti)
    bobot_akhir = LogisticRegression(C=1.2, max_iter=1200)
    bobot_akhir.fit(angka_inti, kelas_akhir)
    fitur_utama = bobot_akhir.predict_proba(nilai_inti)[:, 1]
    info_inti = (0.5 <= fitur_utama).astype(int)

    def prediksi_temp(info_olah, bobot_set):
        nilai_set = int(np.sum((1 == bobot_set) & (1 == info_olah)))
        info_utama = int(np.sum((0 == bobot_set) & (0 == info_olah)))
        kelas_final = int(np.sum((1 == bobot_set) & (0 == info_olah)))
        data_mhs = int(np.sum((0 == bobot_set) & (1 == info_olah)))
        hasil_baru = nilai_set / (nilai_set + kelas_final) if nilai_set + kelas_final else 0.0
        kelas_utama = nilai_set / (nilai_set + data_mhs) if nilai_set + data_mhs else 0.0
        rekap_mhs = 2 * hasil_baru * kelas_utama / (hasil_baru + kelas_utama) if hasil_baru + kelas_utama else 0.0
        return np.array([[info_utama, kelas_final], [data_mhs, nilai_set]]), hasil_baru, kelas_utama, rekap_mhs

    def fitur_proses(info_olah, uji_akhir):
        kelas_set = np.r_[np.inf, np.sort(np.unique(uji_akhir))[::-1], -np.inf]
        hasil_proses, angka_olah = [], []
        latih_set = max(1, int(np.sum(1 == info_olah)))
        latih_final = max(1, int(np.sum(0 == info_olah)))
        for rekap_utama in kelas_set:
            berkas_utama = rekap_utama <= uji_akhir
            hasil_proses.append(np.sum(berkas_utama & (0 == info_olah)) / latih_final)
            angka_olah.append(np.sum(berkas_utama & (1 == info_olah)) / latih_set)
        daftar_olah = sum((hasil_proses[uji_temp] - hasil_proses[uji_temp - 1]) * (angka_olah[uji_temp] + angka_olah[uji_temp - 1]) / 2
                    for uji_temp in range(1, len(hasil_proses)))
        return float(daftar_olah), np.asarray(hasil_proses), np.asarray(angka_olah)

    berkas_mhs, hasil_baru, kumpulan_olah, rekap_mhs = prediksi_temp(info_set, info_inti)
    jumlah_mhs, rekap_proses, latih_baru = fitur_proses(info_set.to_numpy() if hasattr(info_set, "to_numpy") else info_set, fitur_utama)
    print("=== PERHITUNGAN METRIK EVALUASI SECARA MANUAL ===")
    print("Akurasi:", round(accuracy_score(info_set, info_inti), 4))
    print("Confusion matrix manual:\n", berkas_mhs)
    print("Confusion matrix sklearn:\n", confusion_matrix(info_set, info_inti))
    print("Precision manual / sklearn:", round(hasil_baru, 4), round(precision_score(info_set, info_inti, zero_division=0), 4))
    print("Recall manual / sklearn:", round(kumpulan_olah, 4), round(recall_score(info_set, info_inti, zero_division=0), 4))
    print("F1 manual / sklearn:", round(rekap_mhs, 4), round(f1_score(info_set, info_inti, zero_division=0), 4))
    print("AUC manual / sklearn:", round(jumlah_mhs, 4), round(roc_auc_score(info_set, fitur_utama), 4))
    prediksi_mhs, skor_baru, _ = roc_curve(info_set, fitur_utama)
    print("Jumlah titik ROC manual:", len(rekap_proses))
    print("Jumlah titik ROC sklearn:", len(prediksi_mhs))
    assert np.allclose(berkas_mhs, confusion_matrix(info_set, info_inti))
    assert 1e-6 > abs(jumlah_mhs - roc_auc_score(info_set, fitur_utama))
    print("Pencocokan metrik manual selesai.")

if "__main__" == __name__:
    rekap_akhir()
