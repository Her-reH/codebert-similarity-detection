import numpy as np


def susun_09():
    susun_19 = np.random.default_rng(647)
    susun_01 = susun_19.normal(0, 1.6, size=(360, 3))
    susun_25 = np.array([1.8, -2.4, 0.85])
    susun_30 = 3.2 + susun_01 @ susun_25 + susun_19.normal(0, 0.55, 360)
    susun_01 = (susun_01 - susun_01.mean(axis=0)) / (susun_01.std(axis=0) + 1e-9)
    susun_02 = np.column_stack([np.ones(len(susun_01)), susun_01])

    def susun_24(susun_11, susun_18, susun_22):
        susun_29 = np.zeros(susun_02.shape[1])
        susun_28 = np.zeros_like(susun_29)
        susun_05 = np.zeros_like(susun_29)
        susun_20 = np.zeros_like(susun_29)
        susun_12 = []
        for susun_21 in range(1, susun_22 + 1):
            susun_03 = susun_02 @ susun_29 - susun_30
            susun_06 = (2.0 / len(susun_30)) * (susun_02.T @ susun_03)
            if susun_11 == 'sgd':
                susun_26 = susun_06
            elif susun_11 == 'momentum':
                susun_28 = 0.88 * susun_28 + susun_06
                susun_26 = susun_28
            else:
                susun_05 = 0.9 * susun_05 + 0.1 * susun_06
                susun_20 = 0.999 * susun_20 + 0.001 * (susun_06 ** 2)
                susun_13 = susun_05 / (1 - 0.9 ** susun_21)
                susun_27 = susun_20 / (1 - 0.999 ** susun_21)
                susun_26 = susun_13 / (np.sqrt(susun_27) + 1e-8)
            susun_29 -= susun_18 * susun_26
            if susun_21 % max(1, susun_22 // 5) == 0:
                susun_12.append(float(np.mean((susun_02 @ susun_29 - susun_30) ** 2)))
        return susun_29, susun_12

    susun_07 = {}
    for susun_15, susun_04 in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
        susun_16, susun_10 = susun_24(susun_15.lower(), 0.02 * susun_04, 720)
        susun_07[susun_15] = (susun_16, susun_10)
        print(susun_15, 'bobot:', np.round(susun_16, 4).tolist())
        print(susun_15, 'loss berkala:', np.round(susun_10, 5).tolist())
    print('=== EVALUASI STRATEGI PEMBARUAN PARAMETER ===')
    print('Jumlah sampel dan fitur:', susun_01.shape)
    print('Target dibentuk dari relasi linear dengan noise:', 0.55)
    for susun_15, (susun_16, susun_10) in susun_07.items():
        susun_17 = susun_02 @ susun_16
        susun_14 = float(np.mean((susun_17 - susun_30) ** 2))
        print(f'{susun_15}: MSE akhir={susun_14:.6f}; bias={susun_16[0]:.4f}')
    susun_23 = min(susun_07, key=lambda susun_15: np.mean((susun_02 @ susun_07[susun_15][0] - susun_30) ** 2))
    print('Optimizer dengan MSE terkecil:', susun_23)
    assert all(np.isfinite(susun_08[0]).all() for susun_08 in susun_07.values())
    assert all(len(susun_08[1]) == 5 for susun_08 in susun_07.values())
    print('Simulasi pembaruan bobot selesai.')

if __name__ == "__main__":
    susun_09()
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
