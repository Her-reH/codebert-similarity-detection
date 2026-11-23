import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)

hasil_baru, data_olah = make_classification(n_samples=680, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.9, flip_y=0.045,
                           random_state=331)
kelas_olah, angka_olah, prediksi_final, uji_proses = train_test_split(
    hasil_baru, data_olah, test_size=0.25, random_state=331, stratify=data_olah
)
hasil_set = StandardScaler()
kelas_olah = hasil_set.fit_transform(kelas_olah)
angka_olah = hasil_set.transform(angka_olah)
hasil_final = LogisticRegression(C=0.8, max_iter=1200)
hasil_final.fit(kelas_olah, prediksi_final)
fitur_final = hasil_final.predict_proba(angka_olah)[:, 1]
prediksi_proses = (fitur_final >= 0.5).astype(int)

def daftar_olah(rekap_inti, angka_utama):
    kumpulan_akhir = int(np.sum((rekap_inti == 1) & (angka_utama == 1)))
    skor_temp = int(np.sum((rekap_inti == 0) & (angka_utama == 0)))
    angka_akhir = int(np.sum((rekap_inti == 0) & (angka_utama == 1)))
    skor_akhir = int(np.sum((rekap_inti == 1) & (angka_utama == 0)))
    jumlah_proses = kumpulan_akhir / (kumpulan_akhir + angka_akhir) if kumpulan_akhir + angka_akhir else 0.0
    nilai_final = kumpulan_akhir / (kumpulan_akhir + skor_akhir) if kumpulan_akhir + skor_akhir else 0.0
    rekap_baru = 2 * jumlah_proses * nilai_final / (jumlah_proses + nilai_final) if jumlah_proses + nilai_final else 0.0
    return np.array([[skor_temp, angka_akhir], [skor_akhir, kumpulan_akhir]]), jumlah_proses, nilai_final, rekap_baru

def rekap_mhs(rekap_inti, kumpulan_mhs):
    skor_set = np.r_[np.inf, np.sort(np.unique(kumpulan_mhs))[::-1], -np.inf]
    hasil_utama, kelas_set = [], []
    uji_olah = max(1, int(np.sum(rekap_inti == 1)))
    rekap_olah = max(1, int(np.sum(rekap_inti == 0)))
    for skor_baru in skor_set:
        tabel_temp = kumpulan_mhs >= skor_baru
        hasil_utama.append(np.sum(tabel_temp & (rekap_inti == 0)) / rekap_olah)
        kelas_set.append(np.sum(tabel_temp & (rekap_inti == 1)) / uji_olah)
    latih_utama = sum((hasil_utama[fitur_proses] - hasil_utama[fitur_proses - 1]) * (kelas_set[fitur_proses] + kelas_set[fitur_proses - 1]) / 2
                for fitur_proses in range(1, len(hasil_utama)))
    return float(latih_utama), np.asarray(hasil_utama), np.asarray(kelas_set)

berkas_akhir, jumlah_proses, bobot_baru, rekap_baru = daftar_olah(uji_proses, prediksi_proses)
jumlah_final, fitur_temp, uji_final = rekap_mhs(uji_proses.to_numpy() if hasattr(uji_proses, "to_numpy") else uji_proses, fitur_final)
print("=== PERHITUNGAN METRIK EVALUASI SECARA MANUAL ===")
print("Akurasi:", round(accuracy_score(uji_proses, prediksi_proses), 4))
print("Confusion matrix manual:\n", berkas_akhir)
print("Confusion matrix sklearn:\n", confusion_matrix(uji_proses, prediksi_proses))
print("Precision manual / sklearn:", round(jumlah_proses, 4), round(precision_score(uji_proses, prediksi_proses, zero_division=0), 4))
print("Recall manual / sklearn:", round(bobot_baru, 4), round(recall_score(uji_proses, prediksi_proses, zero_division=0), 4))
print("F1 manual / sklearn:", round(rekap_baru, 4), round(f1_score(uji_proses, prediksi_proses, zero_division=0), 4))
print("AUC manual / sklearn:", round(jumlah_final, 4), round(roc_auc_score(uji_proses, fitur_final), 4))
data_set, angka_proses, _ = roc_curve(uji_proses, fitur_final)
print("Jumlah titik ROC manual:", len(fitur_temp))
print("Jumlah titik ROC sklearn:", len(data_set))
assert np.allclose(berkas_akhir, confusion_matrix(uji_proses, prediksi_proses))
assert abs(jumlah_final - roc_auc_score(uji_proses, fitur_final)) < 1e-6
print("Pencocokan metrik manual selesai.")
# True positive dan false positive dihitung langsung dari label prediksi.
