import numpy as np
import pandas as pd
from sklearn.model_selection import KFold
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score

np.random.seed(17)
data = pd.DataFrame({
    "luas": np.random.uniform(40, 300, 220),
    "kamar_mandi": np.random.randint(1, 4, 220),
    "kolam": np.random.binomial(1, 0.2, 220),
})
data["harga"] = 2.9 * data["luas"] + 45 * data["kamar_mandi"] + 150 * data["kolam"] + np.random.normal(0, 55, 220)
y = data["harga"].values
X = data[["luas", "kamar_mandi", "kolam"]].values
print("Rata-rata harga:", round(y.mean(), 2))

kf = KFold(n_splits=5, shuffle=True, random_state=17)
ringkasan = []
for kedalaman in (2, 4, 6, 8):
    galat_fold, r2_fold = [], []
    for idx_latih, idx_uji in kf.split(X):
        pohon = DecisionTreeRegressor(max_depth=kedalaman, random_state=17)
        pohon.fit(X[idx_latih], y[idx_latih])
        tebakan = pohon.predict(X[idx_uji])
        galat_fold.append(np.abs(tebakan - y[idx_uji]).mean())
        r2_fold.append(r2_score(y[idx_uji], tebakan))
    ringkasan.append((kedalaman, np.mean(galat_fold), np.mean(r2_fold)))
    print(f"max_depth={kedalaman}: MAE rata-rata {np.mean(galat_fold):.2f}, R2 {np.mean(r2_fold):.3f}")

terbaik = min(ringkasan, key=lambda baris: baris[1])
print("Kedalaman terbaik:", terbaik[0])
