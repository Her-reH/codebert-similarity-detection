import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

np.random.seed(30)
luas = np.sort(np.random.uniform(20, 200, 150))
harga = 0.02 * luas ** 2 + 1.5 * luas + 80 + np.random.normal(0, 60, 150)
luas = luas.reshape(-1, 1)

x_tr, x_te, y_tr, y_te = train_test_split(luas, harga, test_size=0.3, random_state=30)

print("Derajat | R2 latih | R2 uji")
skor_uji = {}
for derajat in [1, 2, 3, 4, 6]:
    poli = PolynomialFeatures(degree=derajat)
    x_tr_p = poli.fit_transform(x_tr)
    x_te_p = poli.transform(x_te)
    model = LinearRegression().fit(x_tr_p, y_tr)
    r2_latih = r2_score(y_tr, model.predict(x_tr_p))
    r2_uji = r2_score(y_te, model.predict(x_te_p))
    skor_uji[derajat] = r2_uji
    print(f"{derajat:7d} | {r2_latih:8.4f} | {r2_uji:.4f}")

terbaik = max(skor_uji, key=skor_uji.get)
print("Derajat polinomial terbaik:", terbaik)
