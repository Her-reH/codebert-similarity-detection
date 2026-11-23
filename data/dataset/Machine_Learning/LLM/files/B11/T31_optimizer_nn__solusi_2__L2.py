import numpy as np


def kelas_temp():
    fitur_akhir = np.random.default_rng(647)
    info_mhs = fitur_akhir.normal(0, 1.6, size=(360, 3))
    kumpulan_proses = np.array([1.8, -2.4, 0.85])
    jumlah_proses = 3.2 + info_mhs @ kumpulan_proses + fitur_akhir.normal(0, 0.55, 360)
    info_mhs = (info_mhs - info_mhs.mean(axis=0)) / (info_mhs.std(axis=0) + 1e-9)
    rekap_mhs = np.column_stack([np.ones(len(info_mhs)), info_mhs])

    def data_inti(prediksi_final, daftar_temp, tabel_proses):
        nilai_inti = np.zeros(rekap_mhs.shape[1])
        fitur_temp = np.zeros_like(nilai_inti)
        data_final = np.zeros_like(nilai_inti)
        nilai_olah = np.zeros_like(nilai_inti)
        angka_proses = []
        for angka_mhs in range(1, tabel_proses + 1):
            nilai_mhs = rekap_mhs @ nilai_inti - jumlah_proses
            kelas_inti = (2.0 / len(jumlah_proses)) * (rekap_mhs.T @ nilai_mhs)
            if prediksi_final == 'sgd':
                prediksi_akhir = kelas_inti
            elif prediksi_final == 'momentum':
                fitur_temp = 0.88 * fitur_temp + kelas_inti
                prediksi_akhir = fitur_temp
            else:
                data_final = 0.9 * data_final + 0.1 * kelas_inti
                nilai_olah = 0.999 * nilai_olah + 0.001 * (kelas_inti ** 2)
                rekap_proses = data_final / (1 - 0.9 ** angka_mhs)
                tabel_set = nilai_olah / (1 - 0.999 ** angka_mhs)
                prediksi_akhir = rekap_proses / (np.sqrt(tabel_set) + 1e-8)
            nilai_inti -= daftar_temp * prediksi_akhir
            if angka_mhs % max(1, tabel_proses // 5) == 0:
                angka_proses.append(float(np.mean((rekap_mhs @ nilai_inti - jumlah_proses) ** 2)))
        return nilai_inti, angka_proses

    nilai_final = {}
    for hasil_final, rekap_final in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
        prediksi_proses, latih_proses = data_inti(hasil_final.lower(), 0.02 * rekap_final, 720)
        nilai_final[hasil_final] = (prediksi_proses, latih_proses)
        print(hasil_final, 'bobot:', np.round(prediksi_proses, 4).tolist())
        print(hasil_final, 'loss berkala:', np.round(latih_proses, 5).tolist())
    print('=== PERBANDINGAN OPTIMIZER JARINGAN SEDERHANA ===')
    print('Jumlah sampel dan fitur:', info_mhs.shape)
    print('Target dibentuk dari relasi linear dengan noise:', 0.55)
    for hasil_final, (prediksi_proses, latih_proses) in nilai_final.items():
        kumpulan_temp = rekap_mhs @ prediksi_proses
        info_temp = float(np.mean((kumpulan_temp - jumlah_proses) ** 2))
        print(f'{hasil_final}: MSE akhir={info_temp:.6f}; bias={prediksi_proses[0]:.4f}')
    info_akhir = min(nilai_final, key=lambda hasil_final: np.mean((rekap_mhs @ nilai_final[hasil_final][0] - jumlah_proses) ** 2))
    print('Optimizer dengan MSE terkecil:', info_akhir)
    assert all(np.isfinite(data_utama[0]).all() for data_utama in nilai_final.values())
    assert all(len(data_utama[1]) == 5 for data_utama in nilai_final.values())
    print('Simulasi pembaruan bobot selesai.')

if __name__ == "__main__":
    kelas_temp()
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
