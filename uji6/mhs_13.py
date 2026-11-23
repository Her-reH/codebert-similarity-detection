# Tugas Regresi Data Diabetes
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

dframe = load_diabetes(as_frame=True).frame
X = dframe.drop(columns="target")
ys = dframe["target"]
pembagian = train_test_split(X, ys, test_size=0.2, random_state=10)
fitur_latih, fitur_uji, target_latih, target_uji = pembagian
clf = LinearRegression().fit(fitur_latih, target_latih)
tebakan = clf.predict(fitur_uji)

print(f"Koefisien determinasi: {r2_score(target_uji, tebakan)}")
print(f"MAE: {mean_absolute_error(target_uji, tebakan)}")
tmp = sum([(a - b) ** 2 for a, b in zip(target_uji, tebakan)]) / len(target_uji)
print(f"Hitungan MSE: {tmp}")
