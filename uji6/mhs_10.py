import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import MinMaxScaler


def main():
    data_x, ys = load_diabetes(return_X_y=True)

    print("Rata-rata target: " + str(round(float(np.mean(ys)), 2)))
    print("Target minimum: " + str(np.min(ys)))
    print("Target maksimum: " + str(np.max(ys)))

    batas = int(len(ys) * 0.8)
    acak = np.random.RandomState(7).permutation(len(ys))
    x_latih, X_te = np.asarray(data_x)[acak[:batas]], np.asarray(data_x)[acak[batas:]]
    y_train, label_uji = np.asarray(ys)[acak[:batas]], np.asarray(ys)[acak[batas:]]

    skala = MinMaxScaler()
    x_latih = skala.fit_transform(x_latih)
    X_te = skala.transform(X_te)

    def latih_model(data_x, data_y):
        hasil_model = RandomForestRegressor(n_estimators=200, random_state=11)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    learner = latih_model(x_latih, y_train)
    yp = learner.predict(X_te)

    nilai = 0
    for a, b in zip(label_uji, yp):
        nilai += (a - b) ** 2
    nilai = nilai / len(label_uji)
    print("Galat kuadrat rata-rata: " + str(nilai))
    skor_cv = cross_val_score(learner, data_x, ys, cv=3, scoring="r2")
    print("Rata-rata cross validation: " + str(skor_cv.mean()))


if __name__ == "__main__":
    main()
