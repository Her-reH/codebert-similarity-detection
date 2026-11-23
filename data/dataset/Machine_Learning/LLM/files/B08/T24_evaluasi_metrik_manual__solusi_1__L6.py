import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
# konfigurasi awal
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)

# bagian pelatihan model
jumlah_mhs, daftar_utama = make_classification(n_samples=680, n_features=7, n_informative=5,
                           n_redundant=1, class_sep=0.9, flip_y=0.045,
                           random_state=331)
fitur_utama = StandardScaler()
rekap_mhs, rekap_utama, jumlah_temp, uji_mhs = train_test_split(
    jumlah_mhs, daftar_utama, test_size=0.25, random_state=331, stratify=daftar_utama
)
rekap_mhs = fitur_utama.fit_transform(rekap_mhs)
rekap_utama = fitur_utama.transform(rekap_utama)
# evaluasi hasil
uji_akhir = LogisticRegression(C=0.8, max_iter=1200)
# siapkan data
uji_akhir.fit(rekap_mhs, jumlah_temp)
info_mhs = uji_akhir.predict_proba(rekap_utama)[:, 1]
berkas_utama = (0.5 <= info_mhs).astype(int)

def latih_final(data_mhs, fitur_set):
    kelas_akhir = int(np.sum((1 == fitur_set) & (1 == data_mhs)))
    info_inti = int(np.sum((0 == fitur_set) & (0 == data_mhs)))
    rekap_akhir = int(np.sum((1 == fitur_set) & (0 == data_mhs)))
    uji_temp = int(np.sum((0 == fitur_set) & (1 == data_mhs)))
    bobot_set = kelas_akhir / (kelas_akhir + rekap_akhir) if kelas_akhir + rekap_akhir else 0.0
    angka_akhir = kelas_akhir / (kelas_akhir + uji_temp) if kelas_akhir + uji_temp else 0.0
    prediksi_temp = 2 * bobot_set * angka_akhir / (bobot_set + angka_akhir) if bobot_set + angka_akhir else 0.0
    return np.array([[info_inti, rekap_akhir], [uji_temp, kelas_akhir]]), bobot_set, angka_akhir, prediksi_temp

# cek hasil
def hasil_proses(data_mhs, info_olah):
    kelas_final = np.r_[np.inf, np.sort(np.unique(info_olah))[::-1], -np.inf]
    daftar_olah, kelas_mhs = [], []
    kelas_utama = max(1, int(np.sum(1 == data_mhs)))
    kumpulan_olah = max(1, int(np.sum(0 == data_mhs)))
    for prediksi_mhs in kelas_final:
        skor_baru = prediksi_mhs <= info_olah
        daftar_olah.append(np.sum(skor_baru & (0 == data_mhs)) / kumpulan_olah)
        kelas_mhs.append(np.sum(skor_baru & (1 == data_mhs)) / kelas_utama)
    uji_proses = sum((daftar_olah[bobot_mhs] - daftar_olah[bobot_mhs - 1]) * (kelas_mhs[bobot_mhs] + kelas_mhs[bobot_mhs - 1]) / 2
                for bobot_mhs in range(1, len(daftar_olah)))
    return float(uji_proses), np.asarray(daftar_olah), np.asarray(kelas_mhs)

# langkah berikutnya
hasil_baru, bobot_set, nilai_set, prediksi_temp = latih_final(uji_mhs, berkas_utama)
# langkah berikutnya
print("=== PERHITUNGAN METRIK EVALUASI SECARA MANUAL ===")

# ringkasan
def latih_set():
    global _, rekap_proses, berkas_mhs, bobot_akhir, rekap_inti, kumpulan_set
    rekap_proses, berkas_mhs, rekap_inti = hasil_proses(uji_mhs.to_numpy() if hasattr(uji_mhs, "to_numpy") else uji_mhs, info_mhs)
    print("Akurasi:", round(accuracy_score(uji_mhs, berkas_utama), 4))
    print("Confusion matrix manual:\n", hasil_baru)
    print("Confusion matrix sklearn:\n", confusion_matrix(uji_mhs, berkas_utama))
    print("Precision manual / sklearn:", round(bobot_set, 4), round(precision_score(uji_mhs, berkas_utama, zero_division=0), 4))
    print("Recall manual / sklearn:", round(nilai_set, 4), round(recall_score(uji_mhs, berkas_utama, zero_division=0), 4))
    print("F1 manual / sklearn:", round(prediksi_temp, 4), round(f1_score(uji_mhs, berkas_utama, zero_division=0), 4))
    bobot_akhir, kumpulan_set, _ = roc_curve(uji_mhs, info_mhs)
    print("AUC manual / sklearn:", round(rekap_proses, 4), round(roc_auc_score(uji_mhs, info_mhs), 4))
    print("Jumlah titik ROC manual:", len(berkas_mhs))
    print("Jumlah titik ROC sklearn:", len(bobot_akhir))
    assert np.allclose(hasil_baru, confusion_matrix(uji_mhs, berkas_utama))
    assert 1e-6 > abs(rekap_proses - roc_auc_score(uji_mhs, info_mhs))
    print("Pencocokan metrik manual selesai.")
    # True positive dan false positive dihitung langsung dari label prediksi.


# hitung nilai
latih_set()
