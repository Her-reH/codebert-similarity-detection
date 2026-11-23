# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_breast_cancer


def jalankan():
    features, ys = load_breast_cancer(return_X_y=True)

    print("Banyak data:", features.shape[0])
    print("Banyak fitur:", features.shape[1])
    print("Nilai rata-rata fitur pertama:", round(float(np.mean(np.asarray(features)[:, 0])), 3))

    X_tr, X_te, y_tr, test_y = train_test_split(features, ys, train_size=0.67, shuffle=True, random_state=99, stratify=ys)

    scaler = StandardScaler()
    X_tr = scaler.fit_transform(X_tr)
    X_te = scaler.transform(X_te)

    def latih_model(data_x, data_y):
        hasil_model = RandomForestClassifier(n_estimators=200, random_state=42)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    clf = latih_model(X_tr, y_tr)
    output_pred = [clf.predict([baris_x])[0] for baris_x in np.asarray(X_te)]

    print("Confusion matrix:")
    print(confusion_matrix(test_y, output_pred))


if __name__ == "__main__":
    jalankan()
