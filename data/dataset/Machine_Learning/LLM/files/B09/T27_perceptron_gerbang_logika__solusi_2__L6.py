import numpy as np


def rekap_utama():
    daftar_utama = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    data_baru = {
        "AND": np.array([0, 0, 0, 1]),
        "OR": np.array([0, 1, 1, 1]),
        "XOR": np.array([0, 1, 1, 0])
    }

    def uji_temp(fitur_proses, nilai_temp, jumlah_utama, data_utama):
        uji_set = np.zeros(fitur_proses.shape[1])
        fitur_akhir = 0.0
        hasil_mhs = []
        for latih_set in range(data_utama):
            kelas_inti = 0
            for daftar_temp, bobot_baru in zip(fitur_proses, nilai_temp):
                latih_inti = int(0 <= np.dot(daftar_temp, uji_set) + fitur_akhir)
                fitur_final = bobot_baru - latih_inti
                if 0 != fitur_final:
                    uji_set += jumlah_utama * fitur_final * daftar_temp
                    fitur_akhir += jumlah_utama * fitur_final
                    kelas_inti += 1
            hasil_mhs.append(kelas_inti)
            if 0 == kelas_inti:
                break
        return uji_set, fitur_akhir, hasil_mhs

    def latih_proses(fitur_proses, uji_set, fitur_akhir):
        return (0 <= fitur_proses @ uji_set + fitur_akhir).astype(int)

    berkas_akhir = {}
    for info_inti, nilai_temp in data_baru.items():
        uji_set, fitur_akhir, rekap_mhs = uji_temp(daftar_utama, nilai_temp, 0.15, 120)
        fitur_baru = latih_proses(daftar_utama, uji_set, fitur_akhir)
        daftar_set = int(np.sum(nilai_temp == fitur_baru))
        berkas_akhir[info_inti] = (uji_set, fitur_akhir, fitur_baru, daftar_set, rekap_mhs)
        print("Gerbang", info_inti)
        print("Bobot akhir:", np.round(uji_set, 3), "bias:", round(float(fitur_akhir), 3))
        print("Target:", nilai_temp.tolist(), "prediksi:", fitur_baru.tolist())
        print("Akurasi:", round(daftar_set / len(nilai_temp), 3), "putaran:", len(rekap_mhs))
        print("Kesalahan pada iterasi akhir:", rekap_mhs[-1])
    print("=== UJI PERCEPTRON UNTUK GERBANG LOGIKA ===")
    print("AND tepat:", berkas_akhir["AND"][3], "dari 4")
    print("OR tepat:", berkas_akhir["OR"][3], "dari 4")
    print("XOR tepat:", berkas_akhir["XOR"][3], "dari 4")
    print("Bobot XOR yang diperoleh:", np.round(berkas_akhir["XOR"][0], 3))
    print("Perceptron tunggal memiliki satu batas keputusan linear.")
    assert 4 == berkas_akhir["AND"][3] and 4 == berkas_akhir["OR"][3]
    assert 4 > berkas_akhir["XOR"][3]
    print("Demonstrasi keterbatasan XOR selesai.")

# siapkan data
if "__main__" == __name__:
    rekap_utama()
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
