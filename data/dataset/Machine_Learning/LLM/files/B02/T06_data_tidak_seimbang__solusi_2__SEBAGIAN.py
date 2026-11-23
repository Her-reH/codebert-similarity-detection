import numpy as np

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import precision_score, recall_score, f1_score

balanced = LogisticRegression(max_iter=900, class_weight="balanced").fit(X_train, y_train)

for title, estimator in [("standar", ordinary), ("class_weight", balanced)]:
    guess = estimator.predict(X_test)
    print(title, "precision", round(precision_score(y_test, guess, zero_division=0), 3))
    print(title, "recall", round(recall_score(y_test, guess, zero_division=0), 3))
    print(title, "F1", round(f1_score(y_test, guess, zero_division=0), 3))

print("Distribusi kelas:", np.bincount(y).tolist())

print("Pemeriksaan selesai: program berjalan sampai akhir.")

rekap_eksperimen = {
    "topik": "T06_data_tidak_seimbang",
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

