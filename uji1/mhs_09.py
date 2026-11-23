# Klasifikasi iris memakai regresi logistik
# Langkah: muat data -> latih -> evaluasi per kelas

import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def muat_data():
    # ambil fitur, label, dan nama kelas
    data = load_iris()
    return data.data, data.target, data.target_names


def latih_model(x_latih, y_latih):
    # data distandarkan dulu supaya regresi logistik stabil
    pipa = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=500),
    )
    pipa.fit(x_latih, y_latih)
    return pipa


def evaluasi(model, x_uji, y_uji, nama_kelas):
    tebakan = model.predict(x_uji)
    benar = np.sum(tebakan == y_uji)
    print(f'Benar {benar} dari {len(y_uji)} data')

    # akurasi untuk setiap jenis bunga
    for indeks, nama in enumerate(nama_kelas):
        mask = y_uji == indeks
        print(nama, 'akurasi:', round(np.mean(tebakan[mask] == y_uji[mask]), 2))
    return benar / len(y_uji)


def main():
    x, y, nama_kelas = muat_data()
    x_latih, x_uji, y_latih, y_uji = train_test_split(
        x, y, test_size=0.25, random_state=3
    )
    model = latih_model(x_latih, y_latih)

    skor = evaluasi(model, x_uji, y_uji, nama_kelas)
    print('Akurasi keseluruhan:', round(skor, 3))

    # lihat peluang tiap kelas untuk 3 data pertama
    peluang = model.predict_proba(x_uji[:3])
    print('Peluang 3 data pertama:\n', np.round(peluang, 3))


if __name__ == '__main__':
    main()
