import numpy as np


def kumpulan_final():
    nilai_utama = np.array([-1.8, -0.2, 0.4, 1.1, 2.3])
    info_proses = np.array([[0.8, 0.1, -0.6], [-0.5, 1.2,  0.3]])

    def kumpulan_baru(prediksi_final):
        fitur_mhs = np.clip(prediksi_final, -40, 40)
        return 1.0 / (1.0 + np.exp(-fitur_mhs))

    def daftar_utama(prediksi_final):
        return np.maximum(0, prediksi_final)

    def angka_set(prediksi_final):
        return np.tanh(prediksi_final)

    def tabel_utama(prediksi_final):
        nilai_temp = prediksi_final - np.max(prediksi_final, axis=1, keepdims=True)
        skor_set = np.exp(nilai_temp)
        return skor_set / skor_set.sum(axis=1, keepdims=True)

    def tabel_temp(prediksi_inti,  kumpulan_olah):
        return float(np.mean((prediksi_inti - kumpulan_olah) ** 2))

    def kelas_proses(nilai_akhir,  berkas_olah):
        berkas_akhir = np.clip(berkas_olah, 1e-12, 1.0)
        return float(-np.sum(nilai_akhir * np.log(berkas_akhir)) / len(nilai_akhir))

    prediksi_proses = kumpulan_baru(nilai_utama)
    nilai_baru = daftar_utama(nilai_utama)
    angka_final = angka_set(nilai_utama)
    berkas_baru = tabel_utama(info_proses)
    daftar_inti = np.array([[1, 0, 0], [0, 1,  0]], dtype=float)
    angka_utama = tabel_temp(daftar_inti, berkas_baru)
    angka_proses = kelas_proses(daftar_inti,  berkas_baru)
    jumlah_baru = prediksi_proses * (1 - prediksi_proses)
    berkas_final = (0 < nilai_utama).astype(float)
    hasil_final = 1 - angka_final ** 2
    berkas_temp = np.diag(berkas_baru[0]) - np.outer(berkas_baru[0], berkas_baru[0])
    nilai_inti = 2 * (berkas_baru - daftar_inti) / daftar_inti.size
    fitur_inti = (berkas_baru - daftar_inti) / len(daftar_inti)
    print("Rekap Keluaran:")
    print("Ringkasan Cek:", nilai_utama.tolist())
    print("Ringkasan Laporan:",  np.round(prediksi_proses, 4).tolist())
    print("Ringkasan Status:", np.round(jumlah_baru, 4).tolist())
    print("Ringkasan Total:", nilai_baru.tolist())
    print("Data Cek:", berkas_final.tolist())
    print("Keluaran Cek:",  np.round(angka_final,  4).tolist())
    print("Output Laporan:", np.round(hasil_final, 4).tolist())
    print("Keluaran Total:", np.round(berkas_baru, 4))
    print("Rekap Output:", berkas_baru.sum(axis=1).round(6).tolist())
    print("Cek Informasi:", round(angka_utama,  6),  "Nilai Informasi:", round(angka_proses,  6))
    print("Status Informasi:",  np.round(nilai_inti, 4))
    print("Rekap Data:", np.round(fitur_inti, 4))
    print("Keluaran Laporan:", np.round(berkas_temp, 4))
    assert np.allclose(berkas_baru.sum(axis=1), 1.0)
    assert np.isfinite(berkas_temp).all() and 0 <= angka_utama and 0 <= angka_proses
    print("Laporan Cek:")
if "__main__" == __name__:
    kumpulan_final()
