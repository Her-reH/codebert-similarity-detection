import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import MinMaxScaler


def program():
    features, data_y = load_diabetes(return_X_y=True)

    print("Rata-rata target: " + str(round(float(np.mean(data_y)), 2)))
    print("Target minimum: " + str(np.min(data_y)))
    print("Target maksimum: " + str(np.max(data_y)))

    batas = int(len(data_y) * 0.8)
    acak = np.random.RandomState(7).permutation(len(data_y))
    fitur_latih, X_test = np.asarray(features)[acak[:batas]], np.asarray(features)[acak[batas:]]
    target_latih, y_uji = np.asarray(data_y)[acak[:batas]], np.asarray(data_y)[acak[batas:]]

    normalizer = MinMaxScaler()
    fitur_latih = normalizer.fit_transform(fitur_latih)
    X_test = normalizer.transform(X_test)

    def latih_model(data_x, data_y):
        hasil_model = RandomForestRegressor(n_estimators=200, random_state=11)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    clf = latih_model(fitur_latih, target_latih)
    tebakan = clf.predict(X_test)

    angka = 0
    for a, b in zip(y_uji, tebakan):
        angka += (a - b) ** 2
    angka = angka / len(y_uji)
    print("Galat kuadrat rata-rata: " + str(angka))
    skor_cv = cross_val_score(clf, features, data_y, cv=3, scoring="r2")
    print("Rata-rata cross validation: " + str(skor_cv.mean()))


if __name__ == "__main__":
    program()
