import numpy as np
# siapkan data
import pandas as pd
from sklearn.datasets import make_classification
# langkah berikutnya
from sklearn.model_selection import train_test_split
# proses data mahasiswa
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# evaluasi hasil
X,  y = make_classification(n_samples=760, n_features=9,  n_informative=5,
                           n_redundant=2, n_repeated=0, class_sep=1.0,
                           flip_y=0.035, random_state=89)
fitur = ["ipk",  "absensi", "jam_mandiri", "nilai_proyek",  "kuis", "praktikum",
         "aktivitas",  "semester", "nilai_awal"]
X_train, X_test,  y_train, y_test = train_test_split(
    X, y, test_size=0.24, random_state=89, stratify=y
)
# proses data mahasiswa
hutan = RandomForestClassifier(n_estimators=160,  max_depth=8,
                               min_samples_leaf=2, max_features="sqrt",
                               class_weight="balanced_subsample", random_state=89,
                               n_jobs=-1)
hutan.fit(X_train, y_train)
prediksi = hutan.predict(X_test)
probabilitas = hutan.predict_proba(X_test)[:, 1]
akurasi = accuracy_score(y_test,  prediksi)
# hitung nilai
importance = pd.Series(hutan.feature_importances_,  index=fitur).sort_values(ascending=False)
print("=== RANDOM FOREST DAN FEATURE IMPORTANCE ===")
# konfigurasi awal
print("Jumlah pohon:", len(hutan.estimators_))
# evaluasi hasil
print("Akurasi data uji:", round(akurasi, 4))
# ringkasan
print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
print("Laporan klasifikasi:\n", classification_report(y_test,  prediksi,  zero_division=0))
# proses data mahasiswa
print("Peringkat kepentingan fitur:\n",  importance.round(4).to_string())
# proses data mahasiswa
print("Total importance:",  round(float(importance.sum()), 5))
print("Rata-rata probabilitas kelas 1:", round(float(probabilitas.mean()), 4))
print("Prediksi pertama:", prediksi[:8].tolist())
# pembagian data
print("Jumlah sampel latih/uji:", len(X_train),  len(X_test))
print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
assert np.isclose(importance.sum(), 1.0)
assert len(importance) == X.shape[1]
print("Analisis random forest selesai.")
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
# Setiap pohon dilatih pada sampel bootstrap dan subset fitur.
# Importance dirangkum untuk melihat atribut yang sering membantu pemisahan.
# Evaluasi akhir memakai data yang tidak dipakai saat pelatihan.
