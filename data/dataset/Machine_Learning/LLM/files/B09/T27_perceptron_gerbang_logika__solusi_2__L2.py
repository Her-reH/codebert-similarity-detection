import numpy as np


def kelas_akhir():
    angka_final = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    nilai_olah = {
        "AND": np.array([0, 0, 0, 1]),
        "OR": np.array([0, 1, 1, 1]),
        "XOR": np.array([0, 1, 1, 0])
    }

    def angka_utama(uji_olah, hasil_temp, fitur_proses, latih_akhir):
        daftar_akhir = np.zeros(uji_olah.shape[1])
        berkas_final = 0.0
        prediksi_akhir = []
        for uji_akhir in range(latih_akhir):
            data_baru = 0
            for prediksi_inti, hasil_olah in zip(uji_olah, hasil_temp):
                fitur_inti = int(np.dot(prediksi_inti, daftar_akhir) + berkas_final >= 0)
                tabel_inti = hasil_olah - fitur_inti
                if tabel_inti != 0:
                    daftar_akhir += fitur_proses * tabel_inti * prediksi_inti
                    berkas_final += fitur_proses * tabel_inti
                    data_baru += 1
            prediksi_akhir.append(data_baru)
            if data_baru == 0:
                break
        return daftar_akhir, berkas_final, prediksi_akhir

    def angka_proses(uji_olah, daftar_akhir, berkas_final):
        return (uji_olah @ daftar_akhir + berkas_final >= 0).astype(int)

    latih_mhs = {}
    for tabel_utama, hasil_temp in nilai_olah.items():
        daftar_akhir, berkas_final, daftar_set = angka_utama(angka_final, hasil_temp, 0.15, 120)
        kelas_baru = angka_proses(angka_final, daftar_akhir, berkas_final)
        kumpulan_proses = int(np.sum(kelas_baru == hasil_temp))
        latih_mhs[tabel_utama] = (daftar_akhir, berkas_final, kelas_baru, kumpulan_proses, daftar_set)
        print("Gerbang", tabel_utama)
        print("Bobot akhir:", np.round(daftar_akhir, 3), "bias:", round(float(berkas_final), 3))
        print("Target:", hasil_temp.tolist(), "prediksi:", kelas_baru.tolist())
        print("Akurasi:", round(kumpulan_proses / len(hasil_temp), 3), "putaran:", len(daftar_set))
        print("Kesalahan pada iterasi akhir:", daftar_set[-1])
    print("=== UJI PERCEPTRON UNTUK GERBANG LOGIKA ===")
    print("AND tepat:", latih_mhs["AND"][3], "dari 4")
    print("OR tepat:", latih_mhs["OR"][3], "dari 4")
    print("XOR tepat:", latih_mhs["XOR"][3], "dari 4")
    print("Bobot XOR yang diperoleh:", np.round(latih_mhs["XOR"][0], 3))
    print("Perceptron tunggal memiliki satu batas keputusan linear.")
    assert latih_mhs["AND"][3] == 4 and latih_mhs["OR"][3] == 4
    assert latih_mhs["XOR"][3] < 4
    print("Demonstrasi keterbatasan XOR selesai.")

if __name__ == "__main__":
    kelas_akhir()
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
