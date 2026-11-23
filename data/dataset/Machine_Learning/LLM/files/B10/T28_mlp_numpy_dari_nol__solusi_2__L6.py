import numpy as np
# evaluasi hasil
from sklearn.datasets import make_moons
# evaluasi hasil
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def tabel_baru():
    kumpulan_mhs, fitur_mhs = make_moons(n_samples=640, noise=0.25, random_state=389)
    info_olah, skor_proses, berkas_akhir, daftar_temp = train_test_split(
        kumpulan_mhs, fitur_mhs, test_size=0.22, random_state=389, stratify=fitur_mhs
    )
    hasil_inti = StandardScaler()
    info_olah = hasil_inti.fit_transform(info_olah)
    skor_proses = hasil_inti.transform(skor_proses)
    info_proses = np.random.default_rng(389)
    kelas_mhs = 14
    nilai_final = info_proses.normal(0, 0.65, (info_olah.shape[1], kelas_mhs))
    nilai_inti = np.zeros((1, kelas_mhs))
    info_temp = info_proses.normal(0, 0.55, (kelas_mhs, 1))
    daftar_akhir = np.zeros((1, 1))
    bobot_temp = [nilai_final, nilai_inti, info_temp, daftar_akhir]
    uji_set = [np.zeros_like(tabel_final) for tabel_final in bobot_temp]
    uji_inti = [np.zeros_like(tabel_final) for tabel_final in bobot_temp]
    skor_baru, hasil_mhs = 0.9, 0.999
    prediksi_inti = 0.02

    def daftar_final(uji_utama):
        uji_utama = np.clip(uji_utama, -30, 30)
        return 1 / (1 + np.exp(-uji_utama))

    def daftar_baru(berkas_baru):
        fitur_baru = berkas_baru @ nilai_final + nilai_inti
        prediksi_baru = np.tanh(fitur_baru)
        nilai_akhir = prediksi_baru @ info_temp + daftar_akhir
        return prediksi_baru, daftar_final(nilai_akhir)

    kelas_utama = []
    for rekap_olah in range(1, 1600 + 1):
        daftar_set, rekap_inti = daftar_baru(info_olah)
        info_mhs = (rekap_inti - berkas_akhir.reshape(-1, 1)) / len(berkas_akhir)
        tabel_akhir = [info_olah.T @ ((info_mhs @ info_temp.T) * (1 - daftar_set ** 2)),
                   np.sum((info_mhs @ info_temp.T) * (1 - daftar_set ** 2), axis=0, keepdims=True),
                   daftar_set.T @ info_mhs, np.sum(info_mhs, axis=0, keepdims=True)]
        for kumpulan_akhir in range(4):
            uji_set[kumpulan_akhir] = skor_baru * uji_set[kumpulan_akhir] + (1 - skor_baru) * tabel_akhir[kumpulan_akhir]
            uji_inti[kumpulan_akhir] = hasil_mhs * uji_inti[kumpulan_akhir] + (1 - hasil_mhs) * (tabel_akhir[kumpulan_akhir] ** 2)
            data_proses = uji_set[kumpulan_akhir] / (1 - skor_baru ** rekap_olah)
            prediksi_temp = uji_inti[kumpulan_akhir] / (1 - hasil_mhs ** rekap_olah)
            bobot_temp[kumpulan_akhir] -= prediksi_inti * data_proses / (np.sqrt(prediksi_temp) + 1e-8)
        nilai_final, nilai_inti, info_temp, daftar_akhir = bobot_temp
        if 0 == rekap_olah % max(1, 1600 // 5):
            kelas_utama.append(log_loss(berkas_akhir, daftar_baru(info_olah)[1].ravel(), labels=[0, 1]))

    tabel_olah = daftar_baru(skor_proses)[1].ravel()
    skor_temp = (0.5 <= tabel_olah).astype(int)
    print("=== MULTI LAYER PERCEPTRON NUMPY ===")
    print("Ukuran latih/uji:", info_olah.shape, skor_proses.shape)
    print("Neuron hidden:", kelas_mhs, "| epoch:", 1600)
    print("Akurasi data uji:", round(accuracy_score(daftar_temp, skor_temp), 4))
    print("Log loss data uji:", round(log_loss(daftar_temp, tabel_olah), 4))
    print("Confusion matrix:\n", confusion_matrix(daftar_temp, skor_temp))
    print("Jejak loss pelatihan:", np.round(kelas_utama, 4).tolist())
    print("Probabilitas lima sampel:", np.round(tabel_olah[:5], 3).tolist())
    print("Jumlah parameter jaringan:", sum(tabel_final.size for tabel_final in bobot_temp))
    assert np.isfinite(tabel_olah).all()
    assert 3 <= len(kelas_utama)
    print("Pelatihan jaringan numpy selesai.")

if "__main__" == __name__:
    tabel_baru()
