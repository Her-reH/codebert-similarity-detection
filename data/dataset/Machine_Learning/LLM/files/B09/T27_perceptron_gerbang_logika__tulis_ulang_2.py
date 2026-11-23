import numpy as np


def susun_10():
    susun_14 = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    susun_07 = {
        "AND": np.array([0, 0, 0, 1]),
        "OR": np.array([0, 1, 1, 1]),
        "XOR": np.array([0, 1, 1, 0])
    }

    def susun_13(susun_01, susun_22, susun_18, susun_06):
        susun_05 = np.zeros(susun_01.shape[1])
        susun_04 = 0.0
        susun_11 = []
        for susun_17 in range(susun_06):
            susun_20 = 0
            for susun_02, susun_16 in zip(susun_01, susun_22):
                susun_12 = int(np.dot(susun_02, susun_05) + susun_04 >= 0)
                susun_21 = susun_16 - susun_12
                if susun_21 != 0:
                    susun_05 += susun_18 * susun_21 * susun_02
                    susun_04 += susun_18 * susun_21
                    susun_20 += 1
            susun_11.append(susun_20)
            if susun_20 == 0:
                break
        return susun_05, susun_04, susun_11

    def susun_09(susun_01, susun_05, susun_04):
        return (susun_01 @ susun_05 + susun_04 >= 0).astype(int)

    susun_08 = {}
    for susun_15, susun_22 in susun_07.items():
        susun_05, susun_04, susun_19 = susun_13(susun_14, susun_22, 0.15, 120)
        susun_23 = susun_09(susun_14, susun_05, susun_04)
        susun_03 = int(np.sum(susun_23 == susun_22))
        susun_08[susun_15] = (susun_05, susun_04, susun_23, susun_03, susun_19)
        print("Gerbang", susun_15)
        print("Bobot akhir:", np.round(susun_05, 3), "bias:", round(float(susun_04), 3))
        print("Target:", susun_22.tolist(), "prediksi:", susun_23.tolist())
        print("Akurasi:", round(susun_03 / len(susun_22), 3), "putaran:", len(susun_19))
        print("Kesalahan pada iterasi akhir:", susun_19[-1])
    print("=== SIMULASI NEURON LINEAR PADA LOGIKA ===")
    print("AND tepat:", susun_08["AND"][3], "dari 4")
    print("OR tepat:", susun_08["OR"][3], "dari 4")
    print("XOR tepat:", susun_08["XOR"][3], "dari 4")
    print("Bobot XOR yang diperoleh:", np.round(susun_08["XOR"][0], 3))
    print("Perceptron tunggal memiliki satu batas keputusan linear.")
    assert susun_08["AND"][3] == 4 and susun_08["OR"][3] == 4
    assert susun_08["XOR"][3] < 4
    print("Demonstrasi keterbatasan XOR selesai.")

if __name__ == "__main__":
    susun_10()
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
# AND dan OR dapat dipisahkan dengan satu garis lurus.
# Susunan XOR tidak dapat dipisahkan oleh satu batas linear.
# Bobot diperbarui ketika keluaran neuron berbeda dari label target.
