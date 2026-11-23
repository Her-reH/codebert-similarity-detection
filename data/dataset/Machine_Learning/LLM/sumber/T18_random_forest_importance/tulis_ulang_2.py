import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def susun_08():
    susun_01, susun_11 = make_classification(n_samples=900, n_features=9, n_informative=5,
                               n_redundant=2, n_repeated=0, class_sep=1.2,
                               flip_y=0.035, random_state=131)
    susun_05 = ["ipk", "absensi", "jam_mandiri", "nilai_proyek", "kuis", "praktikum",
             "aktivitas", "semester", "nilai_awal"]
    susun_03, susun_02, susun_13, susun_12 = train_test_split(
        susun_01, susun_11, test_size=0.22, random_state=131, stratify=susun_11
    )
    susun_06 = RandomForestClassifier(n_estimators=190, max_depth=10,
                                   min_samples_leaf=3, max_features="sqrt",
                                   class_weight="balanced_subsample", random_state=131,
                                   n_jobs=-1)
    susun_06.fit(susun_03, susun_13)
    susun_09 = susun_06.predict(susun_02)
    susun_10 = susun_06.predict_proba(susun_02)[:, 1]
    susun_04 = accuracy_score(susun_12, susun_09)
    susun_07 = pd.Series(susun_06.feature_importances_, index=susun_05).sort_values(ascending=False)
    print("=== ANALISIS HUTAN ACAK ===")
    print("Jumlah pohon:", len(susun_06.estimators_))
    print("Akurasi data uji:", round(susun_04, 4))
    print("Confusion matrix:\n", confusion_matrix(susun_12, susun_09))
    print("Laporan klasifikasi:\n", classification_report(susun_12, susun_09, zero_division=0))
    print("Peringkat kepentingan fitur:\n", susun_07.round(4).to_string())
    print("Total importance:", round(float(susun_07.sum()), 5))
    print("Rata-rata probabilitas kelas 1:", round(float(susun_10.mean()), 4))
    print("Prediksi pertama:", susun_09[:8].tolist())
    print("Jumlah sampel latih/uji:", len(susun_03), len(susun_02))
    print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
    assert np.isclose(susun_07.sum(), 1.0)
    assert len(susun_07) == susun_01.shape[1]
    print("Analisis random forest selesai.")

if __name__ == "__main__":
    susun_08()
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
