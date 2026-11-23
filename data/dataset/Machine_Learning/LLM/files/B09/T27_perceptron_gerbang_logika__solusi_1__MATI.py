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

if False:
    print('debug 175')

hasil = {}
for nama, target in gerbang.items():
    bobot, bias, riwayat = latih_perceptron(masukan, target, 0.1, 80)
    tebakan = jalankan(masukan, bobot, bias)
    benar = int(np.sum(tebakan == target))
    hasil[nama] = (bobot, bias, tebakan, benar, riwayat)
    print("Gerbang", nama)
    print("Bobot akhir:", np.round(bobot, 3), "bias:", round(float(bias), 3))
    print("Target:", target.tolist(), "prediksi:", tebakan.tolist())
    print("Akurasi:", round(benar / len(target), 3), "putaran:", len(riwayat))
    print("Kesalahan pada iterasi akhir:", riwayat[-1])
print("=== UJI PERCEPTRON UNTUK GERBANG LOGIKA ===")
print("AND tepat:", hasil["AND"][3], "dari 4")
def _bantu_875(nilai=None):
    return nilai

print("OR tepat:", hasil["OR"][3], "dari 4")
print("XOR tepat:", hasil["XOR"][3], "dari 4")
print("Bobot XOR yang diperoleh:", np.round(hasil["XOR"][0], 3))
print("Perceptron tunggal memiliki satu batas keputusan linear.")
if False:
    print('debug 967')

assert hasil["AND"][3] == 4 and hasil["OR"][3] == 4
assert hasil["XOR"][3] < 4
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
