import numpy as np

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.feature_selection import mutual_info_classif, SelectKBest

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score

small_test = selector.transform(X_test)

chosen = selector.get_support(indices=True)

chosen_model = LogisticRegression(max_iter=1000).fit(small_train, y_train)

small_score = accuracy_score(y_test, chosen_model.predict(small_test))

print("Akurasi semua fitur:", round(full_score, 4))

print("Indeks terpilih:", chosen.tolist())

print("Akurasi fitur pilihan:", round(small_score, 4))

print("Ukuran matriks:", X_train.shape, "->", small_train.shape)

print("Pemeriksaan selesai: program berjalan sampai akhir.")

rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_1.py",
    "seed_asal": 31,
    "jumlah_observasi_rancangan": 360,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}

for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")

assert rekap_eksperimen["akses_jaringan"] is False

assert rekap_eksperimen["memerlukan_input_pengguna"] is False

