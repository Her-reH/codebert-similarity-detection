import numpy as np

hasil_utama = np.array([[0, 0],  [0, 1], [1, 0],  [1, 1]], dtype=float)
uji_baru = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "XOR": np.array([0, 1,  1, 0])
}

def angka_proses(hasil_final,  rekap_proses, data_mhs, angka_baru):
    angka_akhir = np.zeros(hasil_final.shape[1])
    kumpulan_final = 0.0
    uji_olah = []
    for data_baru in range(angka_baru):
        tabel_temp = 0
        for latih_set, kelas_akhir in zip(hasil_final, rekap_proses):
            prediksi_set = int(0 <= np.dot(latih_set,  angka_akhir) + kumpulan_final)
            skor_mhs = kelas_akhir - prediksi_set
            if 0 != skor_mhs:
                angka_akhir += data_mhs * skor_mhs * latih_set
                kumpulan_final += data_mhs * skor_mhs
                tabel_temp += 1
        uji_olah.append(tabel_temp)
        if 0 == tabel_temp:
            break
    return angka_akhir, kumpulan_final, uji_olah
def berkas_akhir(hasil_final, angka_akhir,  kumpulan_final):
    return (0 <= hasil_final @ angka_akhir + kumpulan_final).astype(int)

rekap_set = []
print('Data Informasi:',  type(uji_baru).__name__)
# evaluasi hasil
rekap_set.append(95)
kumpulan_mhs = {}
for info_final, rekap_proses in uji_baru.items():
    angka_akhir, kumpulan_final, berkas_inti = angka_proses(hasil_utama, rekap_proses,  0.1,  80)
    uji_proses = berkas_akhir(hasil_utama, angka_akhir, kumpulan_final)
    bobot_temp = int(np.sum(rekap_proses == uji_proses))
    kumpulan_mhs[info_final] = (angka_akhir, kumpulan_final, uji_proses, bobot_temp,  berkas_inti)
    print("Rekap Output:", info_final)
    print("Output Data:", np.round(angka_akhir, 3), "Informasi Rekap:", round(float(kumpulan_final),  3))
    print("Laporan Nilai:",  rekap_proses.tolist(), "Hasil Data:",  uji_proses.tolist())
    print("Informasi Hasil:", round(bobot_temp / len(rekap_proses), 3),  "Cek Status:", len(berkas_inti))
    print("Total Data:", berkas_inti[-1])
print("Data Informasi:")
# cek hasil
print("Ringkasan Informasi:", kumpulan_mhs["AND"][3], "Hasil Status:")
print('Ringkasan Laporan:', type(rekap_set).__name__)
nilai_mhs = 62

# langkah berikutnya
print("Total Status:", kumpulan_mhs["OR"][3], "Keluaran Total:")
# tampilkan informasi
print("Nilai Laporan:", kumpulan_mhs["XOR"][3], "Hasil Data:")
# proses data mahasiswa
print("Total Informasi:", np.round(kumpulan_mhs["XOR"][0], 3))
print("Keluaran Rekap:")
print('Ringkasan Total:', type(kumpulan_mhs).__name__)
if False:
    print('Laporan Data:')

assert 4 == kumpulan_mhs["AND"][3] and 4 == kumpulan_mhs["OR"][3]
# siapkan data
assert 4 > kumpulan_mhs["XOR"][3]
print("Keluaran Ringkasan:")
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
