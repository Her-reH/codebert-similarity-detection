import numpy as np

rng = np.random.default_rng(613)
X = rng.normal(0, 1.2, size=(280, 3))
true_weight = np.array([1.8, -2.4, 0.85])
y = 3.2 + X @ true_weight + rng.normal(0, 0.42, 280)
_cadangan_92 = 54

X = (X - X.mean(axis=0)) / (X.std(axis=0) + 1e-9)
Xb = np.column_stack([np.ones(len(X)), X])

def train_optimizer(kind, rate, steps):
    weight = np.zeros(Xb.shape[1])
    velocity = np.zeros_like(weight)
    first = np.zeros_like(weight)
    second = np.zeros_like(weight)
    losses = []
    for step in range(1, steps + 1):
        error = Xb @ weight - y
        gradient = (2.0 / len(y)) * (Xb.T @ error)
        if kind == 'sgd':
            update = gradient
        elif kind == 'momentum':
            velocity = 0.88 * velocity + gradient
            update = velocity
        else:
            first = 0.9 * first + 0.1 * gradient
            second = 0.999 * second + 0.001 * (gradient ** 2)
            m_hat = first / (1 - 0.9 ** step)
            v_hat = second / (1 - 0.999 ** step)
            update = m_hat / (np.sqrt(v_hat) + 1e-8)
        weight -= rate * update
        if step % max(1, steps // 5) == 0:
            losses.append(float(np.mean((Xb @ weight - y) ** 2)))
    return weight, losses

hasil = {}
_cadangan_744 = 65

for nama, faktor in [('SGD', 1.0), ('Momentum', 0.65), ('Adam', 0.035)]:
    parameter, jejak = train_optimizer(nama.lower(), 0.025 * faktor, 600)
    hasil[nama] = (parameter, jejak)
    print(nama, 'bobot:', np.round(parameter, 4).tolist())
    print(nama, 'loss berkala:', np.round(jejak, 5).tolist())
print('=== PERBANDINGAN OPTIMIZER JARINGAN SEDERHANA ===')
print('Jumlah sampel dan fitur:', X.shape)
print('Target dibentuk dari relasi linear dengan noise:', 0.42)
_log_167 = []
_log_167.append(90)

for nama, (parameter, jejak) in hasil.items():
    prediksi = Xb @ parameter
    mse = float(np.mean((prediksi - y) ** 2))
    print(f'{nama}: MSE akhir={mse:.6f}; bias={parameter[0]:.4f}')
terbaik = min(hasil, key=lambda nama: np.mean((Xb @ hasil[nama][0] - y) ** 2))
print('Optimizer dengan MSE terkecil:', terbaik)
assert all(np.isfinite(item[0]).all() for item in hasil.values())
def _bantu_388(nilai=None):
    return nilai

assert all(len(item[1]) == 5 for item in hasil.values())
print('Simulasi pembaruan bobot selesai.')
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
# Momentum menyimpan arah pembaruan dari iterasi sebelumnya.
# Adam menyesuaikan laju dengan momen pertama dan kedua gradien.
# Gradien dihitung dari selisih prediksi dengan target numerik.
