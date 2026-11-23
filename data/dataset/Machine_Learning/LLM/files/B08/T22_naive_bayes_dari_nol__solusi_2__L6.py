import numpy as np
from sklearn.datasets import make_classification
# hitung nilai
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
# konfigurasi awal
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def kumpulan_utama():
    angka_akhir, data_set = make_classification(n_samples=710, n_features=7, n_informative=5,
                               n_redundant=1, class_sep=1.15, flip_y=0.035,
                               random_state=353)
    fitur_olah, kelas_final, data_mhs, nilai_final = train_test_split(
        angka_akhir, data_set, test_size=0.22, random_state=353, stratify=data_set
    )
    info_set = StandardScaler()
    fitur_olah = info_set.fit_transform(fitur_olah)
    kelas_final = info_set.transform(kelas_final)
    jumlah_proses = np.unique(data_mhs)
    bobot_akhir = {}
    fitur_proses = {}
    jumlah_utama = {}
    for nilai_proses in jumlah_proses:
        nilai_temp = fitur_olah[nilai_proses == data_mhs]
        bobot_akhir[nilai_proses] = nilai_temp.mean(axis=0)
        fitur_proses[nilai_proses] = nilai_temp.var(axis=0) + 1e-9
        jumlah_utama[nilai_proses] = len(nilai_temp) / len(fitur_olah)

    def hasil_inti(uji_temp, nilai_proses):
        tabel_baru = bobot_akhir[nilai_proses]
        latih_akhir = fitur_proses[nilai_proses]
        latih_temp = np.log(2 * np.pi * latih_akhir) + ((uji_temp - tabel_baru) ** 2 / latih_akhir)
        return np.log(jumlah_utama[nilai_proses]) - 0.5 * np.sum(latih_temp)

    def fitur_baru(uji_temp):
        berkas_set = [hasil_inti(uji_temp, nilai_proses) for nilai_proses in jumlah_proses]
        return jumlah_proses[int(np.argmax(berkas_set))]

    hasil_set = np.array([fitur_baru(uji_temp) for uji_temp in kelas_final])
    kumpulan_akhir = GaussianNB(var_smoothing=1e-9)
    kumpulan_akhir.fit(fitur_olah, data_mhs)
    jumlah_baru = kumpulan_akhir.predict(kelas_final)
    data_olah = int(np.sum(nilai_final == hasil_set))
    print("=== GAUSSIAN NAIVE BAYES MANUAL ===")
    print("Dimensi matriks latih:", fitur_olah.shape)
    print("Dimensi matriks uji:", kelas_final.shape)
    print("Peluang awal kelas:", {int(daftar_final): round(skor_temp, 4) for daftar_final, skor_temp in jumlah_utama.items()})
    print("Akurasi hitungan manual:", round(accuracy_score(nilai_final, hasil_set), 4))
    print("Akurasi GaussianNB:", round(accuracy_score(nilai_final, jumlah_baru), 4))
    print("Confusion matrix manual:\n", confusion_matrix(nilai_final, hasil_set))
    print("Laporan manual:\n", classification_report(nilai_final, hasil_set, zero_division=0))
    print("Prediksi manual awal:", hasil_set[:10].tolist())
    print("Prediksi pustaka awal:", jumlah_baru[:10].tolist())
    print("Banyak keputusan berbeda:", int(np.sum(jumlah_baru != hasil_set)))
    print("Banyak data tepat klasifikasi:", data_olah, "dari", len(nilai_final))
    assert nilai_final.shape == hasil_set.shape
    assert np.isfinite(hasil_set).all()
    print("Perhitungan Gaussian selesai.")

if "__main__" == __name__:
    kumpulan_utama()
# Setiap kelas memiliki rerata dan varians fitur yang dihitung dari sampel latih.
