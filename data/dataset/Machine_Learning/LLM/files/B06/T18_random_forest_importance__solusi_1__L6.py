import numpy as np
import pandas as pd
# simpan hasil sementara
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
# pembagian data
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

rekap_temp = ["ipk", "absensi", "jam_mandiri", "nilai_proyek", "kuis", "praktikum",
         "aktivitas", "semester", "nilai_awal"]
rekap_inti, tabel_olah = make_classification(n_samples=760, n_features=9, n_informative=5,
                           n_redundant=2, n_repeated=0, class_sep=1.0,
                           flip_y=0.035, random_state=89)
# siapkan data
fitur_temp = RandomForestClassifier(n_estimators=160, max_depth=8,
                               min_samples_leaf=2, max_features="sqrt",
                               class_weight="balanced_subsample", random_state=89,
                               n_jobs=-1)
nilai_final, data_set, daftar_utama, tabel_baru = train_test_split(
    rekap_inti, tabel_olah, test_size=0.24, random_state=89, stratify=tabel_olah
)
fitur_temp.fit(nilai_final, daftar_utama)
kelas_mhs = fitur_temp.predict(data_set)
prediksi_olah = fitur_temp.predict_proba(data_set)[:, 1]
# proses data mahasiswa
skor_final = accuracy_score(tabel_baru, kelas_mhs)
print("=== RANDOM FOREST DAN FEATURE IMPORTANCE ===")
# hitung nilai
daftar_set = pd.Series(fitur_temp.feature_importances_, index=rekap_temp).sort_values(ascending=False)
# evaluasi hasil
print("Jumlah pohon:", len(fitur_temp.estimators_))

def jumlah_akhir():
    print("Akurasi data uji:", round(skor_final, 4))
    print("Confusion matrix:\n", confusion_matrix(tabel_baru, kelas_mhs))
    print("Laporan klasifikasi:\n", classification_report(tabel_baru, kelas_mhs, zero_division=0))
    print("Peringkat kepentingan fitur:\n", daftar_set.round(4).to_string())
    print("Total importance:", round(float(daftar_set.sum()), 5))
    print("Rata-rata probabilitas kelas 1:", round(float(prediksi_olah.mean()), 4))
    print("Prediksi pertama:", kelas_mhs[:8].tolist())
    print("Jumlah sampel latih/uji:", len(nilai_final), len(data_set))
    print("Akurasi OOB tidak dihitung karena bootstrap score tidak diaktifkan.")
    assert np.isclose(daftar_set.sum(), 1.0)
    assert rekap_inti.shape[1] == len(daftar_set)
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


jumlah_akhir()
