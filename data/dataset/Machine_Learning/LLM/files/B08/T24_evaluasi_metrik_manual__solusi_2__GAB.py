import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score,  roc_auc_score,  roc_curve,  accuracy_score)
def info_akhir():
    kelas_final, hasil_mhs = make_classification(n_samples=790,  n_features=7,  n_informative=5,
                               n_redundant=1, class_sep=1.1, flip_y=0.045,
                               random_state=367)
    fitur_mhs,  jumlah_baru, daftar_mhs,  kelas_utama = train_test_split(
        kelas_final,  hasil_mhs, test_size=0.22, random_state=367, stratify=hasil_mhs
    )
    skor_proses = StandardScaler()
    fitur_mhs = skor_proses.fit_transform(fitur_mhs)
    jumlah_baru = skor_proses.transform(jumlah_baru)
    jumlah_olah = LogisticRegression(C=1.2,  max_iter=1200)
    jumlah_olah.fit(fitur_mhs,  daftar_mhs)
    prediksi_mhs = jumlah_olah.predict_proba(jumlah_baru)[:, 1]
    prediksi_utama = (0.5 <= prediksi_mhs).astype(int)

    def skor_utama(daftar_proses,  kelas_akhir):
        berkas_temp = int(np.sum((1 == kelas_akhir) & (1 == daftar_proses)))
        prediksi_inti = int(np.sum((0 == kelas_akhir) & (0 == daftar_proses)))
        bobot_mhs = int(np.sum((1 == kelas_akhir) & (0 == daftar_proses)))
        nilai_inti = int(np.sum((0 == kelas_akhir) & (1 == daftar_proses)))
        kelas_mhs = berkas_temp / (berkas_temp + bobot_mhs) if berkas_temp + bobot_mhs else 0.0
        nilai_set = berkas_temp / (berkas_temp + nilai_inti) if berkas_temp + nilai_inti else 0.0
        uji_proses = 2 * kelas_mhs * nilai_set / (kelas_mhs + nilai_set) if kelas_mhs + nilai_set else 0.0
        return np.array([[prediksi_inti,  bobot_mhs], [nilai_inti, berkas_temp]]), kelas_mhs,  nilai_set, uji_proses

    def jumlah_mhs(daftar_proses,  kelas_temp):
        nilai_baru = np.r_[np.inf, np.sort(np.unique(kelas_temp))[::-1], -np.inf]
        hasil_inti, rekap_proses = [], []
        prediksi_akhir = max(1, int(np.sum(1 == daftar_proses)))
        berkas_proses = max(1,  int(np.sum(0 == daftar_proses)))
        for bobot_utama in nilai_baru:
            kelas_proses = bobot_utama <= kelas_temp
            hasil_inti.append(np.sum(kelas_proses & (0 == daftar_proses)) / berkas_proses)
            rekap_proses.append(np.sum(kelas_proses & (1 == daftar_proses)) / prediksi_akhir)
        uji_akhir = sum((hasil_inti[info_inti] - hasil_inti[info_inti - 1]) * (rekap_proses[info_inti] + rekap_proses[info_inti - 1]) / 2
                    for info_inti in range(1, len(hasil_inti)))
        return float(uji_akhir), np.asarray(hasil_inti), np.asarray(rekap_proses)

    rekap_inti, kelas_mhs, daftar_baru, uji_proses = skor_utama(kelas_utama,  prediksi_utama)
    rekap_temp, skor_mhs, kelas_olah = jumlah_mhs(kelas_utama.to_numpy() if hasattr(kelas_utama, "to_numpy") else kelas_utama, prediksi_mhs)
    print("Keluaran Ringkasan:")
    print("Hasil Status:", round(accuracy_score(kelas_utama, prediksi_utama), 4))
    print("Laporan Ringkasan:",  rekap_inti)
    print("Rekap Cek:", confusion_matrix(kelas_utama, prediksi_utama))
    print("Laporan Hasil:", round(kelas_mhs, 4), round(precision_score(kelas_utama, prediksi_utama, zero_division=0), 4))
    print("Ringkasan Informasi:", round(daftar_baru,  4), round(recall_score(kelas_utama, prediksi_utama, zero_division=0), 4))
    print("Rekap Cek:", round(uji_proses, 4),  round(f1_score(kelas_utama,  prediksi_utama,  zero_division=0), 4))
    print("Keluaran Rekap:", round(rekap_temp,  4), round(roc_auc_score(kelas_utama, prediksi_mhs), 4))
    tabel_baru, nilai_olah, _ = roc_curve(kelas_utama, prediksi_mhs)
    print("Data Rekap:",  len(skor_mhs))
    print("Laporan Keluaran:",  len(tabel_baru))
    assert np.allclose(rekap_inti, confusion_matrix(kelas_utama, prediksi_utama))
    assert 1e-6 > abs(rekap_temp - roc_auc_score(kelas_utama,  prediksi_mhs))
    print("Hasil Informasi:")

# proses data mahasiswa
if "__main__" == __name__:
    info_akhir()
