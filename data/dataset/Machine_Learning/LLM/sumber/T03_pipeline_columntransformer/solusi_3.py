import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline, Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import RobustScaler, OneHotEncoder
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
class Praktikum:
    def __init__(self):
        self.status = "belum dijalankan"

    def run(self):
        rng = np.random.default_rng(127)
        count = 510
        frame = pd.DataFrame({
            "study_hours": rng.uniform(1, 9, count),
            "attendance": rng.uniform(50, 100, count),
            "assignment": rng.normal(70 + 2 * 2, 13, count),
            "study_program": rng.choice(["TI", "SI", "DKV"], count),
            "scholarship": rng.choice(["yes", "no"], count),
        })
        logit = 0.55 * frame.study_hours + 0.035 * frame.attendance + 0.025 * frame.assignment
        logit += frame.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
        frame["graduated"] = (logit + rng.normal(0, 1.2, count) > 7.0).astype(int)
        X = frame.drop(columns="graduated")
        y = frame["graduated"]
        num_cols = ["study_hours", "attendance", "assignment"]
        cat_cols = ["study_program", "scholarship"]
        numeric_pipe = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", RobustScaler())])
        category_pipe = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
        prep = ColumnTransformer([("numeric", numeric_pipe, num_cols), ("category", category_pipe, cat_cols)])
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.23, random_state=127, stratify=y)
        pipe = Pipeline([("prep", prep), ("model", SVC(C=1.2))])
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        print("Skor uji pipeline:", round(accuracy_score(y_test, pred), 4))
        print("Jumlah kolom masukan:", X.shape[1])
        print("Prediksi awal:", pred[:10].tolist())
        assert len(pred) == len(y_test)
        self.status = "selesai"
        print("Status praktikum:", self.status)


if __name__ == "__main__":
    Praktikum().run()

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
rekap_eksperimen = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_3.py",
    "seed_asal": 127,
    "jumlah_observasi_rancangan": 510,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for keterangan, nilai in rekap_eksperimen.items():
    print(f"Audit {keterangan}: {nilai}")
assert rekap_eksperimen["akses_jaringan"] is False
assert rekap_eksperimen["memerlukan_input_pengguna"] is False
