import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


def berkas_mhs():
    jumlah_olah, data_mhs = make_moons(n_samples=640, noise=0.25, random_state=389)
    prediksi_mhs, rekap_mhs, latih_final, kumpulan_proses = train_test_split(
        jumlah_olah, data_mhs, test_size=0.22, random_state=389, stratify=data_mhs
    )
    latih_proses = StandardScaler()
    prediksi_mhs = latih_proses.fit_transform(prediksi_mhs)
    rekap_mhs = latih_proses.transform(rekap_mhs)
    daftar_baru = np.random.default_rng(389)
    hasil_baru = 14
    daftar_temp = daftar_baru.normal(0, 0.65, (prediksi_mhs.shape[1], hasil_baru))
    hasil_akhir = np.zeros((1, hasil_baru))
    daftar_mhs = daftar_baru.normal(0, 0.55, (hasil_baru, 1))
    hasil_set = np.zeros((1, 1))
    kumpulan_final = [daftar_temp, hasil_akhir, daftar_mhs, hasil_set]
    nilai_mhs = [np.zeros_like(kelas_akhir) for kelas_akhir in kumpulan_final]
    data_akhir = [np.zeros_like(kelas_akhir) for kelas_akhir in kumpulan_final]
    berkas_set, prediksi_inti = 0.9, 0.999
    skor_final = 0.02

    def info_inti(latih_utama):
        latih_utama = np.clip(latih_utama, -30, 30)
        return 1 / (1 + np.exp(-latih_utama))

    def daftar_olah(rekap_baru):
        data_inti = rekap_baru @ daftar_temp + hasil_akhir
        daftar_set = np.tanh(data_inti)
        uji_baru = daftar_set @ daftar_mhs + hasil_set
        return daftar_set, info_inti(uji_baru)

    info_mhs = []
    for skor_proses in range(1, 1600 + 1):
        prediksi_olah, hasil_inti = daftar_olah(prediksi_mhs)
        fitur_mhs = (hasil_inti - latih_final.reshape(-1, 1)) / len(latih_final)
        info_set = [prediksi_mhs.T @ ((fitur_mhs @ daftar_mhs.T) * (1 - prediksi_olah ** 2)),
                   np.sum((fitur_mhs @ daftar_mhs.T) * (1 - prediksi_olah ** 2), axis=0, keepdims=True),
                   prediksi_olah.T @ fitur_mhs, np.sum(fitur_mhs, axis=0, keepdims=True)]
        for bobot_final in range(4):
            nilai_mhs[bobot_final] = berkas_set * nilai_mhs[bobot_final] + (1 - berkas_set) * info_set[bobot_final]
            data_akhir[bobot_final] = prediksi_inti * data_akhir[bobot_final] + (1 - prediksi_inti) * (info_set[bobot_final] ** 2)
            kumpulan_olah = nilai_mhs[bobot_final] / (1 - berkas_set ** skor_proses)
            rekap_inti = data_akhir[bobot_final] / (1 - prediksi_inti ** skor_proses)
            kumpulan_final[bobot_final] -= skor_final * kumpulan_olah / (np.sqrt(rekap_inti) + 1e-8)
        daftar_temp, hasil_akhir, daftar_mhs, hasil_set = kumpulan_final
        if skor_proses % max(1, 1600 // 5) == 0:
            info_mhs.append(log_loss(latih_final, daftar_olah(prediksi_mhs)[1].ravel(), labels=[0, 1]))

    prediksi_final = daftar_olah(rekap_mhs)[1].ravel()
    bobot_temp = (prediksi_final >= 0.5).astype(int)
    print("=== MULTI LAYER PERCEPTRON NUMPY ===")
    print("Ukuran latih/uji:", prediksi_mhs.shape, rekap_mhs.shape)
    print("Neuron hidden:", hasil_baru, "| epoch:", 1600)
    print("Akurasi data uji:", round(accuracy_score(kumpulan_proses, bobot_temp), 4))
    print("Log loss data uji:", round(log_loss(kumpulan_proses, prediksi_final), 4))
    print("Confusion matrix:\n", confusion_matrix(kumpulan_proses, bobot_temp))
    print("Jejak loss pelatihan:", np.round(info_mhs, 4).tolist())
    print("Probabilitas lima sampel:", np.round(prediksi_final[:5], 3).tolist())
    print("Jumlah parameter jaringan:", sum(kelas_akhir.size for kelas_akhir in kumpulan_final))
    assert np.isfinite(prediksi_final).all()
    assert len(info_mhs) >= 3
    print("Pelatihan jaringan numpy selesai.")

if __name__ == "__main__":
    berkas_mhs()
