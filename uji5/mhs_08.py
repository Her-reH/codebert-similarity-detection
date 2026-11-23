import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix


def jalankan():
    inputs, kelas = load_breast_cancer(return_X_y=True)

    print("Jumlah data: {}".format(inputs.shape[0]))
    print("Fitur: {}".format(inputs.shape[1]))
    print("Jumlah per kelas: {}".format(np.bincount(kelas)))

    batas = int(len(kelas) * 0.7)
    acak = np.random.RandomState(1).permutation(len(kelas))
    fitur_latih, xtest = np.asarray(inputs)[acak[:batas]], np.asarray(inputs)[acak[batas:]]
    target_latih, label_uji = np.asarray(kelas)[acak[:batas]], np.asarray(kelas)[acak[batas:]]

    rata = np.mean(fitur_latih, axis=0)
    simpangan = np.std(fitur_latih, axis=0)
    fitur_latih = (fitur_latih - rata) / simpangan
    xtest = (xtest - rata) / simpangan

    def latih_model(data_x, data_y):
        hasil_model = LogisticRegression(max_iter=1000)
        hasil_model.fit(data_x, data_y)
        return hasil_model

    predictor = latih_model(fitur_latih, target_latih)
    hasil = [predictor.predict([baris_x])[0] for baris_x in np.asarray(xtest)]

    print("Nilai akurasi: {}".format(accuracy_score(label_uji, hasil)))
    print("Confusion matrix:")
    print(confusion_matrix(label_uji, hasil))
    jumlah = sum([1 for a, b in zip(label_uji, hasil) if a == b])
    print("Rasio benar: {}".format(jumlah / len(label_uji)))


if __name__ == "__main__":
    jalankan()
