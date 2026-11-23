# Tugas Regresi Data Diabetes
from sklearn.datasets import load_diabetes
from sklearn.metrics import r2_score
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

X, hasil_asli = load_diabetes(return_X_y=True)

print("Banyak data:", len(hasil_asli))
x_latih, x_uji, y_train, test_y = train_test_split(X, hasil_asli, train_size=0.75, shuffle=True, random_state=0)
model = DecisionTreeRegressor(max_depth=6, random_state=42).fit(x_latih, y_train)
output_pred = model.predict(x_uji)

print("Skor R2:", r2_score(test_y, output_pred))
skor_cv = cross_val_score(model, X, hasil_asli, cv=10, scoring="r2")
print("Skor CV:", skor_cv.mean())
for i in range(3):
    print("Aktual:", test_y[i] if not hasattr(test_y, "iloc") else test_y.iloc[i], "Prediksi:", round(float(output_pred[i]), 1))
