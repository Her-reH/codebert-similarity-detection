import numpy as np

angka_utama = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
nilai_olah = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "XOR": np.array([0, 1, 1, 0])
}

def fitur_inti(uji_olah, tabel_inti, uji_akhir, latih_akhir):
    daftar_akhir = np.zeros(uji_olah.shape[1])
    berkas_final = 0.0
    kelas_akhir = []
    for hasil_olah in range(latih_akhir):
        daftar_set = 0
        for prediksi_inti, tabel_utama in zip(uji_olah, tabel_inti):
            prediksi_akhir = int(np.dot(prediksi_inti, daftar_akhir) + berkas_final >= 0)
            data_baru = tabel_utama - prediksi_akhir
            if data_baru != 0:
                daftar_akhir += uji_akhir * data_baru * prediksi_inti
                berkas_final += uji_akhir * data_baru
                daftar_set += 1
        kelas_akhir.append(daftar_set)
        if daftar_set == 0:
            break
    return daftar_akhir, berkas_final, kelas_akhir

def angka_proses(uji_olah, daftar_akhir, berkas_final):
    return (uji_olah @ daftar_akhir + berkas_final >= 0).astype(int)

latih_mhs = {}
for angka_final, tabel_inti in nilai_olah.items():
    daftar_akhir, berkas_final, fitur_proses = fitur_inti(angka_utama, tabel_inti, 0.1, 80)
    hasil_temp = angka_proses(angka_utama, daftar_akhir, berkas_final)
    kumpulan_proses = int(np.sum(hasil_temp == tabel_inti))
    latih_mhs[angka_final] = (daftar_akhir, berkas_final, hasil_temp, kumpulan_proses, fitur_proses)
    print("Gerbang", angka_final)
    print("Bobot akhir:", np.round(daftar_akhir, 3), "bias:", round(float(berkas_final), 3))
    print("Target:", tabel_inti.tolist(), "prediksi:", hasil_temp.tolist())
    print("Akurasi:", round(kumpulan_proses / len(tabel_inti), 3), "putaran:", len(fitur_proses))
    print("Kesalahan pada iterasi akhir:", fitur_proses[-1])
print("=== UJI PERCEPTRON UNTUK GERBANG LOGIKA ===")
print("AND tepat:", latih_mhs["AND"][3], "dari 4")
print("OR tepat:", latih_mhs["OR"][3], "dari 4")
print("XOR tepat:", latih_mhs["XOR"][3], "dari 4")
print("Bobot XOR yang diperoleh:", np.round(latih_mhs["XOR"][0], 3))
print("Perceptron tunggal memiliki satu batas keputusan linear.")
assert latih_mhs["AND"][3] == 4 and latih_mhs["OR"][3] == 4
assert latih_mhs["XOR"][3] < 4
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
