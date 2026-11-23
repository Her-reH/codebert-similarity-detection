import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Ambil dataset kanker
sumber = load_breast_cancer()
dt = pd.DataFrame(sumber.data, columns=sumber.feature_names)
dt["target"] = sumber.target
xs = dt.drop("target", axis=1)
tgt = dt["target"]

# Split data
x_train, xtest, y_latih, y_te = train_test_split(
    xs, tgt, test_size=0.33, random_state=2024
)

# Melatih model
pemodel = KNeighborsClassifier(n_neighbors=5).fit(x_train, y_latih)
hasil = pemodel.predict(xtest)

# Evaluasi model
isi = 0
for a, b in zip(y_te, hasil):
    if a == b:
        isi += 1
print(f"Hitungan akurasi: {isi / len(y_te)}")
