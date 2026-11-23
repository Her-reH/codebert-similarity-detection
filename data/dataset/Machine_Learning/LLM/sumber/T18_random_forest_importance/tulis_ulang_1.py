import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

olah_01, olah_10 = make_classification(n_samples=760, n_features=9, n_informative=5,
                           n_redundant=2, n_repeated=0, class_sep=1.0,
                           flip_y=0.035, random_state=89)
olah_05 = ["ipk", "absensi", "jam_mandiri", "nilai_proyek", "kuis", "praktikum",
         "aktivitas", "semester", "nilai_awal"]
olah_03, olah_02, olah_12, olah_11 = train_test_split(
    olah_01, olah_10, test_size=0.24, random_state=89, stratify=olah_10
)
olah_06 = RandomForestClassifier(n_estimators=160, max_depth=8,
                               min_samples_leaf=2, max_features="sqrt",
                               class_weight="balanced_subsample", random_state=89,
                               n_jobs=-1)
olah_06.fit(olah_03, olah_12)
olah_08 = olah_06.predict(olah_02)
olah_09 = olah_06.predict_proba(olah_02)[:, 1]
olah_04 = accuracy_score(olah_11, olah_08)
olah_07 = pd.Series(olah_06.feature_importances_, index=olah_05).sort_values(ascending=False)
print("=== ANALISIS HUTAN ACAK ===")
print("Jumlah pohon:", len(olah_06.estimators_))
print("Akurasi data uji:", round(olah_04, 4))
print("Confusion matrix:\n", confusion_matrix(olah_11, olah_08))
print("Laporan klasifikasi:\n", classification_report(olah_11, olah_08, zero_division=0))
print("Peringkat kepentingan fitur:\n", olah_07.round(4).to_string())
print("Total importance:", round(float(olah_07.sum()), 5))
print("Rata-rata probabilitas kelas 1:", round(float(olah_09.mean()), 4))
print("Prediksi pertama:", olah_08[:8].tolist())
print("Jumlah sampel latih/uji:", len(olah_03), len(olah_02))
print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
assert np.isclose(olah_07.sum(), 1.0)
assert len(olah_07) == olah_01.shape[1]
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
