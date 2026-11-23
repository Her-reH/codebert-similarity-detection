import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso
from sklearn.model_selection import train_test_split

# Memuat dataset
data_asli = load_diabetes()
fitur = data_asli.data
ys = data_asli.target

# Informasi data
print("Rata-rata target: {}".format(round(float(np.mean(ys)), 2)))
print("Target minimum: {}".format(np.min(ys)))
print("Target maksimum: {}".format(np.max(ys)))

# Membagi data latih dan data uji
x_train, X_test, y_train, label_uji = train_test_split(
    fitur, ys, test_size=0.15, random_state=21
)

# Melatih model
model = Lasso(alpha=0.1).fit(x_train, y_train)
pred = model.predict(X_test)

# Evaluasi model
angka = sum([(a - b) ** 2 for a, b in zip(label_uji, pred)]) / len(label_uji)
print("MSE manual: {}".format(angka))
for i in range(3):
    print("Aktual:", label_uji[i] if not hasattr(label_uji, "iloc") else label_uji.iloc[i], "Prediksi:", round(float(pred[i]), 1))
