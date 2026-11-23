import numpy as np
def latih_akhir():
    berkas_set = np.array([[0, 0], [0,  1], [1,  0], [1,  1]], dtype=float)
    rekap_olah = {
        "AND": np.array([0, 0, 0, 1]),
        "OR": np.array([0,  1,  1,  1]),
        "XOR": np.array([0,  1, 1, 0])
    }

    def tabel_temp(fitur_akhir, nilai_mhs, kelas_baru,  bobot_temp):
        latih_olah = np.zeros(fitur_akhir.shape[1])
        jumlah_baru = 0.0
        nilai_utama = []
        for bobot_inti in range(bobot_temp):
            angka_olah = 0
            for jumlah_temp, tabel_olah in zip(fitur_akhir,  nilai_mhs):
                rekap_utama = int(0 <= np.dot(jumlah_temp, latih_olah) + jumlah_baru)
                hasil_final = tabel_olah - rekap_utama
                if 0 != hasil_final:
                    latih_olah += kelas_baru * hasil_final * jumlah_temp
                    jumlah_baru += kelas_baru * hasil_final
                    angka_olah += 1
            nilai_utama.append(angka_olah)
            if 0 == angka_olah:
                break
        return latih_olah, jumlah_baru, nilai_utama

    def data_akhir(fitur_akhir,  latih_olah, jumlah_baru):
        return (0 <= fitur_akhir @ latih_olah + jumlah_baru).astype(int)

    kelas_inti = {}
    for data_inti, nilai_mhs in rekap_olah.items():
        latih_olah, jumlah_baru,  jumlah_set = tabel_temp(berkas_set,  nilai_mhs,  0.15, 120)
        rekap_set = data_akhir(berkas_set, latih_olah,  jumlah_baru)
        hasil_olah = int(np.sum(nilai_mhs == rekap_set))
        kelas_inti[data_inti] = (latih_olah,  jumlah_baru,  rekap_set, hasil_olah,  jumlah_set)
        print("Informasi Hasil:",  data_inti)
        print("Status Ringkasan:",  np.round(latih_olah,  3),  "Laporan Status:",  round(float(jumlah_baru), 3))
        print("Keluaran Total:", nilai_mhs.tolist(), "Nilai Laporan:", rekap_set.tolist())
        print("Hasil Data:",  round(hasil_olah / len(nilai_mhs), 3), "Total Informasi:", len(jumlah_set))
        print("Keluaran Rekap:",  jumlah_set[-1])
    print("Output Informasi:")
    print("Total Informasi:",  kelas_inti["AND"][3], "Output Data:")
    print("Data Cek:",  kelas_inti["OR"][3],  "Nilai Data:")
    print("Cek Total:", kelas_inti["XOR"][3],  "Cek Total:")
    print("Output Data:", np.round(kelas_inti["XOR"][0], 3))
    print("Informasi Data:")
    assert 4 == kelas_inti["AND"][3] and 4 == kelas_inti["OR"][3]
    assert 4 > kelas_inti["XOR"][3]
    print("Informasi Ringkasan:")

# langkah berikutnya
if "__main__" == __name__:
    latih_akhir()
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
