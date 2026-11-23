import numpy as np

from sklearn.datasets import make_classification

from sklearn.model_selection import train_test_split

from sklearn.feature_selection import SelectKBest, f_classif

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score

X, y = make_classification(n_samples=360, n_features=14, n_informative=5, n_redundant=3, random_state=31)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=31, stratify=y)

base = LogisticRegression(max_iter=1000)

base.fit(X_train, y_train)

full_score = accuracy_score(y_test, base.predict(X_test))

selector = SelectKBest(score_func=f_classif, k=6)

small_train = selector.fit_transform(X_train, y_train)

def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    X, y = make_classification(n_samples=425, n_features=13, n_informative=4, n_redundant=2, random_state=83)
    x_a, x_b, y_a, y_b = train_test_split(X, y, test_size=.22, random_state=83, stratify=y)
    forest = RandomForestClassifier(n_estimators=100, random_state=83).fit(x_a, y_a)
    score_all = accuracy_score(y_b, forest.predict(x_b))
    mi = mutual_info_classif(x_a, y_a, random_state=83)
    keep = np.argsort(mi)[-5:]
    chosen_forest = RandomForestClassifier(n_estimators=100, random_state=83).fit(x_a[:, keep], y_a)
    score_keep = accuracy_score(y_b, chosen_forest.predict(x_b[:, keep]))
    print("MI tiap fitur:", np.round(mi, 3).tolist())
    print("Fitur dipakai:", keep.tolist())
    print("Akurasi awal/seleksi:", round(score_all, 4), round(score_keep, 4))
    print("Eksperimen selesai tanpa input tambahan.")

if __name__ == "__main__":
    main()

rekap_eksperimen = {
    "topik": "T05_seleksi_fitur",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}

for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")

assert rekap_eksperimen["akses_jaringan"] is False

assert rekap_eksperimen["memerlukan_input_pengguna"] is False

