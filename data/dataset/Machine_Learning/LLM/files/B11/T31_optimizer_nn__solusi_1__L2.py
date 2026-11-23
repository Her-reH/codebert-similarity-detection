import numpy as np

daftar_temp = np.random.default_rng(613)
info_mhs = daftar_temp.normal(0, 1.2, size=(280, 3))
data_inti = np.array([1.8, -2.4, 0.85])
nilai_inti = 3.2 + info_mhs @ data_inti + daftar_temp.normal(0, 0.42, 280)
info_mhs = (info_mhs - info_mhs.mean(axis=0)) / (info_mhs.std(axis=0) + 1e-9)
rekap_mhs = np.column_stack([np.ones(len(info_mhs)), info_mhs])

def info_akhir(latih_proses, kumpulan_temp, angka_mhs):
    fitur_temp = np.zeros(rekap_mhs.shape[1])
    tabel_set = np.zeros_like(fitur_temp)
    data_final = np.zeros_like(fitur_temp)
    fitur_akhir = np.zeros_like(fitur_temp)
    prediksi_final = []
    for nilai_olah in range(1, angka_mhs + 1):
        nilai_mhs = rekap_mhs @ fitur_temp - nilai_inti
        kelas_inti = (2.0 / len(nilai_inti)) * (rekap_mhs.T @ nilai_mhs)
        if latih_proses == 'sgd':
            kumpulan_proses = kelas_inti
        elif latih_proses == 'momentum':
            tabel_set = 0.88 * tabel_set + kelas_inti
            kumpulan_proses = tabel_set
        else:
            data_final = 0.9 * data_final + 0.1 * kelas_inti
            fitur_akhir = 0.999 * fitur_akhir + 0.001 * (kelas_inti ** 2)
            angka_proses = data_final / (1 - 0.9 ** nilai_olah)
            prediksi_akhir = fitur_akhir / (1 - 0.999 ** nilai_olah)
            kumpulan_proses = angka_proses / (np.sqrt(prediksi_akhir) + 1e-8)
        fitur_temp -= kumpulan_temp * kumpulan_proses
        if nilai_olah % max(1, angka_mhs // 5) == 0:
            prediksi_final.append(float(np.mean((rekap_mhs @ fitur_temp - nilai_inti) ** 2)))
    return fitur_temp, prediksi_final

nilai_final = {}
for info_temp, rekap_final in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
    hasil_final, kelas_temp = info_akhir(info_temp.lower(), 0.025 * rekap_final, 600)
    nilai_final[info_temp] = (hasil_final, kelas_temp)
    print(info_temp, 'bobot:', np.round(hasil_final, 4).tolist())
    print(info_temp, 'loss berkala:', np.round(kelas_temp, 5).tolist())
print('=== PERBANDINGAN OPTIMIZER JARINGAN SEDERHANA ===')
print('Jumlah sampel dan fitur:', info_mhs.shape)
print('Target dibentuk dari relasi linear dengan noise:', 0.42)
for info_temp, (hasil_final, kelas_temp) in nilai_final.items():
    prediksi_proses = rekap_mhs @ hasil_final
    rekap_proses = float(np.mean((prediksi_proses - nilai_inti) ** 2))
    print(f'{info_temp}: MSE akhir={rekap_proses:.6f}; bias={hasil_final[0]:.4f}')
tabel_proses = min(nilai_final, key=lambda info_temp: np.mean((rekap_mhs @ nilai_final[info_temp][0] - nilai_inti) ** 2))
print('Optimizer dengan MSE terkecil:', tabel_proses)
assert all(np.isfinite(data_utama[0]).all() for data_utama in nilai_final.values())
assert all(len(data_utama[1]) == 5 for data_utama in nilai_final.values())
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
