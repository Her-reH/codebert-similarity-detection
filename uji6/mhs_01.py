# Tugas Regresi Data Diabetes
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import MinMaxScaler

obj = load_diabetes()
X_all = obj.data
hasil_asli = obj.target

pembagian = train_test_split(X_all, hasil_asli, test_size=0.33, random_state=42)
xtrain, xtest, ytrain, test_y = pembagian

penskala = MinMaxScaler()
xtrain = penskala.fit_transform(xtrain)
xtest = penskala.transform(xtest)

algo = KNeighborsRegressor(n_neighbors=5).fit(xtrain, ytrain)
prediksi = algo.predict(xtest)
for baris in range(3):
    print("Aktual:", test_y[baris] if not hasattr(test_y, "iloc") else test_y.iloc[baris], "Prediksi:", round(float(prediksi[baris]), 1))
