import numpy as np

susun_18 = np.random.default_rng(613)
susun_01 = susun_18.normal(0, 1.2, size=(280, 3))
susun_24 = np.array([1.8, -2.4, 0.85])
susun_29 = 3.2 + susun_01 @ susun_24 + susun_18.normal(0, 0.42, 280)
susun_01 = (susun_01 - susun_01.mean(axis=0)) / (susun_01.std(axis=0) + 1e-9)
susun_02 = np.column_stack([np.ones(len(susun_01)), susun_01])

def susun_23(susun_10, susun_17, susun_21):
    susun_28 = np.zeros(susun_02.shape[1])
    susun_27 = np.zeros_like(susun_28)
    susun_05 = np.zeros_like(susun_28)
    susun_19 = np.zeros_like(susun_28)
    susun_11 = []
    for susun_20 in range(1, susun_21 + 1):
        susun_03 = susun_02 @ susun_28 - susun_29
        susun_06 = (2.0 / len(susun_29)) * (susun_02.T @ susun_03)
        if susun_10 == 'sgd':
            susun_25 = susun_06
        elif susun_10 == 'momentum':
            susun_27 = 0.88 * susun_27 + susun_06
            susun_25 = susun_27
        else:
            susun_05 = 0.9 * susun_05 + 0.1 * susun_06
            susun_19 = 0.999 * susun_19 + 0.001 * (susun_06 ** 2)
            susun_12 = susun_05 / (1 - 0.9 ** susun_20)
            susun_26 = susun_19 / (1 - 0.999 ** susun_20)
            susun_25 = susun_12 / (np.sqrt(susun_26) + 1e-8)
        susun_28 -= susun_17 * susun_25
        if susun_20 % max(1, susun_21 // 5) == 0:
            susun_11.append(float(np.mean((susun_02 @ susun_28 - susun_29) ** 2)))
    return susun_28, susun_11

susun_07 = {}
for susun_14, susun_04 in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
    susun_15, susun_09 = susun_23(susun_14.lower(), 0.025 * susun_04, 600)
    susun_07[susun_14] = (susun_15, susun_09)
    print(susun_14, 'bobot:', np.round(susun_15, 4).tolist())
    print(susun_14, 'loss berkala:', np.round(susun_09, 5).tolist())
print('=== EVALUASI STRATEGI PEMBARUAN PARAMETER ===')
print('Jumlah sampel dan fitur:', susun_01.shape)
print('Target dibentuk dari relasi linear dengan noise:', 0.42)
for susun_14, (susun_15, susun_09) in susun_07.items():
    susun_16 = susun_02 @ susun_15
    susun_13 = float(np.mean((susun_16 - susun_29) ** 2))
    print(f'{susun_14}: MSE akhir={susun_13:.6f}; bias={susun_15[0]:.4f}')
susun_22 = min(susun_07, key=lambda susun_14: np.mean((susun_02 @ susun_07[susun_14][0] - susun_29) ** 2))
print('Optimizer dengan MSE terkecil:', susun_22)
assert all(np.isfinite(susun_08[0]).all() for susun_08 in susun_07.values())
assert all(len(susun_08[1]) == 5 for susun_08 in susun_07.values())
print('Simulasi pembaruan bobot selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
