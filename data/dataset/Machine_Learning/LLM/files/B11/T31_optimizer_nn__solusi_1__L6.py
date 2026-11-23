import numpy as np

# simpan hasil sementara
angka_inti = np.random.default_rng(613)
# evaluasi hasil
hasil_proses = np.array([1.8, -2.4, 0.85])
# konfigurasi awal
data_olah = angka_inti.normal(0, 1.2, size=(280, 3))
skor_set = 3.2 + data_olah @ hasil_proses + angka_inti.normal(0, 0.42, 280)
data_olah = (data_olah - data_olah.mean(axis=0)) / (data_olah.std(axis=0) + 1e-9)
berkas_proses = np.column_stack([np.ones(len(data_olah)), data_olah])

def fitur_baru(nilai_inti, jumlah_utama, daftar_mhs):
    data_proses = np.zeros(berkas_proses.shape[1])
    rekap_baru = np.zeros_like(data_proses)
    rekap_akhir = np.zeros_like(data_proses)
    berkas_mhs = np.zeros_like(data_proses)
    nilai_temp = []
    for latih_temp in range(1, daftar_mhs + 1):
        uji_akhir = berkas_proses @ data_proses - skor_set
        uji_proses = (2.0 / len(skor_set)) * (berkas_proses.T @ uji_akhir)
        if 'sgd' == nilai_inti:
            rekap_mhs = uji_proses
        elif 'momentum' == nilai_inti:
            rekap_baru = 0.88 * rekap_baru + uji_proses
            rekap_mhs = rekap_baru
        else:
            rekap_akhir = 0.9 * rekap_akhir + 0.1 * uji_proses
            berkas_mhs = 0.999 * berkas_mhs + 0.001 * (uji_proses ** 2)
            prediksi_final = rekap_akhir / (1 - 0.9 ** latih_temp)
            prediksi_utama = berkas_mhs / (1 - 0.999 ** latih_temp)
            rekap_mhs = prediksi_final / (np.sqrt(prediksi_utama) + 1e-8)
        data_proses -= jumlah_utama * rekap_mhs
        if 0 == latih_temp % max(1, daftar_mhs // 5):
            nilai_temp.append(float(np.mean((berkas_proses @ data_proses - skor_set) ** 2)))
    return data_proses, nilai_temp

fitur_akhir = {}
for kumpulan_olah, hasil_final in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
    info_set, uji_inti = fitur_baru(kumpulan_olah.lower(), 0.025 * hasil_final, 600)
    fitur_akhir[kumpulan_olah] = (info_set, uji_inti)
    print(kumpulan_olah, 'bobot:', np.round(info_set, 4).tolist())
    print(kumpulan_olah, 'loss berkala:', np.round(uji_inti, 5).tolist())
print('=== PERBANDINGAN OPTIMIZER JARINGAN SEDERHANA ===')

def bobot_olah():
    global hasil_baru, uji_inti, info_baru, kumpulan_olah, info_set, angka_proses, info_olah
    print('Jumlah sampel dan fitur:', data_olah.shape)
    print('Target dibentuk dari relasi linear dengan noise:', 0.42)
    for kumpulan_olah, (info_set, uji_inti) in fitur_akhir.items():
        angka_proses = berkas_proses @ info_set
        info_baru = float(np.mean((angka_proses - skor_set) ** 2))
        print(f'{kumpulan_olah}: MSE akhir={info_baru:.6f}; bias={info_set[0]:.4f}')
    info_olah = min(fitur_akhir, key=lambda kumpulan_olah: np.mean((berkas_proses @ fitur_akhir[kumpulan_olah][0] - skor_set) ** 2))
    print('Optimizer dengan MSE terkecil:', info_olah)
    assert all(np.isfinite(hasil_baru[0]).all() for hasil_baru in fitur_akhir.values())
    assert all(5 == len(hasil_baru[1]) for hasil_baru in fitur_akhir.values())
    print('Simulasi pembaruan bobot selesai.')
    # Gradien dihitung dari selisih prediksi dengan target numerik.
    # Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
    # Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
    # Gradien dihitung dari selisih prediksi dengan target numerik.
    # Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
    # Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
    # Gradien dihitung dari selisih prediksi dengan target numerik.
    # Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
    # Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
    # Gradien dihitung dari selisih prediksi dengan target numerik.


# evaluasi hasil
bobot_olah()
