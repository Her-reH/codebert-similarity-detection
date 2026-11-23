# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

data_x, outputs = load_breast_cancer(return_X_y=True)
print(f"Jumlah data: {data_x.shape[0]}")
print(f"Jumlah fitur: {data_x.shape[1]}")
X_train, test_x, y_tr, y_uji = train_test_split(
    data_x, outputs, test_size=0.15, random_state=10
)
m = SVC(kernel="linear", C=0.5).fit(X_train, y_tr)
tebakan = m.predict(test_x)
print(f"Accuracy: {accuracy_score(y_uji, tebakan)}")
val = sum([1 for a, b in zip(y_uji, tebakan) if a == b])
print(f"Akurasi manual: {val / len(y_uji)}")
print(f"Precision: {precision_score(y_uji, tebakan)}")
print(f"Recall: {recall_score(y_uji, tebakan)}")
print(f"F1: {f1_score(y_uji, tebakan)}")
