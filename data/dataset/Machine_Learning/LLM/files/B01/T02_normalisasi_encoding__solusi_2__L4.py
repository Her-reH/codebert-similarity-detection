from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
import numpy as np

def main():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    rng = np.random.default_rng(83)
    count = 425
    frame = pd.DataFrame({
        "study_hours": rng.uniform(1, 9, count),
        "attendance": rng.uniform(50, 100, count),
        "assignment": rng.normal(70 + 1 * 2, 13, count),
        "study_program": rng.choice(["TI", "SI", "DKV"], count),
        "scholarship": rng.choice(["yes", "no"], count),
    })
    logit = 0.55 * frame.study_hours + 0.035 * frame.attendance + 0.025 * frame.assignment
    logit += frame.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    frame["graduated"] = (7.0 < logit + rng.normal(0, 1.2, count)).astype(int)
    X = frame.drop(columns="graduated")
    y = frame["graduated"]
    num_cols = ["study_hours", "attendance", "assignment"]
    cat_cols = ["study_program", "scholarship"]
    prep = ColumnTransformer([("angka", MinMaxScaler(), num_cols),
                              ("kategori", OneHotEncoder(handle_unknown="ignore"), cat_cols)])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.24, random_state=83, stratify=y)
    transformed_train = prep.fit_transform(X_train)
    transformed_test = prep.transform(X_test)
    print("Dimensi hasil encoding:", transformed_train.shape)
    model = LogisticRegression(max_iter=1000)
    model.fit(transformed_train, y_train)
    pred = model.predict(transformed_test)
    print("Akurasi:", round(accuracy_score(y_test, pred), 4))
    print("Contoh label prediksi:", pred[:12].tolist())
    print("Jumlah kelas latih:", y_train.value_counts().to_dict())
    assert len(y_train) == transformed_train.shape[0]
    print("Eksperimen selesai tanpa input tambahan.")


if "__main__" == __name__:
    main()
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T02_normalisasi_encoding",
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
