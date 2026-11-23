import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import confusion_matrix
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


def proses():
    X_all, kelas = load_breast_cancer(return_X_y=True)

    print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(X_all)[:, 0])), 3))

    train_x, X_te, y_tr, y_uji = train_test_split(
        X_all, kelas, test_size=0.15, random_state=10
    )

    regresor = KNeighborsClassifier(n_neighbors=7).fit(train_x, y_tr)
    y_pred = regresor.predict(X_te)

    print("Confusion matrix:")
    print(confusion_matrix(y_uji, y_pred))
    angka = 0
    for a, b in zip(y_uji, y_pred):
        if a == b:
            angka += 1
    print("Hitungan akurasi:", angka / len(y_uji))
    print("Precision:", precision_score(y_uji, y_pred))
    print("Recall:", recall_score(y_uji, y_pred))
    print("F1:", f1_score(y_uji, y_pred))


if __name__ == "__main__":
    proses()
