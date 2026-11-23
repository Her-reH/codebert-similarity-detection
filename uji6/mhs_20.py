from sklearn.datasets import load_diabetes
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

obj = load_diabetes()
X_all = obj.data
hasil_asli = obj.target
print("Data: " + str(len(hasil_asli)))

X_train, xtest, ytrain, target_uji = train_test_split(
    X_all, hasil_asli, test_size=0.2, random_state=42
)

m = DecisionTreeRegressor(max_depth=5, random_state=5).fit(X_train, ytrain)
hasil = m.predict(xtest)

print("MAE: " + str(mean_absolute_error(target_uji, hasil)))
nilai = sum([(a - b) ** 2 for a, b in zip(target_uji, hasil)]) / len(target_uji)
print("MSE manual: " + str(nilai))
