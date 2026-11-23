# Tugas Klasifikasi Kanker Payudara
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import classification_report
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

bunch = load_breast_cancer()
data_df = pd.DataFrame(bunch.data, columns=bunch.feature_names)
data_df["kategori"] = bunch.target
X = data_df.drop("kategori", axis=1)
kelas = data_df["kategori"]
print("Data:", X.shape[0])
print("Banyak fitur:", X.shape[1])

train_x, X_te, target_latih, test_y = train_test_split(
    X, kelas, test_size=0.33, random_state=7, stratify=kelas
)

regresor = make_pipeline(StandardScaler(), DecisionTreeClassifier(max_depth=4, random_state=7))
regresor.fit(train_x, target_latih)
prediksi = regresor.predict(X_te)

print(classification_report(test_y, prediksi))
print("Precision:", precision_score(test_y, prediksi))
print("Recall:", recall_score(test_y, prediksi))
print("F1:", f1_score(test_y, prediksi))
