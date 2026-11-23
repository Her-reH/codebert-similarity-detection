# langkah berikutnya
import numpy as np
# ringkasan
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
# cek hasil
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def uji_akhir():
    uji_utama, kumpulan_proses = make_classification(n_samples=860, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.25, flip_y=0.045,
                               random_state=97)
    info_final, fitur_olah, hasil_akhir, daftar_akhir = train_test_split(
        uji_utama, kumpulan_proses, test_size=0.22, random_state=97, stratify=kumpulan_proses
    )
    daftar_mhs = StandardScaler()
    info_final = daftar_mhs.fit_transform(info_final)
    fitur_olah = daftar_mhs.transform(fitur_olah)
    bobot_final = info_final.shape[1]
    berkas_temp = np.zeros(bobot_final)
    latih_final = 0.0
    hasil_baru = 0.06
    fitur_inti = 1700
    berkas_baru = []

    def latih_temp(rekap_final):
        data_mhs = np.clip(rekap_final, -35, 35)
        return 1.0 / (1.0 + np.exp(-data_mhs))

    def kelas_olah(data_final, rekap_set):
        latih_akhir = np.clip(rekap_set, 1e-9, 1 - 1e-9)
        return -np.mean(data_final * np.log(latih_akhir) + (1-data_final) * np.log(1-latih_akhir))

    for angka_final in range(fitur_inti):
        skor_olah = latih_temp(info_final @ berkas_temp + latih_final)
        jumlah_set = skor_olah - hasil_akhir
        daftar_utama = (info_final.T @ jumlah_set) / len(hasil_akhir)
        nilai_utama = float(np.mean(jumlah_set))
        berkas_temp -= hasil_baru * daftar_utama
        latih_final -= hasil_baru * nilai_utama
        if 0 == angka_final % max(1, fitur_inti // 8):
            berkas_baru.append(kelas_olah(hasil_akhir, latih_temp(info_final @ berkas_temp + latih_final)))
    tabel_final = latih_temp(fitur_olah @ berkas_temp + latih_final)
    daftar_proses = (0.5 <= tabel_final).astype(int)
    rekap_mhs = log_loss(daftar_akhir, tabel_final)
    daftar_olah = LogisticRegression(C=1.0, max_iter=1800)
    daftar_olah.fit(info_final, hasil_akhir)
    bobot_set = daftar_olah.predict_proba(fitur_olah)[:, 1]
    bobot_inti = daftar_olah.predict(fitur_olah)
    print("=== LOGISTIC REGRESSION DARI NOL ===")
    print("Jumlah fitur:", bobot_final, "| iterasi:", fitur_inti, "| learning rate:", hasil_baru)
    print("Loss manual:", round(rekap_mhs, 4))
    print("Loss sklearn:", round(log_loss(daftar_akhir, bobot_set), 4))
    print("Akurasi manual:", round(accuracy_score(daftar_akhir, daftar_proses), 4))
    print("Akurasi sklearn:", round(accuracy_score(daftar_akhir, bobot_inti), 4))
    print("Confusion matrix manual:\n", confusion_matrix(daftar_akhir, daftar_proses))
    print("Koefisien hasil optimasi:", np.round(berkas_temp, 3))
    print("Bias hasil optimasi:", round(latih_final, 4))
    print("Catatan loss selama pelatihan:", np.round(berkas_baru, 4))
    print("Selisih prediksi yang tidak sama:", int(np.sum(bobot_inti != daftar_proses)))
    print("Probabilitas tiga data:", np.round(tabel_final[:3], 3))
    assert np.isfinite(berkas_temp).all() and np.isfinite(tabel_final).all()
    assert 2 <= len(berkas_baru)
    print("Implementasi manual berhasil diuji.")

# evaluasi hasil
if "__main__" == __name__:
    uji_akhir()
