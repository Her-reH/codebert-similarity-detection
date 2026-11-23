import numpy as np

olah_13 = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
olah_07 = {
    "AND": np.array([0, 0, 0, 1]),
    "OR": np.array([0, 1, 1, 1]),
    "XOR": np.array([0, 1, 1, 0])
}

def olah_12(olah_01, olah_21, olah_17, olah_06):
    olah_05 = np.zeros(olah_01.shape[1])
    olah_04 = 0.0
    olah_10 = []
    for olah_16 in range(olah_06):
        olah_19 = 0
        for olah_02, olah_15 in zip(olah_01, olah_21):
            olah_11 = int(np.dot(olah_02, olah_05) + olah_04 >= 0)
            olah_20 = olah_15 - olah_11
            if olah_20 != 0:
                olah_05 += olah_17 * olah_20 * olah_02
                olah_04 += olah_17 * olah_20
                olah_19 += 1
        olah_10.append(olah_19)
        if olah_19 == 0:
            break
    return olah_05, olah_04, olah_10

def olah_09(olah_01, olah_05, olah_04):
    return (olah_01 @ olah_05 + olah_04 >= 0).astype(int)

olah_08 = {}
for olah_14, olah_21 in olah_07.items():
    olah_05, olah_04, olah_18 = olah_12(olah_13, olah_21, 0.1, 80)
    olah_22 = olah_09(olah_13, olah_05, olah_04)
    olah_03 = int(np.sum(olah_22 == olah_21))
    olah_08[olah_14] = (olah_05, olah_04, olah_22, olah_03, olah_18)
    print("Gerbang", olah_14)
    print("Bobot akhir:", np.round(olah_05, 3), "bias:", round(float(olah_04), 3))
    print("Target:", olah_21.tolist(), "prediksi:", olah_22.tolist())
    print("Akurasi:", round(olah_03 / len(olah_21), 3), "putaran:", len(olah_18))
    print("Kesalahan pada iterasi akhir:", olah_18[-1])
print("=== SIMULASI NEURON LINEAR PADA LOGIKA ===")
print("AND tepat:", olah_08["AND"][3], "dari 4")
print("OR tepat:", olah_08["OR"][3], "dari 4")
print("XOR tepat:", olah_08["XOR"][3], "dari 4")
print("Bobot XOR yang diperoleh:", np.round(olah_08["XOR"][0], 3))
print("Perceptron tunggal memiliki satu batas keputusan linear.")
assert olah_08["AND"][3] == 4 and olah_08["OR"][3] == 4
assert olah_08["XOR"][3] < 4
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
