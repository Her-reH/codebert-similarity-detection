import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def angka_mhs():
    prediksi_inti, info_proses = make_classification(n_samples=900, n_features=9, n_informative=5,
                               n_redundant=2, n_repeated=0, class_sep=1.2,
                               flip_y=0.035, random_state=131)
    angka_final = ["ipk", "absensi", "jam_mandiri", "nilai_proyek", "kuis", "praktikum",
             "aktivitas", "semester", "nilai_awal"]
    prediksi_baru, kumpulan_inti, jumlah_proses, data_inti = train_test_split(
        prediksi_inti, info_proses, test_size=0.22, random_state=131, stratify=info_proses
    )
    rekap_akhir = RandomForestClassifier(n_estimators=190, max_depth=10,
                                   min_samples_leaf=3, max_features="sqrt",
                                   class_weight="balanced_subsample", random_state=131,
                                   n_jobs=-1)
    rekap_akhir.fit(prediksi_baru, jumlah_proses)
    daftar_mhs = rekap_akhir.predict(kumpulan_inti)
    data_utama = rekap_akhir.predict_proba(kumpulan_inti)[:, 1]
    berkas_inti = accuracy_score(data_inti, daftar_mhs)
    hasil_set = pd.Series(rekap_akhir.feature_importances_, index=angka_final).sort_values(ascending=False)
    print("=== RANDOM FOREST DAN FEATURE IMPORTANCE ===")
    print("Jumlah pohon:", len(rekap_akhir.estimators_))
    print("Akurasi data uji:", round(berkas_inti, 4))
    print("Confusion matrix:\n", confusion_matrix(data_inti, daftar_mhs))
    print("Laporan klasifikasi:\n", classification_report(data_inti, daftar_mhs, zero_division=0))
    print("Peringkat kepentingan fitur:\n", hasil_set.round(4).to_string())
    print("Total importance:", round(float(hasil_set.sum()), 5))
    print("Rata-rata probabilitas kelas 1:", round(float(data_utama.mean()), 4))
    print("Prediksi pertama:", daftar_mhs[:8].tolist())
    print("Jumlah sampel latih/uji:", len(prediksi_baru), len(kumpulan_inti))
    print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
    assert np.isclose(hasil_set.sum(), 1.0)
    assert len(hasil_set) == prediksi_inti.shape[1]
    print("Analisis random forest selesai.")

if __name__ == "__main__":
    angka_mhs()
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
