
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

rng = np.random.default_rng(21)
jumlah_responden = 190

data_akademik = pd.DataFrame({
    "ipk": rng.uniform(2.0, 4.0, jumlah_responden),
    "kehadiran": rng.uniform(55, 100, jumlah_responden),
    "nilai_tugas": rng.uniform(45, 100, jumlah_responden),
    "nilai_uts": rng.uniform(40, 100, jumlah_responden),
    "nilai_uas": rng.uniform(40, 100, jumlah_responden)
})

data_akademik = data_akademik.round(2)

print("SAMPEL DATA AKADEMIK")
print(data_akademik.head())

print("\nStatistik nilai:")
print(data_akademik.describe())

skor_kelulusan = (
    data_akademik["ipk"] * 18
    + data_akademik["kehadiran"] * 0.16
    + data_akademik["nilai_tugas"] * 0.22
    + data_akademik["nilai_uts"] * 0.18
    + data_akademik["nilai_uas"] * 0.26
)

data_akademik["kelas"] = np.select(
    [
        (skor_kelulusan >= 65)
        & (data_akademik["ipk"] >= 2.70)
    ],
    [1],
    default=0
)

fitur = data_akademik.drop(columns=["kelas"])
target = data_akademik["kelas"]

x_belajar, x_validasi, y_belajar, y_validasi = train_test_split(
    fitur,
    target,
    test_size=0.25,
    random_state=21,
    stratify=target
)

model_hutan = RandomForestClassifier(
    n_estimators=120,
    max_depth=5,
    min_samples_leaf=3,
    random_state=21,
    criterion="gini"
)

model_hutan.fit(x_belajar, y_belajar)

prediksi_kelas = model_hutan.predict(x_validasi)

akurasi = accuracy_score(y_validasi, prediksi_kelas)

print("\nHASIL RANDOM FOREST")
print("Akurasi:", round(akurasi * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_validasi, prediksi_kelas))

print("Confusion Matrix:")
print(confusion_matrix(y_validasi, prediksi_kelas))

hasil_pengujian = x_validasi.copy()

hasil_pengujian["kelas_asli"] = y_validasi
hasil_pengujian["kelas_prediksi"] = prediksi_kelas

hasil_pengujian["status"] = hasil_pengujian[
    "kelas_prediksi"
].map({
    0: "Tidak Lulus Tepat Waktu",
    1: "Lulus Tepat Waktu"
})

hasil_pengujian["benar"] = (
    hasil_pengujian["kelas_asli"]
    == hasil_pengujian["kelas_prediksi"]
)

print("\nHASIL KLASIFIKASI")
print(hasil_pengujian.head(12))

print("\nJumlah prediksi benar:")
print(int(hasil_pengujian["benar"].sum()))

print("\nJumlah prediksi salah:")
print(int((~hasil_pengujian["benar"]).sum()))

print("\nPENTINGNYA FITUR")
kepentingan = pd.Series(
    model_hutan.feature_importances_,
    index=fitur.columns
).sort_values(ascending=False)

print(kepentingan)

print("\nJumlah data pelatihan:", len(x_belajar))
print("Jumlah data pengujian:", len(x_validasi))
