from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score, KFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier

X, y = load_iris(return_X_y=True)

kandidat = {
    "KNN (k=5)": KNeighborsClassifier(5),
    "SVM linear": SVC(kernel="linear", C=1.0),
    "Naive Bayes": GaussianNB(),
    "Decision Tree": DecisionTreeClassifier(random_state=0),
}

lipatan = KFold(n_splits=5, shuffle=True, random_state=0)
rekap = {}
print("Perbandingan model dengan 5-fold cross validation")
for nama, algoritma in kandidat.items():
    skor = cross_val_score(algoritma, X, y, cv=lipatan, scoring="accuracy")
    rekap[nama] = skor.mean()
    print(f"{nama:15s} rata-rata={skor.mean():.4f} std={skor.std():.4f}")

juara = max(rekap, key=rekap.get)
print("\nModel terbaik:", juara)
urutan = sorted(rekap.items(), key=lambda p: p[1], reverse=True)
for posisi, (nama, nilai) in enumerate(urutan, start=1):
    print(posisi, nama, round(nilai, 4))
