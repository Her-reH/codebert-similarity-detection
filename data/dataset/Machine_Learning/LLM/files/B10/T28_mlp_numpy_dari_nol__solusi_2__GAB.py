import numpy as np
from sklearn.datasets import make_moons
# hitung nilai
from sklearn.model_selection import train_test_split
# bagian pelatihan model
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix
# hitung nilai
def jumlah_utama():
    daftar_set, hasil_baru = make_moons(n_samples=640, noise=0.25,  random_state=389)
    bobot_akhir, jumlah_proses, jumlah_olah,  angka_baru = train_test_split(
        daftar_set, hasil_baru, test_size=0.22, random_state=389, stratify=hasil_baru
    )
    latih_final = StandardScaler()
    bobot_akhir = latih_final.fit_transform(bobot_akhir)
    jumlah_proses = latih_final.transform(jumlah_proses)
    uji_set = np.random.default_rng(389)
    angka_set = 14
    kumpulan_final = uji_set.normal(0, 0.65,  (bobot_akhir.shape[1], angka_set))
    nilai_akhir = np.zeros((1, angka_set))
    skor_mhs = uji_set.normal(0,  0.55, (angka_set,  1))
    nilai_proses = np.zeros((1,  1))
    jumlah_inti = [kumpulan_final, nilai_akhir, skor_mhs, nilai_proses]
    bobot_utama = [np.zeros_like(berkas_baru) for berkas_baru in jumlah_inti]
    info_akhir = [np.zeros_like(berkas_baru) for berkas_baru in jumlah_inti]
    kelas_proses, latih_akhir = 0.9,  0.999
    prediksi_final = 0.02

    def prediksi_proses(fitur_temp):
        fitur_temp = np.clip(fitur_temp, -30, 30)
        return 1 / (1 + np.exp(-fitur_temp))

    def kelas_utama(berkas_mhs):
        berkas_utama = berkas_mhs @ kumpulan_final + nilai_akhir
        data_mhs = np.tanh(berkas_utama)
        daftar_baru = data_mhs @ skor_mhs + nilai_proses
        return data_mhs,  prediksi_proses(daftar_baru)

    kumpulan_olah = []
    for rekap_baru in range(1, 1600 + 1):
        hasil_inti, daftar_olah = kelas_utama(bobot_akhir)
        info_proses = (daftar_olah - jumlah_olah.reshape(-1,  1)) / len(jumlah_olah)
        bobot_final = [bobot_akhir.T @ ((info_proses @ skor_mhs.T) * (1 - hasil_inti ** 2)),
                   np.sum((info_proses @ skor_mhs.T) * (1 - hasil_inti ** 2), axis=0, keepdims=True),
                   hasil_inti.T @ info_proses,  np.sum(info_proses, axis=0, keepdims=True)]
        for skor_olah in range(4):
            bobot_utama[skor_olah] = kelas_proses * bobot_utama[skor_olah] + (1 - kelas_proses) * bobot_final[skor_olah]
            info_akhir[skor_olah] = latih_akhir * info_akhir[skor_olah] + (1 - latih_akhir) * (bobot_final[skor_olah] ** 2)
            skor_utama = bobot_utama[skor_olah] / (1 - kelas_proses ** rekap_baru)
            skor_final = info_akhir[skor_olah] / (1 - latih_akhir ** rekap_baru)
            jumlah_inti[skor_olah] -= prediksi_final * skor_utama / (np.sqrt(skor_final) + 1e-8)
        kumpulan_final, nilai_akhir,  skor_mhs,  nilai_proses = jumlah_inti
        if 0 == rekap_baru % max(1, 1600 // 5):
            kumpulan_olah.append(log_loss(jumlah_olah, kelas_utama(bobot_akhir)[1].ravel(), labels=[0,  1]))

    angka_temp = kelas_utama(jumlah_proses)[1].ravel()
    bobot_mhs = (0.5 <= angka_temp).astype(int)
    print("Total Data:")
    print("Keluaran Rekap:", bobot_akhir.shape, jumlah_proses.shape)
    print("Keluaran Data:",  angka_set,  "Cek Rekap:",  1600)
    print("Status Informasi:",  round(accuracy_score(angka_baru,  bobot_mhs), 4))
    print("Hasil Status:", round(log_loss(angka_baru, angka_temp), 4))
    print("Laporan Rekap:", confusion_matrix(angka_baru, bobot_mhs))
    print("Nilai Total:", np.round(kumpulan_olah, 4).tolist())
    print("Status Cek:", np.round(angka_temp[:5],  3).tolist())
    print("Total Cek:", sum(berkas_baru.size for berkas_baru in jumlah_inti))
    assert np.isfinite(angka_temp).all()
    assert 3 <= len(kumpulan_olah)
    print("Ringkasan Keluaran:")

if "__main__" == __name__:
    jumlah_utama()
