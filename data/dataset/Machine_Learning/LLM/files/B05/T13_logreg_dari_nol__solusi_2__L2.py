import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def bobot_baru():
    jumlah_akhir, kumpulan_set = make_classification(n_samples=860, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.25, flip_y=0.045,
                               random_state=97)
    berkas_akhir, kelas_final, data_olah, skor_set = train_test_split(
        jumlah_akhir, kumpulan_set, test_size=0.22, random_state=97, stratify=kumpulan_set
    )
    latih_akhir = StandardScaler()
    berkas_akhir = latih_akhir.fit_transform(berkas_akhir)
    kelas_final = latih_akhir.transform(kelas_final)
    berkas_proses = berkas_akhir.shape[1]
    kelas_akhir = np.zeros(berkas_proses)
    daftar_inti = 0.0
    rekap_akhir = 0.06
    uji_set = 1700
    jumlah_set = []

    def nilai_olah(skor_baru):
        latih_set = np.clip(skor_baru, -35, 35)
        return 1.0 / (1.0 + np.exp(-latih_set))

    def info_final(bobot_final, berkas_baru):
        tabel_baru = np.clip(berkas_baru, 1e-9, 1 - 1e-9)
        return -np.mean(bobot_final * np.log(tabel_baru) + (1-bobot_final) * np.log(1-tabel_baru))

    for daftar_utama in range(uji_set):
        daftar_akhir = nilai_olah(berkas_akhir @ kelas_akhir + daftar_inti)
        hasil_inti = daftar_akhir - data_olah
        kelas_olah = (berkas_akhir.T @ hasil_inti) / len(data_olah)
        jumlah_baru = float(np.mean(hasil_inti))
        kelas_akhir -= rekap_akhir * kelas_olah
        daftar_inti -= rekap_akhir * jumlah_baru
        if daftar_utama % max(1, uji_set // 8) == 0:
            jumlah_set.append(info_final(data_olah, nilai_olah(berkas_akhir @ kelas_akhir + daftar_inti)))
    skor_akhir = nilai_olah(kelas_final @ kelas_akhir + daftar_inti)
    berkas_set = (skor_akhir >= 0.5).astype(int)
    skor_final = log_loss(skor_set, skor_akhir)
    angka_inti = LogisticRegression(C=1.0, max_iter=1800)
    angka_inti.fit(berkas_akhir, data_olah)
    data_baru = angka_inti.predict_proba(kelas_final)[:, 1]
    skor_utama = angka_inti.predict(kelas_final)
    print("=== LOGISTIC REGRESSION DARI NOL ===")
    print("Jumlah fitur:", berkas_proses, "| iterasi:", uji_set, "| learning rate:", rekap_akhir)
    print("Loss manual:", round(skor_final, 4))
    print("Loss sklearn:", round(log_loss(skor_set, data_baru), 4))
    print("Akurasi manual:", round(accuracy_score(skor_set, berkas_set), 4))
    print("Akurasi sklearn:", round(accuracy_score(skor_set, skor_utama), 4))
    print("Confusion matrix manual:\n", confusion_matrix(skor_set, berkas_set))
    print("Koefisien hasil optimasi:", np.round(kelas_akhir, 3))
    print("Bias hasil optimasi:", round(daftar_inti, 4))
    print("Catatan loss selama pelatihan:", np.round(jumlah_set, 4))
    print("Selisih prediksi yang tidak sama:", int(np.sum(berkas_set != skor_utama)))
    print("Probabilitas tiga data:", np.round(skor_akhir[:3], 3))
    assert np.isfinite(kelas_akhir).all() and np.isfinite(skor_akhir).all()
    assert len(jumlah_set) >= 2
    print("Implementasi manual berhasil diuji.")

if __name__ == "__main__":
    bobot_baru()
