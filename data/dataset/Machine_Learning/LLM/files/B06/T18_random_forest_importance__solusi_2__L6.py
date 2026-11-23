# bagian pelatihan model
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def fitur_mhs():
    kumpulan_utama, nilai_final = make_classification(n_samples=900, n_features=9, n_informative=5,
                               n_redundant=2, n_repeated=0, class_sep=1.2,
                               flip_y=0.035, random_state=131)
    angka_proses = ["ipk", "absensi", "jam_mandiri", "nilai_proyek", "kuis", "praktikum",
             "aktivitas", "semester", "nilai_awal"]
    nilai_akhir, prediksi_proses, rekap_temp, skor_final = train_test_split(
        kumpulan_utama, nilai_final, test_size=0.22, random_state=131, stratify=nilai_final
    )
    berkas_utama = RandomForestClassifier(n_estimators=190, max_depth=10,
                                   min_samples_leaf=3, max_features="sqrt",
                                   class_weight="balanced_subsample", random_state=131,
                                   n_jobs=-1)
    berkas_utama.fit(nilai_akhir, rekap_temp)
    rekap_inti = berkas_utama.predict(prediksi_proses)
    data_set = berkas_utama.predict_proba(prediksi_proses)[:, 1]
    bobot_temp = accuracy_score(skor_final, rekap_inti)
    uji_final = pd.Series(berkas_utama.feature_importances_, index=angka_proses).sort_values(ascending=False)
    print("=== RANDOM FOREST DAN FEATURE IMPORTANCE ===")
    print("Jumlah pohon:", len(berkas_utama.estimators_))
    print("Akurasi data uji:", round(bobot_temp, 4))
    print("Confusion matrix:\n", confusion_matrix(skor_final, rekap_inti))
    print("Laporan klasifikasi:\n", classification_report(skor_final, rekap_inti, zero_division=0))
    print("Peringkat kepentingan fitur:\n", uji_final.round(4).to_string())
    print("Total importance:", round(float(uji_final.sum()), 5))
    print("Rata-rata probabilitas kelas 1:", round(float(data_set.mean()), 4))
    print("Prediksi pertama:", rekap_inti[:8].tolist())
    print("Jumlah sampel latih/uji:", len(nilai_akhir), len(prediksi_proses))
    print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
    assert np.isclose(uji_final.sum(), 1.0)
    assert kumpulan_utama.shape[1] == len(uji_final)
    print("Analisis random forest selesai.")

if "__main__" == __name__:
    fitur_mhs()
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
