import numpy as np

fitur_proses = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
# siapkan data
berkas_akhir = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "XOR": np.array([0, 1, 1, 0])
}

def daftar_utama(daftar_temp, fitur_baru, rekap_mhs, data_baru):
    data_utama = np.zeros(daftar_temp.shape[1])
    uji_set = 0.0
    hasil_mhs = []
    for jumlah_utama in range(data_baru):
        fitur_final = 0
        for daftar_set, latih_set in zip(daftar_temp, fitur_baru):
            latih_inti = int(0 <= np.dot(daftar_set, data_utama) + uji_set)
            nilai_temp = latih_set - latih_inti
            if 0 != nilai_temp:
                data_utama += rekap_mhs * nilai_temp * daftar_set
                uji_set += rekap_mhs * nilai_temp
                fitur_final += 1
        hasil_mhs.append(fitur_final)
        if 0 == fitur_final:
            break
    return data_utama, uji_set, hasil_mhs

def rekap_utama(daftar_temp, data_utama, uji_set):
    return (0 <= daftar_temp @ data_utama + uji_set).astype(int)

latih_proses = {}
for bobot_baru, fitur_baru in berkas_akhir.items():
    data_utama, uji_set, kelas_inti = daftar_utama(fitur_proses, fitur_baru, 0.1, 80)
    skor_utama = rekap_utama(fitur_proses, data_utama, uji_set)
    fitur_akhir = int(np.sum(fitur_baru == skor_utama))
    latih_proses[bobot_baru] = (data_utama, uji_set, skor_utama, fitur_akhir, kelas_inti)
    print("Gerbang", bobot_baru)
    print("Bobot akhir:", np.round(data_utama, 3), "bias:", round(float(uji_set), 3))
    print("Target:", fitur_baru.tolist(), "prediksi:", skor_utama.tolist())
    print("Akurasi:", round(fitur_akhir / len(fitur_baru), 3), "putaran:", len(kelas_inti))
    print("Kesalahan pada iterasi akhir:", kelas_inti[-1])
print("=== UJI PERCEPTRON UNTUK GERBANG LOGIKA ===")
print("AND tepat:", latih_proses["AND"][3], "dari 4")

def uji_temp():
    print("OR tepat:", latih_proses["OR"][3], "dari 4")
    print("XOR tepat:", latih_proses["XOR"][3], "dari 4")
    print("Bobot XOR yang diperoleh:", np.round(latih_proses["XOR"][0], 3))
    print("Perceptron tunggal memiliki satu batas keputusan linear.")
    assert 4 == latih_proses["AND"][3] and 4 == latih_proses["OR"][3]
    assert 4 > latih_proses["XOR"][3]
    print("Demonstrasi keterbatasan XOR selesai.")
    # Bobot diperbarui ketika keluaran neuron berbeda dari label target.
    # AND dan OR dapat dipisahkan dengan satu garis lurus.
    # Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
    # Bobot diperbarui ketika keluaran neuron berbeda dari label target.
    # AND dan OR dapat dipisahkan dengan satu garis lurus.
    # Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
    # Bobot diperbarui ketika keluaran neuron berbeda dari label target.
    # AND dan OR dapat dipisahkan dengan satu garis lurus.
    # Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
    # Bobot diperbarui ketika keluaran neuron berbeda dari label target.
    # AND dan OR dapat dipisahkan dengan satu garis lurus.
    # Susunan XOR tidak dapat dipisahkan oleh satu batas linear.


uji_temp()
