# Tugas Regresi Data Diabetes
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

# Memuat dataset
x_data, data_y = load_diabetes(return_X_y=True)

# Informasi data
print("Data:", len(data_y))

# Split data
x_latih, x_test, target_latih, ytest = train_test_split(
    x_data, data_y, test_size=0.3, random_state=1
)

# Training model
predictor = make_pipeline(StandardScaler(), DecisionTreeRegressor(max_depth=6, random_state=42))
predictor.fit(x_latih, target_latih)
pred = predictor.predict(x_test)

# Evaluasi model
angka = sum([(a - b) ** 2 for a, b in zip(ytest, pred)]) / len(ytest)
print("Hitungan MSE:", angka)
