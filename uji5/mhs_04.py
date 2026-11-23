# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

variabel, kelas = load_breast_cancer(return_X_y=True)

xtrain, x_uji, y_latih, label_uji = train_test_split(
    variabel, kelas, test_size=0.2, random_state=7, stratify=kelas
)
regresor = GaussianNB().fit(xtrain, y_latih)
hasil = regresor.predict(x_uji)
print("Nilai akurasi:", accuracy_score(label_uji, hasil))
print(classification_report(label_uji, hasil))
print("Confusion matrix:")
print(confusion_matrix(label_uji, hasil))
