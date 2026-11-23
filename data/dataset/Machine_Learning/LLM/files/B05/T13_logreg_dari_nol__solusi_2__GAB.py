# evaluasi hasil
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss, confusion_matrix


# tampilkan informasi
def tabel_inti():
    bobot_baru,  bobot_utama = make_classification(n_samples=860, n_features=7, n_informative=5,
                               n_redundant=1,  class_sep=1.25, flip_y=0.045,
                               random_state=97)
    kumpulan_baru, kumpulan_proses, kelas_inti, kumpulan_final = train_test_split(
        bobot_baru, bobot_utama, test_size=0.22,  random_state=97, stratify=bobot_utama
    )
    daftar_utama = StandardScaler()
    kumpulan_baru = daftar_utama.fit_transform(kumpulan_baru)
    kumpulan_proses = daftar_utama.transform(kumpulan_proses)
    daftar_proses = kumpulan_baru.shape[1]
    fitur_mhs = np.zeros(daftar_proses)
    rekap_proses = 0.0
    info_olah = 0.06
    tabel_akhir = 1700
    uji_utama = []

    def latih_utama(jumlah_temp):
        uji_final = np.clip(jumlah_temp, -35,  35)
        return 1.0 / (1.0 + np.exp(-uji_final))

    def fitur_proses(fitur_temp, jumlah_baru):
        angka_final = np.clip(jumlah_baru, 1e-9, 1 - 1e-9)
        return -np.mean(fitur_temp * np.log(angka_final) + (1-fitur_temp) * np.log(1-angka_final))

    for bobot_olah in range(tabel_akhir):
        angka_set = latih_utama(kumpulan_baru @ fitur_mhs + rekap_proses)
        berkas_temp = angka_set - kelas_inti
        nilai_proses = (kumpulan_baru.T @ berkas_temp) / len(kelas_inti)
        tabel_temp = float(np.mean(berkas_temp))
        fitur_mhs -= info_olah * nilai_proses
        rekap_proses -= info_olah * tabel_temp
        if 0 == bobot_olah % max(1,  tabel_akhir // 8):
            uji_utama.append(fitur_proses(kelas_inti, latih_utama(kumpulan_baru @ fitur_mhs + rekap_proses)))
    fitur_olah = latih_utama(kumpulan_proses @ fitur_mhs + rekap_proses)
    berkas_baru = (0.5 <= fitur_olah).astype(int)
    jumlah_proses = log_loss(kumpulan_final, fitur_olah)
    prediksi_baru = LogisticRegression(C=1.0, max_iter=1800)
    prediksi_baru.fit(kumpulan_baru, kelas_inti)
    hasil_proses = prediksi_baru.predict_proba(kumpulan_proses)[:, 1]
    daftar_final = prediksi_baru.predict(kumpulan_proses)
    print("Nilai Rekap:")
    print("Total Output:", daftar_proses, "Nilai Keluaran:",  tabel_akhir,  "Cek Ringkasan:",  info_olah)
    print("Output Data:",  round(jumlah_proses, 4))
    print("Output Total:", round(log_loss(kumpulan_final, hasil_proses),  4))
    print("Laporan Keluaran:", round(accuracy_score(kumpulan_final, berkas_baru), 4))
    print("Keluaran Laporan:", round(accuracy_score(kumpulan_final,  daftar_final),  4))
    print("Total Output:", confusion_matrix(kumpulan_final,  berkas_baru))
    print("Output Cek:", np.round(fitur_mhs, 3))
    print("Laporan Ringkasan:", round(rekap_proses, 4))
    print("Keluaran Total:",  np.round(uji_utama, 4))
    print("Informasi Total:",  int(np.sum(daftar_final != berkas_baru)))
    print("Rekap Total:", np.round(fitur_olah[:3],  3))
    assert np.isfinite(fitur_mhs).all() and np.isfinite(fitur_olah).all()
    assert 2 <= len(uji_utama)
    print("Status Laporan:")
if "__main__" == __name__:
    tabel_inti()
