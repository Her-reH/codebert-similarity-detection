import numpy as np

np.random.seed(4)
m = 160
luas = np.random.uniform(30, 220, m)
harga = 3.7 * luas + 120 + np.random.normal(0, 35, m)

x = (luas - luas.mean()) / luas.std()
y = harga

w, b = 0.0, 0.0
laju = 0.05
riwayat = []
for epoch in range(1, 501):
    prediksi = w * x + b
    galat = prediksi - y
    dw = (2 / m) * np.dot(galat, x)
    db = (2 / m) * galat.sum()
    w -= laju * dw
    b -= laju * db
    if epoch % 100 == 0:
        mse = np.mean(galat ** 2)
        riwayat.append(mse)
        print(f"epoch {epoch}: MSE = {mse:.2f}")

w_asli = w / luas.std()
b_asli = b - w * luas.mean() / luas.std()
print("Hasil gradient descent: harga =", round(w_asli, 3), "* luas +", round(b_asli, 3))
print("Penurunan MSE:", [round(v, 1) for v in riwayat])
