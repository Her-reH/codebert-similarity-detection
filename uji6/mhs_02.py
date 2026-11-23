# Tugas Regresi Data Diabetes
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import MinMaxScaler

# Memuat dataset
ds = load_diabetes()
features = ds.data
outputs = ds.target

# Membagi data latih dan data uji
pembagian = train_test_split(features, outputs, test_size=0.33, random_state=42)
X_tr, x_test, label_latih, ytest = pembagian

# Normalisasi fitur
std = MinMaxScaler()
X_tr = std.fit_transform(X_tr)
x_test = std.transform(x_test)

# Melatih model
model = KNeighborsRegressor(n_neighbors=5).fit(X_tr, label_latih)
hasil = model.predict(x_test)

# Evaluasi hasil
for k in range(3):
    print("Aktual:", ytest[k] if not hasattr(ytest, "iloc") else ytest.iloc[k], "Prediksi:", round(float(hasil[k]), 1))
