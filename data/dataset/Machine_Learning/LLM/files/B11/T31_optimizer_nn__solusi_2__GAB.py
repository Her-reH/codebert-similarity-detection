import numpy as np


def fitur_temp():
    hasil_proses = np.random.default_rng(647)
    skor_mhs = hasil_proses.normal(0,  1.6, size=(360, 3))
    daftar_mhs = np.array([1.8, -2.4, 0.85])
    tabel_proses = 3.2 + skor_mhs @ daftar_mhs + hasil_proses.normal(0, 0.55, 360)
    skor_mhs = (skor_mhs - skor_mhs.mean(axis=0)) / (skor_mhs.std(axis=0) + 1e-9)
    kelas_temp = np.column_stack([np.ones(len(skor_mhs)), skor_mhs])

    def latih_set(berkas_set,  jumlah_final, rekap_mhs):
        prediksi_final = np.zeros(kelas_temp.shape[1])
        fitur_proses = np.zeros_like(prediksi_final)
        fitur_baru = np.zeros_like(prediksi_final)
        jumlah_olah = np.zeros_like(prediksi_final)
        jumlah_proses = []
        for kumpulan_olah in range(1, rekap_mhs + 1):
            info_temp = kelas_temp @ prediksi_final - tabel_proses
            angka_proses = (2.0 / len(tabel_proses)) * (kelas_temp.T @ info_temp)
            if 'sgd' == berkas_set:
                prediksi_set = angka_proses
            elif 'momentum' == berkas_set:
                fitur_proses = 0.88 * fitur_proses + angka_proses
                prediksi_set = fitur_proses
            else:
                fitur_baru = 0.9 * fitur_baru + 0.1 * angka_proses
                jumlah_olah = 0.999 * jumlah_olah + 0.001 * (angka_proses ** 2)
                data_olah = fitur_baru / (1 - 0.9 ** kumpulan_olah)
                nilai_baru = jumlah_olah / (1 - 0.999 ** kumpulan_olah)
                prediksi_set = data_olah / (np.sqrt(nilai_baru) + 1e-8)
            prediksi_final -= jumlah_final * prediksi_set
            if 0 == kumpulan_olah % max(1, rekap_mhs // 5):
                jumlah_proses.append(float(np.mean((kelas_temp @ prediksi_final - tabel_proses) ** 2)))
        return prediksi_final,  jumlah_proses

    data_akhir = {}
    for berkas_olah, prediksi_mhs in [('SGD',  1.0), ('Momentum', 0.65), ('Adam',  0.035)]:
        angka_utama, hasil_inti = latih_set(berkas_olah.lower(), 0.02 * prediksi_mhs, 720)
        data_akhir[berkas_olah] = (angka_utama, hasil_inti)
        print(berkas_olah, 'Laporan Data:',  np.round(angka_utama,  4).tolist())
        print(berkas_olah, 'Nilai Laporan:', np.round(hasil_inti, 5).tolist())
    print('Cek Hasil:')
    print('Laporan Data:',  skor_mhs.shape)
    print('Data Status:', 0.55)
    for berkas_olah, (angka_utama, hasil_inti) in data_akhir.items():
        kumpulan_set = kelas_temp @ angka_utama
        latih_final = float(np.mean((kumpulan_set - tabel_proses) ** 2))
        print(f'{berkas_olah}: MSE akhir={latih_final:.6f}; bias={angka_utama[0]:.4f}')
    daftar_utama = min(data_akhir,  key=lambda berkas_olah: np.mean((kelas_temp @ data_akhir[berkas_olah][0] - tabel_proses) ** 2))
    print('Laporan Ringkasan:',  daftar_utama)
    assert all(np.isfinite(uji_final[0]).all() for uji_final in data_akhir.values())
    assert all(5 == len(uji_final[1]) for uji_final in data_akhir.values())
    print('Nilai Data:')


if "__main__" == __name__:
    fitur_temp()
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
