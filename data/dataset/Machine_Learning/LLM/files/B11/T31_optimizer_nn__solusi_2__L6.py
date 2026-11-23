import numpy as np


# simpan hasil sementara
def hasil_baru():
    jumlah_utama = np.random.default_rng(647)
    kelas_inti = jumlah_utama.normal(0, 1.6, size=(360, 3))
    fitur_baru = np.array([1.8, -2.4, 0.85])
    data_proses = 3.2 + kelas_inti @ fitur_baru + jumlah_utama.normal(0, 0.55, 360)
    kelas_inti = (kelas_inti - kelas_inti.mean(axis=0)) / (kelas_inti.std(axis=0) + 1e-9)
    data_olah = np.column_stack([np.ones(len(kelas_inti)), kelas_inti])

    def info_baru(nilai_inti, angka_set, latih_temp):
        rekap_baru = np.zeros(data_olah.shape[1])
        prediksi_utama = np.zeros_like(rekap_baru)
        hasil_final = np.zeros_like(rekap_baru)
        angka_final = np.zeros_like(rekap_baru)
        bobot_olah = []
        for berkas_mhs in range(1, latih_temp + 1):
            berkas_proses = data_olah @ rekap_baru - data_proses
            rekap_akhir = (2.0 / len(data_proses)) * (data_olah.T @ berkas_proses)
            if 'sgd' == nilai_inti:
                hasil_proses = rekap_akhir
            elif 'momentum' == nilai_inti:
                prediksi_utama = 0.88 * prediksi_utama + rekap_akhir
                hasil_proses = prediksi_utama
            else:
                hasil_final = 0.9 * hasil_final + 0.1 * rekap_akhir
                angka_final = 0.999 * angka_final + 0.001 * (rekap_akhir ** 2)
                nilai_temp = hasil_final / (1 - 0.9 ** berkas_mhs)
                rekap_mhs = angka_final / (1 - 0.999 ** berkas_mhs)
                hasil_proses = nilai_temp / (np.sqrt(rekap_mhs) + 1e-8)
            rekap_baru -= angka_set * hasil_proses
            if 0 == berkas_mhs % max(1, latih_temp // 5):
                bobot_olah.append(float(np.mean((data_olah @ rekap_baru - data_proses) ** 2)))
        return rekap_baru, bobot_olah

    uji_proses = {}
    for info_proses, uji_akhir in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
        kumpulan_olah, uji_inti = info_baru(info_proses.lower(), 0.02 * uji_akhir, 720)
        uji_proses[info_proses] = (kumpulan_olah, uji_inti)
        print(info_proses, 'bobot:', np.round(kumpulan_olah, 4).tolist())
        print(info_proses, 'loss berkala:', np.round(uji_inti, 5).tolist())
    print('=== PERBANDINGAN OPTIMIZER JARINGAN SEDERHANA ===')
    print('Jumlah sampel dan fitur:', kelas_inti.shape)
    print('Target dibentuk dari relasi linear dengan noise:', 0.55)
    for info_proses, (kumpulan_olah, uji_inti) in uji_proses.items():
        info_mhs = data_olah @ kumpulan_olah
        prediksi_final = float(np.mean((info_mhs - data_proses) ** 2))
        print(f'{info_proses}: MSE akhir={prediksi_final:.6f}; bias={kumpulan_olah[0]:.4f}')
    daftar_mhs = min(uji_proses, key=lambda info_proses: np.mean((data_olah @ uji_proses[info_proses][0] - data_proses) ** 2))
    print('Optimizer dengan MSE terkecil:', daftar_mhs)
    assert all(np.isfinite(fitur_akhir[0]).all() for fitur_akhir in uji_proses.values())
    assert all(5 == len(fitur_akhir[1]) for fitur_akhir in uji_proses.values())
    print('Simulasi pembaruan bobot selesai.')

# evaluasi hasil
if "__main__" == __name__:
    hasil_baru()
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
