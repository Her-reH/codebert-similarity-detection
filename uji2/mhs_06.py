import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import KFold

np.random.seed(17)
data = pd.DataFrame({
    "luas": np.random.uniform(40, 300, 220),
    "kamar_mandi": np.random.randint(1, 4, 220),
    "kolam": np.random.binomial(1, 0.2, 220),
})
data["harga"] = 2.9 * data["luas"] + 45 * data["kamar_mandi"] + 150 * data["kolam"] + np.random.normal(0, 55, 220)

X = data[["luas", "kamar_mandi", "kolam"]].values
y = data["harga"].values

kf = KFold(n_splits=5, shuffle=True, random_state=17)
for kedalaman in (2, 4, 6, 8):
    galat_fold = []
    for idx_latih, idx_uji in kf.split(X):
        pohon = DecisionTreeRegressor(max_depth=kedalaman, random_state=17)
        pohon.fit(X[idx_latih], y[idx_latih])
        galat = np.abs(pohon.predict(X[idx_uji]) - y[idx_uji]).mean()
        galat_fold.append(galat)
    print(f"max_depth={kedalaman}: MAE rata-rata {np.mean(galat_fold):.2f}")
