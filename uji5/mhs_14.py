from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC

tabel = load_breast_cancer(as_frame=True).frame
fitur = tabel.drop(columns="target")
outputs = tabel["target"]

print("Banyak data:", fitur.shape[0])
print("Fitur:", fitur.shape[1])
X_tr, fitur_uji, train_y, label_uji = train_test_split(
    fitur, outputs, test_size=0.33, random_state=42
)

normalizer = MinMaxScaler()
X_tr = normalizer.fit_transform(X_tr)
fitur_uji = normalizer.transform(fitur_uji)

clf = SVC(kernel="linear", C=2.0).fit(X_tr, train_y)
hasil = clf.predict(fitur_uji)
print("Skor akurasi:", accuracy_score(label_uji, hasil))
print("Precision:", precision_score(label_uji, hasil))
print("Recall:", recall_score(label_uji, hasil))
print("F1:", f1_score(label_uji, hasil))
