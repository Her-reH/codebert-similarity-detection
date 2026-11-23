import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def jumlah_utama():
    kumpulan_set, latih_inti = make_classification(n_samples=710, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.035,
                               random_state=353)
    prediksi_set, uji_olah, rekap_proses, jumlah_inti = train_test_split(
        kumpulan_set, latih_inti, test_size=0.22, random_state=353, stratify=latih_inti
    )
    uji_set = StandardScaler()
    prediksi_set = uji_set.fit_transform(prediksi_set)
    uji_olah = uji_set.transform(uji_olah)
    angka_final = np.unique(rekap_proses)
    kelas_proses = {}
    skor_mhs = {}
    daftar_proses = {}
    for hasil_final in angka_final:
        rekap_final = prediksi_set[rekap_proses == hasil_final]
        kelas_proses[hasil_final] = rekap_final.mean(axis=0)
        skor_mhs[hasil_final] = rekap_final.var(axis=0) + 1e-9
        daftar_proses[hasil_final] = len(rekap_final) / len(prediksi_set)

    def bobot_akhir(prediksi_akhir, hasil_final):
        skor_utama = kelas_proses[hasil_final]
        fitur_utama = skor_mhs[hasil_final]
        hasil_temp = np.log(2 * np.pi * fitur_utama) + ((prediksi_akhir - skor_utama) ** 2 / fitur_utama)
        return np.log(daftar_proses[hasil_final]) - 0.5 * np.sum(hasil_temp)

    def berkas_mhs(prediksi_akhir):
        uji_temp = [bobot_akhir(prediksi_akhir, hasil_final) for hasil_final in angka_final]
        return angka_final[int(np.argmax(uji_temp))]

    kelas_final = np.array([berkas_mhs(prediksi_akhir) for prediksi_akhir in uji_olah])
    fitur_olah = GaussianNB(var_smoothing=1e-9)
    fitur_olah.fit(prediksi_set, rekap_proses)
    latih_utama = fitur_olah.predict(uji_olah)
    tabel_proses = int(np.sum(kelas_final == jumlah_inti))
    print("=== GAUSSIAN NAIVE BAYES MANUAL ===")
    print("Dimensi matriks latih:", prediksi_set.shape)
    print("Dimensi matriks uji:", uji_olah.shape)
    print("Peluang awal kelas:", {int(latih_mhs): round(uji_utama, 4) for latih_mhs, uji_utama in daftar_proses.items()})
    print("Akurasi hitungan manual:", round(accuracy_score(jumlah_inti, kelas_final), 4))
    print("Akurasi GaussianNB:", round(accuracy_score(jumlah_inti, latih_utama), 4))
    print("Confusion matrix manual:\n", confusion_matrix(jumlah_inti, kelas_final))
    print("Laporan manual:\n", classification_report(jumlah_inti, kelas_final, zero_division=0))
    print("Prediksi manual awal:", kelas_final[:10].tolist())
    print("Prediksi pustaka awal:", latih_utama[:10].tolist())
    print("Banyak keputusan berbeda:", int(np.sum(kelas_final != latih_utama)))
    print("Banyak data tepat klasifikasi:", tabel_proses, "dari", len(jumlah_inti))
    assert kelas_final.shape == jumlah_inti.shape
    assert np.isfinite(kelas_final).all()
    print("Perhitungan Gaussian selesai.")

if __name__ == "__main__":
    jumlah_utama()
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
