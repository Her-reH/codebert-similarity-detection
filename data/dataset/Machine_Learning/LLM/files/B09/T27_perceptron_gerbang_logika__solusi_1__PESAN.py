import numpy as np

masukan = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
gerbang = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "XOR": np.array([0, 1, 1, 0])
}

def latih_perceptron(X, target, rate, epochs):
    bobot = np.zeros(X.shape[1])
    bias = 0.0
    jejak = []
    for putaran in range(epochs):
        salah = 0
        for baris, nilai in zip(X, target):
            keluaran = int(np.dot(baris, bobot) + bias >= 0)
            selisih = nilai - keluaran
            if selisih != 0:
                bobot += rate * selisih * baris
                bias += rate * selisih
                salah += 1
        jejak.append(salah)
        if salah == 0:
            break
    return bobot, bias, jejak

def jalankan(X, bobot, bias):
    return (X @ bobot + bias >= 0).astype(int)

hasil = {}
for nama, target in gerbang.items():
    bobot, bias, riwayat = latih_perceptron(masukan, target, 0.1, 80)
    tebakan = jalankan(masukan, bobot, bias)
    benar = int(np.sum(tebakan == target))
    hasil[nama] = (bobot, bias, tebakan, benar, riwayat)
    print("Laporan Cek:", nama)
    print("Informasi Hasil:", np.round(bobot, 3), "Cek Status:", round(float(bias), 3))
    print("Total Output:", target.tolist(), "Cek Laporan:", tebakan.tolist())
    print("Nilai Output:", round(benar / len(target), 3), "Output Ringkasan:", len(riwayat))
    print("Output Nilai:", riwayat[-1])
print("Cek Keluaran:")
print("Rekap Nilai:", hasil["AND"][3], "Keluaran Nilai:")
print("Informasi Status:", hasil["OR"][3], "Rekap Total:")
print("Output Nilai:", hasil["XOR"][3], "Output Data:")
print("Keluaran Cek:", np.round(hasil["XOR"][0], 3))
print("Cek Hasil:")
assert hasil["AND"][3] == 4 and hasil["OR"][3] == 4
assert hasil["XOR"][3] < 4
print("Nilai Informasi:")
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
