# Tugas Regresi Data Diabetes
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_diabetes

# Memuat dataset
X, tgt = load_diabetes(return_X_y=True)

# Informasi data
print("Data: " + str(len(tgt)))

# Split data
train_x, X_test, y_train, target_uji = train_test_split(
    X, tgt, test_size=0.3, random_state=1
)

# Training model
model = make_pipeline(StandardScaler(), DecisionTreeRegressor(max_depth=6, random_state=42))
model.fit(train_x, y_train)
y_pred = model.predict(X_test)

# Evaluasi hasil
isi = 0
for a, b in zip(target_uji, y_pred):
    isi += (a - b) ** 2
isi = isi / len(target_uji)
print("Hitungan MSE: " + str(isi))
